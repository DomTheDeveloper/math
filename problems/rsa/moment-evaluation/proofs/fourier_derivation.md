# Fourier and Mellin audit of the concentrated hyperbola moment

## Result and scope

The modified Bessel expansion gives an exact representation of the concentrated kernel, an explicit finite truncation rule, and a rigorous certificate for the resulting normalized-moment error. At the proposed concentration parameter

\[
\beta=20N\ln(4N),
\]

the sufficient rectangular truncation developed here contains \(O(N(\ln N)^2)\) complex Fourier terms. This term count is exponential in the bit length of \(N\), before accounting for the cost of evaluating the retained oscillatory kernels.

A separate lower bound shows that any approximation obtained by retaining original product Fourier terms and achieving uniform kernel error at most \(1/2\) requires at least \(2\beta/\pi\) such terms, when the integration interval contains an integer factor point. This lower bound is specific to that representation and approximation requirement. It does not apply to compressed summation, changed coefficients, direct evaluation of the exponential, approximation of the moment alone, or arbitrary algorithms.

No polynomial-time evaluator of the normalized moment is established by this audit. No assertion that such an evaluator is impossible is made.

## 1. Definitions and input bounds

Let \(N>0\), \(r=\sqrt N\), and \(\beta>0\). Define

\[
I_N=[r/\sqrt2,r],
\qquad
E_N(x)=\sin^2(\pi x)+\sin^2(\pi N/x),
\]

\[
w_N(x)=\sqrt{1+(N/x^2)^2},
\qquad
H_N(x)=x+N/x.
\]

The two integrals and their ratio are

\[
Z=\int_{I_N}w_N(x)e^{-\beta E_N(x)}\,dx,
\]

\[
A=\int_{I_N}H_N(x)w_N(x)e^{-\beta E_N(x)}\,dx,
\qquad
\mu=A/Z.
\]

Two elementary bounds used below are

\[
\mathcal L_N:=\int_{I_N}w_N(x)\,dx\le r/\sqrt2\le r
\]

and

\[
2r\le H_N(x)\le \frac3{\sqrt2}r\le3r.
\]

For the length bound, use \(\sqrt{1+t^2}\le1+t\), \(t\ge0\), and integrate:

\[
\mathcal L_N
\le \int_{r/\sqrt2}^r(1+N/x^2)\,dx
=r/\sqrt2.
\]

For the bound on \(H_N\), its derivative is \(1-N/x^2\le0\) on \(I_N\), and its endpoint values are \(3r/\sqrt2\) and \(2r\).

The normalized-moment certificate below uses the additional input bound

\[
\boxed{Z\ge z_0:=\frac2{\pi e\sqrt\beta}.}
\]

That denominator bound comes from the existing concentration argument for distinct odd primes \(p>q\ge3\), \(N=pq\), \(p/q<2\), and \(\beta=20N\ln(4N)\). The concentration argument is not reproved here. All uses of this bound below are explicit. The Fourier identities and coefficient-tail bounds themselves hold for every \(N>0\) and \(\beta>0\).

## 2. Exact Fourier expansion

Write

\[
g_\beta(t)=e^{-\beta\sin^2(\pi t)},
\qquad z=\beta/2.
\]

Since \(\sin^2(\pi t)=(1-\cos(2\pi t))/2\), the Jacobi–Anger expansion gives

\[
g_\beta(t)=e^{-z}e^{z\cos(2\pi t)}
=\sum_{k\in\mathbb Z}a_ke^{2\pi i kt},
\qquad
\boxed{a_k=e^{-z}I_{|k|}(z).}
\]

The source identity is NIST DLMF 10.35.2:

https://dlmf.nist.gov/10.35.E2

The coefficients satisfy

\[
a_k\ge0,\qquad a_{-k}=a_k,\qquad \sum_{k\in\mathbb Z}a_k=1.
\]

For example, positivity follows directly by expanding

\[
e^{-z}\exp((z/2)u)\exp((z/2)u^{-1})
\]

as a Laurent series. Setting \(u=1\) gives the normalization. Thus the Fourier series is absolutely and uniformly convergent.

Multiplying the two absolutely convergent series yields

