# Independent review of the integration-cost bound

December 6, 2026. Paper-level review only. No implementation, experiments, or changes to the audited file were made.

## Verdict

**The claimed \(O(Nn^{3/2})\) sufficient function-sample bound is supported by the argument, including its explicit constants, for every integer \(N\ge2\) and \(1\le k\le N\).** I found no counterexample or invalid holomorphic-strip step. The resulting \(N\,\operatorname{poly}(n)\) bit-cost conclusion is also supportable; §5's precision discussion can be made more explicit using the concrete allocation below.

The explicit Gaussian count is \(Pq<108N\lceil\sqrt n\rceil(4n+4)\). The constructive \(2q\)-node Clenshaw–Curtis alternative doubles this sample-count constant; it preserves the stated asymptotic bound. Neither count is an implemented or measured runtime result.

## 1. Change of variable and complex strip

For \(z=x+iy\), \(|y|\le1\), the radicand satisfies
\[
\Re(z^2+4N)=x^2+4N-y^2>0.
\]
Thus the square root positive on the real axis is single-valued and holomorphic throughout a neighborhood of this strip. In particular,
\[
\left|\frac z{\sqrt{z^2+4N}}\right|^2
=\frac{x^2+y^2}{|z^2+4N|}
\le\frac{x^2+y^2}{x^2+4N-y^2}\le1.
\]
The denominator here is a modulus, not its square; the audited formula handles that correctly.

It follows that \(|J|\le1\) and \(|J-1|\le1\). Integrating those derivatives on a vertical segment proves both imaginary-part bounds. The identity \(t(t-z)=N\) also shows that t never vanishes on this branch and that \(t-z=N/t\), so the complex substitution is legitimate.

For \(\rho=1/(4\pi\sqrt\beta)\), one has \(\rho<1\) and \(\pi\rho<1\). Applying \(\Re\sin^2(a+ib)\ge-\sinh^2b\) and \(\sinh u\le2u\) separately to the two phases gives
\[
\Re\widetilde E_N\ge-8\pi^2\rho^2=-1/(2\beta).
\]
Consequently \(|G|\le e^{1/2}<2\) on every complex circle of radius \(\rho\) centered on the real axis. This is global in the real part; the proof does not need factors or known peak locations.

The transformed curvature identity
\(\widetilde E_N''(z_d)=2\pi^2[j^2+(1-j)^2]\)
and its interval \([\pi^2,2\pi^2]\) also check out.

## 2. Tail removal and retained length

For \(N\ge2\), the retained half-width \(r=1/N\) is at most \(1/2\). All intervals \([a-r,a+r]\), \(2\le a\le k\), are within the padded domain, and their interiors do not overlap. Outside them, the distance from every integer is at least \(1/N\), including at the padded ends.

Hence the discarded contribution is nonnegative and bounded by
\[
N e^{-16n}<1/(16N^7).
\]
The proof using \(n\ge\ln N\) and \(n\ge2\) is valid.

The exact transformed length is
\[
\ell_a=\frac2N+\frac2{a^2-N^{-2}}.
\]
Since \(N^{-2}\le1/4\), the telescoping series used in the audit gives
\[
L_z:=\sum_{a=2}^k\ell_a<2+\frac43=\frac{10}3.
\]
This uniform bound is the step that removes one factor N from the full-domain strip estimate.

The edge cases are harmless: k=1 gives a zero integral and no panels; for N=2, the only retained interval exactly fills the padded nonzero prefix.

## 3. Panel, order, and error constants

Let \(s=\lceil\sqrt n\rceil\), \(h_0=1/(32Ns)\). Then
\[
\frac{h_0}{\rho}=\frac{\pi\sqrt n}{4s}<1,
\qquad
P<\frac{10}{3h_0}+N
=\frac{320}{3}Ns+N<108Ns.
\]

