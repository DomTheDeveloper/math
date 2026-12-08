# Universal Normalization of Hyperbola Moments

**Dom the Developer — December 8, 2026**

[Reading page](index.html) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Complete package](source.zip)

## Result

The full normalizer of the balanced hyperbola moment has a uniform approximation
that depends only on the product. This removes numerical integration of the
denominator at the stated accuracy. A single centered integral then gives a
squared-distance estimate with analytical error below **1/32**.

The theorem does not provide an efficient general evaluator for the remaining
integral. One bounded numerical illustration, **N = 15 only**, meets the complete
rounding and integration budget: the exact decimal estimate **2.03267** has
certified error below **0.047894 < 1/16**. That experiment uses the experimental
`mpmath.iv` backend. The separate rational block and grid certificates use exact
integer/rational arithmetic. None of these results is a formal-verification or
large-modulus recovery claim.

## 1. A finite, uniform normalizer

Assume

$$
N=pq,\qquad p>q\ge3\text{ distinct odd primes},\qquad p<2q.
$$

Write $r=\sqrt N$, $b=\operatorname{bitlength}(N)$, $B=20N(b+2)$,
$c=3/\sqrt2$, and $I=[r/\sqrt2,r]$. Define

$$
E(x)=\sin^2(\pi x)+\sin^2(\pi N/x),\qquad
w(x)=\sqrt{1+(N/x^2)^2},\qquad H(x)=x+N/x.
$$

The full normalizer is $Z_B=\int_Iw e^{-BE}\,dx$. The paper proves

$$
\boxed{1-\frac1{1000B}<\sqrt{\pi B}\,Z_B<1+\frac{501}{1000B}.}
$$

The constants are uniform over the promised family. The proof covers the moving
endpoints and every false well, with no factor-dependent remainder constant.
The balance and distinct-prime assumptions are necessary as stated; several
integer intersections or an endpoint zero would change the leading normalization.

The proof uses signed arclength from the integer point. A curvature bound gives
a fourth-order chord estimate, and then

$$
\pi^2s^2-34s^4\le E(s)\le\pi^2s^2\qquad(|s|\le1/4).
$$