\[
\boxed{
e^{-\beta E_N(x)}
=\sum_{k,\ell\in\mathbb Z}a_ka_\ell
e^{2\pi i(kx+\ell N/x)}.
}
\]

The absolute coefficient sum of the double series is one. The bound is independent of \(x\), so integration over \(I_N\) can be interchanged with summation.

Define

\[
K_{k,\ell}^{(j)}(N)
=\int_{I_N}H_N(x)^jw_N(x)
e^{2\pi i(kx+\ell N/x)}\,dx,
\qquad j=0,1.
\]

Then

\[
Z=\sum_{k,\ell}a_ka_\ell K_{k,\ell}^{(0)}(N),
\qquad
A=\sum_{k,\ell}a_ka_\ell K_{k,\ell}^{(1)}(N).
\]

These are exact formulas. Their compact expression does not establish a bound on the cost of evaluating the sums.

## 3. Exact probabilistic interpretation and a coefficient-tail bound

Let \(U,V\) be independent Poisson variables with mean \(z/2\). Expanding their probabilities shows

\[
\Pr(U-V=k)=a_k.
\]

Equivalently, the generating function is

\[
\sum_{k\in\mathbb Z}a_ke^{tk}
=\exp\bigl(z(\cosh t-1)\bigr).
\]

This identity also follows immediately from NIST DLMF 10.35.1:

https://dlmf.nist.gov/10.35.E1

In particular, this distribution has mean zero and variance \(z\).

For an integer cutoff \(K\ge0\), put

\[
\delta_K=\sum_{|k|>K}a_k.
\]

For every \(t>0\), applying Markov's inequality separately to the two tails gives

\[
\boxed{
\delta_K\le
2\exp\bigl(-Kt+z(\cosh t-1)\bigr).
}
\]

Using \(K\), rather than the sharper integer threshold \(K+1\), is conservative. For \(K>0\), the optimizing value is

\[
t_* = \operatorname{arsinh}(K/z),
\]

and therefore

\[
\boxed{
\delta_K\le
2\exp\left[
-K\operatorname{arsinh}(K/z)
+z\left(\sqrt{1+(K/z)^2}-1\right)
\right].
}
\]

This expression can be used directly as a rigorous truncation certificate, provided its numerical evaluation is enclosed with the required rounding guarantees.

### A simpler explicit cutoff

Given a target \(\delta\in(0,1)\), define

\[
D=\ln(2/\delta),
\qquad
\boxed{K=\left\lceil2\sqrt{zD}+D\right\rceil.}
\]

Then \(\delta_K\le\delta\).

To prove this, note that for \(0\le t\le1\),

\[
\cosh t-1
=\sum_{m\ge1}\frac{t^{2m}}{(2m)!}
\le t^2(\cosh1-1)\le t^2.
\]

If \(D\le z\), take \(t=\sqrt{D/z}\). Then

\[
-Kt+z(\cosh t-1)
\le -(2\sqrt{zD}+D)\sqrt{D/z}+D
\le-D.
\]

If \(D>z\), take \(t=1\). Then

\[
-K+z(\cosh1-1)
\le-2\sqrt{zD}-D+z
\le-D.
\]

In either case, the tail is at most \(2e^{-D}=\delta\).

## 4. Rectangular truncation and the normalized-moment error

Let

\[
F_K(x)=\sum_{|k|,|\ell|\le K}
a_ka_\ell e^{2\pi i(kx+\ell N/x)}.
\]

The omitted coefficient mass equals

\[
1-(1-\delta_K)^2=2\delta_K-\delta_K^2\le2\delta_K.
\]

Thus

\[
\boxed{\|e^{-\beta E_N}-F_K\|_\infty\le2\delta_K.}
\]

Let

\[
Z_K=\int_{I_N}w_NF_K\,dx,
\qquad
A_K=\int_{I_N}H_Nw_NF_K\,dx.
\]

The elementary bounds from Section 1 imply

\[
\boxed{|Z-Z_K|\le2r\delta_K,}
\qquad
\boxed{|A-A_K|\le6N\delta_K.}
\]

Since \(\mu=A/Z\le3r\),

\[
\frac{A_K}{Z_K}-\mu
=\frac{(A_K-A)-\mu(Z_K-Z)}{Z_K}.
\]

