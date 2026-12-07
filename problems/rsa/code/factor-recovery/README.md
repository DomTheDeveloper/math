# Reproduction

By Dom the Developer.

The two original verification programs are unchanged copies. The replay.py wrapper validates their checksums, reruns the bounded audit, and compares exact fields; --families adds the five generated examples.

make_figures.py generates the three figures and exact data. build_publication.py, additions.md, and the two templates build the edited Markdown, LaTeX, and HTML from the preserved report.

Use the wrapper to write new results to the artifacts directory without changing the original data. The original programs, when run directly, write results beside themselves.
