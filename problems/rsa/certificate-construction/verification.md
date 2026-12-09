# Verification scope

**From Coordinates to Certificates**

**Shared-Base Inputs, Controlled Flows, and Binary Multiplier Energies**

**Dom the Developer · December 9, 2026**

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Reading page](index.html) · [Complete package](source.zip) · [Publication record](verification.json)

## Written mathematical guarantees

The shared-base theorem assumes N = (aB + 1)(bB + 1), with a known base B and positive coefficients smaller than B. It proves exact digit extraction, carry correction, coefficient reconstruction, and a singleton coordinate certificate. For the published large fixtures, the base is determined from N's bit length by a public rule. This is an N-only method on that restricted domain.

The controlled-flow theorem concerns a dimensionless first-order equation with D = d² and positive integer d:

$$z'=D-z^2+\xi,\qquad 0\le z(0)\le\epsilon,\qquad
|\xi|\le\eta<D.$$

If endpoint measurement error is at most rho and epsilon + eta + rho ≤ 1/4, nearest-integer rounding at dimensionless time one returns d. The coefficient D comes from N; the unknown root is used in the proof, not supplied to the evolution. The guarantee concerns the specified model and bounds, without an apparatus or complete physical cost claim.

The normalized ideal realization sets L = bitlength(D), s = ceil(L/2), U = 2^s, K = s + 4, and R = D/U², all from D alone. For w' = K(R − w²), w(0) = 0, the theorem gives |Uw(1) − d| < 1/8. State and path are below one, speed is below K, and acceleration magnitude is below 2K². Parameter and readout precision remain part of the resource accounting; the needed fractional precision scales as O(log D) bits. No physical realization or free-readout claim follows from these bounds.

For its perturbed realization, a nonnegative initial state bounded by epsilon/U, additive forcing bounded by eta/U, and endpoint error bounded by rho/U suffice when epsilon + eta + rho ≤ 1/4. Scaling the endpoint by U and rounding remains exact. Any programmed error in R contributes forcing multiplied by K and must be included in the disturbance budget.

The continuous-potential certificate assumes x > 0, y = N/x, x,y ≥ 2, and sqrt(N)/2 ≤ x ≤ 2sqrt(N). A certified bound V_N(x) ≤ E ≤ 1/(2N), together with readout that certifies the same nearest integers to x and y, proves that those integers multiply to N. The readout uncertainty intervals may establish this by lying strictly inside their respective nearest-integer bins. This theorem certifies a supplied point; it gives no procedure for acquiring it.

The binary-formation theorem concerns binary variables. Nonnegative AND, full-adder, and pin penalties vanish exactly on a consistent multiplication with odd m-bit factor registers and output N. Every nonzero binary energy is at least one. The literal variable and penalty counts are 5m² + 2m and 3m² + 2m + 4. Under the distinct-prime input promise, the zero states encode the two factor orders.

These are written proofs. No new Lean artifact or kernel compilation is claimed. The static gap is not a bound on an annealing-path gap, state-preparation time, or global convergence.

An ideal-energy acceptance condition h < 1 concerns an actual binary assignment or a diagonal energy eigenstate with that energy. It is not interchangeable with a low quantum or ensemble mean energy. The coefficient-error bounds in the manuscript are scoped to classical diagonal energy perturbations, not arbitrary coherent perturbations or preparation dynamics.

## The reused large input population

The [public fixture file](data/public-proth-fixtures.json) is copied verbatim from the prior coordinate publication. Its SHA-256 is

~~~text
19521c1c9f310877da687b510fa38ea8f9c8be9fc9f6219defda3fc5423db143
~~~

There are two products at each of 128, 256, 512, 1024, 2048, and 4096 bits. Their factors have equal bit lengths and verified Proth certificates. This project introduces no new large fixture population.

For n = bitlength(N), their public format is B = 2^(n/2 − 32), with odd coefficients satisfying 3 × 2^30 ≤ b < a < 2^32 and 0 < a,b < B. Consequently N reveals their coefficient sum and product through its base-B digits after carry correction.

The previous supplied-coordinate checks remain valid. The newly established structural recovery means that successful N-only runs on these same inputs cannot establish general semiprime retrieval performance.

## Exact structure verification

~~~sh
python3 code/verify_structure.py --check
~~~

The recovery function accepts N alone and derives the base from the public format. It does not accept or access reference factors, coefficients, or prime certificates. The caller first consults those references after recovery returns, then checks both Proth certificates, exact factor equality, multiplication, the coordinate, and its inverse.

The [structure report](data/structure-checks.json) records:

