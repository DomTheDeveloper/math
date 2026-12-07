# Fixed small-input geometry audit

Author: Dom the Developer

## Scope and reproducibility

The audit uses the same 396 known products of two distinct odd primes with
`N <= 2000` as the earlier experiment. Inputs range from 4 to 11 bits. It
recomputes the four-square coefficients by exact integer convolution and
checks identities against the supplied factor pairs. It adds no factor-location
procedure and accepts no target-number or input-limit argument.

Run `python code/bounded_checks.py` from the project directory. The preserved input dataset is `artifacts/geometric-checks.json`; its SHA-256 is included in `results.json`.
Timing fields will vary across runs. Numerical landscape values use NumPy
double precision and are explicitly separated from exact checks.

## Direction 1: precision of a smooth sphere-count baseline

For distinct odd prime pairs, put `S=p+q`, `D=p-q`, and `N=pq`. Consider the
baseline

\[
\widehat R_4(N)=8(N+1+2\sqrt N).
\]

Using the established identity `R4(N)=8(N+1+S)`, its deficit is exactly

\[
\Delta=R_4(N)-\widehat R_4(N)
=8(S-2\sqrt N)
=\frac{8D^2}{S+2\sqrt N}.
\]

This deficit is nonnegative. Since `S>=8`, squaring positive quantities gives

\[
\Delta<16
\iff S-2<2\sqrt N
\iff (S-2)^2<4N
\iff D^2<4S-4.
\]

The last inequality is evaluated with integers in the experiment. Its use of
the supplied factor witnesses is for auditing the baseline, not for constructing
an N-only estimate of its error.

**Measured:** the baseline meets the strict additive-error threshold on
**36 of 396** cases, about **9.09%** of this finite collection. It fails the
threshold on 360 cases. This percentage is specific to the stated collection;
it is not a probability estimate for larger inputs or cryptographic keys.

| Known factor ratio | Cases | Deficit below 16 |
|---|---:|---:|
| `1 <= p/q < 2` | 42 | 33 |
| `2 <= p/q < 4` | 50 | 3 |
| `4 <= p/q < 16` | 108 | 0 |
| `p/q >= 16` | 196 | 0 |

The smallest measured deficit is approximately `0.190503` at `1763=43*41`.
The largest is approximately `4599.505789` at `1983=661*3`. The algebraic
deficit formula is exact; the displayed decimal evaluations are approximate.

**Interpretation:** replacing the unknown factor sum by its continuous lower
bound is sufficient for only part of this toy collection. A smooth radius-based
baseline does not supply a uniform constant-error count estimate.

## Direction 2: sampled energy landscapes

For each of the four fixed inputs, the script samples

\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t)
\]

on `[2,sqrt(N)]` at 4,097, 16,385, and 65,537 equally spaced positions. It
counts a strict interior grid minimum when its sampled value is lower than
both immediate neighbors. It does not run a minimizer or a root-finding method.

| Fixed input | Known pair | Interior grid minima at each of the three resolutions | `E_N(sqrt(N))` |
|---:|---:|---:|---:|
| 77 | 11, 7 | 29 / 29 / 29 | 0.8437865 |
| 143 | 13, 11 | 59 / 59 / 59 | 0.0341923 |
| 221 | 17, 13 | 95 / 95 / 95 | 0.3336660 |
| 437 | 23, 19 | 197 / 197 / 197 | 0.1745299 |

These are **numerical grid counts**, not certified counts of all continuous
stationary points. Resolution agreement does not eliminate missed features or
floating-point uncertainty. Endpoints are excluded from the minimum counts.

The known factor point has exact energy zero by the sine identity. Floating-point
evaluation returns residuals of order `10^-29`; those residuals are rounding
effects, not nonzero exact minima.

The balanced point is stationary by the analytic exchange symmetry. Its sampled
energy is positive in all four cases. The separately evaluated second derivative
is positive in all four cases; these numerical curvature values are recorded in
the JSON and are not used as a substitute for a rigorous interval proof.

**Interpretation:** the unique arithmetic zero coexists with many sampled valleys.
The fixed-input observations do not establish a successful global selection
rule or a complexity bound for one.

## Direction 3: exact identities

All seven checks passed on all 396 supplied prime pairs:

- The independently recomputed count equals the original exact count.
- The count equals `8(p+1)(q+1)`.
- `R4(N)/8-N-1` equals the supplied sum `p+q`.
- `(p+q)^2-(p-q)^2=4N`.
- With `u=(p-q)/(p+q)` and `w=2/(p+q)`, `u^2+Nw^2=1`.
- The rational ellipse's inverse returns the supplied point's coordinates.
- The four-square count is divisible by 32.

Rational identities use Python's exact `Fraction` arithmetic. Checking the inverse
on supplied points verifies the displayed representation. It does not locate a
point from N alone. The universal identities are justified algebraically; these
finite checks only validate this implementation and its test records.

## Direction 4: complete finite-index cost record

The recorded run charges setup, construction of all coefficients through 2,000,
count-and-sum queries, and witness verification separately. It makes 71,618
coefficient-addition updates. The final index payload is 16,008 bytes: 2,001
unsigned 64-bit entries. This excludes the Python container's overhead.

The JSON includes the measured values of `T_setup`, `T_build`, total `T_online`,
total `T_verify`, first-answer accounted cost, amortized accounted cost over all
396 queries, `S_index`, and peak Python allocations from `tracemalloc`.

Timing is from one CPython run with allocation tracing enabled. Imports, landscape
sampling, output serialization, and plotting are outside the timed index experiment.
Tiny online timings contain interpreter and clock overhead; these are accounting
observations, not hardware-independent performance estimates. The peak allocation
measure is not resident process memory and includes parsed witness data and work
arrays. The meaning of each field is included in the JSON.

For a hypothetical variable bound B, the same dense coefficient procedure performs
at most `O(B^(3/2))` coefficient updates and stores `O(B)` integers. The executable
fixes B at 2,000. The short query time is enabled by an index covering every integer
up to B, so neither the first-answer cost nor the index size is polynomial in the
bit length merely because queries are short.

## Publication status

- **Proved algebraically:** the baseline deficit and its exact threshold test;
  the supplied-point circle/ellipse/cone identities.
- **Verified on fixed small inputs:** all 396 identity records; baseline
  threshold counts; the finite coefficient table.
- **Measured numerically:** landscape grid minima, floating-point energies,
  timings, and traced allocations.
- **Unresolved:** a general fast point-selection or constant-error sphere-count
  method from N alone. No RSA-2048 reversal result or speedup over general
  factoring methods is established by this audit.
