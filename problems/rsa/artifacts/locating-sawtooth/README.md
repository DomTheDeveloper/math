# Exact illustrative data

**Dom the Developer · December 6, 2026**

[Paper and figures](../../papers/locating-sawtooth/) ·
[Plot generator](../../code/locating-sawtooth/make_figures.py) ·
[Lean build receipt](../../lean/projects/locating-sawtooth/build-receipt.json) ·
[Lean axiom report](../../lean/projects/locating-sawtooth/axiom-audit.log)

The JSON records the four exact feature points for 91 = 13 × 7, all nine eligible rising rows and their rational crossing addresses, and the 115 counterexample. The CSV contains the 36 discrete samples in the plotted eight-row window. Factors are supplied to the illustration. This is a record of exact arithmetic and geometry, not a blind large-input factoring benchmark.

The figure generator verifies the 91 peak gcd, exact crossing uniqueness in its complete candidate range, and the two relevant 115 crossings before exporting the data. Its rational calculations precede floating-point rendering.

The Lean receipt describes 39 successfully compiled theorems and their precise scope. Manuscript arguments about prime enumeration, adjacency, candidate-row counts, analytic precision, and bit complexity are not inferred from that theorem count.

The [PDF build receipt](paper-build-receipt.json) records the Tectonic compiler version, seven-page output, source and PDF hashes, and actual diagnostics. The [full TeX log](paper.log) and [compiler output](paper-build.log) preserve that build record.
