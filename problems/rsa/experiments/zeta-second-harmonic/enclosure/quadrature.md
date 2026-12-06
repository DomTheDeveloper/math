# Finite Quadrature and a Certified Coefficient Enclosure

**Dom the Developer**  
December 6, 2026

This note bounds the discretization, finite-grid tail, and numerical evaluation errors for the Gaussian coefficient observable. Together with a bound for its smoothing bias, these estimates give a finite enclosure for one Dirichlet coefficient. All analytic arguments stay in the absolutely convergent half-plane $\Re s>1$ and require neither RH nor information about individual zeta zeros.

The status is **written mathematical proof**. No numerical evaluation of a large-target observable has been certified here. The explicit sampling prescription below has exponentially many nodes in the bit length of its integer argument; evaluating those nodes is additional work.

[Total smoothing-bias bounds](README.md) · [Coefficient identities and conditioning](../transfer/README.md) · [Parent research module](../)

## 1. Observable and assumptions

For $\Re s>1$, let

$$
F(s)=\frac{\zeta''(s)}{\zeta(s)}=\sum_{n\ge1}a(n)n^{-s}.
$$

The coefficient identities proved in the linked notes imply

$$
0\le a(n)\le\log^2 n,
\qquad |F(\sigma+it)|\le F(\sigma)\quad(\sigma>1).
$$

Fix an integer $N\ge2$, real $\sigma>1$, and $\tau>0$. Write

$$
C=\frac{N^\sigma}{\sqrt{2\pi}\tau},\qquad
g(t)=F(\sigma+it)e^{it\log N}e^{-t^2/(2\tau^2)},\qquad
G=C\int_{\mathbb R}g(t)\,dt.
$$

Termwise integration is justified by absolute convergence and gives

$$
G=\sum_{n\ge1}a(n)\left(\frac Nn\right)^\sigma
e^{-\tau^2\log^2(N/n)/2}=a(N)+B,
\qquad B\ge0.
$$

Here $B$ is the total smoothing bias. Define the infinite and finite grid sums by

$$
Q_h=Ch\sum_{j\in\mathbb Z}g(jh),\qquad
Q_{h,m}=Ch\sum_{j=-m}^{m}g(jh),\qquad T=mh,
$$

where $h>0$ and $m\ge1$ is an integer. The finite sum uses **full endpoint weights**. This convention is needed for the tail estimate below. Since $g(-t)=\overline{g(t)}$, both exact grid sums and $G$ are real.

## 2. Infinite-grid error from an analytic strip

Choose a strip half-width $\alpha$ with $0<\alpha<\sigma-1$. For real $x$ and $|y|\le\alpha$,

$$
|g(x+iy)|\le
F(\sigma-y)N^{-y}e^{y^2/(2\tau^2)}e^{-x^2/(2\tau^2)}.
$$

Consequently, the normalized boundary integrals satisfy

$$
\begin{aligned}
C\int_{\mathbb R}|g(x+i\alpha)|\,dx
&\le e^{\alpha^2/(2\tau^2)}N^{\sigma-\alpha}F(\sigma-\alpha)=M_+,\\
C\int_{\mathbb R}|g(x-i\alpha)|\,dx
&\le e^{\alpha^2/(2\tau^2)}N^{\sigma+\alpha}F(\sigma+\alpha)=M_-.
\end{aligned}
$$

Use the Fourier-transform convention

$$
\widehat g(\xi)=\int_{\mathbb R}g(t)e^{-i\xi t}\,dt.
$$

For $\xi>0$, shifting the contour to $\Im t=-\alpha$ gives
$C|\widehat g(\xi)|\le M_-e^{-\alpha\xi}$. For $\xi<0$, shift to $\Im t=+\alpha$ to obtain $C|\widehat g(\xi)|\le M_+e^{-\alpha|\xi|}$. The Gaussian majorant makes the vertical contour edges vanish.

Every derivative of $F(\sigma+it)$ is bounded on the real line: the absolutely convergent majorant is $\sum_n(\log n)^{k+2}n^{-\sigma}$ for the $k$th derivative. Thus $g$ is a Schwartz function, and Poisson summation applies without an additional regularity assumption:

$$
h\sum_{j\in\mathbb Z}g(jh)
=\sum_{k\in\mathbb Z}\widehat g(2\pi k/h).
$$

The $k=0$ term is the integral. Bounding the positive and negative Fourier aliases separately and summing their geometric series proves

$$
\boxed{
|Q_h-G|\le E_{\mathrm{alias}}:=
\frac{e^{\alpha^2/(2\tau^2)}N^\sigma
\left(N^{-\alpha}F(\sigma-\alpha)+N^\alpha F(\sigma+\alpha)\right)}
{e^{2\pi\alpha/h}-1}.
}
$$

