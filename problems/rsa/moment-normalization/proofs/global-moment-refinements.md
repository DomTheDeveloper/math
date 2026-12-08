# Signed cancellation and energy-coordinate normalization

Dom the Developer — December 8, 2026

## Scope

This note derives two mathematical refinements of the published hyperbola moment. The first strengthens the accuracy bound of the unchanged formula. The second changes its weight. Neither supplies an efficient integral evaluator, a procedure for locating the contributing well, or a cryptographic-size computation. No large modulus is constructed or tested. No novelty or priority claim is made.

The statements invoke the finite geometric and tail lemmas in:
https://domthedeveloper.com/math/problems/rsa/moment-normalization/

## 1. Assumptions and inherited lemmas

Let \(N=pq\), with distinct odd primes \(p>q\ge3\) and \(p<2q\). Put
\[
r=\sqrt N,\quad S=p+q,\quad b=\operatorname{bitlength}(N),\quad
B=20N(b+2),\quad c=3/\sqrt2,\quad I=[r/\sqrt2,r].
\]
Then \(N\ge15,\ b\ge4,\ B\ge1800,\ r/\sqrt B<1/10,\ N/B\le1/120\).

Define
\[
E(x)=\sin^2(\pi x)+\sin^2(\pi N/x),\quad
w(x)=\sqrt{1+(N/x^2)^2},\quad H(x)=x+N/x.
\]
Signed arclength \(s\) from \((q,p)\), increasing with \(x\), satisfies \(ds=w\,dx\). The arc contains \([-h,h]\), \(h=1/4\), and its total length is less than \(r\). The inherited bounds are
\[
2r\le H\le cr,\quad |H'(s)|\le1/\sqrt5,\quad
\|\gamma''(s)\|\le1/(\sqrt2 r).
\]
With \(a=\pi^2-34/16>307/40\), on \(|s|\le h\),
\[
\pi^2s^2-34s^4\le E(s)\le\pi^2s^2,\qquad E(s)\ge as^2.
\]
For \(f=e^{-BE}\) and \(g=e^{-B\pi^2s^2}\), this implies
\[
0\le f-g\le34Bs^4e^{-aBs^2}.
\]
Outside that local arc, \(E\ge3/(4N)\). Set
\[
T=r\sqrt{\pi B}e^{-3B/(4N)}.
\]
The published tail calculation gives
\[
BT<2^{-22-(23/2)b}<1/1000.
\]
For \(Z_B=\int_I we^{-BE}\,dx\), \(D=\sqrt{\pi B}Z_B\), the normalizer theorem gives
\[
|D-1|<501/(1000B).
\]
The unknown factor point is used only in the proof, not in either defining integral.

## 2. A sharper bound for the unchanged formula

Keep
\[
Y_B=\int_I(H-2r)we^{-BE}\,dx,\qquad
S_0=2r+\sqrt{\pi B}Y_B.
\]
Let \(\Pi_N\) be projection onto \([2r,cr]\), \(S_*=\Pi_N(S_0)\), and \(Q_*=S_*(S_*-2r)\). The target is \(Q=(p-r)^2+(q-r)^2\).

### Theorem A

\[
\boxed{|S_0-S|<r/(15B)}
\]
and
\[
\boxed{|Q_*-Q|<(c-1)/(150(b+2))<3/(400(b+2)).}
\]
For a 2048-bit product of distinct 1024-bit primes, this gives
\[
\boxed{|Q_*-Q|<3/820000<0.000003659.}
\]
It applies to the unchanged exact estimator; it is not a numerical evaluation.

### Proof

Since \(H(s)=\langle(1,1),\gamma(s)\rangle\), curvature gives \(|H''|\le1/r\). Taylor's theorem yields
\[
H(s)-S=h_1s+R(s),\quad |h_1|\le1/\sqrt5,\quad |R(s)|\le s^2/(2r).
\]
The local interval is symmetric, so \(\int_{-h}^h s g(s)\,ds=0\). Subtract this zero before taking absolute values. For \(M=\sqrt{\pi B}\),
\[
\begin{aligned}
\left|M\int_{-h}^h(H-S)f\,ds\right|
&\le \frac{M}{2r}\int_{\mathbb R}s^2e^{-aBs^2}\,ds
+\frac{34BM}{\sqrt5}\int_{\mathbb R}|s|^5e^{-aBs^2}\,ds\\
&=\frac{\pi}{4a^{3/2}rB}+
\frac{68\sqrt\pi}{\sqrt5\,a^3B^{3/2}}.
\end{aligned}
\]
The Gaussian moments are \(\int_{\mathbb R}s^2e^{-\lambda s^2}ds=\sqrt\pi/(2\lambda^{3/2})\) and \(\int_{\mathbb R}|s|^5e^{-\lambda s^2}ds=2/\lambda^3\).

