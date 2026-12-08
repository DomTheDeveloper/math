# Certified evaluation of the balanced moment: analytic audit

Author: Dom the Developer  
Date: December 8, 2026  
Status: Mathematical construction and evaluator specification. The integer-window Taylor evaluator described here has not been implemented or benchmarked. Existing toy interval experiments are separate numerical methods.

## 1. Scope and result

Assume that \(N=pq\ge15\), with distinct odd primes \(q<p<2q\). Write
\[
b=\operatorname{bitlength}(N),\qquad r=\sqrt N,\qquad c=\frac3{\sqrt2},
\qquad I=[r/\sqrt2,r].
\]
The existing balanced-moment theorem concerns
\[
E(x)=\sin^2(\pi x)+\sin^2(\pi N/x),\quad
w(x)=\sqrt{1+N^2/x^4},\quad H(x)=x+N/x,
\]
\[
Z(\beta)=\int_I w(x)e^{-\beta E(x)}\,dx,\qquad
A(\beta)=\int_I H(x)w(x)e^{-\beta E(x)}\,dx,\qquad
\mu(\beta)=A(\beta)/Z(\beta).
\]
It establishes
\[
|\mu(\beta_0)-(p+q)|\le\frac18,\qquad
\beta_0=20N\ln(4N).
\]
This audit supplies:

1. An exact integer choice of inverse temperature that preserves the theorem.
2. A factor-independent way to discard most of the integration domain with a proved error bound.
3. An explicit Taylor panel construction using \(O(\sqrt{N b})\) panels and degree \(O(b)\).
4. Explicit numerator and denominator error budgets sufficient for a certified quotient.
5. A stable coefficient-extraction route and the numerical obligations needed to turn the analytic construction into a bit-complexity theorem.

The construction explicitly enumerates \(O(\sqrt N)\) integer neighborhoods. Its cost is exponential in the input length \(b\). It is not a polynomial-time evaluator, a general factoring lower bound, or a report of recovering a cryptographic modulus.

## 2. An exact integer temperature

Use
\[
\boxed{B=20N(b+2).}
\]
Because \(N<2^b\),
\[
\ln(4N)<(b+2)\ln2<b+2,
\]
so \(B\ge\beta_0\).

The previous concentration proof bounds the mass outside the correct local neighborhood by
\[
P_{\mathrm{out}}(\beta)
\le \frac{\pi e\sqrt{N\beta}}2 e^{-\beta/(5N)}.
\]
The function \(\sqrt\beta e^{-\beta/(5N)}\) decreases for \(\beta>5N/2\). Since \(\beta_0>5N/2\), its bound at \(B\) is no larger than at \(\beta_0\). All local estimates in that proof remain valid. Consequently,
\[
\boxed{|\mu(B)-(p+q)|\le\frac18.}
\]
This change removes a transcendental parameter from the evaluator. The integer \(B\) has \(O(b)\) bits.

The same proof gives the denominator lower bound
\[
\boxed{Z(B)\ge z=\frac2{\pi e\sqrt B}.}
\]
In addition,
\[
2r\le H(x)\le cr,\qquad
\int_I w(x)\,dx\le r/\sqrt2<r.
\]
The lower bound on \(Z\) is conditional on the stated balanced-semiprime promise. The integration and tail estimates below do not require knowing the factors.

## 3. Exact quotient error budgets

Suppose numerical integration supplies \(\widetilde Z,\widetilde A\) with
\[
|\widetilde Z-Z|\le D_Z=\frac{z}{32cr},\qquad
|\widetilde A-A|\le D_A=\frac z{32}.
\]
Since \(\mu=A/Z\le cr\),
\[
\begin{aligned}
\left|\frac{\widetilde A}{\widetilde Z}-\mu\right|
&\le\frac{|\widetilde A-A|+\mu|\widetilde Z-Z|}
{Z-|\widetilde Z-Z|}\\
&\le\frac{z/32+z/32}{z-z/(32cr)}
\le\frac2{31}<\frac18.
\end{aligned}
\]
The last inequality uses \(cr>1\). These budgets include all sources of numerical error, rather than only a quadrature truncation error.