There is no further factor of two: the two boundary contributions already occur in the numerator. This is an explicit adaptation of the analytic-strip trapezoidal-rule argument in Trefethen and Weideman, Section 5; the adapted boundary constants and regularity verification are given above.

## 3. Elementary rational constants

A nonnegative unimodal function satisfies $\sum_{n\ge1}f(n)\le\int_1^\infty f(x)\,dx+\max f$. One proof integrates the statement that an interval contains at most its length plus one integers over the superlevel sets of $f$.

For $f(x)=(\log x)^2x^{-s}$, $s>1$, its integral is $2/(s-1)^3$ and its maximum is $(2/(es))^2$. Hence

$$
F(s)\le\sum_{n\ge1}\frac{\log^2n}{n^s}
\le\frac{2}{(s-1)^3}+\left(\frac{2}{es}\right)^2.
$$

Using $e>5/2$ gives the convenient rational bounds

$$
F(2)\le\frac94,\qquad
F(3/2)\le\frac{33}{2},\qquad
F(5/2)\le\frac7{10}.
$$

For example, the last inequality follows from $16/27+64/625<7/10$. The [bias note](README.md) proves the sharper $F(2)<9/5$; the looser $9/4$ makes the self-contained prescription below particularly simple.

Set $\sigma=2$ and $\alpha=1/2$. For $N\ge2$ and $\tau\ge1$,

$$
E_{\mathrm{alias}}\le
\frac{e^{1/(8\tau^2)}\left((33/2)N^{3/2}+(7/10)N^{5/2}\right)}
{e^{\pi/h}-1}
\le\boxed{\frac{11N^{5/2}}{e^{\pi/h}-1}}.
$$

Indeed, $e^{1/(8\tau^2)}\le8/7$, using $e^x\le(1-x)^{-1}$ for $0\le x<1$, and $N^{3/2}\le N^{5/2}/2$. The remaining constant is $(8/7)(33/4+7/10)=358/35<11$.

## 4. Finite-grid tail and endpoint convention

Positivity of the coefficient majorant yields

$$
|Q_h-Q_{h,m}|
\le 2ChF(\sigma)\sum_{j=m+1}^\infty e^{-(jh)^2/(2\tau^2)}.
$$

The Gaussian decreases on the positive real axis, so its right-endpoint sum is bounded by the corresponding integral from $T=mh$. It follows that

$$
\boxed{
|Q_h-Q_{h,m}|\le E_{\mathrm{tail}}:=
N^\sigma F(\sigma)\operatorname{erfc}\!\left(\frac{T}{\sqrt2\tau}\right)
\le \sqrt{\frac2\pi}\,N^\sigma F(\sigma)
\frac{\tau}{T}e^{-T^2/(2\tau^2)}.
}
$$

Here $\operatorname{erfc}(u)=(2/\sqrt\pi)\int_u^\infty e^{-v^2}\,dv$; the final inequality is the elementary Gaussian tail bound, valid for $T>0$.

If the finite sum instead gives the endpoints $\pm T$ half weight, its difference from $Q_{h,m}$ is bounded by

$$
E_{\mathrm{end}}=\frac{hN^\sigma F(\sigma)}{\sqrt{2\pi}\tau}
e^{-T^2/(2\tau^2)}.
$$

Add this term for that alternative convention. For the full-weight sum, the decomposition is simply $G-Q_h+Q_h-Q_{h,m}$. No separate continuous-integral tail needs to be added to that decomposition.

## 5. Certified evaluation and arithmetic errors

Suppose the node evaluations satisfy certified bounds

$$
|\widetilde F_j-F(\sigma+ijh)|\le\delta_j.
$$

With exact weights and arithmetic, their propagated contribution is at most

$$
E_{\mathrm{nodes}}=Ch\sum_{j=-m}^m e^{-(jh)^2/(2\tau^2)}\delta_j.
$$

If every $\delta_j\le\delta$, monotonicity of the Gaussian also gives
$h\sum_{j\in\mathbb Z}e^{-(jh)^2/(2\tau^2)}\le h+\sqrt{2\pi}\tau$. Therefore

$$
\boxed{
E_{\mathrm{nodes}}\le
N^\sigma\delta\left(1+\frac{h}{\sqrt{2\pi}\tau}\right).
}
$$

Let $\rho\ge0$ be an additional certified absolute error covering the evaluation of phase and Gaussian weights, the normalization, and the final summation. Equivalently, those operations can be included directly in interval enclosures for the summands. If nodes or parameters are approximated, their displacement errors also belong in this certification. Agreement between repeated floating-point calculations is not itself such a bound.