The exact rational comparisons
\[
400(22/7)^2<9(307/40)^3,\qquad
544^2(22/7)<5(307/40)^6
\]
imply
\[
\pi/(4a^{3/2})<3/80,\qquad
68\sqrt\pi/(\sqrt5a^3)<1/8.
\]
Using \(r/\sqrt B<1/10\), the local normalized moment is therefore below \(1/(20rB)\).

The exact error identity is
\[
S_0-S=M\int_I(H-S)e^{-BE}\,ds+(S-2r)(D-1).
\]
The outer normalized mass is below \(1/(1000B)\). Since \(|H-S|\) and \(S-2r\) are at most \((c-2)r\), the tail and normalizer terms together are below \(251(c-2)r/(500B)\). Thus
\[
\begin{aligned}
|S_0-S|
&<\frac rB\left(\frac1{20N}+\frac{251(c-2)}{500}\right)\\
&<\frac rB\left(\frac1{300}+\frac{251}{4000}\right)
=\frac{793r}{12000B}<\frac r{15B}.
\end{aligned}
\]
Here \(N\ge15\), \(c-2<1/8\), and \(1/15-793/12000=7/12000>0\).

Projection cannot increase sum error. On the projected range, the derivative of \(t(t-2r)\) is at most \(2(c-1)r\). Therefore
\[
|Q_*-Q|<2(c-1)N/(15B)
=(c-1)/(150(b+2))<3/(400(b+2)).
\]
This proves Theorem A.

## 3. Energy-coordinate Jacobian weight