Whenever \(2r\delta_K<z_0\), the input bound \(Z\ge z_0\) therefore gives

\[
\boxed{
\left|\frac{A_K}{Z_K}-\frac AZ\right|
\le\frac{12N\delta_K}{z_0-2r\delta_K}.
}
\]

For \(N\ge1\), the sufficient choice

\[
\boxed{\delta_K\le\frac{z_0}{256N}}
\]

implies

\[
Z_K\ge z_0\left(1-\frac1{128r}\right)
\ge\frac{127}{128}z_0
\]

and

\[
\boxed{
\left|\frac{A_K}{Z_K}-\frac AZ\right|
\le\frac6{127}<\frac1{16}.
}
\]

This certificate covers Fourier truncation. It does not assume that the retained sums have already been evaluated accurately.

### Including numerical errors in the retained sums

Suppose the computed values satisfy

\[
|\widetilde Z-Z_K|\le\eta_0,
\qquad
|\widetilde A-A_K|\le\eta_1.
\]

The same quotient identity yields

\[
\boxed{
\left|\frac{\widetilde A}{\widetilde Z}-\frac AZ\right|
\le
\frac{12N\delta_K+\eta_1+3r\eta_0}
{z_0-2r\delta_K-\eta_0},
}
\]

when the denominator on the right is positive.

One concrete sufficient budget is

\[
\delta_K\le\frac{z_0}{256N},
\qquad
\eta_0\le\frac{z_0}{128r},
\qquad
\eta_1\le\frac{z_0}{128}.
\]

For \(N\ge1\), the numerator is at most \(5z_0/64\), and the denominator is at least \(63z_0/64\). Consequently,

\[
\boxed{
\left|\frac{\widetilde A}{\widetilde Z}-\frac AZ\right|
\le\frac5{63}<\frac18.
}
\]

Errors in the Fourier coefficients must be included in \(\eta_0,\eta_1\). If the coefficients were exact and every retained \(K_{k,\ell}^{(j)}\) had an absolute numerical error at most \(\varepsilon_j\), then its weighted sum would have error at most \(\varepsilon_j\), because the retained coefficients are nonnegative and their sum is at most one. This avoids an automatic division of the per-kernel tolerance by the number of modes; it does not reduce the number of modes.

## 5. Sufficient mode count at the concentration parameter

Specialize to

\[
\beta=20N\ln(4N),\qquad
z_0=\frac2{\pi e\sqrt\beta},\qquad
\delta=\frac{z_0}{256N}.
\]

Then

\[
\delta=\frac1{128\pi eN\sqrt\beta},
\qquad
D=\ln(2/\delta)=\ln(256\pi eN\sqrt\beta).
\]

An explicit sufficient cutoff is therefore

\[
\boxed{
K=
\left\lceil
2\sqrt{\frac\beta2\ln(256\pi eN\sqrt\beta)}
+\ln(256\pi eN\sqrt\beta)
\right\rceil.
}
\]

As \(N\to\infty\),

\[
\delta=\Theta\left(N^{-3/2}(\ln N)^{-1/2}\right),
\qquad D=O(\ln N),
\]

and hence

\[
K=O(\sqrt N\ln N).
\]

The rectangle contains

\[
\boxed{(2K+1)^2=O(N(\ln N)^2)}
\]

complex Fourier terms. For a positive integer \(N\) of bit length \(b\), this is \(O(2^bb^2)\).

This is a sufficient term-count bound for the stated uniform truncation and quotient certificate. It is not a full runtime bound, and it is not a lower bound on all possible evaluators of the moment.

## 6. Representation-specific lower bound for retaining original terms

Assume now that \(I_N\) contains a point \(x=q\) for which both \(q\) and \(N/q=p\) are integers. The intended balanced semiprime case has this property.

First bound the largest Fourier coefficient. The modified Bessel integral formulas imply

\[
0\le a_k\le a_0,
\qquad
a_0=\frac1{2\pi}\int_{-\pi}^{\pi}
e^{-z(1-\cos\theta)}\,d\theta.
\]

The source identities are NIST DLMF 10.32.1 and 10.32.3:

https://dlmf.nist.gov/10.32.E1

https://dlmf.nist.gov/10.32.E3

For \(|\theta|\le\pi\),

