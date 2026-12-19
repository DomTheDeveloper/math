# Halver: exact candidate reduction in affine binary systems

**Dominic Aziz Dabish (Dom the Developer)**  
**Technical note and reproducible reference implementation, December 19, 2026**

[Read the paper](Halver_Affine.pdf) · [Readable source](paper.md) · [Download source and data](Halver_Affine_Source.zip)

This release presents standard binary Gaussian elimination as an exact
candidate-halving process. For a consistent system on `d` unknown bits with
coefficient rank `r`, the represented candidate set has `2**(d-r)` elements.
Every new independent equation halves that set; redundant equations retain it;
contradictions are reported. Optional kernel vectors certify the equal split.

This is an expository implementation of classical linear algebra. It does not
implement integer factorization, an RSA HILO, or an instantaneous primitive.
The large dimensions below count unknowns in supplied binary linear equations.

## Results

- All **167,606** state/equation transitions passed across every distinct
  nonempty affine candidate set through **five variables** (2,824 states).
- The suite checked **120,482** pairing witnesses and **634,876** directed
  candidate-to-partner checks. It also covered 5,040 permutations of the
  disclosed seven-row fixture and 24 malformed-input cases.
- All **33** dense-system trials passed, with three trials at each width from
  8 through **8,192 variables**. Every sampled system had full column rank.
- Median solve time was **0.135211 seconds** for 2,048 variables and
  **2.960884 seconds** for 8,192 variables on the recorded shared host.

These are scoped executable checks and measurements, not formal proof-assistant
verification or a comparison with optimized libraries such as M4RI.

## Quick start

The solver and validator require Python 3.10 or newer and use only the
standard library. The benchmark runner additionally requires Linux or Unix
because it records process resource usage with Python's `resource` module.

```bash
python3 halver.py
python3 validate.py --max-width 5 --output reproduced/validation.json
python3 benchmark.py --output reproduced
```

The `reproduced/` destination preserves the published measurements. The default
benchmark uses three trials each at 8, 16, 32, 64, 128, 256, 512, 1024, 2048,
4096, and 8192 variables. For a short run:

```bash
python3 benchmark.py --sizes 8 16 32 64 --repeats 3 --output reproduced
```

### API

```python
from halver import AffineHalver

state = AffineHalver(3)
state.add(0b011, 1)  # x0 XOR x1 = 1
step = state.add(0b110, 0, certificate=True)  # x1 XOR x2 = 0
assert step.status == "independent"
assert state.rank == 2
assert state.candidate_count == 2
state.add(0b001, 1)  # x0 = 1
assert state.solution() == 0b001
```

Bit `j` of a mask denotes variable `x_j`. The optional witness `v` satisfies
every previous coefficient equation homogeneously and flips the new equation.
It certifies pairing of candidates; it is not a supplied answer. For a deficient
consistent system, `solution()` returns a representative with free variables
zero. A contradiction makes the state absorbing and `solution()` raises.

## Mathematical guarantee and cost

For `C = {x : A x = b}`, consistency and rank-nullity give `|C| = 2^(d-r)`.
An independent new row has a kernel vector `v` for the previous system with
new-row parity one. Translation `x -> x XOR v` pairs the accepted and rejected
halves. The paper gives the full proofs and the dependent-row classification.

A straightforward dense implementation has an `O(m*d^2)` bit-operation upper
bound for `m` supplied rows and `O(d^2)` basis storage. For `m = O(d)`, total
work is `O(d^3)`. Integer-packed row operations are not constant-cost operations
in that bit model. Exact halving depth and elapsed runtime are different.

## Validation scope

The independent reference uses explicit truth-table intersections, not Gaussian
elimination. It discovers every nonempty affine set through width five and
tests every next equation from one canonical construction of that set. This
does not cover every syntactic history or every internal echelon basis. The
separate six-bit fixture is checked in all 5,040 row orders.

Full counts, reference-transition hashes, source hashes, and run environment:
[validation.json](results/validation.json).

## Scaling protocol

At width `d`, the harness draws `d+32` dense coefficient rows from a seeded
pseudorandom generator. A separately generated witness produces a consistent
right-hand side. The solver receives only the rows and right-hand sides; it
does not receive that witness. No sample is rerolled because of rank or timing.
Every recovered assignment is checked against every original equation. Full
rank additionally requires equality to the generated witness.

Solve time includes state creation, all insertions, and extraction. Measured
total also includes input generation, right-hand sides, hashing, and final
verification; interpreter startup, imports, and result serialization are
excluded. Optional pairing witnesses are disabled in scaling timings and
tested separately on the exhaustive small domain. All three timings at each
width are retained, rather than selecting the fastest run.

- [All trials and metadata](results/benchmark.json)
- [Raw CSV](results/benchmark.csv)
- [Summary CSV](results/benchmark_summary.csv)
- [Scaling figure](figures/scaling.png)

The recorded environment was CPython 3.12.16 on an AMD EPYC 9V74 shared Linux
host. The reference solver is sequential. The small sample count and shared
host limit timing conclusions.

## Rebuild the report

The optional document builder additionally needs Matplotlib, Pandoc, and
Tectonic. It checks source hashes against the recorded result files before
building the report and does not rerun the experiments.

```bash
python3 build_report.py
python3 package_release.py
```

The report template is `paper_template.md`; `paper.md` and `paper.tex` are
generated editable sources. The archive includes the paper, source, figures,
data, and a SHA-256 manifest. Archived results remain a record of their exact
source versions; a changed solver requires a new validation and benchmark run.

## Attribution and status

The underlying rank-nullity and Gaussian-elimination results are classical.
For established efficient dense GF(2) implementations, see Martin R. Albrecht,
Gregory V. Bard, and Clément Pernet, *Efficient Dense Gaussian Elimination over
the Finite Field with Two Elements* (2011),
[arXiv:1111.6549](https://arxiv.org/abs/1111.6549).

This is a public expository technical note, not a claim of a new elimination
algorithm or a peer-reviewed publication. Preparation used AI-assisted writing
and coding. An efficient reduction of general factor-sum constraints to this
tractable affine family is not supplied.
