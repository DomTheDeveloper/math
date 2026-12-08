# Independent audit of the signed and Jacobian refinements

**Dom the Developer — December 8, 2026**

**Result: PASS within the stated mathematical scope.** No blocking mismatch
was found in Theorems A, B, or C of `global-moment-refinements.md`.

Audited source SHA-256:
`18a4c0ef8dfe8634bb7e4ca13fb57d9de77f8cd5ff2da34714e6170bac8798b9`.

This is an independent written review plus seventeen fixed exact rational
comparisons. It is not formal verification, a numerical integral computation,
a large-modulus experiment, or a factor-recovery test.

## Theorem A

The earlier independent derivation in `sharper_bound_cross_review.md` confirms
the curvature remainder, the symmetric arclength cancellation and both Gaussian
moments. The complete source uses different rational majorants for the same
local coefficient. Both of its squared comparisons pass:

\[
400(22/7)^2<9(307/40)^3,
\qquad544^2(22/7)<5(307/40)^6.
\]

These imply the asserted 3/80 and 1/8 coefficients, respectively. Their
combination with r/sqrt(B)<1/10 is strictly below 1/20. The outer and normalizer
contributions and the projected quadratic propagation agree with the earlier
independent review.

## Theorem B: Jacobian and Gaussian normalization

The derivative formula for E is correct. Its Cauchy--Schwarz bound yields
J_N<=pi w wherever E>0. Assigning any finite value at the unique isolated
energy zero changes no integral. The resulting integrand is bounded and
integrable; the formula does not require an inverse branch in its definition.

The local monotonicity argument is valid. For s>0, the horizontal displacement
and its derivative are positive, while the vertical displacement and its
derivative are negative. Each squared-sine derivative is therefore strictly
positive when the displacement magnitude is at most 1/4. For s<0 both energy
terms have strictly negative derivatives. Thus each half of the signed local
arc maps monotonically to energy, and sqrt(E) has the two asserted branches.

At both local endpoints E>=a/16. The intermediate-value theorem and strict
monotonicity therefore provide each branch for every t in [0,sqrt(a)/4]. The
core exists and lies inside the previously justified symmetric arc. Outside
the core but still inside that arc, E>=a/16>3/(4N). The inherited lower bound
covers the rest of the full domain. All these statements hold uniformly for
N>=15 under the stated balanced distinct-prime promise.

On each core branch J_N dx=|dt|. The exact normalized core mass is consequently

\[
2\sqrt{B/\pi}\int_0^{\sqrt a/4}e^{-Bt^2}\,dt.
\]

The missing mass of the full Gaussian is nonnegative and at most G_J. The
outside-core contribution is nonnegative and at most T because J_N<=pi w.
Writing the full mass as 1-g+t_out, with 0<=g<=G_J and 0<=t_out<=T, proves

\[
1-G_J\le\widetilde D\le1+T,
\qquad|\widetilde D-1|\le\max\{G_J,T\}.
\]

The maximum, rather than the sum, is correct here because the missing Gaussian
mass and the added outside mass have opposite signs in the normalization error.

Both strengthened tails pass their boundary checks. The inherited estimate
gives NBT<2^(-22-(21/2)b)<=2^-64<1/1000. Also 4/sqrt(pi a)<1 and a/16>1/3,
so G_J<B^(-1/2) exp(-B/3). Using N<=B/120 and the cubic positive exponential
term gives

\[
NBG_J<\frac{27}{20B^{3/2}}<\frac{27}{20B}
\le\frac3{4000}<\frac1{1000}.
\]

The minimum parameter B=1800 is sufficient. No larger-size asymptotic
assumption is hidden in this comparison.

## Theorem C: paired-branch accuracy

The energy inequalities give t/pi<=v_+(t),v_-(t)<=t/sqrt(a). The quartic bound
places both magnitudes in the same interval

\[
\left[t/\pi,\ t/\pi+\frac{34t^3}{\pi^2 a^{3/2}}\right].
\]

Therefore their difference is at most the length of that interval; no factor
of two is missing. The displayed quotient proof is read for t>0 and extends
continuously to t=0. The common-base interval is what justifies the tighter
paired bound.

Combining that difference with |H'(0)|<=1/sqrt(5) and the curvature remainder
|R(s)|<=s^2/(2r) gives the stated t^3 and t^2 majorants. The half-line Gaussian
moments and coefficients are correct:

\[
\frac1{4arB}+
\frac{17}{\sqrt5\pi^{5/2}a^{3/2}B^{3/2}}.
\]

The exact comparison 680^2<5*3^5*(307/40)^3 proves the second coefficient is
less than 1/40; a>15/2 proves the first is less than 1/30. The core contribution
is thus below 43/(1200rB).

The outer centered term and normalizer bias do require a sum of their absolute
bounds. The source uses T+max{G_J,T}, which is correct, and bounds their total
by 1/(4000rB). Hence the total is below

\[
\frac{433}{12000rB}<\frac1{25rB},
\]

with exact margin 47/(12000rB). Projection and the derivative of t(t-2r)
then yield |Q_tilde-Q|<9/(100B), and B=41000N gives 9/(4100000N).

## Algorithmic scope and regularity interface

The two inverse branches are used only to prove existence and bounds. The
source expressly supplies no efficient procedure for locating the core,
constructing the branches or evaluating the full integral. The analytical
outside-core estimate is not a computed N-only exclusion cover: the core in
that argument is still described using the unknown factor point.

The new Jacobian expression is mathematically N-only, but that fact alone is
not a running-time or numerical-conditioning result. The absolute value in
|E'| creates cusps at positive-energy critical points, and direct interval
division by sqrt(E) can encounter 0/0 near an energy zero. The original
analytic Taylor/DFT certificate therefore does not transfer automatically.

This distinction has been added explicitly to `cost_certificate.md`. The
existing small-input interval trials evaluate the original analytic centered
integrand and cannot be credited as implementations of the new Jacobian
weight. No numerical result for the new weight is asserted by this audit.

The review supports stronger analytical accuracy and the stated conditional
research directions. It supplies no cryptographic-size evaluation, efficient
cover construction, factor recovery, or general complexity breakthrough.