A local Gaussian comparison is combined with the complete outer-arc energy gap
$E\ge3/(4N)$. The explicit tails prove the finite enclosure above. The leading
term agrees with classical [Laplace analysis in DLMF §2.3(iii)](https://dlmf.nist.gov/2.3#iii).
That background does not replace the uniform tail proof, and no literature
priority claim is made.

## 2. One centered integral and the distance guarantee

Set

$$
Y_B=\int_I(H-2r)w e^{-BE}\,dx,\qquad
S_0=2r+\sqrt{\pi B}\,Y_B.
$$

There is no integral in this formula's denominator. Every input is determined
by $N$. A first-moment bound strengthens the previous accuracy target:

$$
\boxed{|S_0-(p+q)|<\frac1{8\sqrt B}.}
$$

Project $S_0$ onto the known sum range $[2r,cr]$, obtaining $S_*$. For
$Q_* = S_*(S_*-2r)$ and the geometric squared distance
$Q=(p-r)^2+(q-r)^2$,

$$
\boxed{|Q_*-Q|<\frac{c-1}{4\sqrt{20(b+2)}}<\frac1{32}.}
$$

These are bounds for the exact integral-defined expressions. An actual
implementation must certify the integral, endpoints, roots, prefactor,
projection, and final quadratic. The paper supplies one sufficient scalar
allocation. Numerical error at most $1/(128r)$ in $S_0$, followed by a separately
certified final-stage arithmetic allowance of $1/128$, is sufficient for total
$Q$ error below $1/16$. The required precision has $O(b)$ bits. That statement
is not an integration-time bound.

## 3. The one new integration trial

The only predeclared input is $N=15$, with $B=1800$. The program directly encloses
$Y_B$ on a complete dyadic partition. It evaluates no normalizer integral and
uses no factor location in its integrand, refinement priority, or stopping test.
Known factors $(3,5)$ are consulted only afterward.

| Quantity | Outward-rounded enclosure or observation |
|---|---|
| $S_0$ | [7.99803197267216, 8.00206428927532] |
| Final $Q$ interval, including the analytical allowance | [1.98477617069869, 2.08055943440648] |
| Exact decimal estimate | 2.03267 |
| Certified estimate error | Less than 0.047894, hence less than 1/16 |
| Final panels | 327 |
| Interval evaluations | 653 |
| Predeclared limits | 20,000 panels and 30 seconds |

The exact binary-rational endpoints in the JSON define the certificate, rather
than these decimal displays. A fresh endpoint sum checks the incremental
accumulator. Exact rational leaf endpoints prove full coverage without gaps
or overlaps. Interval propagation includes scalar rounding and the analytical
$1/32$ allowance. Sign-aware rational squaring checks containment of
$64-16\sqrt{15}$ independently.

The run used `mpmath` 1.3.0 with 50 interval decimal digits. Its experimental
interval backend remains a trust assumption. Fresh-process replays reproduce
all non-timing and non-RSS fields. This one four-bit example validates the
stated implementation on its declared input; it supports no runtime scaling
inference.

[Fixture explanation](proofs/single-integral-fixture.md) · [Program](code/single_integral_fixture.py) · [Frozen result](data/single_integral_fixture_results.json) · [Replay receipt](audits/single-integral-replay-audit.json) · [Independent review](audits/single-integral-root-review.json)

## 4. Whole-block certificates

For integer coefficients $a,d$ not both zero, consider
$L(x)=aN/x+dx$. If the entire image of a real block $J$ is enclosed in a rational
interval at distance $\eta>0$ from the integers, then

$$
E(x)\ge\frac{4\eta^2}{a^2+d^2}\qquad(x\in J).
$$

This gives a mass bound for the whole block, including all its real points.
The certificate preserves the correlation between the two hyperbola coordinates.
It can be stronger than independently bounding the two sine ranges.

For the fixed known input $N=5353$, the choice $J=[57,63]$, $a=2$, $d=3$
proves $Z_J<2^{-170}$ by exact rational arithmetic, with no numerical sine or
exponential call. This excludes seven integer centers at once. A second block,
$[52,54]$, contains the known integer point and is correctly left unexcluded.
A supplied divisor-free integer-block certificate can likewise be lifted to a
whole-region energy gap $E>1/N$ and a mass bound; obtaining that certificate
must be charged to the evaluator.

The reciprocal rational-tangent technique has an established antecedent in
[Hiary's 2016 paper](https://arxiv.org/abs/1408.2608), which treats short intervals
collectively and proves $N^{1/3+o(1)}$ bit complexity. The paper gives explicit
attribution. Its conservative local block rule and $N^{1/3}$ block count are
not a new factoring algorithm or exponent improvement.

[Full block proof](proofs/blocks.md) · [Fixed program](code/block_fixture.py) · [Frozen evidence](data/block_fixture_results.json)

## 5. The grid counterexample without a transcendental backend

For the fixed known input $N=2491$, the earlier five trapezoid grids differ from one another by less than $2\cdot10^{-10000}$ while missing the continuous
moment by more than 2.7812. The new certificate re-establishes the required
finite inequalities with 160-bit dyadic intervals, exact fractions, integer
square roots, a Machin enclosure of pi, and explicit Taylor remainders.

All **89 exact checks** pass, and every non-timing certificate field reproduces
exactly. The proof includes the first-quadrant argument selecting the correct
branch of Machin's identity. An independent bounded audit passes **484** further
arithmetic and exact-value checks; no correctness fault was found for this fixed
certificate. The continuous-moment comparison still invokes the written
analytical theorem. Python integer execution and those proofs remain trust
assumptions; no proof-assistant verification is claimed.

[Exact program](code/rational_counterexample.py) · [Frozen certificate](data/rational_counterexample_results.json) · [Independent audit](audits/rational-audit.json) · [484 supplemental checks](code/rational_audit_checks.py)

## 6. Costs and reproducibility

| Cost | Single-integral N=15 run |
|---|---|
| Build/import | No compilation; arithmetic-library import 0.076028431 s |
| Setup | 0.000200598 s |
| Online integration | 0.232077429 s |
| Verification | 0.003880846 s |
| Index storage | 0 bytes |
| Peak storage | Whole-process RSS 14,036 KiB; 327 retained panels |

These times describe one observed run. Output serialization is excluded; RSS
includes Python and libraries. The separate rational grid and block programs
have their own phase records. Their times do not measure integration or provide
an asymptotic performance comparison.

To replay all four fixed programs without overwriting frozen evidence:

```bash
python -m pip install -r requirements.txt
python reproduce.py
```

The helper accepts no target input. It runs unchanged copies in a temporary
directory and compares every non-timing/non-RSS field. The three rational
programs use the Python standard library; only the single-integral fixture
requires `mpmath`. Build the manuscript with `tectonic paper.tex`.

[Normalizer proof](proofs/normalizer.md) · [19 exact constant checks](code/normalizer_constants_check.py) · [Constant results](data/normalizer_constants_results.json) · [Independent proof audit](audits/normalizer-independent-audit.md) · [Audit receipt](audits/normalizer-independent-audit.json)

## Paths forward

The normalizer has a uniform product-only enclosure, and the single-integral
implementation meets the full accuracy budget on one fixed example. Efficient
general evaluation remains unresolved. Useful next results would aggregate
many integer projections, reduce the total cost of exclusion certificates, or
collectively evaluate the retained contributions while preserving a complete
error budget.

The work reports no unknown-factor or large-modulus trial, no 2048-bit recovery,
no universal lower bound, and no polynomial-time general classical factoring
algorithm. The [preceding moment-evaluation note](https://domthedeveloper.com/math/problems/rsa/moment-evaluation/)
retains the earlier six-fixture results and distinct evaluation-cost analysis.

[Verification scope](verification.md) · [Publication provenance](publication-manifest.json) · [PDF review](pdf-review.json) · [SHA-256 sums](SHA256SUMS)
