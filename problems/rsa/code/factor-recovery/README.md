# Reproduction

By Dom the Developer.

The two original verification programs are unchanged copies. The replay.py wrapper validates their checksums, reruns the bounded audit, and compares exact fields; --families adds the five generated examples.

make_figures.py generates the three figures and exact data. build_publication.py, additions.md, and the two templates build the edited Markdown, LaTeX, and HTML from the preserved report.

The current builder also incorporates implementation.md and evaluation-limits.md.
The latter records the checked limitations of the bounded stages, a valid modular
quotient identity, output-size scope, and primary-source attribution.

Use the wrapper to write new results to the artifacts directory without changing the original data. The original programs, when run directly, write results beside themselves.

## Bounded Python implementation

[Implementation and usage](implementation/README.md) provides the executable
`solve(N)` interface for arbitrary integer inputs, including 2048-bit inputs.
It returns a verified integer factor pair or an explicit unresolved result.
The implementation has independent regression tests, certified synthetic
controls, and a full replay verifier. Its original sources and measurements
are preserved separately from the publication replay.

From the repository root:

```sh
python3 problems/rsa/code/factor-recovery/implementation/verify_publication.py
python3 problems/rsa/code/factor-recovery/implementation/make_figure.py
python3 problems/rsa/code/factor-recovery/verify_evaluation_limits.py
```

The limitation audit uses known toy prime pairs with products at most 65,535.
Its custom widths zero through eight and caps `min(20,q-1)` check the predicted
failure conditions; they are not the published solver defaults or a performance
benchmark. The solver source and its original large synthetic observations are unchanged.