A convenient alternative normalizes the numerator:
\[
C=A/r,\qquad \mu=rC/Z.
\]
If both \(C\) and \(Z\) have absolute error at most
\[
\boxed{D=\frac{z}{128r}=\frac1{64\pi e\,r\sqrt B},}
\]
then, using \(C/Z\le c<3\) and \(r\ge1\),
\[
\left|r\frac{\widetilde C}{\widetilde Z}-\mu\right|
\le\frac{r(1+c)D}{z-D}
<\frac4{127}<\frac1{16}.
\]
Here \(r\) in the displayed ratio is exact. A floating-point output must also include the error in computing and multiplying by \(r\). Alternatively, interval arithmetic can retain an enclosing interval for \(r\) through the final quotient. There is ample margin between \(4/127\) and \(1/16\), but it must be allocated explicitly.

For positive integration intervals \(A\in[A_-,A_+]\) and \(Z\in[Z_-,Z_+]\), with \(Z_->0\), the exact ratio lies in
\[
[A_-/Z_+,\,A_+/Z_-].
\]
This is the preferred final certificate. Positivity and the proved lower bound are essential; apparent convergence of decimal ratios is not a substitute.

## 4. Integer windows and the omitted tail

Let
\[
K_N=\lceil\sqrt N\rceil,\qquad K_B=\lceil\sqrt B\rceil,\qquad
\delta=\frac1{2K_N}.
\]
Retain the disjoint intervals
\[
J_k=I\cap[k-\delta,k+\delta],
\]
for all integers
\[
\lfloor\sqrt{N/2}\rfloor\le k\le K_N,
\]
and discard empty intersections.

These choices use only \(N\). They explicitly enumerate \(O(\sqrt N)\) candidate integer neighborhoods. No assertion that the number of neighborhoods is polynomial in \(b\) is intended.

For real \(x\),
\[
\sin^2(\pi x)\ge4\,\operatorname{dist}(x,\mathbb Z)^2.
\]
Outside the retained windows, therefore,
\[
E(x)\ge4\delta^2=\frac1{K_N^2}.
\]
For \(N\ge15\), \(K_N^2\le2N\). Hence
\[
BE(x)\ge \frac B{K_N^2}\ge10(b+2).
\]
The omitted integrals obey
\[
\boxed{T_Z\le r e^{-10(b+2)},\qquad
T_A\le cN e^{-10(b+2)}.}
\]
Equivalently, \(T_C\le cr e^{-10(b+2)}\).

These bounds are much smaller than the quotient budgets. In particular,
\[
T_Z\le\frac{D_Z}{4},\qquad T_A\le\frac{D_A}{4},
\]
and, for the normalized common budget,
\[
\boxed{T_Z\le D/4,\qquad T_C\le D/4.}
\]

For an elementary verification of the stronger normalized statement, it suffices to show
\[
256\pi ec\,N\sqrt B\,e^{-10(b+2)}\le1.
\]
For \(b\ge4\), use \(N<2^b\), \(b+2\le2^b\), \(\sqrt{20}<5\), \(\pi<4\), \(e<3\), and \(c<3\). The left side is less than
\[
2^{2b+16}\,2^{-10b-20}=2^{-8b-4}<1.
\]

The retained intervals have total length less than two:
\[
\sum_k |J_k|
\le\frac{K_N+1}{K_N}<2.
\]
This bounded total length is useful for summing local error estimates without paying an additional factor of \(\sqrt N\).

## 5. A uniform complex neighborhood