\[
1-\cos\theta
=2\sin^2(\theta/2)\ge\frac{2\theta^2}{\pi^2}.
\]

Extending the resulting Gaussian integral to the real line gives

\[
a_0
\le\frac1{2\pi}\int_{\mathbb R}
e^{-2z\theta^2/\pi^2}\,d\theta
=\frac{\sqrt\pi}{2\sqrt{2z}}
=\boxed{\frac{\sqrt\pi}{2\sqrt\beta}}.
\]

Let \(\mathcal S\subset\mathbb Z^2\) be any finite set, and retain its original coefficients:

\[
F_{\mathcal S}(x)=\sum_{(k,\ell)\in\mathcal S}
a_ka_\ell e^{2\pi i(kx+\ell N/x)}.
\]

At the integer factor point,

\[
e^{2\pi i(kq+\ell p)}=1
\]

for every mode. The triangle inequality bounds the truncation error everywhere by the omitted coefficient mass, and equality holds at \(q\). Thus

\[
\boxed{
\|e^{-\beta E_N}-F_{\mathcal S}\|_\infty
=1-\sum_{(k,\ell)\in\mathcal S}a_ka_\ell.
}
\]

If \(\mathcal S\) has \(M\) elements, then

\[
\sum_{(k,\ell)\in\mathcal S}a_ka_\ell
\le Ma_0^2\le\frac{M\pi}{4\beta}.
\]

Therefore uniform error at most \(\varepsilon<1\) requires

\[
\boxed{M\ge\frac{4(1-\varepsilon)\beta}{\pi}.}
\]

In particular,

\[
\boxed{
\varepsilon\le\frac12
\quad\Longrightarrow\quad
M\ge\frac{2\beta}{\pi}.
}
\]

At \(\beta=20N\ln(4N)\), this is \(\Omega(N\ln N)\), or \(\Omega(2^bb)\) for \(b\)-bit \(N\).

### Exact scope of this lower bound

The bound counts retained original complex exponential terms. Grouping conjugate terms into cosines changes counts by constant factors. The proof requires either uniform approximation on a domain containing an integer factor point or uniform approximation of the underlying two-variable periodic product on a domain containing an integer lattice point.

It does not establish a lower bound for any of the following:

- Resummation or a compressed evaluation of many terms together.
- Approximations with modified coefficients or a different basis.
- Direct evaluation of \(e^{-\beta E_N(x)}\) at specified points.
- Approximation of \(A\), \(Z\), or their ratio without uniform approximation of the kernel.
- Arbitrary integration algorithms or arbitrary algorithms for determining factors.

In particular, large omitted coefficient mass need not imply a comparably large error in an integrated quantity, because the oscillatory kernels may cancel. The lower bound makes no assertion about exploiting such cancellation efficiently.

## 7. Hyperbolic coordinates and oscillatory kernels

Set

\[
x=re^u,\qquad -\tfrac12\ln2\le u\le0.
\]

Then

\[
H_N(x)=2r\cosh u,
\qquad
w_N(x)\,dx=r\sqrt{e^{2u}+e^{-2u}}\,du,
\]

and the phase becomes

\[
2\pi r(ke^u+\ell e^{-u}).
\]

For \(k,\ell>0\), put

\[
u_* = \tfrac12\ln(\ell/k).
\]

Then

\[
ke^u+\ell e^{-u}
=2\sqrt{k\ell}\cosh(u-u_*).
\]

The stationary point lies in the closed half interval precisely when

\[
\tfrac12\le\ell/k\le1.
\]

Its phase value is

\[
4\pi\sqrt{k\ell N}.
\]

Both negative indices give the conjugate phase. Opposite-sign nonzero indices instead give a hyperbolic sine phase after shifting \(u\), and have no real stationary point. Zero-index cases can be handled separately.

This structure suggests nonstationary estimates for opposite-sign modes, stationary-phase estimates for interior same-sign modes, and uniform transition estimates when a stationary point approaches an endpoint. The latter cases prevent using an interior stationary-phase approximation as a uniform certificate without additional work. This audit establishes no collective summation bound that would make all such kernels inexpensive to evaluate.

### Relation to complete Bessel integrals

For positive real \(\alpha,\gamma\), the complete monomial-weight analogue is