Cauchy's coefficient bound with \(M=2\) gives a degree-\((2q-1)\) Taylor remainder no larger than \(2M4^{-q}\), because every panel's half-width is at most \(\rho/2\). Polynomial exactness and positive weights therefore give panel error at most \(4Mh4^{-q}\). Summation yields
\[
4ML_z4^{-q}<\frac{80}3\,4^{-q}<32\,4^{-q}.
\]
For \(q=4n+4\),
\[
32\,4^{-q}=2^{-8n-3}<\frac1{16N^7},
\]
using \(N<2^n\) and \(n\ge2\).

The allocated total error is therefore valid:
\[
\text{tail}<\frac1{16N^7},\qquad
\text{quadrature}<\frac1{16N^7},\qquad
\text{numerics}\le\frac1{8N^7},
\]
whose sum is strictly below \(1/(4N^7)\).

The Gaussian exactness and positivity properties, and the positive cosine-sum Clenshaw–Curtis weights, agree with [DLMF §3.5](https://dlmf.nist.gov/3.5). An interpolatory Clenshaw–Curtis rule with \(2q\) nodes integrates degree \(2q-1\), so the same remainder proof applies with twice as many samples.

## 4. Making the polynomial-bit precision claim explicit

This is a useful addition to the exposition, rather than a change to the sample-count theorem.

The same strip estimate yields, for every real z,
\[
|G'(z)|\le2/\rho
\]
by Cauchy's derivative bound. Let T be the total number of samples, including the factor of two if using Clenshaw–Curtis. Then \(T=O(Nn^{3/2})\). All exact quadrature weights are positive and their sum is \(L_z<4\).

One concrete numerical-error allocation is:

| Component | Sufficient accuracy | Total contribution |
|---|---:|---:|
| Real sample position | \(\eta_x\le\rho/(256N^7)\) | \(<8\eta_x/\rho\le1/(32N^7)\) |
| Function value at the approximate sample position | Absolute error \(\le1/(128N^7)\) | \(<1/(32N^7)\) |
| Each global affine-scaled quadrature weight | Absolute error \(\le1/(64TN^7)\) | \(\le1/(32N^7)\), since approximate real function values have magnitude below 2 |
| Product/sum accumulation | Total certified error \(\le1/(32N^7)\) | \(\le1/(32N^7)\) |

These four terms total at most \(1/(8N^7)\). The estimate follows by telescoping the error into exact-weight node perturbation, exact-weight function error, approximate-function weight error, and accumulation error.

All specified tolerances require O(n) fractional bits: \(\rho^{-1}=O(N\sqrt n)\) and \(\log T=O(n)\). The rational endpoints and panel counts have O(n)-bit descriptions. Clenshaw–Curtis nodes and weights are finite cosine sums of polynomial length in n, so their generation has polynomial bit cost.

The real integrand is between 0 and 1. Thus large negative exponential arguments may safely be replaced by a small certified enclosure after comparison with the desired absolute tolerance. Argument reduction and additional guard bits cost polynomially, not exponentially, in n. This supports the stated \(N\,\operatorname{poly}(n)\) bound without asserting an optimal polynomial exponent.

For a prefix table, the numerical budget must be allocated globally across the complete set of retained panels. Every prefix then inherits a no-larger sum of absolute panel errors. With that natural allocation, the claimed same-order preprocessing and \(O(Nn)\)-bit table are valid.

## 5. Remaining portions and limits

The improved midpoint constants also hold: \(K\le3N\), \(|E''|\le19N^2\), and \(|w''|<160N^4n\). Taking \(m\ge8N^7\sqrt n\) gives midpoint truncation error at most \(5/(48N^7)<1/(8N^7)\).

The Fourier–Bessel expansion and termwise integration are justified by uniform absolute convergence on the finite real interval. The \(\Omega(\sqrt\beta)\) mode bound applies to direct uniform Fourier reconstruction of each factor. The tensor-product consequence is appropriately confined to that reconstruction strategy, rather than all methods of evaluating the integral.

No substantive correction to the new theorem is required. Its significance should remain stated as a proved improvement of a sufficient integration-work bound: \(O(Nn^{3/2})\) samples and \(N\,\operatorname{poly}(n)\) bit operations are still exponential in the input length and do not constitute a fast general factoring algorithm.
