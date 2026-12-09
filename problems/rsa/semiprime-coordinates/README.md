# Exact Semiprime Coordinates

## Distance, Prescribed Motion, and Physical Retrieval

**Dom the Developer · December 8, 2026**

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Reading page](index.html) · [Complete package](source.zip) · [Verification scope](verification.md)

This follow-up to [Collision Geometry of Semiprimes](../collision-distance/) gives exact formulas for a prime-product sawtooth coordinate, a replacement integer-pair coordinate with an elementary decoder, prescribed-time trajectories, and concrete tests of a force law and an optical interference model.

**Research status:** the written identities, reductions, and model-specific counterexamples are established. A general fast evaluator of the selected coordinate remains unresolved. No unknown 2048-bit factor recovery, complete sixth-root factoring algorithm, physical apparatus, or new Lean kernel check is reported.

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

## Motion and physical formation

For fixed known spacing h and deadline T, displacement, constant velocity, and constant acceleration from rest are

$$D=h\,i(N),\qquad v=\frac{h\,i(N)}T,\qquad a=\frac{2h\,i(N)}{T^2}.$$

Each reversibly encodes the same unknown coordinate. Arrival at the endpoint needs a separate first-collision argument: connecting edges can intercept the ray earlier.

![Known target coordinates reached at one second.](figures/one-second-velocities.png)

The dimensionless potential V_N(x) = sin²(πx) + sin²(πN/x) has its zeros at the factor coordinates. However, sqrt(221) is a positive-energy strict local minimum and a locally attracting equilibrium under positive damping. The paper proves this analytically.

![True factor zeros and a stable nonfactor equilibrium for N=221.](figures/n-only-force.png)

For equal-amplitude optical sums with phases 2π m^j N/d, the paper proves exact ideal selectivity and a near-factor contrast bound. At cubic order, the sixth-root scale concerns the number of terms under a specified contrast requirement. Path range, wavelength spacing, preparation, and readout still require accounting. An in-range prime nonfactor gives an explicit high-order resonance.

## Reproduce the evidence

From this directory:

~~~sh
python3 code/verify.py --check
python3 figures.py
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

## Files and related work

- [Exact 300-row CSV](data/coordinate-checks.csv), [exact audit](data/exact-checks.json), and [floating observations](data/physics-observations.json).
- [Verifier instructions](code/README.md), [figure source](figures.py), and [verification scope](verification.md).
- [Collision Geometry of Semiprimes](../collision-distance/) retains the earlier collision and distance results and a separate 325-pair census.
- The bibliography includes original optical papers by Bigourd, Rangelov, and Tamma and collaborators, alongside OEIS and Shor's quantum algorithm. The contrast calculation is proved in the manuscript.

The resource model distinguishes construction, setup, online work, verification, retained index storage, and peak workspace, with first-answer and amortized costs. No general impossibility claim about physics-based computation is made.

## Paths forward

1. Construct an N-only evaluator of J, or a certified estimate within 1/2, with all costs polynomial in bit length.
2. Prove global hitting or convergence for specified dynamics, including initialization, precision, and readout.
3. Establish uniform optical discrimination and count the full physical resources.

[RSA catalogue](../index.html) · [Mathematics catalogue](../../../index.html) · [domthedeveloper.com](https://domthedeveloper.com)
