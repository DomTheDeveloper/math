# Independent review of the symmetry-based first-moment improvement

**Dom the Developer — December 8, 2026**

This review independently derives the sharper bound communicated by the global
bounds reviewer, using the published revision-2 hypotheses and lemmas. It is a
written mathematical review with exact checks of the rational constants, not
proof-assistant verification. No numerical integral or modulus is evaluated.

Let gamma(s) be the signed arclength parametrization from (q,p), with
H(s)=gamma_1(s)+gamma_2(s), r=sqrt(N), S=p+q, M=sqrt(pi B),
and a=pi^2-34/16>307/40. The original proof ensures the entire symmetric arc
[-1/4,1/4] is inside the integration domain. Its curvature bound gives

\[
|H''(s)|\le\|(1,1)\|\|\gamma''(s)\|
\le\sqrt2\frac1{\sqrt{2N}}=\frac1r.
\]

Consequently

\[
H(s)-S=H'(0)s+R_H(s),\qquad
|H'(0)|\le\frac1{\sqrt5},\qquad |R_H(s)|\le\frac{s^2}{2r}.
\]

Put G(s)=exp(-pi^2 B s^2). The original quartic energy estimate gives

\[
0\le e^{-BE(s)}-G(s)\le34B s^4 e^{-aBs^2}.
\]

The integral of H'(0)s G(s) over the symmetric local arc is exactly zero.
Subtracting that zero and applying the two remainder bounds yields

\[
\begin{aligned}
\left|M\int_{-1/4}^{1/4}(H-S)e^{-BE}\,ds\right|
&\le \frac{34BM}{\sqrt5}\int_{\mathbb R}|s|^5e^{-aBs^2}\,ds
+\frac{M}{2r}\int_{\mathbb R}s^2e^{-aBs^2}\,ds\\
&=\frac{68\sqrt\pi}{\sqrt5 a^3 B^{3/2}}
+\frac{\pi}{4r a^{3/2}B}.
\end{aligned}
\]

Both Gaussian moment factors are correct: the fifth absolute moment is
2/(aB)^3 and the second moment is sqrt(pi)/(2(aB)^(3/2)).

To bound the sum by 1/(20rB), use

\[
\pi<22/7,\quad \sqrt\pi<9/5,\quad \sqrt5>11/5,
\quad a>307/40,\quad \sqrt a>11/4,\quad r/\sqrt B<1/10.
\]

The resulting rational majorant of its coefficient is

\[
\frac{22/7}{4(307/40)(11/4)}
+\frac{68(9/5)}{(11/5)(307/40)^3}\frac1{10}
=\frac{110356720}{2227952111}<\frac1{20}.
\]

The exact margin is 20817711/44559042220. All substitutions have the correct
direction and preserve strictness.

The original outer-arc contribution and normalizer bias jointly contribute
at most 251(c-2)r/(500B). Since N>=15 and c-2<1/8,

\[
|S_0-S|<\frac rB\left(\frac1{20N}+\frac{251(c-2)}{500}\right)
<\frac rB\left(\frac1{300}+\frac{251}{4000}\right)
=\frac{793r}{12000B}<\frac r{15B}.
\]

The final rational margin is 1/15-793/12000=7/12000>0. The first comparison is
strict from the local bound even when N=15.

The already proved projection and quadratic derivative estimate then gives

\[
\boxed{|Q_*-Q|<\frac{c-1}{150(b+2)}<\frac3{400(b+2)}.}
\]

For b=2048 the rational upper bound is 3/820000. The same hypotheses as the
published corollary remain necessary. This change proves stronger analytical
accuracy for the same exact expression. It does not reduce the global cost of
evaluating the integral or establish factor recovery.

**Review result:** no mathematical mismatch found in the communicated proof.
The cancellation is valid because the local arc is genuinely symmetric in
arclength; it would not be justified by an arbitrary symmetric x-panel.
