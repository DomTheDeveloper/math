#!/usr/bin/env python3
"""Build the research note and accessible static page. By Dom the Developer."""
from pathlib import Path
import argparse
import posixpath
import re
import shutil
import subprocess
import tempfile

BASE = Path(__file__).resolve().parent
TITLE = 'Second-Harmonic Bounds and the RSA Research Suite'


def expanded_source():
    source = (BASE/'README.md').read_text()
    notes = []
    for folder, filename, number, prefix in [
        ('literature', 'README.md', 9, 'L'),
        ('transfer', 'README.md', 10, 'T'),
        ('enclosure', 'README.md', 11, 'E'),
        ('enclosure', 'quadrature.md', 12, 'Q'),
        ('enclosure', 'integer_schedule.md', 13, 'I'),
        ('compression', 'README.md', 14, 'C'),
        ('literature', 'acceleration.md', 15, 'A'),
        ('audit', 'README.md', 16, 'S'),
    ]:
        lines = (BASE/folder/filename).read_text().splitlines()
        title = lines[0].removeprefix('# ')
        body = '\n'.join(lines[5:]).lstrip()
        body = re.sub(r'^##', '###', body, flags=re.MULTILINE)
        body = re.sub(r'\[(\d+)\]', lambda m: '['+prefix+m[1]+']', body)
        def local_link(match):
            target = match[1]
            if '://' in target or target.startswith(('#', 'mailto:')):
                return match[0]
            return ']('+posixpath.normpath(folder+'/'+target)+')'
        body = re.sub(r'\]\(([^)]+)\)', local_link, body)
        notes.append('## '+str(number)+'. '+title+'\n\n'+body)
    marker = '<!-- FOLLOWUP_NOTES -->'
    if source.count(marker) != 1:
        raise ValueError('Expected one follow-up insertion marker')
    return source.replace(marker, '\n\n'.join(notes))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tex-format', type=Path, help='Optional local pdflatex format file')
    args = parser.parse_args()
    for tool in ('pandoc', 'pdflatex'):
        if shutil.which(tool) is None:
            raise SystemExit(f'Required document tool is unavailable: {tool}')
    with tempfile.TemporaryDirectory(prefix='second-harmonic-note-') as directory:
        temp = Path(directory)
        combined = temp / 'combined.md'
        combined.write_text(expanded_source())
        nav = temp / 'nav.html'
        nav.write_text('<nav aria-label="Breadcrumb"><a href="../../">RSA suite</a> / '
                       '<a href="../">Experiments</a> / '
                       '<a href="https://domthedeveloper.com">Dom the Developer</a></nav>\n')
        subprocess.run(['pandoc', str(combined), '--from=markdown',
                        '--to=html5', '--standalone', '--mathml',
                        '--metadata', f'pagetitle={TITLE}', '--css=style.css',
                        '--include-before-body', str(nav),
                        '--output', str(BASE/'index.html')], check=True)
        header = temp/'header.tex'
        header.write_text('\\AtBeginDocument{\\hypersetup{pdftitle={'+TITLE+'},pdfauthor={Dom the Developer}}}\n'
                          '\\setlength{\\emergencystretch}{3em}\n')
        subprocess.run(['pandoc', str(combined), '--from=markdown',
                        '--to=latex', '--standalone', '-V', 'geometry:margin=0.85in',
                        '-V', 'papersize:letter', '-V', 'fontsize:11pt',
                        '-V', 'colorlinks:true', '--include-in-header', str(header),
                        '--output', str(BASE/'paper.tex')], check=True)
        command = ['pdflatex', '-interaction=nonstopmode', '-halt-on-error']
        if args.tex_format:
            command.append('-fmt='+str(args.tex_format.resolve()))
        command += ['-output-directory', str(temp), str(BASE/'paper.tex')]
        for _ in range(2):
            run = subprocess.run(command, cwd=BASE, stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT, text=True, timeout=45)
            if run.returncode:
                raise SystemExit(run.stdout[-12000:])
        shutil.copyfile(temp/'paper.pdf', BASE/'paper.pdf')
        warnings = [line for line in (temp/'paper.log').read_text().splitlines()
                    if 'Overfull' in line or 'Missing character' in line]
        if warnings:
            print('\n'.join(warnings))
    print('Built index.html, paper.tex and paper.pdf')


if __name__ == '__main__':
    main()
