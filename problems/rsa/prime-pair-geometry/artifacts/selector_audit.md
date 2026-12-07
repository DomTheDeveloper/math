# Selector audit and precision requirement

**By Dom the Developer — December 7, 2026**

## Scope

The coordinate maps are reversible once the correct point is known. This audit examines a few concrete rules for selecting that point and proves a sufficient precision bound for a supplied ratio estimate. It does not provide an N-only ratio evaluator, a general factoring algorithm, or an impossibility theorem for every possible selector.

The large arithmetic fixtures are deterministic positive integers chosen before their products are formed. They are not asserted to be prime and are not cryptographic keys. The coordinate identities hold for every positive integer pair, so primality is unnecessary for those identity checks.

## 1. Continuous balance selects the square-root pair

For the product-radius circle,

\[
r=\frac{N}{N+K},\quad
X=r\frac{p^2-q^2}{p^2+q^2},\quad
Y=r\frac{2pq}{p^2+q^2},
\]

the top point is (X,Y)=(0,r). The exact inverse gives

\[
p^2=N\frac{r+X}{Y}=N,\qquad q^2=N.
\]

Hence this rule returns p=q=√N. Under the semiprime promise it succeeds for prime squares, and fails to return integer factors for every nonsquare semiprime.

For example, the known prime pair 13,17 gives N=221, but the top of the circle gives √221,√221. This is a limitation of this specific continuous selector, not a statement about all geometric procedures.

## 2. The nearest prime to √N need not divide N

Take the known example

\[
N=589=19\cdot31.
\]

Since 24²<589<25², the square root lies between 24 and 25. The neighboring primes are 23 and 29, so 23 is the nearest prime. However,

\[
589=23\cdot25+14.
\]

Thus nearest-prime rounding fails on this example. Both actual factors are five-bit primes, so merely requiring equal factor bit lengths does not rescue that rule.

## 3. Divisibility is not a monotone binary-search predicate

For N=221, consider the predicate B(d) meaning d divides N. Then

| d | N mod d | B(d) |
| --- | --- | --- |
| 12 | 5 | false |
| 13 | 0 | true |
| 14 | 11 | false |

This false-true-false pattern rules out treating B itself as a monotone threshold predicate. It does not rule out a different comparison oracle with additional mathematical content. Any such oracle would need its own evaluation algorithm and correctness proof.

## 4. A precise conditional rounding theorem

Let N=pq with p≥q>0. Suppose both integers have the same bit length, and define

\[
\rho=\frac qp.
\]

Then

\[
\frac12<\rho\le1.
\]

For distinct factors, the upper inequality is strict. A semiprime's bit length alone does not imply this premise: equal factor bit length is an explicit additional assumption.

The inverse formulas in terms of the ratio are

\[
p(\rho)=\sqrt{\frac N\rho},\qquad
q(\rho)=\sqrt{N\rho}.
\]

On the interval [1/2,1],

\[
|p'(\rho)|=\frac{\sqrt N}{2\rho^{3/2}}
\le\sqrt{2N},\qquad
|q'(\rho)|=\frac{\sqrt N}{2\sqrt\rho}
\le\sqrt{N/2}.
\]

Let an estimate be clipped to that interval, so that ρ̂∈[1/2,1]. Clipping cannot increase its error relative to the true ratio. By the mean value theorem,

\[
\left|\sqrt{N/\widehat\rho}-p\right|
\le\sqrt{2N}\,|\widehat\rho-\rho|,
\]

\[
\left|\sqrt{N\widehat\rho}-q\right|
\le\sqrt{N/2}\,|\widehat\rho-\rho|.
\]

Therefore, with exact square-root evaluation, the sufficient condition

\[
\boxed{|\widehat\rho-\rho|<\frac1{2\sqrt{2N}}}
\]

puts both quantities strictly within one half of their correct integers, so nearest-integer rounding recovers p,q.

### A guard for numerical evaluation

A convenient stronger hypothesis is

\[
|\widehat\rho-\rho|<\frac1{4\sqrt{2N}}.
\]

This bounds the ratio-induced p error by 1/4 and q error by 1/8. If each numerical square-root result has certified additional absolute error at most 1/8, rounding remains correct. A rigorous implementation must include these arithmetic errors; an unqualified floating-point estimate is not a certificate.

### Consequence for a 2048-bit product

For N<2²⁰⁴⁸, the sufficient absolute ratio accuracy

\[
\boxed{|\widehat\rho-\rho|\le2^{-1027}}
\]

