# Exact Semiprime Coordinates

## Distance, Prescribed Motion, and Physical Retrieval

**Dom the Developer · December 8, 2026 · Revised December 9, 2026**

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Reading page](index.html) · [Complete package](source.zip) · [Verification scope](verification.md)

This follow-up to [Collision Geometry of Semiprimes](../collision-distance/) gives exact formulas for a prime-product sawtooth coordinate, a replacement integer-pair coordinate with an elementary decoder, prescribed-time trajectories, and concrete tests of a force law and an optical interference model.

**4096-bit revision:** a coarse coordinate certificate now suffices for exact conditional decoding, and an integer-only rule classifies the symmetry equilibrium at every integer input. All 12 constructed products through 4096 bits pass the large checks, with 24 verified prime certificates. A fast procedure that obtains the coordinate certificate from N alone remains unresolved. No unknown 2048- or 4096-bit factor recovery, complete sixth-root factoring algorithm, physical apparatus, or new Lean kernel check is reported.

## Exact coordinates and a complete decoder

Assume N = pq with distinct primes p > q. The original sawtooth is the row ordering of [OEIS A339116](https://oeis.org/A339116), with plotting index 1 assigned to 6. It is not numerical sorting. If p and q have prime ranks a and b, its index is

$$i(N)=\frac{(a-1)(a-2)}2+b.$$

The divisor indicator

$$\delta_d(N)=\lfloor N/d\rfloor-\lfloor(N-1)/d\rfloor$$

selects the unique smaller factor among 2 through floor(sqrt(N)). The paper uses it to give exact N-only expressions for both coordinates. Literal evaluation scans that entire candidate interval.

The replacement coordinate enumerates **all integer pairs** p > q >= 2:

$$J(p,q)=\frac{(p-2)(p-3)}2+q-1.$$

Its exact inverse is

$$r=\left\lfloor\frac{1+\operatorname{isqrt}(8J-7)}2\right\rfloor,\qquad p=r+2,\qquad q=J-\frac{r(r-1)}2+1.$$

J has O(log N) bits. Computing the selected J from N and retrieving the factors are polynomial-time equivalent on the promised family. This is a proved reduction, not an efficient evaluator of J.

| Input | Original plotting index i | Replacement J | Decoded factors |
|---:|---:|---:|---:|
| 221 | 21 | 117 | 17, 13 |

The original index decoder returns **prime ranks**; the J decoder returns **integer factors**. Prime-rank lookup costs cannot be discarded.

## A smaller certificate at 4096 bits

Supplying N with the coordinate lets us discard low bits. Put s = isqrt(N). The revised theorem proves that **any certified integer interval containing J with width at most s meets at most two consecutive admissible larger-factor rows**. For odd N, parity leaves at most one candidate; exact division gives q.

Define

$$k=\lfloor\log_2 s\rfloor,\qquad C(N)=\left\lfloor J(N)/2^k\right\rfloor.$$

The prefix C supplies the interval from C × 2^k through (C + 1) × 2^k − 1, so it meets the theorem's width bound. For example, N = 323 has J = 152, s = 17, k = 4, and C = 9. Its interval [144,159] meets rows 19 and 20; parity selects 19, and 323/19 = 17.

| Sufficient budget for a 4096-bit product with two 2048-bit factors | Bound |
|---|---:|
| Full coordinate J | At most 4095 bits |
| Discarded lower coordinate bits | 2047 |
| Retained prefix C | At most 2048 bits |
| Candidate larger factors | At most 2 consecutive integers |
| Candidates after odd parity | At most 1 |

The theorem also allows a certified coordinate estimate with absolute error at most s/2. For the explicit normalization Z = J/2^4095, an error at most 2^-2049 suffices. Nearest rounding to 2048 binary fractional places would meet that bound if Z were available.

Discarding an additional b bits leaves at most 2^b + 1 raw candidates. At b = 12 the sufficient prefix budget is 2036 bits and the raw bound is 4097 candidates. These are sufficient bounds, not optimality claims.

![Coarse bin for N=323 and the 4096-bit coordinate budget.](figures/coarse-coordinate.png)

**The certificate remains the missing computation.** Obtaining C(N) from N is polynomial-time equivalent to promised factor retrieval. The large tests prepare C from the known construction factors. They establish that the conditional decoder works with large integers; they do not provide an efficient N-only prefix evaluator.

## Motion and physical formation

For fixed known spacing h and deadline T, displacement, constant velocity, and constant acceleration from rest are

$$D=h\,i(N),\qquad v=\frac{h\,i(N)}T,\qquad a=\frac{2h\,i(N)}{T^2}.$$

Each reversibly encodes the same unknown coordinate. Arrival at the endpoint needs a separate first-collision argument: connecting edges can intercept the ray earlier.

![Known target coordinates reached at one second.](figures/one-second-velocities.png)

The dimensionless potential V_N(x) = sin²(πx) + sin²(πN/x) has its zeros at the factor coordinates. However, sqrt(221) is a positive-energy strict local minimum and a locally attracting equilibrium under positive damping. The paper proves this analytically.

The revision classifies this symmetry equilibrium exactly for **every integer N ≥ 1**. Set s = isqrt(N) and r = N − s². Its curvature is positive precisely when

$$16r<8s+1\quad\text{or}\quad16r>24s+9;$$

otherwise it is negative. There are no zero-curvature integer cases. The proof uses arithmetic separation from quarter-integer square roots, so computation needs no large-argument floating trigonometry. This is a fast N-only observable at 4096 bits, with an output of one curvature sign.

For motion on the J lattice, a supplied certified readout can have errors up to hs/2 in displacement, hs/(2T) in constant velocity, or hs/T² in constant acceleration from rest. Converting the readout back to a coordinate interval then invokes the coarse-certificate theorem. The preparation and certification of that readout remain part of the unresolved evaluator.

![True factor zeros and a stable nonfactor equilibrium for N=221.](figures/n-only-force.png)

For equal-amplitude optical sums with phases 2π m^j N/d, the paper proves exact ideal selectivity and a near-factor contrast bound. At cubic order, the sixth-root scale concerns the number of terms under a specified contrast requirement. Path range, wavelength spacing, preparation, and readout still require accounting. An in-range prime nonfactor gives an explicit high-order resonance.

## Reproduce the evidence

From this directory:

~~~sh
python3 code/verify.py --check
python3 code/verify_large.py --check
python3 figures.py
python3 large_figures.py
tectonic paper.tex
~~~

The verifier uses Python's standard library. Figure regeneration requires NumPy and Matplotlib. Tectonic or a complete LaTeX installation builds the manuscript.

| Exact audit | Outcome |
|---|---:|
| Distinct pairs among the first 25 primes | 300 / 300 passed |
| Product bit lengths | 3–14 |
| Largest coordinate-audit input | 8633 = 97 × 89 |
| Divisor-indicator candidate terms | 10,300 |
| Prime-count table entries | 4,317 |
| Original-index and J decoders | All passed |

Fixed optical illustrations use N=11111 and N=26671, up to 15 bits. Floating trigonometric values are labeled separately from exact arithmetic. Neither dataset measures physical performance or unknown cryptographic-input recovery.

The large cohort contains two actual products at each of 128, 256, 512, 1024, 2048, and 4096 bits. Each factor has a Proth certificate verified with exact modular exponentiation. All 12 full-coordinate and supplied-prefix round trips pass. Additional checks cover 4,851 small integer pairs, 510 row-boundary values of p, 33,957 intervals, and 1,176 odd-product prefix decodes.

| Operation on the two 4096-bit fixtures | Case 1 | Case 2 |
|---|---:|---:|
| Encode prefix from known factors | 11.847 µs | 11.858 µs |
| Decode supplied prefix | 38.638 µs | 39.500 µs |
| Compute N-only symmetry-curvature sign | 9.594 µs | 9.354 µs |
| Verify product | 3.686 µs | 3.696 µs |
| Verify both prime certificates | 39.0843 ms | 39.2342 ms |

These are observed software medians, with 101 repetitions except three for certificate verification. Timing includes clock overhead; memory measurement is separate. Each 4096-bit fixture uses a 256-byte prefix payload, and conditional decoding allocated a peak of 3,564 additional traced Python bytes, excluding preallocated inputs and process memory. Total observed construction time for the 24 public fixture primes was 6.695138169 seconds. No first-answer or amortized unknown-factor recovery time is established.

## Files and related work

- [Exact 300-row CSV](data/coordinate-checks.csv), [exact audit](data/exact-checks.json), and [floating observations](data/physics-observations.json).
- [Public large fixtures and prime certificates](data/large-fixtures.json), [large exact checks](data/large-exact-checks.json), [operation measurements](data/large-benchmark-observations.json), and [fixture construction observations](data/large-generation-observations.json).
- [Verifier instructions](code/README.md), [figure source](figures.py), and [verification scope](verification.md).
- [Collision Geometry of Semiprimes](../collision-distance/) retains the earlier collision and distance results and a separate 325-pair census.
- The bibliography includes original optical papers by Bigourd, Rangelov, and Tamma and collaborators, alongside OEIS and Shor's quantum algorithm. The contrast calculation is proved in the manuscript.

The resource model distinguishes construction, setup, online work, verification, retained index storage, and peak workspace, with first-answer and amortized costs. No general impossibility claim about physics-based computation is made.

## Paths forward

1. Construct C(N), or a certified interval containing J of width at most isqrt(N), with all costs polynomial in bit length.
2. Use the exact symmetry-curvature classifier as a diagnostic while proving global hitting or convergence for specified dynamics, including initialization, precision, and readout.
3. Establish uniform optical discrimination and count the full physical resources.

[RSA catalogue](../index.html) · [Mathematics catalogue](../../../index.html) · [domthedeveloper.com](https://domthedeveloper.com)
