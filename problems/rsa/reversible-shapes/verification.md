# Verification and claim scope

By Dom the Developer. December 7, 2026.

## Written proofs

The manuscript proves the coordinate inverses and cone conditions, compact torus injection and exact intersections, unique energy zero on the semiprime interval, conditional count rounding, exact baseline discrepancy, exact false minima and derivative-sign counterexamples for N=77, arc-length bounds, exchange symmetry, and the power-sum recurrence.

Jacobi's four-square identity is a cited classical input. This paper is not claiming a new proof of that theorem or a formal Lean verification.

## Fixed computational checks

The audit contains exactly 396 known products of distinct odd primes with N<=2000 (4-11 bits). It recomputes signed ordered four-square counts independently with integer coefficient convolution. Seven exact assertions per input pass: **2,772 of 2,772**. Exact rational arithmetic checks the ellipse and its inverse on supplied points.

The baseline's strict error threshold is evaluated exactly using `(p-q)^2 < 4(p+q)-4`, with the known factor witnesses used only for this audit. It holds in **36 of 396** cases. This finite frequency is not an estimate for larger or cryptographic inputs.

The four energy landscapes use only N=77,143,221,437 at the three declared grid sizes. Counts 29,59,95,197 are strict interior minima of sampled floating-point arrays. They are not certified continuous stationary-point counts. No optimizer or root finder is used.

## Costs

The record describes count-and-sum lookups from a finite prepared index, not unknown-factor discovery. It includes setup, coefficient-table build, 396 online lookups, witness verification, first-answer and amortized accounting, final index payload, and peak traced Python allocations. Imports, plotting, landscape sampling, and serialization are excluded from those timing measurements. Allocation tracing and interpreter overhead are included. Peak traced allocations are not process RSS.

With arbitrary-precision coefficient storage, the dense construction has a variable-cutoff upper bound of O(B^(3/2)) arithmetic updates, O(B) coefficient slots, and a conservative O(B^(3/2) log B) bit-arithmetic bound. Its executable fixes B=2000 and stores the final table in unsigned 64-bit slots; this fixed storage format is not an arbitrary-B implementation. Fast table lookup does not eliminate build or storage costs.

## Small-shape scaling follow-up

The separate fixed scaling study checks 1,442 distinct supplied prime pairs spanning 4–21 bits: 1,431 pairs from the 54 odd primes between 3 and 257, plus 32 ratio controls with 21 overlaps. All six certificate assertions per distinct pair pass (8,652), as do all 32 ratio-deviation identities. The shape outline is constructed from N; its highlighted arithmetic point uses the supplied factors. Written scale and sampling proofs accompany three additional scientific figures. This is a separate sample design, not an exhaustive extension by product size.

The record separates stage timings from certificate-pipeline wall time, and sets T_online to null because no unknown-point selector is implemented. See the [experimental report](experiments/scale-patterns/report.md) and [summary](experiments/scale-patterns/summary.json).

## Publication validation

The PDF is compiled from the included TeX and inspected after rendering. Local relative links and artifact existence are checked. The public byline is Dom the Developer. The original three figures are preserved, and one additional bounded-audit figure is included.

The [final validation receipt](artifacts/publication-validation.json) records the actual PDF page count, artifact hashes, checks run, and any limits. No claim of a general runtime improvement, a cryptographic attack, or an RSA-2048 factorization is made.