Set the rational radius
\[
\boxed{R=\frac1{64K_B}.}
\]
It satisfies
\[
R\le\frac1{16\pi\sqrt B}.
\]
For a real center \(u\in I\), consider \(|z-u|\le R\). Write \(a=r/\sqrt2\). The radius is smaller than \(a/4\), so
\[
|z|\ge3a/4,\qquad
\frac N{|z|^2}\le\frac{32}{9}<4.
\]
Consequently,
\[
|\operatorname{Im}z|\le R,\qquad
|\operatorname{Im}(N/z)|\le4R.
\]
Also \(|\arg z|\le\arctan(1/3)<\pi/8\), and therefore
\[
\operatorname{Re}(1+N^2/z^4)>1.
\]
The principal square root
\[
w(z)=\sqrt{1+N^2/z^4}
\]
is analytic throughout every such disk, with
\[
|w(z)|<5.
\]
Further,
\[
|H(z)|=|z+N/z|<4r.
\]

For real \(u,v\),
\[
\operatorname{Re}\sin^2(u+iv)\ge-\sinh^2 v.
\]
Since \(\sinh t\le2t\) for the small arguments in question,
\[
\begin{aligned}
|e^{-BE(z)}|
&\le\exp\{B[\sinh^2(\pi R)+\sinh^2(4\pi R)]\}\\
&\le\exp(68\pi^2BR^2)
\le e^{17/64}<e.
\end{aligned}
\]
Thus the two integrands satisfy the uniform analytic bounds
\[
\boxed{|f_Z(z)|\le5e,\qquad |f_A(z)|\le20er,}
\]
where \(f_Z=we^{-BE}\) and \(f_A=Hwe^{-BE}\).
For the normalized numerator \(f_C=f_A/r\), both \(f_Z\) and \(f_C\) are bounded by the same constant
\[
\boxed{M=20e<60.}
\]

These bounds do not use the unknown factors or a location estimate for the true vertex.

## 6. Proved Taylor panel count and truncation error

Partition every retained \(J_k\) into
\[
P_0=\left\lceil\frac{64K_B}{K_N}\right\rceil
\]
equal panels. Every full panel has width \(h\le R\), since \(|J_k|\le1/K_N\).

The total number of panels satisfies
\[
P\le(K_N+1)P_0
\le128K_B+2K_N
\le130K_B.
\]
In particular,
\[
\boxed{P=O(\sqrt B)=O(\sqrt{N b}).}
\]
This is a proved analytic panel count, not a measured implementation runtime.

For a function \(f\) analytic and bounded by \(M_f\) on the disk of radius \(R\) about a panel center, Cauchy's coefficient estimate gives
\[
\left|f(x)-\sum_{j=0}^m a_j(x-u)^j\right|
\le M_f2^{-m},\qquad |x-u|\le R/2.
\]
Because the retained intervals have total length below two, summing the integration errors gives
\[
|\Delta Z_{\mathrm{Taylor}}|\le10e\,2^{-m},\qquad
|\Delta A_{\mathrm{Taylor}}|\le40er\,2^{-m}.
\]
It suffices to take
\[
\boxed{m=\left\lceil\log_2(2560\pi e^2r\sqrt B)\right\rceil.}
\]
Then
\[
|\Delta Z_{\mathrm{Taylor}}|\le D_Z/4,\qquad
|\Delta A_{\mathrm{Taylor}}|\le D_A/4.
\]
The omitted tail has already consumed at most another quarter of each budget. Half of each budget remains available for coefficient computation, endpoint/root evaluation, panel integration arithmetic, accumulation, and final ratio arithmetic.

Here \(r\sqrt B=N\sqrt{20(b+2)}\), so \(m=O(b)\). If a wholly integer parameter selection is preferred, define
\[
\ell=\operatorname{bitlength}(20(b+2)),\qquad
m=17+b+\lceil\ell/2\rceil.
\]
Since \(2560\pi e^2<2^{17}\), this is sufficient.

For a panel of width \(h\), its polynomial integral is
\[
h\sum_{j=0}^{\lfloor m/2\rfloor}
\frac{a_{2j}(h/2)^{2j}}{2j+1}.
\]
Using normalized coefficients \(a_jR^j\) avoids representing large unscaled derivatives. However, merely normalizing coefficients does not by itself prove numerical stability of every recurrence that might compute them.

## 7. Arithmetic status and a stable realization

### 7.1 What is proved without numerical implementation assumptions

