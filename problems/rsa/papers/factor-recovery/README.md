# Factor Recovery

## Modular Sequences, Exact Selectors, and the Cost of Evaluation

By **Dom the Developer** · December 6, 2026

[Read online](index.html) · [PDF](paper.pdf) · [LaTeX](paper.tex) · [Markdown](paper.md) · [Complete source package](source.zip)

Exact modular lifting, factorial and binomial selectors, polynomial-time guarantees for explicit promised families, and an infinite counterfamily against any fixed polynomial-width terminal window. The missing general binomial-gcd evaluator is specified precisely.

The selector theorem does not establish inexpensive evaluation. No general classical polynomial-time factoring theorem, RSA-2048 factorization, cryptographic hardness proof, or global optimality result is claimed.

## Evidence

- [Complete preserved original record](../../artifacts/factor-recovery/original/README.md).
- [Fresh replay](../../artifacts/factor-recovery/replay-summary.json): 1,501,715 assertions, zero failures, all 15,658 semiprimes below 65,536.
- [Five generated close-factor examples](../../artifacts/factor-recovery/promised-family-results.json), from 16 through 256 bits.
- [Lean companion](../../lean/projects/factor-recovery/README.md): 66 theorems and 4 definitions; all 70 declarations audited, including the implementation contracts and evaluator limitations.
- [Bounded Python program](../../code/factor-recovery/implementation/README.md): accepts arbitrary 2048-bit integers, verifies every returned split, and reports unresolved cases explicitly.
- [Independent implementation replay](../../artifacts/factor-recovery/implementation/replay.json): 20 tests, 335 exact fields across six cases, certified synthetic controls, and a completed 4,194,305-term negative run.
- [Exact figure data](../../artifacts/factor-recovery/figure-data.json).
- [Evaluation limits](../../artifacts/factor-recovery/evaluation-limits/): twelve new Lean theorems and 135,665 toy assertions. The bounded probes provably have gcd one under the stated RSA prime-size and separation conditions. General efficient evaluation remains open.
- [Sources and editorial record](SOURCES.md).

## Reproduction

From the repository root:

~~~sh
python3 problems/rsa/code/factor-recovery/replay.py --families
python3 problems/rsa/code/factor-recovery/make_figures.py
python3 problems/rsa/code/factor-recovery/implementation/verify_publication.py
python3 problems/rsa/code/factor-recovery/implementation/make_figure.py
python3 problems/rsa/code/factor-recovery/verify_evaluation_limits.py
python3 problems/rsa/code/factor-recovery/build_publication.py
tectonic -X compile problems/rsa/papers/factor-recovery/paper.tex --keep-logs
~~~

Omit --families for the standard-library-only audit. Generated examples need python-flint; figures need matplotlib; publication generation needs Pandoc and a LaTeX engine. The pinned Lean project has separate instructions. The ZIP preserves repository-relative paths.

## Source coverage

The mathematical framework, original programs, numerical records, and checksum manifest were recovered in full. The available conversation summary supplied the request sequence. A complete message-by-message transcript was not recovered; this is a documented reconstruction, not a verbatim chat export.

## Paths forward

Construct a general polynomial-time binomial-gcd evaluator; derive a short certified factor-containing set from the product; or prove efficient extraction from compressed modular constraints, including all construction and storage costs.