meets the stronger bound above. Indeed, √(2N)<2¹⁰²⁴·⁵, so the induced p error is less than 2⁻²·⁵<1/4. Together with the stated square-root error budget, this permits exact rounding.

This is a precision theorem. It supplies no method for obtaining the correct 1027-bit approximation to the unknown ratio. Required precision is linear in the input bit length; tiny geometric spacing alone is not an exponential-time lower bound.

## 5. The corresponding angular precision

In this circle map,

\[
\theta=2\arctan\rho,
\qquad
2\arctan(1/2)<\theta\le\frac\pi2.
\]

Since ρ=tan(θ/2),

\[
\frac{d\rho}{d\theta}
=\frac{1+\rho^2}{2}\le1
\]

throughout the balanced interval. Clip an angular estimate to the closed interval [2 arctan(1/2), π/2]; this cannot increase its distance to the true angle. Its absolute error then bounds the ratio error. With exact angle-to-ratio conversion, the sufficient angular error 2⁻¹⁰²⁷ radians supports the conditional rounding conclusion for a 2048-bit product. For finite arithmetic, one explicit budget is angular error at most 2⁻¹⁰²⁸ radians and additional certified tangent-evaluation error at most 2⁻¹⁰²⁸; their sum bounds the ratio error by 2⁻¹⁰²⁷. The stated square-root error budget must also be enforced.

## 6. Product-only measurements have at most one continuous differential direction

Let I be an interval of positive numbers, and let g₁,...,gₘ:I→ℝ be differentiable. On the positive pairs with pq∈I, define

\[
H(p,q)=(g_1(pq),\ldots,g_m(pq)).
\]

The chain rule gives the Jacobian factorization

\[
\boxed{
J_H(p,q)=
\begin{pmatrix}g_1'(pq)\\\vdots\\g_m'(pq)\end{pmatrix}
\begin{pmatrix}q&p\end{pmatrix},
\qquad \operatorname{rank}J_H\le1.
}
\]

Every row is a scalar multiple of (q,p). In particular, the nonzero tangent vector (p,−q) is in the kernel. More directly, the curve

\[
\gamma(t)=(p e^t,q e^{-t})
\]

satisfies γ₁(t)γ₂(t)=pq and therefore H(γ(t))=H(p,q) for all real t. The invariance statement itself does not require differentiability; differentiability supplies the rank formulation.

**Consequence.** Any finite list of equations that merely re-expresses the product as gᵢ(pq)=gᵢ(N) retains the whole positive-real curve pq=N. Examples include a product-only radius r(N), its full circumference, its enclosed area, and a product-only height in a higher-dimensional embedding. These constraints cannot isolate one positive-real pair by adding independent continuous conditions.

**Boundary of the statement.** A measurement that actually depends on p+q or on the factor ratio across the positive-real product curve is outside this product-only class. The theorem does not rule out computing a useful arithmetic function of N, adding an independently justified factor-dependent condition, or exploiting integrality and primality. For a semiprime, those discrete conditions already select one unordered prime pair. No computational lower bound or impossibility theorem for fast factoring follows from the rank bound.

## 7. Reproducible evidence and limits

Run `python code/verify_geometry.py` from this project's root. It writes `artifacts/verification.json` and the deterministic `artifacts/fixtures.json`.

- Every ordered pair from the 46 primes through 199 is checked using exact fractions: 2,116 inputs.
- Large known-input fixtures cover products of 128, 256, 512, 1024, 2048 and 4096 bits; 12 fixtures have exactly 2048-bit products.
- Encoding, identity checks and inverse checks are timed separately from fixture construction. These are not unknown-factor recovery timings.
- The two named selector counterexamples are exact small calculations.
- Four known small pairs are checked with positive and negative exact ratio perturbations; all recovered squared values remain in the correct nearest-integer rounding cells.

The publication may claim exact geometric identities, exact decoding from supplied coordinates, implementation checks at the listed sizes, and the conditional precision theorem. It may not claim that these checks demonstrate efficient recovery of unknown factors, the security of any generated fixture, or a general solver for secure RSA-2048.

## Paths forward

The remaining mathematical obligation is an explicit N-only selector with a complete correctness and bit-complexity proof. A ratio or angle approximation must come with a certified error bound tight enough for the rounding theorem. Precomputation and the computation of that approximation belong in the total cost. The counterexamples above reject only the stated simple rules; a different selector requires separate analysis.
