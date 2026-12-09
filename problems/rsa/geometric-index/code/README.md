# Code and reproduction

**Dom the Developer**

These programs support the paper
[The Sawtooth Index as a Geometric Boundary Difference](../paper.pdf).
All computational demonstrations have explicit small-input bounds. The code
does not implement an unrestricted large-integer recovery method.

## Programs

| File | Purpose | Scope |
|---|---|---|
| [bounded_sawtooth_index.py](bounded_sawtooth_index.py) | Build the exact reverse table; independently validate it; run the original benchmark protocol | At most 20 input bits |
| [geometric_identity_demo.py](geometric_identity_demo.py) | Check the weighted identity and render the 119 example | Cutoffs 0 through 4,095 |
| [boundary_audit.py](boundary_audit.py) | Check cancellation, complete-column and repeated-rank block sums, grouping, and envelope examples | Exhaustive checks through 65,535; fixed illustrations below 2²⁰ |
| [draw_sawtooth_laser.py](draw_sawtooth_laser.py) | Draw the original sawtooth and the supplied mirror for 119 | Fixed seven-bit example |

The first and third programs use only the Python standard library. Rendering
the geometric figure additionally requires NumPy and Matplotlib. The preserved
timing record was generated with Python 3.12.16 on x86-64 Linux.

## Run from the project directory

```bash
python3 code/boundary_audit.py
python3 code/bounded_sawtooth_index.py --bits 20 --query 119 118 218 219 221 121
```

The boundary audit writes [experiments/boundary_audit.json](../experiments/boundary_audit.json).
It compares the weighted formula, its boundary differences, the cancelled
selector, and grouped counts against a separately constructed and independently
classified reference table. It also verifies 4,960 supplied equal-rank blocks.

The query example returns index 19 for 119 and reports no point for 121, because
the graph excludes prime squares. Queries outside the declared table range
raise a range error. The original global index is preserved: omitted products
above a cutoff do not cause later rows to be renumbered.

To regenerate the original figure and its smaller verification example:

```bash
python3 code/geometric_identity_demo.py
```

This script writes its generated PNG, SVG, and verification JSON beside the
script. The published copies are in [figures/](../figures/) and
[experiments/geometric_identity_checks.json](../experiments/geometric_identity_checks.json).

To make a fresh timing record while preserving the original measurement:

```bash
python3 code/bounded_sawtooth_index.py --benchmark --output fresh_benchmark_results.json
```

Expect timing variation. The published
[benchmark_results.json](../experiments/benchmark_results.json) remains the
record of the original run; later timings should be identified separately.

## How to interpret the evidence

The audit's candidate tests and prime-count requests are **logical operation
counts**. Primality and prime ranks are supplied by the bounded, precomputed
prime data in this audit. They must not be interpreted as constant-time
operations on arbitrarily large inputs or as measured wall-clock speedups.

The smooth-envelope examples use ordinary floating-point subtraction. They
illustrate the mathematically proved failure family; they are not certified
large-argument evaluations. The interval enclosing
\(\sum_p p^{-3}\) instead uses directed Decimal arithmetic and an explicit
tail bound. Its method and endpoints are recorded in the audit JSON.

The original inverse-table timings include three complete builds per range and
five timed batches of 100,000 fixed-seed queries. Query timing includes the
checked public method and a checksum, and excludes preprocessing, validation,
input generation, warm-up, and file I/O. The reported memory numbers are array
payloads, excluding Python overhead and temporary arrays.

For complete scope and proof status, read [verification.md](../verification.md)
and [lean/README.md](../lean/README.md).

## Rebuild the paper and archive

From the project directory, with Tectonic and the figure dependencies installed:

```bash
python3 render_publication_figures.py
tectonic paper.tex
python3 package_source.py
python3 verify_publication.py
```

The packaging script writes [manifest.json](../manifest.json), with SHA-256
hashes for every included publication file, and [source.zip](../source.zip).
The archive uses fixed entry timestamps and sorted paths. Rebuilding the PDF
or regenerating data can change its bytes; rebuild the manifest afterward.
The integrity verifier checks source provenance, local page links, file hashes,
and archive contents. It does not replace the mathematical proofs or finite
audit. In an extracted archive, it checks all file hashes and skips the outer
ZIP check when that ZIP is absent.