The preceding sections establish the integer temperature, omitted-tail error, complex analytic bounds, panel count, polynomial degree, and exact-real quotient budgets. They show that a finite certificate can be built from a specified number of local polynomial integrations.

They do not certify an arbitrary implementation that obtains derivatives through ordinary floating-point automatic differentiation. In particular:

- A small Taylor remainder does not certify the computed Taylor coefficients.
- Cancellation in a recurrence for \(e^{-BE}\) needs a separate forward-error bound.
- Tiny values of \(e^{-BE}\) must be enclosed or discarded with an absolute-error certificate.
- All errors must be propagated through the positive denominator.
- The panel method in this note is not the method used in the separate toy interval experiments.

### 7.2 A coefficient-extraction construction that avoids a derivative recurrence

The following variant provides a direct route to polynomial bit precision per panel. It is a theoretical evaluator specification; no corresponding executable has been checked in this audit.

Use panels of width at most \(R/2\), increasing the per-window subdivision count to
\[
P_1=\left\lceil\frac{128K_B}{K_N}\right\rceil.
\]
There are at most \(258K_B\), or conservatively \(260K_B\), panels.

Work with either \(f_Z\) or \(f_C\), both bounded by \(M=20e\). For a panel center \(u\), expand
\[
f(u+(R/2)t)=\sum_{k\ge0}\gamma_kt^k.
\]
The function is analytic for \(|t|\le2\), so
\[
|\gamma_k|\le M2^{-k}.
\]
On the real panel, \(|t|\le1/2\).

Let
\[
T=2b+24,\qquad J=T+1.
\]
These choices satisfy
\[
2^{-T}\le D/(64M).
\]
For example,
\[
D>\frac1{3840\,2^{3b/2}}>2^{-2b-12},
\]
and \(64M<2^{12}\).

Evaluate the function on the \(J\) points
\[
u+(R/2)\omega_j,\qquad \omega_j=e^{2\pi ij/J},
\]
and form the discrete Fourier coefficients
\[
d_k=\frac1J\sum_{j=0}^{J-1}
f(u+(R/2)\omega_j)\omega_j^{-k},\qquad0\le k\le T.
\]
For exact evaluations and exact arithmetic,
\[
d_k=\gamma_k+\sum_{\ell\ge1}\gamma_{k+\ell J},
\]
and hence
\[
|d_k-\gamma_k|
\le\frac{M\,2^{-k-J}}{1-2^{-J}}.
\]
The aliasing error is therefore explicit, rather than inferred from agreement of two discretizations.

Across all retained panels, Taylor truncation is at most
\[
\frac{2M}{3}4^{-T}\le D/96,
\]
and Fourier aliasing contributes at most
\[
\frac{16M}{3}2^{-J}\le D/24.
\]
If the numerical error of each \(d_k\) is at most \(D/64\), its integrated contribution is at most \(D/16\): on a panel, the polynomial error is bounded by a geometric series with ratio at most \(1/2\), and the total retained length is below two.

Allocate at most \(D/4\) to the remaining panel integration and accumulation arithmetic. Including the omitted-domain error \(D/4\), the sum of these displayed contributions is less than \(D\). Thus the common normalized quotient budget is achievable by this specified approximation plan.

### 7.3 Why only polynomial bit precision should be needed

The following observations remove the main apparent conditioning obstacles. They also state the numerical obligations an implementation must discharge.

First, \(\log(1/D)=O(b)\), \(\log P=O(b)\), and all scalar parameters and loop indices have \(O(b)\) bits. Assigning an absolute error of order \(D/P\) to a panel still asks for only \(O(b)\) fractional bits.

Second, the Fourier coefficient calculation averages bounded function values. Its exact linear map has no exponentially large coefficient norm. Roots of unity and their powers must be enclosed as well as the function values; choosing their errors smaller by a polynomial factor in \(J\) costs only \(O(\log b)\) extra bits.

Third, function evaluation on the inner circle is locally well conditioned as a function of the point. Cauchy's estimate on the outer disk gives a derivative bound of order \(M/R\), and a perturbation of the root-of-unity coordinate changes the physical point by \(R/2\) times that perturbation. The \(1/R\) factor cancels in this composition.