\[
\int_0^\infty x^{\nu-1}e^{-\alpha x-\gamma/x}\,dx
=2\left(\frac\gamma\alpha\right)^{\nu/2}
K_\nu(2\sqrt{\alpha\gamma}).
\]

This follows by substitution from NIST DLMF 10.32.10:

https://dlmf.nist.gov/10.32.E10

For example, substitute \(t=\gamma/x\) into that source integral. The positive parameters ensure absolute convergence at both ends for any fixed complex \(\nu\).

The kernels in this audit have a finite interval and a non-monomial arclength weight. They are consequently incomplete, weighted versions of this structure. Purely imaginary parameters in a complete improper integral additionally require a justified limiting or continuation argument; direct substitution into an absolutely convergent real-parameter formula does not by itself supply one. Naming a kernel by a special function does not bound the cost of its evaluation at the required parameters and precision.

### Reciprocity symmetry

The map \(x\mapsto N/x\) preserves \(E_N\), \(H_N\), and the arclength measure \(w_N(x)\,dx\), with orientation reversed. Extending the interval to

\[
J_N=[\sqrt{N/2},\sqrt{2N}]
\]

doubles both \(A\) and \(Z\), leaving their ratio unchanged. For kernels defined over \(J_N\), it also gives

\[
K_{k,\ell}^{(j),J}=K_{\ell,k}^{(j),J}.
\]

This allows a constant-factor reduction in duplicated terms. It does not alter the preceding asymptotic term counts.

## 8. Mellin convergence qualification

The ordinary Mellin transform

\[
\int_0^\infty x^{s-1}g_\beta(x)\,dx
\]

has no fundamental strip.

Near zero, \(g_\beta(x)\to1\), so ordinary improper convergence requires \(\Re s>0\). At infinity, \(g_\beta\) is positive periodic with nonzero mean, and ordinary convergence requires \(\Re s<0\). At \(\Re s=0\), the nonzero constant component still prevents convergence of the corresponding improper integral. The conditions cannot hold simultaneously.

An unwindowed Mellin-convolution formula for this kernel therefore requires a finite window, damping, subtraction of appropriate terms, or an explicitly defined regularization. Without such a qualification it is not a valid ordinary convergent-integral identity.

Finite windows away from zero make the Mellin transforms well-defined. Logarithmic coordinates also turn \(x\mapsto N/x\) into reflection. However, the transformed functions still contain the \(N\)-dependent oscillation and localization. A compact contour formula is not itself a certificate of polynomial-time evaluation.

## 9. Computational conclusion

This Fourier route provides:

1. An exact global expansion with normalized nonnegative coefficients.
2. A rigorous coefficient-tail certificate and an explicit cutoff.
3. Exact constants for propagation into a normalized-moment error budget.
4. A representation-specific obstruction to uniform approximation by a small number of original product modes.
5. Hyperbolic coordinates and symmetry that clarify the retained kernels.

It supplies a mathematically certified finite approximation scheme. At the concentration parameter used here, directly listing its modes has exponential size in the input bit length. Establishing an efficient evaluator would require a further result that controls collective summation, exploits a different representation, or approximates the normalized moment with a rigorously smaller workload. No such further result is proved in this report.

## Primary sources

- NIST Digital Library of Mathematical Functions, Section 10.35, generating functions and Jacobi–Anger expansions: https://dlmf.nist.gov/10.35
- DLMF 10.35.1, modified Bessel generating function: https://dlmf.nist.gov/10.35.E1
- DLMF 10.35.2, expansion of \(e^{z\cos\theta}\): https://dlmf.nist.gov/10.35.E2
- NIST Digital Library of Mathematical Functions, Section 10.32, integral representations: https://dlmf.nist.gov/10.32
- DLMF 10.32.1, integral for \(I_0\): https://dlmf.nist.gov/10.32.E1
- DLMF 10.32.3, integer-order integral for \(I_n\): https://dlmf.nist.gov/10.32.E3
- DLMF 10.32.10, integral for \(K_\nu\): https://dlmf.nist.gov/10.32.E10

The truncation, quotient-error, and representation-specific lower bounds are derived explicitly above from those identities and the stated input bound on \(Z\).