For \(E(x)>0\), define
\[
J_N(x)=|E'(x)|/(2\sqrt{E(x)}).
\]
Assign zero at the isolated zero of \(E\); changing a value at one point does not affect any integral. Equivalently, \(J_N=|(\sqrt E)'|\) almost everywhere. This is an N-only definition. It supplies no procedure for finding a zero or inverting an energy level.

For \(u=N/x^2\),
\[
E'=2\pi[\sin(\pi x)\cos(\pi x)-u\sin(\pi N/x)\cos(\pi N/x)].
\]
Cauchy--Schwarz proves
\[
|E'|\le2\pi\sqrt E\sqrt{\cos^2(\pi x)+u^2\cos^2(\pi N/x)}
\le2\pi w\sqrt E,
\]
and hence \(0\le J_N\le\pi w\) almost everywhere.

Set
\[
\widetilde Z_B=\int_I J_Ne^{-BE}dx,\quad
\widetilde Y_B=\int_I(H-2r)J_Ne^{-BE}dx,\quad
\widetilde M=\sqrt{B/\pi},
\]
\[
\widetilde D=\widetilde M\widetilde Z_B,\qquad
\widetilde S_0=2r+\widetilde M\widetilde Y_B.
\]

### Local monotonicity

On \(0<|s|\le1/4\), each coordinate displacement from the integer point has magnitude at most \(1/4\). The horizontal coordinate increases with \(s\), and the vertical coordinate decreases. Because \(\sin(2\pi z)\) has the sign of \(z\) on this range, the derivative of each squared-sine term is strictly positive for \(s>0\) and strictly negative for \(s<0\). Thus \(E'(s)\) has the sign of \(s\).

Put \(t_0=\sqrt a/4\). Since \(E(\pm h)\ge a/16\), there are two local branches with \(t=\sqrt E\) ranging from zero to \(t_0\). Their union is the core. On each branch \(J_Ndx=|dt|\), so its normalized mass is exactly
\[
2\sqrt{B/\pi}\int_0^{t_0}e^{-Bt^2}\,dt.
\]
These local inverse branches are proof devices, not an algorithm that finds the core.

Every point outside the core has \(E\ge3/(4N)\). Outside the original local arc this is inherited; on its two remaining pieces \(E\ge a/16>3/(4N)\).

### Theorem B

Let
\[
G_J=\frac4{\sqrt{\pi aB}}e^{-aB/16}.
\]
Then
\[
\boxed{1-G_J\le\widetilde D\le1+T,\qquad
|\widetilde D-1|<1/(1000NB).}
\]

### Proof

The missing normalized Gaussian mass beyond \(t_0\) is at most \(G_J\). Since \(J_N\le\pi w\) and the arc length is below \(r\), the outside-core normalized mass is at most \(T\). This gives the enclosure.

For the simplification,
\[
NBT<N\,2^{-22-(23/2)b}<2^{-22-(21/2)b}\le2^{-64}<1/1000.
\]
Also \(a>7\), \(\pi>3\), and \(a/16>1/3\) imply
\[
G_J<B^{-1/2}e^{-B/3}.
\]
Using \(N\le B/120\) and \(e^{B/3}\ge B^3/162\),
\[
NBG_J<
\frac{B^{3/2}}{120}e^{-B/3}
\le\frac{27}{20B^{3/2}}
<\frac{27}{20B}
\le\frac3{4000}<1/1000.
\]
The enclosure gives \(|\widetilde D-1|\le\max\{G_J,T\}<1/(1000NB)\).

## 4. Pairing the energy-coordinate branches

Let \(v_+(t),v_-(t)\) be the positive and negative arclength magnitudes on the core at level \(t\). Both satisfy
\[
t/\pi\le v_\pm(t)\le t/\sqrt a.
\]
The quartic estimate gives
\[
0\le v_\pm-\frac t\pi
=\frac{\pi^2v_\pm^2-t^2}{\pi(\pi v_\pm+t)}
\le\frac{34v_\pm^3}{\pi^2}
\le\frac{34t^3}{\pi^2a^{3/2}}.
\]
Both magnitudes belong to an interval of that same length, so
\[
|v_+(t)-v_-(t)|\le Ct^3,\qquad C=34/(\pi^2a^{3/2}).
\]
Taylor's theorem for \(H\) consequently gives
\[
|H(v_+(t))+H(-v_-(t))-2S|
\le(C/\sqrt5)t^3+t^2/(ra).
\]
This does not assume perfect symmetry of the curve or of its energy.

### Theorem C

Let \(\widetilde S_*=\Pi_N(\widetilde S_0)\) and \(\widetilde Q_*=\widetilde S_*(\widetilde S_*-2r)\). Then
\[
\boxed{|\widetilde S_0-S|<1/(25rB),\qquad
|\widetilde Q_*-Q|<9/(100B).}
\]
For the stated 2048-bit family, the distance error is below \(9/(4100000N)\).

### Proof

Pair the two core branches and extend the positive majorant to all \(t\ge0\):
\[
\begin{aligned}
\left|\widetilde M\int_{\rm core}(H-S)J_Ne^{-BE}dx\right|
&\le\sqrt{B/\pi}\int_0^\infty[(C/\sqrt5)t^3+t^2/(ra)]e^{-Bt^2}dt\\
&=\frac1{4arB}
+\frac{17}{\sqrt5\,\pi^{5/2}a^{3/2}B^{3/2}}.
\end{aligned}
\]
The moments used are \(\int_0^\infty t^3e^{-Bt^2}dt=1/(2B^2)\) and \(\int_0^\infty t^2e^{-Bt^2}dt=\sqrt\pi/(4B^{3/2})\).

The bounds \(a>15/2\) and
\[
680^2<5\cdot3^5(307/40)^3
\]
prove
\[
1/(4a)<1/30,\qquad
17/(\sqrt5\,\pi^{5/2}a^{3/2})<1/40.
\]
The core centered moment is below
\[
\frac1{rB}\left(\frac1{30}+\frac1{400}\right)
=\frac{43}{1200rB}.
\]

The exact error identity is
\[
\widetilde S_0-S=
\widetilde M\int_I(H-S)J_Ne^{-BE}dx+
(S-2r)(\widetilde D-1).
\]
The outer centered moment and normalizer term together are below
\[
(c-2)r(T+\max\{G_J,T\})
<2(c-2)r/(1000NB)<1/(4000rB).
\]
Thus
\[
|\widetilde S_0-S|<
\frac1{rB}\left(\frac{43}{1200}+\frac1{4000}\right)
=\frac{433}{12000rB}<\frac1{25rB}.
\]
The positive margin is \(1/25-433/12000=47/12000\).

Projection and the quadratic derivative bound give
\[
|\widetilde Q_*-Q|<2(c-1)/(25B)<9/(100B).
\]

## 5. Evaluation limits

Theorem A improves the analytical error of the existing expression through signed local cancellation. It may be incorporated into a numerical error budget without redefining the integrand.

Theorems B and C define a different N-only integral. Its local inverse branches are centered at the unknown factor point. Their existence is used to prove the bound; their construction has not been supplied as an efficient procedure.

Globally, the absolute Jacobian counts every monotone energy branch. It does not remove the work of identifying, integrating or certifying those branches. False wells remain. Their combined contribution has an analytical bound, but a general efficient evaluation of the retained moment remains unresolved.

A validated numerical implementation would also need to handle the limiting behavior of \(J_N\) near the zero. Dividing two small interval quantities does not automatically provide a stable or informative enclosure. No implementation of this new weight is claimed.

The fixed exact checker verifies rational constants and coefficient combinations only. The written geometry, Gaussian moments and change-of-variable arguments remain mathematical proof obligations. No formal verification is claimed.

## Paths forward

Independently review the cancellation and paired-branch proofs. Assess whether either refinement can be used by a validated evaluator without prior well localization. Account for domain coverage, branch or block construction, retained quadrature, scalar accuracy and final verification. These accuracy results alone do not bound those costs.