Fourth, direct elementary evaluation also requires only polynomial precision. The real parts of \(z\) and \(N/z\) have \(O(b)\) integer bits, while their imaginary parts are bounded. Their sine and cosine values are bounded by absolute constants. Multiplication of their squared sum by \(B\) asks for \(O(\log B)=O(b)\) guard bits. The exact exponential argument \(h=-BE(z)\) satisfies \(\operatorname{Re}h\le17/64\). On a small certified neighborhood of this argument,
\[
|e^{h+\eta}-e^h|\le e^{17/64+|\eta|}|\eta|.
\]
Thus the exponential itself does not amplify an absolute error in \(h\) by \(e^{B}\).

Fifth, a large negative real part of \(h\) can be handled by a proved absolute cutoff. Once the upper endpoint of its interval is below the logarithm of the allowed error, the exponential can be enclosed by a disk of that radius. An implementation need not write exponentially many leading zero bits. If the cutoff does not apply, the relevant real exponential argument is \(O(b)\). Its imaginary part has \(O(b)\) integer bits and can be reduced modulo \(2\pi\) with a certified remainder.

Sixth, the principal square root in \(w\) is evaluated in the half-plane \(\operatorname{Re}(1+N^2/z^4)>1\), away from both zero and its branch cut. Reciprocals and the division by \(r\) are likewise away from zero. The endpoints and centers are algebraic expressions involving square roots and rational numbers; their interval evaluation requires no unknown factor.

A constructive polynomial-time scalar evaluator can use rational bounds for \(\pi\), argument reduction followed by Taylor bounds for sine and cosine, integer square-root enclosures, and a truncated or range-reduced exponential. Each operation is on a polynomial number of \(O(\operatorname{poly}(b))\)-bit numbers. Exact dyadic accumulation, or directed rounding with the allocated error, then gives a polynomial bit cost per panel.

**Cost statement with its assumptions.** If the indicated elementary-function and arithmetic subroutines return validated enclosures with polynomial bit cost in their requested precision and input length, this construction has
\[
\boxed{O(\sqrt N\,\operatorname{poly}(b))}
\]
bit complexity. The panel count and error allocations are explicit above. The scalar conditioning analysis explains why the requested precision can be polynomial in \(b\), without an \(O(B)\)-bit precision requirement.

This audit does not supply a fully specified machine-arithmetic implementation, an explicit optimal exponent in the polynomial, or measured runtime for this construction. Those must not be presented as completed work. A rigorous implementation must record the elementary-function enclosures, coefficient errors, panel geometry errors, accumulated rounding error, and final quotient enclosure. The separate toy interval computations cannot be used as a benchmark of this unimplemented construction.

The notation \(O(\sqrt N\,\operatorname{poly}(b))\) remains exponential in \(b\). No claim of progress to polynomial-time factor recovery follows from it.

## 8. Exact alternative coordinates

The reciprocal term can be removed from the integration variable. Set
\[
d=N/x-x,\qquad s=\sqrt{4N+d^2}.
\]
Then \(d\in[0,r/\sqrt2]\), \(H=s\), and
\[
E=1-\cos(\pi d)\cos(\pi s).
\]
The arclength element becomes
\[
w(x)|dx|=\sqrt{\frac{2N+d^2}{4N+d^2}}\,dd.
\]
Therefore
\[
Z=\int_0^{r/\sqrt2}
\sqrt{\frac{2N+d^2}{4N+d^2}}\,
e^{-B[1-\cos(\pi d)\cos(\pi\sqrt{4N+d^2})]}\,dd,
\]
\[
A=\int_0^{r/\sqrt2}
\sqrt{4N+d^2}\sqrt{\frac{2N+d^2}{4N+d^2}}\,
e^{-B[1-\cos(\pi d)\cos(\pi\sqrt{4N+d^2})]}\,dd.
\]
These identities are exact. They expose the integer-interference condition and remove the \(N/x\) expression from the phase.

