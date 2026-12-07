#!/usr/bin/env python3
"""Render the preserved article as the project's reading page."""
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
body = subprocess.check_output(
    ["pandoc", str(root / "paper.md"),
     "--from=markdown+tex_math_single_backslash", "--to=html5", "--mathjax"],
    text=True,
)
page = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>From Repeated Addition to the Factor Sum | Dom the Developer</title>
<meta name="author" content="Dom the Developer">
<meta name="description" content="Repeated addition, the sum and gap of two primes, Euler's totient, and exact non-coprime counting.">
<link rel="canonical" href="https://domthedeveloper.com/math/problems/rsa/factor-sum/">
<style>
:root{color-scheme:light;--ink:#16283c;--muted:#5b6774;--line:#dbe3eb;--accent:#165b78}
*{box-sizing:border-box}body{margin:0;background:#fafbfc;color:var(--ink);font:18px/1.7 Georgia,"Times New Roman",serif}
.page{max-width:850px;margin:0 auto;padding:32px 34px 64px}a{color:var(--accent);text-underline-offset:.18em}
nav,.byline,.files,footer{font:14px/1.7 system-ui,sans-serif}nav{margin-bottom:34px}
header{border-bottom:1px solid var(--line);padding-bottom:26px;margin-bottom:32px}
h1{font-size:clamp(30px,5vw,43px);line-height:1.2;letter-spacing:-.025em;max-width:760px;margin:.2em 0 .5em}
h2{font-size:27px;line-height:1.3;margin:2em 0 .7em}h3{font-size:21px;line-height:1.4;margin:1.6em 0 .5em}
p{margin:1em 0}.byline{color:var(--muted)}.files{display:flex;flex-wrap:wrap;gap:10px 20px;margin-top:20px}
.math.display{display:block;overflow-x:auto;overflow-y:hidden;padding:12px 0}
blockquote{border-left:3px solid #74a6b7;padding:3px 20px;margin:24px 0;background:#f0f5f7}
li{margin:.25em 0}table{border-collapse:collapse;width:100%;font-size:.9em}th,td{padding:8px;border-bottom:1px solid var(--line);text-align:left}pre{overflow:auto;padding:14px;background:#eef2f5;font-size:14px}code{font-size:.85em}footer{border-top:1px solid var(--line);margin-top:42px;padding-top:20px;color:var(--muted)}
@media(max-width:540px){body{font-size:17px}.page{padding:22px 18px 48px}h2{font-size:23px}}
@media print{body{background:white}.page{max-width:none;padding:0}.files,nav{display:none}a{color:inherit}.math.display{overflow:visible}}
</style>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
</head>
<body><div class="page">
<nav><a href="../../../">Mathematics work</a> / <a href="../">RSA and integer factorization</a></nav>
<header>
<h1>From Repeated Addition to the Factor Sum</h1>
<p class="byline">By <a href="https://domthedeveloper.com">Dom the Developer</a> · December 6, 2026</p>
<div class="files"><a href="paper.pdf">Read PDF</a><a href="paper.tex">LaTeX source</a><a href="paper.md">Original text</a><a href="https://github.com/DomTheDeveloper/math/tree/main/problems/rsa/factor-sum/lean">Lean proofs</a><a href="verification.json">Exact checks</a><a href="counting-followup.html">Prefix-count companion</a></div>
</header>
<main>
""" + body + """
</main>
<footer>Mathematics work — by <a href="https://domthedeveloper.com">Dom the Developer</a>.<br>
<a href="https://github.com/DomTheDeveloper/math/tree/main/problems/rsa/factor-sum">Publication sources and proof scope</a></footer>
</div></body></html>
"""
(root / "index.html").write_text(page)

# The companion has its own page; the preserved article body stays untouched.
companion = (root / "counting-followup.md").read_text()
companion_body = subprocess.check_output(
    ["pandoc", "--from=markdown+tex_math_single_backslash", "--to=html5", "--mathjax"],
    input="## Scope\n" + companion.split("## Scope\n", 1)[1], text=True,
)
head = page.split("<header>", 1)[0]
head = head.replace("From Repeated Addition to the Factor Sum |", "Prefix Counts and the Factor Sum |")
head = head.replace('href="https://domthedeveloper.com/math/problems/rsa/factor-sum/"',
                    'href="https://domthedeveloper.com/math/problems/rsa/factor-sum/counting-followup.html"')
head = head.replace("Repeated addition, the sum and gap of two primes, Euler's totient, and exact non-coprime counting.",
                    "Exact shortened-count identities, residue-sum classification, proofs, and bounded verification.")
companion_page = head + """<header>
<h1>Prefix Counts and the Factor Sum</h1>
<p class="byline">By <a href="https://domthedeveloper.com">Dom the Developer</a> · December 6, 2026</p>
<div class="files"><a href="./">Original article</a><a href="counting-followup.md">Companion source</a><a href="counting-check/results.json">Verification results</a><a href="https://github.com/DomTheDeveloper/math/tree/main/problems/rsa/factor-sum/counting-check">Reproduce the checks</a></div>
</header><main>
""" + companion_body + "\n</main>\n" + page.split("</main>\n", 1)[1]
(root / "counting-followup.html").write_text(companion_page)
print("Built the original and companion reading pages.")