For a computed complex result $\widehat Q$, use $q=\Re\widehat Q$ and define

$$
E_{\mathrm{num}}=E_{\mathrm{alias}}+E_{\mathrm{tail}}+E_{\mathrm{nodes}}+\rho.
$$

Under the stated evaluation assumptions, $|q-G|\le E_{\mathrm{num}}$. Include $E_{\mathrm{end}}$ when using half endpoint weights.

## 6. A complete coefficient interval

Any proved upper bound $B\le E_{\mathrm{bias}}$ can now be combined with the numerical error. The positivity $B\ge0$ gives the asymmetric enclosure

$$
\boxed{
a(N)\in
\left[
\max\{0,q-E_{\mathrm{num}}-E_{\mathrm{bias}}\},\;
\min\{\log^2N,q+E_{\mathrm{num}}\}
\right].
}
$$

A simple, fully explicit choice at $\sigma=2$ follows from integer spacing. For every $n\ne N$,

$$
|\log(N/n)|\ge\log(1+1/N)\ge\frac1{N+1}.
$$

Consequently,

$$
\boxed{
0\le B\le E_{\mathrm{bias}}:=
\frac94N^2\exp\!\left(-\frac{\tau^2}{2(N+1)^2}\right).
}
$$

This global majorant is conservative. The nearby-coefficient separation in the [companion note](README.md) can replace it without changing the quadrature proof. The enclosure theorem is conditional on the specified certified node and arithmetic errors being supplied; it does not assert that they have already been computed.

## 7. One explicit sufficient prescription and its node count

Take $N\ge2$, $0<\varepsilon\le1$, $\sigma=2$, and $\alpha=1/2$. Define

$$
\begin{aligned}
r&=\sqrt{2\log(9N^2/\varepsilon)},&
\tau&=(N+1)r,\\
h&=\frac{\pi}{\log(1+44N^{5/2}/\varepsilon)},&
m&=\left\lceil\frac{\tau r}{h}\right\rceil,
\qquad T=mh.
\end{aligned}
$$

These definitions give $r>1$, $\tau>1$, and $T\ge\tau r$. Direct substitution proves

$$
E_{\mathrm{bias}}\le\frac\varepsilon4,\qquad
E_{\mathrm{alias}}\le\frac\varepsilon4,\qquad
E_{\mathrm{tail}}\le\frac\varepsilon{4r}\le\frac\varepsilon4.
$$

For the full-weight finite sum, it therefore suffices to require

$$
\delta\le
\frac{\varepsilon}
{8N^2(1+h/(\sqrt{2\pi}\tau))},\qquad
\rho\le\frac\varepsilon8.
$$

Then $E_{\mathrm{nodes}}+\rho\le\varepsilon/4$, and $|q-a(N)|\le\varepsilon$. Parameter rounding must preserve the displayed error bounds; the prescription itself is in exact real arithmetic.

For the tolerance $\varepsilon=N^{-1/2}$,

$$
r^2=5\log N+2\log9,\qquad
\tau=\Theta(N\sqrt{\log N}),\qquad
T=\Theta(N\log N),\qquad
h=\Theta(1/\log N).
$$

Thus this particular direct prescription uses

$$
\boxed{2m+1=\Theta\!\left(N(\log N)^2\right)}
$$

grid nodes. Conjugate symmetry roughly halves the number of distinct evaluations and leaves the asymptotic order unchanged. If the integer has $b$ bits, this node count is $\Theta(2^b b^2)$. It is a sufficient construction, not a lower bound on other quadratures or algorithms.

The count does not charge the cost of producing certified values of $F(2+it)$ at heights up to $T$, nor the cost of accurate weights and accumulation. The displayed upper limit for the uniform absolute node error $\delta$ is $\Theta(N^{-5/2})$ for this choice of $\varepsilon$; its logarithm is $O(\log N)$, but that observation alone does not provide an efficient evaluation algorithm. The result closes the mathematical error budget while leaving the finite evaluation cost explicit.

## Reference

L. N. Trefethen and J. A. C. Weideman, *The Exponentially Convergent Trapezoidal Rule*, **SIAM Review 56**(3), 385–458 (2014), DOI [10.1137/130932132](https://doi.org/10.1137/130932132). See Section 5, especially Theorem 5.1 and the Fourier-transform and asymmetric-strip arguments on printed pages 400–403; Section 6 separates discretization from truncation. [Primary author-hosted PDF](https://people.maths.ox.ac.uk/trefethen/publication/PDF/2014_149.pdf).