Alternatively, use the sum coordinate \(s\in[2r,cr]\):
\[
Z=\int_{2r}^{cr}
\sqrt{\frac{s^2-2N}{s^2-4N}}\,
e^{-B[1-\cos(\pi s)\cos(\pi\sqrt{s^2-4N})]}\,ds,
\]
and \(A\) is the same integral with an extra factor \(s\). Its endpoint singularity is integrable; the \(d\) coordinate removes it.

Finally, \(d=rv\) puts the interval on the fixed domain \(v\in[0,1/\sqrt2]\). The phases then contain \(r v\) and \(r\sqrt{4+v^2}\). A compact domain has not removed the growing oscillation frequency or certified a cheap evaluator.

## 9. A restricted Fourier representation limitation

This observation concerns one explicit representation class, not every integration algorithm.

Let
\[
f_B(t)=e^{-B\sin^2(\pi t)}
\]
and suppose a trigonometric polynomial
\[
P_K(t)=\sum_{|k|\le K}c_ke^{2\pi ikt}
\]
satisfies \(\|P_K-f_B\|_\infty\le\varepsilon\). Since
\[
\int_0^1f_B(t)\,dt
\le\int_{-\infty}^{\infty}e^{-4Bt^2}\,dt
=\frac{\sqrt\pi}{2\sqrt B},
\]
every coefficient obeys
\[
|c_k|\le\int_0^1|P_K(t)|\,dt
\le\frac{\sqrt\pi}{2\sqrt B}+\varepsilon.
\]
At the origin, \(|P_K(0)|\ge1-\varepsilon\). Consequently,
\[
\boxed{
2K+1\ge
\frac{1-\varepsilon}
{\sqrt\pi/(2\sqrt B)+\varepsilon}.}
\]
For \(\varepsilon\le B^{-1/2}\) and \(B\ge4\), this implies \(K=\Omega(\sqrt B)\).

Such small uniform errors arise naturally in a factorwise Fourier approximation of the integrand. If each factor \(f_B\) has uniform error \(\varepsilon\le1\), the product error is at most \(3\varepsilon\). The induced errors in \(Z\) and \(C=A/r\) are at most \(3\varepsilon r\) and \(3c\varepsilon r\). The common budget \(D\) is therefore met by the sufficient condition
\[
\varepsilon\le\frac{D}{3cr}
=\frac1{192\pi ec\,N\sqrt B}.
\]
At this accuracy, an explicitly stored uniform trigonometric approximation cannot have only polynomially many frequencies in \(b\).

A naive double expansion of the two factors has quadratically many pairs of frequencies. This does not prove that every structured evaluation must enumerate those pairs. Nor does the displayed lower bound apply to a global moment evaluator that uses a different representation, cancellation, arithmetic structure, or a different certificate.

## 10. Concrete next computation

The next implementation task is a small certified demonstration of the integer-window method, starting with a predeclared toy input such as \(N=15\), and then \(35\) or \(143\). These are known-factor fixtures, not challenge targets.

For each fixture, record:

1. The exact integer \(B\), window endpoints, number of enumerated integers, retained windows, panels, Taylor degree, and coefficient extraction size.
2. The omitted-tail certificate, Taylor remainder, Fourier aliasing error if that coefficient method is used, numerical coefficient error, geometry error, and accumulation error.
3. Positive intervals for \(Z\) and \(A\), or for \(Z\) and \(C\).
4. The resulting quotient interval, using interval arithmetic through the division and through any occurrence of \(r\).
5. The difference between the observed error and its proved upper bound.

Known factors should be used only for the audit comparison, never for selecting windows or panel locations in this evaluator. The method must be labeled separately from existing toy quadrature experiments, so successful results from one implementation are not attributed to another.

## Paths forward

The remaining research target is a globally certified evaluator whose cost is polynomial in \(b\), or a sharply stated additional promise under which such an evaluator can be proved efficient. The construction here gives a finite, factor-independent certificate and an explicit exponential-work upper bound. A useful next result must reduce that work while retaining the denominator, tail, and arithmetic certificates; concentration alone does not provide the reduction.
