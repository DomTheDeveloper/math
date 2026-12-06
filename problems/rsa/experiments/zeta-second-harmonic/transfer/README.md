# From Zeta Phase Bounds to Coefficient Extraction

**Dom the Developer**  
December 6, 2026

This note identifies the analytic weights, precision, and frequency resolution needed to connect a second-harmonic bound to the suite's ordinary-zeta coefficient experiment. The identities below have elementary written derivations. The accompanying checks use exact finite algebra and approximate numerical observations; they do not constitute a Lean proof, interval certification, or factor recovery.

[Validation program](transfer_checks.py) · [Recorded results](results.json) · [Parent research module](../)

## 1. The coefficient and its positivity

For a real number $\sigma>1$, absolute convergence gives

$$
F(s)=\frac{\zeta''(s)}{\zeta(s)}
=\sum_{n\ge1}a(n)n^{-s},
\qquad
a(n)=\sum_{d\mid n}\mu(d)\log^2(n/d).
$$

Here $\mu$ is the Mobius function. A second expression follows from

$$
\frac{\zeta''}{\zeta}
=\left(\frac{\zeta'}{\zeta}\right)'
+\left(\frac{\zeta'}{\zeta}\right)^2.
$$

Using $-\zeta'/\zeta=\sum\Lambda(n)n^{-s}$, where $\Lambda$ is the von Mangoldt function, yields

$$
\boxed{a(n)=\Lambda(n)\log n+\sum_{uv=n}\Lambda(u)\Lambda(v)\ge0.}
$$

The inequality concerns every coefficient, including coefficients that vanish. For distinct primes $p,q$ and $N=pq$, only the two ordered prime pairs contribute to the convolution, so

$$
a(N)=2\log p\log q.
$$

For a prime square, the same coefficient identity instead gives $a(p^2)=3(\log p)^2$. The distinct-prime formula above must not be extended to that case. This coefficient contains factor information. Its identity does not supply an inexpensive procedure for extracting it.

## 2. The additional weight at a zeta zero

Write Hardy's real-valued function as

$$
Z_{\mathrm H}(t)=e^{i\vartheta(t)}\zeta(1/2+it).
$$

The notation and phase convention are standard [1]. Suppose $\rho=1/2+i\gamma$ is a **simple** zero. Differentiation along the critical line uses $d/ds=-i\,d/dt$. Since $Z_{\mathrm H}(\gamma)=0$,

$$
\zeta'(\rho)=-i e^{-i\vartheta(\gamma)}Z_{\mathrm H}'(\gamma),
$$

$$
\zeta''(\rho)=e^{-i\vartheta(\gamma)}
\bigl(2i\vartheta'(\gamma)Z_{\mathrm H}'(\gamma)
-Z_{\mathrm H}''(\gamma)\bigr).
$$

Consequently,

$$
\boxed{
\operatorname{Res}_{s=\rho}F(s)
=\frac{\zeta''(\rho)}{\zeta'(\rho)}
=-2\vartheta'(\gamma)
-i\frac{Z_{\mathrm H}''(\gamma)}{Z_{\mathrm H}'(\gamma)}.
}
$$

The real part is determined by the ordinary phase derivative. The imaginary part contains an additional derivative-amplitude ratio. A bound on sums of $\chi(\rho)^2=e^{-4i\vartheta(\gamma)}$ does not, by itself, bound this ratio or the differently weighted sums arising from coefficient extraction. This specifies an analytic quantity that a proposed transfer theorem must control.

Simplicity is a real qualification. If $\zeta(s)=(s-\rho)^m h(s)$, with $h(\rho)\ne0$, then

$$
F(s)=\frac{m(m-1)}{(s-\rho)^2}
+\frac{2m}{s-\rho}\frac{h'(s)}{h(s)}
+\frac{h''(s)}{h(s)}.
$$

Multiple zeros can introduce double poles. A contour argument must handle those terms or explicitly assume simplicity; a numerically nonzero derivative is not a general simplicity theorem.

## 3. Coefficient precision needed for the factor sum

For distinct primes $p>q$, define

$$
L=\log N,\qquad a=2\log p\log q,
\qquad d=\log(p/q)=\sqrt{L^2-2a}.
$$

The factor sum is the explicit function

$$
S(a)=p+q=2\sqrt N\cosh\!\left(\frac{\sqrt{L^2-2a}}2\right).
$$

We regard $S$ as a real function on the domain $a\le L^2/2$. Differentiating gives

$$
|S'(a)|=\sqrt N\frac{\sinh(d/2)}{d}\ge\frac{\sqrt N}{2},
$$

with the continuous limiting value at $d=0$. Here $d=0$ is only an endpoint of the real conditioning model; it is not the actual prime-square Dirichlet coefficient. The inequality follows from $\sinh x\ge x$. If both $a$ and an estimate $\widehat a$ are in the real domain, the mean-value theorem therefore implies

$$
|S(\widehat a)-S(a)|\ge
\frac{\sqrt N}{2}|\widehat a-a|.
$$

For this reconstruction route to have sum error below $1/2$, its actual coefficient error must satisfy

$$
\boxed{|\widehat a-a|<N^{-1/2}.}
$$

A sufficient bound is available under a ratio promise. Let $D=\log R>0$, and require both $a$ and $\widehat a$ to lie in the ratio domain $[(L^2-D^2)/2,L^2/2]$. Their joining interval then corresponds to $0\le d\le D$. The function $\sinh(d/2)/d$ is increasing, because $x\cosh x-\sinh x$ has nonnegative derivative for $x\ge0$. Thus

$$
|S(\widehat a)-S(a)|\le
\sqrt N\frac{\sinh(D/2)}{D}|\widehat a-a|.
$$

It suffices to establish

$$
|\widehat a-a|<\frac{D}{2\sqrt N\sinh(D/2)}.
$$

The function $S$ is decreasing. Therefore a certified coefficient enclosure $a\in[a_-,a_+]$, with $a_-\le a_+\le L^2/2$, has the monotone image

$$
S(a)\in[S(a_+),S(a_-)].
$$

Using this enclosure numerically requires certified evaluation with outward rounding at both endpoints. Agreement between two working precisions alone does not certify that interval. To apply the ratio-dependent error bound to the whole enclosure, both endpoints must also lie in its stated ratio domain.

The domain condition must be checked when using this bound. Accuracy on the scale $N^{-1/2}$ requires only $O(\log N)$ precision bits. Precision alone is therefore not an exponential barrier. The unresolved resource question is how to evaluate the coefficient to that accuracy, including truncation and numerical errors.

## 4. Exact Gaussian smoothing and adjacent-frequency resolution

Consider the ideal Gaussian integral, before finite truncation or quadrature:

$$
G_{\tau,\sigma}(N)=
\frac{N^\sigma}{\sqrt{2\pi}\tau}
\int_{-\infty}^{\infty}F(\sigma+it)e^{it\log N}
e^{-t^2/(2\tau^2)}\,dt,
\qquad \sigma>1.
$$

Absolute convergence permits interchange of the series and integral. The Gaussian Fourier transform gives

$$
\boxed{
G_{\tau,\sigma}(N)=\sum_{n\ge1}a(n)
\left(\frac Nn\right)^\sigma
\exp\!\left(-\frac{\tau^2}{2}\log^2\frac Nn\right).
}
$$

The target term is $a(N)$, and every other term is nonnegative. Hence the ideal smoothing bias satisfies $G_{\tau,\sigma}(N)-a(N)\ge0$. Rewriting the integral through zeros does not remove this positive coefficient leakage.

Let $\delta_N=\log(1+1/N)$. The adjacent Gaussian frequency response, excluding its coefficient and the prefactor $(N/(N+1))^\sigma$, is $e^{-\tau^2\delta_N^2/2}$. Requiring this response to be at most $0<\varepsilon<1$ is equivalent to

$$
\boxed{
\tau\ge\frac{\sqrt{2\log(1/\varepsilon)}}{\log(1+1/N)}
\ge N\sqrt{2\log(1/\varepsilon)}.
}
$$

The last inequality uses $\log(1+1/N)\le1/N$. With fixed $\tau=12N$, the adjacent response tends to

$$
e^{-72}=5.3801861600211384\times10^{-32}.
$$

This is a resolution statement for the specified direct kernel. It is not a lower bound for factoring or every possible coefficient extractor. In particular, no assertion is made that $a(N+1)>0$ for an RSA challenge. Actual arithmetic sparsity can matter. When that coefficient is positive, its displayed term gives a positive lower contribution to the smoothing bias; otherwise it contributes zero. Truncation, quadrature, and evaluation errors remain separate obligations.

## 5. Bounded validation

The program accepts no target modulus. It uses fixed cases and separates exact from approximate evidence.

| Check | Recorded result |
| --- | --- |
| Formal coefficient polynomials for every n from 1 through 128 | All 128 identities matched; 113 were nonzero; all coefficients were nonnegative |
| Residue identity at the first four computed zeros | Passed at 40 and 70 decimal digits |
| Largest residue change between precision runs | Approximately 4.7050e-40 |
| Five supplied tiny prime pairs | Ten perturbations, five interval checks, and five necessary-threshold checks passed |
| Synthetic Gaussian cases | Seven exponents checked, using log1p(1/N) |

The supplied pairs are $(7,5),(17,11),(101,97),(17,3),(3,2)$. The exact coefficient comparison independently uses a Mobius divisor recurrence and a Mangoldt prime-power table. Numerical repetition measures stability and provides no interval certificate.

For synthetic $N=2^b$, with $b=8,16,32,64,128,512,1024$, fixed $\tau/N=12$ meets the response target $\varepsilon=N^{-1/2}$ in the first five cases. At exponents 512 and 1024 the required ratios are approximately 18.83856 and 26.64175. These are synthetic frequency responses, not factorization trials; $b$ denotes the exponent, not the bit length of $2^b$.

The complete validation took 0.570939 seconds in the recorded environment. Fresh zero generation is included in each precision run. The first residue run took 0.207517 seconds; the independent repeat and comparison took 0.357554 seconds. Whole-process peak RSS was 17,264,640 bytes, with no persistent lookup index.

## Reproduction and remaining obligation

From the repository root, with this module's mpmath 1.3.0 dependency installed:

```bash
python3 problems/rsa/experiments/zeta-second-harmonic/transfer/transfer_checks.py
```

The optional `--output` argument selects the results path. The remaining research target is a proved estimate for the actual weighted observable, with an effective finite error and complete evaluation cost. The present identities specify that target without establishing a fast evaluator.

## References

[1] NIST Digital Library of Mathematical Functions, [Section 25.10: Zeros](https://dlmf.nist.gov/25.10) and [Section 25.4: Reflection Formulas](https://dlmf.nist.gov/25.4). Standard Hardy-function, phase, and functional-equation background.

[2] [mpmath zeta-function documentation](https://mpmath.org/doc/current/functions/zeta.html). Numerical implementation reference. The elementary derivations and their restricted scope are given above.
