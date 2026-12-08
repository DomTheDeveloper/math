# A bounded numerical check of the single centered integral

**Dom the Developer — December 8, 2026**

## Result

The one predeclared fixture is \(N=15\), with \(b=4\) and \(B=1800\).
The program directly encloses

\[
Y_B=\int_{\sqrt{N/2}}^{\sqrt N}
\bigl(x+N/x-2\sqrt N\bigr)
\sqrt{1+(N/x^2)^2}\,
e^{-B(\sin^2(\pi x)+\sin^2(\pi N/x))}\,dx.
\]

It computes no normalizer integral. The resulting interval for
\(S_0=2\sqrt N+\sqrt{\pi B}\,Y_B\) is contained in the following outward
decimal enclosure:

\[
S_0\in[7.99803197267216,\ 8.00206428927532].
\]

After interval projection to \([2\sqrt N,3\sqrt{N/2}]\), interval evaluation
of \(s(s-2\sqrt N)\), and addition of the proved analytical allowance
\(|Q_*-Q|<1/32\), the final interval is contained in

\[
\boxed{Q\in[1.98477617069869,\ 2.08055943440648].}
\]

The exact binary-rational endpoints in the result JSON, rather than these
rounded decimal displays, define the certificate. Their midpoint has radius
less than \(0.047892<1/16\). A convenient exact decimal estimate also obeys

\[
\boxed{\widehat Q=2.03267,
\qquad |\widehat Q-Q|<0.047894<1/16.}
\]

The latter margin is checked by exact rational comparisons with both final
interval endpoints. This is a bounded numerical illustration of the theorem's
precision budget, not evidence about large-input running time.

## What the enclosure covers

The affine change of variable
\(x=\sqrt{N/2}+(\sqrt N-\sqrt{N/2})t\) maps \([0,1]\) to the full spatial
domain. Adaptive dyadic panels cover all of \([0,1]\). On each panel, ordinary
interval arithmetic encloses both sine phases, the exponential density, and
the positive centered factor. Monotonicity of \(H(x)=x+N/x\) on the exact
domain permits its endpoint values to bound the centered factor.

The program encloses integration endpoints, \(\pi\), square roots, the
prefactor, projection and final quadratic. It accumulates lower and upper
panel endpoints separately with directed interval arithmetic. At completion,
it repeats the endpoint summation from the retained panels, without the
incremental subtraction updates. Exact `Fraction` endpoints verify that the
dyadic leaves meet without gaps or overlaps and have union \([0,1]\).

The numerical \(S_0\) interval also satisfies the stronger explicit budget

\[
\operatorname{width}(S_0)\le\frac1{64\sqrt N},
\]

so its exact midpoint approximates the exact integral-defined \(S_0\) to
at most \(1/(128\sqrt N)\). The final certificate uses direct interval
propagation and the analytical \(1/32\) bound, thereby including the scalar
rounding rather than assuming it is exact.

Only after integration does a separate check consult the known witness
\((3,5)\). It confirms containment of

\[
Q=64-16\sqrt{15}
\]

by exact rational squaring inequalities. The factor values do not enter
partition selection, the integrand, a stopping condition, or the theorem's
error allowance.

## Recorded cost and reproducibility

The frozen run used 327 final panels, 653 interval panel evaluations, and a
maximum of 327 simultaneously retained panels. Measured times were:

| Quantity | Observation |
|---|---:|
| \(T_{\mathrm{build}}\) | No compilation; interpreted Python |
| Arithmetic-library import | 0.0760 s |
| \(T_{\mathrm{setup}}\) | 0.000201 s |
| \(T_{\mathrm{online}}\) | 0.2321 s |
| \(T_{\mathrm{verify}}\) | 0.003881 s |
| \(S_{\mathrm{index}}\) | 0 bytes |
| Peak process RSS | 14,036 KiB |

Output serialization is excluded from these phase times. RSS is the process
high-water measurement, not a Python-object-only memory count. The program
has limits of 20,000 panels and 30 seconds for its online loop; this run met
its accuracy budget well before either limit.

Run the adjacent `single_integral_fixture.py` with Python and `mpmath`
installed. It accepts no command-line input arguments and only evaluates the
fixed \(N=15\) fixture. A fresh-process replay reproduced every non-timing and
non-RSS record exactly. The replay audit also checked argument rejection and
the exact error margin for the displayed estimate \(2.03267\).

Files:

- `single_integral_fixture.py`: self-contained fixed-fixture program.
- `single_integral_fixture_results.json`: intervals, exact endpoint ratios,
  complete dyadic leaf list, scope and measured costs.
- `single-integral-replay-audit.json`: source/result checksums, replay status
  and exact report-estimate comparison.

## Trust boundary

The run used `mpmath` 1.3.0 with 50 decimal digits in its experimental `iv`
module. The interval arithmetic and the written analytical theorem remain
trust assumptions. Exact endpoint and coverage checks do not turn this into
a proof-assistant-verified computation. Python's ordinary `float` conversion
is used for panel priority, and timing also uses floating-point values.
Priority affects refinement order and does not define a mathematical bound;
the bounds themselves use `mpmath.iv`'s directed arbitrary-precision interval
arithmetic.

No unknown-factor input, large modulus, challenge, or general recovery
workflow was tested. One successful four-bit example establishes that this
implementation can meet the prescribed error budget on this fixture. It
establishes no useful asymptotic global integration cost.
