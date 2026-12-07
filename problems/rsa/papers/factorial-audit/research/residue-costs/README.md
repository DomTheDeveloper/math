# From Residues to Witnesses

**Exact Sieve Counts and the Cost of Locating a Factor**

By **Dom the Developer** · December 6, 2026

This note separates exact residue coverage, short-interval candidate counts, and
the cost of locating a factor. It reviews Hittmeir's known sum-discriminant
identities, proves elementary bounds for squarefree CRT class lists, and gives
explicit limits on the conclusions supported by those counts. No unknown factor
was recovered and no new factoring exponent or record is claimed.

## Read and reproduce

- [Paper PDF](paper.pdf) · [LaTeX source](paper.tex) · [Readable paper](paper.md).
- [Detailed verification report](report.md) · [Exact verification receipt](verification.json).
- [Fixed-fixture verifier](verify_residue_counts.py) · [Formula-derived scale data](scale-data.csv).
- [Publication build record](publication-build.json).

## Main results

For a unit parameter modulo a product of `t` distinct odd primes, the known local
trace count is `(ell + chi_ell(a))/2`. CRT multiplies these counts. If `R` is the
complete-period class count and `rho = R/M`, the note proves

\[
R\ge t!,\qquad
\frac{2^{-t}}{t+1}\le\rho\le2^{-t}\frac{t+2}{2}.
\]

A fixed-power density target `rho <= N^(-delta)` therefore requires
`t = Omega(log N)`. Explicitly emitting every CRT class then requires
`exp(Omega(log N log log N))` records. Conversely, an explicit class budget
`R <= N^alpha` permits only a subpower density saving. These statements concern
complete explicit lists for squarefree moduli, not prime-power constraints,
implicit methods, or factoring in general. Adding factor-sum parity preserves
`R` classes modulo `2M`.

The exact floor-count formula also shows why full-period density cannot simply
be applied to a short interval. At `a=1`, `M=15`, the allowed classes are
`{2,5,7,8,10,13}`. The two-integer intervals `[3,4]` and `[7,8]` contain zero and
two allowed values, respectively, while density times width is `4/5` for both.
Hittmeir's Section 5, Equation (5.1), explicitly treats its short-interval
thinning as heuristic.

The paper additionally proves a prime-survivor bound for unit-only wheels and
the inequality `sum sqrt(h_i) >= sqrt(sum h_i)` for independently charged dense
partitions. Its interval-extraction formula is an upper accounting bound for
independent calls to established Harvey–Hittmeir theory. Existing faster
algorithms are attributed to prior work; none was implemented for this note.

![Complete-period density reduction and CRT class growth. These are count models, not factoring runtimes.](figures/residue-scales.png)

## Evidence and scope

The verifier passed **31,852 exact assertions with zero failures**. Its fixed
domain contains **312 field parameters** and **1,154 CRT parameters across 15
declared moduli at most 1155**. The 32 scale rows multiply local cardinality
formulas; large CRT residue sets were not enumerated. The plotted density and
class-growth scales are not runtime measurements.

Finite checks supplement the written proofs; they do not prove the theorems
universally. There is no new Lean compilation or cryptographic factor-recovery
experiment. The cost discussion accounts for `T_build`, `T_setup`, `T_online`,
`T_verify`, `S_index`, and `S_peak`, and separates first-answer cost from an
amortized cost with an actually shared build.

Run the fixed checks and publication builder from this directory:

```sh
python3 verify_residue_counts.py
python3 build.py
```

The verifier needs only Python's standard library. Building also requires
Matplotlib, Pandoc, Tectonic, and pypdf. The PDF and full Markdown derive from
the same LaTeX source.

Primary references: [Hittmeir's trace and subset-sum formulation](https://arxiv.org/abs/2205.10074v2)
and [the published hyperbolic-sieve improvement](https://arxiv.org/abs/1608.08766).

## Paths forward

- Prove a useful survivor bound for the actual input-dependent short interval.
- Find a compact reporting or selection algorithm that preserves the true
  witness and charges all construction and evaluation work.
- Compare complete first-answer and amortized costs, including verification and
  storage, before claiming an improvement over an established algorithm.