| Check | Recorded outcome |
|---|---:|
| Restricted-family recoveries | 12 / 12 |
| Singleton coordinate certificates | 12 / 12 |
| Reference prime certificates | 24 / 24 |
| Ordered toy pairs, all positive a,b < B for B = 2 through 32 | 10,416 |
| Carry-zero toy cases | 4,960 |
| Carry-one toy cases | 5,456 |
| Equal-coefficient toy cases | 496 |

The generic toy identity includes squares; the large cohort contains distinct-prime products. Both 128-bit cases require carry one. The other ten cases require carry zero.

| Property of the actual 4096-bit cases | Case 1 | Case 2 |
|---|---:|---:|
| Factor bit lengths | 2048, 2048 | 2048, 2048 |
| Coefficient discriminant bits | 55 | 57 |
| Coefficient difference bits | 28 | 29 |
| Selected coordinate bits | 4095 | 4095 |
| Certified coordinate interval width | 0 | 0 |

The report distinguishes reconstruction from later validation. Reconstruction uses one exact integer square root and one carry comparison, with no enumeration of carry hypotheses or candidate divisors. Later checks separately verify two prime certificates and the coordinate inverse.

## Exact binary-formation verification

~~~sh
python3 code/verify_binary_formation.py --check
~~~

The formation is constructed from N and m alone. The audit uses four fixed toy inputs:

| N | Factor width m | Allocated variables | Penalty terms | Canonical input assignments |
|---:|---:|---:|---:|---:|
| 35 | 3 | 51 | 37 | 64 |
| 143 | 4 | 88 | 60 | 256 |
| 899 | 5 | 135 | 89 | 1,024 |
| 3599 | 6 | 192 | 124 | 4,096 |

The [binary report](data/binary-formation-checks.json) records all eight AND truth-table rows and all 32 full-adder rows. It checks that each fixed gate input has exactly one zero-energy output.

Across the four formations, the exact totals are 5,440 canonical input assignments, eight zero states, 932 single-variable flips from zero states, and 30,912 terminal-carry zero checks. The eight zeros are the two ordered factor pairs for each input.

All input bitstrings are enumerated, including leading-zero and even values. Their internal states are computed by forward arithmetic. The verifier does not enumerate every possible internal bitstring. Zero-state completeness follows from the proved gate characterization and the unique forward assignment once input bits are fixed.

The flip checks concern immediate neighbors of the eight valid states. They do not establish a global energy landscape, an annealing runtime, or a convergence theorem.

At m = 2048 the formulas give 20,975,616 allocated variables and 12,587,012 penalty terms. This is a count-only evaluation. No circuit of that size is instantiated, enumerated, or simulated by the verifier.

## Floating visualization and physical scope

The exact evidence files contain integer-arithmetic checks. Any plotted flow trajectory or potential curve is a separate visualization of a specified mathematical model. A floating plot is not a certified energy measurement, an interval proof, or a hardware experiment.

The first-order root-flow theorem is analytic. No timing or apparatus measurement is reported. Selecting a one-second time unit for the root stage does not charge input processing, parameter programming, reset, readout, and final verification automatically. Physical range, maximum rate, bandwidth, noise, and accuracy remain required implementation specifications.

Digital integer-square-root extraction is already polynomial. The restricted family's digit structure supplies the information needed before either digital or modeled physical root extraction.

## Reproduction and publication checks

Run from the publication directory:

~~~sh
python3 code/verify_structure.py --check
python3 code/verify_binary_formation.py --check
python3 figures.py
tectonic paper.tex
~~~

Both exact verifiers use explicit requirements that remain active under Python optimization. Their fixed --write modes regenerate the respective result files; they expose no arbitrary-modulus or search-size command-line interface.

The 11-page PDF was compiled with Tectonic. Its final log has no LaTeX warnings, overfull boxes, or underfull boxes. The author metadata is Dom the Developer. All eleven pages were rendered with Poppler and visually reviewed; the tables, normalized theorem, and plotted flow were also inspected at full-page size. Both figure assets were reviewed separately.

The [publication record](verification.json) records exact reproduction in normal and optimized Python, local-link checks, the build and visual review, and SHA-256 hashes for the packaged artifacts. The reading page uses responsive CSS and local figures; no live browser visual review is claimed. The source archive includes the paper, source, verifiers, public inputs, exact evidence, figures, and these scope notes. Its entries are checked byte for byte against the final files.

## Paths forward

1. Extend certified N-only interval construction beyond the shared-base promise.
2. Prove a complete preparation or convergence procedure for the binary formation.
3. Account for all physical setup, evolution, readout, and verification resources before asserting a complete retrieval time.
