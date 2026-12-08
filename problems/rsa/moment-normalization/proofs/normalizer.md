# A uniform normalizer bound for the balanced hyperbola moment

**Dom the Developer — December 8, 2026**

**Status:** Explicit mathematical proof, with a new single-integral consequence
for the existing construction. This note supplies no efficient evaluator for
the remaining integral, no large-modulus experiment, and no claim of priority
over the numerical-analysis literature.

## 1. Main result

Assume

\[
N=pq,\qquad p>q\ge3\text{ distinct odd primes},\qquad p<2q.
\]

Write

\[
r=\sqrt N,\quad b=\operatorname{bitlength}(N),\quad
B=20N(b+2),\quad c=3/\sqrt2,
\]

and define on \(I=[r/\sqrt2,r]\)

\[
E(x)=\sin^2(\pi x)+\sin^2(\pi N/x),\quad
w(x)=\sqrt{1+(N/x^2)^2},\quad H(x)=x+N/x.
\]

Let

\[
Z_B=\int_I w(x)e^{-BE(x)}\,dx,
\qquad D_N=\sqrt{\pi B}\,Z_B.
\]

**Uniform finite normalizer theorem.** Under these assumptions,

\[
\boxed{
1-\frac1{1000B}<D_N<1+\frac{501}{1000B}.
}
\]

In particular,

\[
\boxed{
\left|\sqrt{\pi B}\,Z_B-1\right|<\frac{501}{1000B}<\frac1B.
}
\]

Thus the factor-independent expression \(1/\sqrt{\pi B}\) is a relative
\(O(1/B)\) approximation to the entire normalizer, with an explicit uniform
constant. The factors are used in the proof to establish the unique interior
zero, but their values do not occur in the resulting enclosure.

The balanced, distinct-semiprime promise is essential to this theorem as
stated. Multiple integer intersections would contribute multiple local peaks;
a zero at an endpoint would have a different leading normalization.

## 2. A single centered integral retains and strengthens the distance guarantee

Define the positive centered integral

\[
Y_B=\int_I (H(x)-2r)w(x)e^{-BE(x)}\,dx
\]

and the new sum estimate

\[
\boxed{S_0(N)=2r+\sqrt{\pi B}\,Y_B.}
\]

This formula contains one global integral and no integral in a denominator.
Every quantity in it depends only on \(N\).

The existing finite concentration theorem gives

\[
\mu_B=2r+Y_B/Z_B,\qquad |\mu_B-(p+q)|\le1/8,
\qquad 0\le\mu_B-2r\le(c-2)r.
\]

Since

\[
S_0=2r+D_N(\mu_B-2r),
\]

the normalizer theorem implies

\[
\boxed{
|S_0-(p+q)|
\le\frac18+
\frac{501(c-2)r}{1000B}
<\frac18+\frac1{5000}.
}
\]

For the final simple inequality, use \(c-2<1/8\), \(r>3\),
\(b+2\ge6\), and \(r/B=1/[20r(b+2)]<1/360\). The extra term is below
\(501/2880000<1/5000\).

Let \(\Pi_N(t)=\min\{cr,\max\{2r,t\}\}\) project onto the known sum range,
and put

\[
S_*(N)=\Pi_N(S_0(N)),\qquad
Q_*(N)=S_*(N)(S_*(N)-2r).
\]

Projection cannot increase distance to the true sum, which belongs to the
projection interval. The derivative of \(s(s-2r)\) is at most
\(2(c-1)r\) there. Therefore

\[
\boxed{
|Q_*(N)-Q|
<\left(\frac14+\frac1{2500}\right)(c-1)\sqrt N
<0.281\sqrt N,
}
\]

where \(Q=(p-r)^2+(q-r)^2\). For the last decimal bound, use
\(c-1<561/500\):

\[
\frac{313}{1250}\frac{561}{500}
=\frac{175593}{625000}<\frac{281}{1000}.
\]

This preserves the earlier \(0.281\sqrt N\) analytic distance guarantee while
eliminating numerical integration of the normalizer. It does not eliminate the
global evaluation problem in \(Y_B\).

In fact, a first-moment estimate using the same Gaussian comparison proves the
stronger bounds

\[
\boxed{|S_0-(p+q)|<\frac1{8\sqrt B}}
\]

and

\[
\boxed{
|Q_*(N)-Q|<
\frac{c-1}{4\sqrt{20(b+2)}}<\frac1{32}.
}
\]

Section 10 proves these directly, without invoking the older \(1/8\)
concentration theorem. They are analytical accuracy bounds for the exact
single-integral formula, not runtime guarantees for evaluating it.

### Numerical error budget

If a validated evaluation additionally encloses \(S_0\) to absolute error at
most \(1/16\), including the square-root and multiplication arithmetic, then
its total distance from the true integer sum is less than

\[
\frac18+\frac1{5000}+\frac1{16}
=\frac3{16}+\frac1{5000}<\frac14.
\]

With exact scalar arithmetic, it is sufficient to evaluate \(Y_B\) with
absolute error at most

\[
\frac1{16\sqrt{\pi B}}.
\]

An actual numerical implementation must also enclose errors in \(r\),
\(\sqrt{\pi B}\), and the final multiplication. The tolerances and the
explicit normalizer interval require only a polynomial number of bits in
\(b\), but this statement is not a bound on the work needed to integrate
\(Y_B\).

For a certified positive numerator interval, the asymmetric enclosure for
\(D_N\) can alternatively be propagated directly instead of using the
point estimate \(D_N\approx1\).

## 3. A more general inequality with explicit tails

The local comparison below proves the following statement for any positive
inverse temperature \(\beta\), under the same promise on \(N\):

\[
\boxed{
1-G(\beta)
\le\sqrt{\pi\beta}\,Z_\beta
\le1+\frac1{2\beta}+T(N,\beta),
}
\]

where

\[
G(\beta)=\frac4{\pi^{3/2}\sqrt\beta}
\exp\left(-\frac{\pi^2\beta}{16}\right),
\]

\[
T(N,\beta)=r\sqrt{\pi\beta}
\exp\left(-\frac{3\beta}{4N}\right).
\]

The first tail accounts for extending a local Gaussian integral to the full
real line. The second bounds the entire part of the hyperbola arc outside a
fixed arclength neighborhood of the true zero. Both include the moving
integration endpoints and all false wells.

## 4. The true zero has uniform endpoint clearance

Let \(s\) be signed arclength on the hyperbola \(\gamma(x)=(x,N/x)\), measured
from \(\gamma(q)=(q,p)\). Since \(2q-p\ge1\),

\[
q-r/\sqrt2
=\frac{q(2q-p)}{2(q+r/\sqrt2)}>\frac14.
\]

Because distinct odd primes differ by at least two,

\[
r-q>\frac12.
\]

Arclength is at least horizontal displacement, so the interval
\([-1/4,1/4]\) of signed arclength lies inside the integration arc. This
clearance is uniform over all promised inputs.

Zero energy requires both coordinates to be integers. The only integer point
on the specified arc is \((q,p)\), by the semiprime and balance assumptions.

## 5. Uniform curvature gives a fourth-order chord bound

The curvature of \(xy=N\) is

\[
\kappa(x)=\frac{2N}{(x^2+(N/x)^2)^{3/2}}
\le\frac1{\sqrt{2N}}.
\]

Write \(K=1/\sqrt{2N}\), let \(\tau(s)\) be the unit tangent, and let
\(\rho(s)=\|\gamma(s)-\gamma(0)\|\) be the chord length. The curvature bound
gives

\[
\|\tau(u)-\tau(v)\|\le K|u-v|,
\qquad
\langle\tau(u),\tau(v)\rangle
\ge1-\frac{K^2}{2}(u-v)^2.
\]

Integrating twice along the arc proves

\[
\boxed{
s^2-\frac{K^2s^4}{12}\le\rho(s)^2\le s^2.
}
\]

For negative \(s\), apply the same argument with the orientation reversed.
The coefficient follows from
\(\int_0^{|s|}\int_0^{|s|}(u-v)^2\,du\,dv=|s|^4/6\).

## 6. Uniform local energy comparison

For every real \(t\),

\[
t^2-t^4/3\le\sin^2t\le t^2.
\]

For the lower bound, use
\(\cos u\le1-u^2/2+u^4/24\). One elementary proof is that the fourth
derivative of the difference between the right side and \(\cos u\) is
\(1-\cos u\ge0\), while its first four initial data vanish at zero; the
functions are even.

Both coordinates of \(\gamma(0)\) are integers, so apply this inequality to
the two coordinate displacements. Their fourth powers sum to at most
\(\rho(s)^4\le s^4\). Combining with the chord bound gives

\[
\pi^2s^2-
\left(\frac{\pi^4}{3}+\frac{\pi^2}{24N}\right)s^4
\le E(s)\le\pi^2s^2.
\]

Since \(N\ge15\), \(\pi^2<10\), and \(\pi^4<100\), the quartic coefficient
is below 34. Hence

\[
\boxed{\pi^2s^2-34s^4\le E(s)\le\pi^2s^2.}
\]

On \(|s|\le1/4\), put

\[
a=\pi^2-34/16>307/40>0.
\]

Here \(\pi^2>49/5\) suffices for the rational lower bound. Thus
\(E(s)\ge as^2\) on the whole local arc.

The elementary bound \(1-e^{-u}\le u\) for \(u\ge0\) now gives

\[
0\le e^{-\beta E(s)}-e^{-\beta\pi^2s^2}
\le34\beta s^4e^{-a\beta s^2}.
\]

Integrating the right side over the real line yields

\[
\int_{-1/4}^{1/4}
\bigl(e^{-\beta E(s)}-e^{-\beta\pi^2s^2}\bigr)\,ds
\le\frac{3\cdot34\sqrt\pi}{4a^{5/2}\beta^{3/2}}.
\]

Multiplication by \(\sqrt{\pi\beta}\) makes this at most

\[
\frac1\beta\frac{3\cdot34\pi}{4a^{5/2}}<\frac1{2\beta}.
\]

The final constant comparison can be checked with rational arithmetic alone
after \(\pi<22/7\) and \(a>307/40\):

\[
4\left(\frac{3\cdot34\cdot22}{4\cdot7}\right)^2
<\left(\frac{307}{40}\right)^5.
\]

The positive difference between the right and left sides is
\(4715351997043/5017600000\).

## 7. The Gaussian endpoint tail

The full Gaussian normalization is

\[
\sqrt{\pi\beta}\int_{\mathbb R}e^{-\pi^2\beta s^2}\,ds=1.
\]

For \(\lambda,h>0\),

\[
\int_{|s|>h}e^{-\lambda s^2}\,ds
\le\frac{e^{-\lambda h^2}}{\lambda h}.
\]

Taking \(h=1/4\) and \(\lambda=\pi^2\beta\) gives exactly the bound
\(G(\beta)\) in Section 3. Since \(E(s)\le\pi^2s^2\), integrating on the
available local arc proves

\[
\sqrt{\pi\beta}Z_\beta\ge1-G(\beta).
\]

## 8. All other wells are included in the outer-tail bound

For nearest integers \(u,v\) to \(x,N/x\), put
\(\eta^2=(x-u)^2+(N/x-v)^2\). Then

\[
E(x)\ge4\eta^2,
\quad
|uv-N|\le\sqrt{x^2+(N/x)^2}\,\eta+\eta^2/2.
\]

Since \(x^2+(N/x)^2\le5N/2\), the condition \(E(x)\le1/N\) implies

\[
|uv-N|\le\sqrt{5/8}+1/(8N)<1.
\]

The product is an integer, so \(uv=N\); on the balanced arc this forces
\((u,v)=(q,p)\). Thus every incorrect rounding cell has \(E(x)>1/N\).

If \(|s|\ge1/4\), the speed bound \(w\le\sqrt5\) gives

\[
|x-q|\ge |s|/\sqrt5\ge1/(4\sqrt5).
\]

In the correct rounding cell this implies \(E(x)\ge4(x-q)^2\ge1/20\).
Combining the correct and incorrect cells,

\[
E(x)\ge\min\{1/N,1/20\}\ge3/(4N)
\qquad(|s|\ge1/4).
\]

The total arclength is below \(r\). Therefore the entire outer contribution
is at most

\[
r e^{-3\beta/(4N)}.
\]

After normalization this is \(T(N,\beta)\). Together with the local comparison
and the Gaussian tail, it proves the master inequality in Section 3.

## 9. Specialization to the exact parameter B

For the specified \(B\), one has \(b\ge4\) and \(B\ge1800\).

First, using \(\pi>3\),

\[
BG(B)<\sqrt B e^{-B/2}\le8/B^{3/2}<1/1000.
\]

The middle inequality follows from \(e^{B/2}\ge B^2/8\), and the final
inequality already holds for \(B>400\).

Second,

\[
BT(N,B)=20\sqrt{20\pi}\,N^2(b+2)^{3/2}e^{-15(b+2)}.
\]

Use \(20\sqrt{20\pi}<2^8\), \(N<2^b\), \(b+2\le2^b\), and \(e>2\):

\[
BT(N,B)
<2^{8+(7/2)b-15(b+2)}
=2^{-22-(23/2)b}
\le2^{-68}<1/1000.
\]

The master inequality consequently gives

\[
1-\frac1{1000B}
<\sqrt{\pi B}Z_B
<1+\frac1{2B}+\frac1{1000B}
=1+\frac{501}{1000B}.
\]

This proves the main theorem with no asymptotic remainder whose constant
depends on the unknown factors.

## 10. A stronger first-moment bound

On the balanced arc, put \(u=N/x^2\in[1,2]\). The derivative of \(H\) with
respect to signed arclength is

\[
\left|\frac{dH}{ds}\right|
=\frac{u-1}{\sqrt{1+u^2}}\le\frac1{\sqrt5}.
\]

The ratio is increasing in \(u\), because its derivative is
\((1+u)/(1+u^2)^{3/2}>0\). Consequently,

\[
|H(s)-S|\le |s|/\sqrt5,\qquad S=p+q.
\]

Write \(M=\sqrt{\pi B}\). The exact error identity for the centered
single-integral estimate is

\[
S_0-S
=M\int_I(H-S)e^{-BE}\,ds+(S-2r)(D_N-1).
\]

On the local arc \(|s|\le1/4\), the absolute value of the first integral is
bounded using \(E(s)\ge as^2\):

\[
\frac{M}{\sqrt5}\int_{\mathbb R}|s|e^{-aBs^2}\,ds
=\frac{\sqrt\pi}{\sqrt5\,a\sqrt B}
<\frac1{9\sqrt B}.
\]

The last constant comparison follows by squaring and using

\[
81(22/7)<5(307/40)^2.
\]

On the outer arc, \(|H-S|\le(c-2)r\). Its normalized mass is less than
\(1/(1000B)\), by Section 9. The normalizer error contributes at most
\(501(c-2)r/(1000B)\). Combining these terms gives

\[
|S_0-S|
<\frac1{9\sqrt B}+\frac{251(c-2)r}{500B}.
\]

Because \(c-2<1/8\) and

\[
\frac r{\sqrt B}=\frac1{\sqrt{20(b+2)}}<\frac1{10},
\]

we obtain

\[
|S_0-S|
<\frac1{\sqrt B}\left(\frac19+\frac{251}{40000}\right)
<\frac1{8\sqrt B}.
\]

The final rational inequality is strict: the difference between \(1/8\) and
the parenthesized expression is \(2741/360000\).

Projection onto \([2r,cr]\) cannot increase the sum error. Applying the
derivative bound for \(s(s-2r)\) therefore yields

\[
|Q_*-Q|
<\frac{(c-1)r}{4\sqrt B}
=\frac{c-1}{4\sqrt{20(b+2)}}.
\]

For a simple uniform rational bound, \(c-1<9/8\) and
\(\sqrt{20(b+2)}>10\), so this is less than \(9/320<1/32\).

This stronger statement makes the remaining numerical precision requirement
transparent. For example, a computed value of \(S_0\) with certified error
at most \(1/(128r)\), followed by exact projection and exact evaluation of
the quadratic, gives a distance estimate with error below

\[
\frac1{32}+\frac{c-1}{64}=\frac{c+1}{64}<\frac1{16}.
\]

Actual projection, square roots and quadratic arithmetic must also be
enclosed; the displayed bounds leave a positive margin for that rounding.
With exact scalar arithmetic, the stated sum-evaluation tolerance asks for
absolute error at most \(1/(128r\sqrt{\pi B})\) in \(Y_B\). Its reciprocal
has \(O(b)\) logarithmic size. This controls precision but does not supply
an integration-time bound.

## 11. An independent weaker bound using the rounding cell

The preceding stronger result can be checked against a separate route that
does not use the curvature comparison. Let \(C\) be the correct rounding cell.
On \(C\), \(E(x)\ge4(x-q)^2\), \(w\le\sqrt5\), and
\(|H(x)-S|\le|x-q|\). Thus

\[
\int_C|H-S|w e^{-BE}\,dx
\le\sqrt5\int_{\mathbb R}|t|e^{-4Bt^2}\,dt
=\frac{\sqrt5}{4B}.
\]

Outside \(C\), the energy exceeds \(1/N\), the arc length is at most \(r\),
and \(|H-S|<r\). Dividing by the established lower bound
\(Z_B\ge2/(\pi e\sqrt B)\) gives

\[
|\mu_B-S|
\le\frac{\pi e\sqrt5}{8\sqrt B}
+\frac{\pi eN\sqrt B}{2}e^{-B/N}.
\]

Consequently the exact normalized-moment distance estimator obeys

\[
|\mu_B(\mu_B-2r)-Q|
\le\frac{\pi e(c-1)}{8\sqrt{b+2}}
+\pi e(c-1)\sqrt{20}\,N^2\sqrt{b+2}\,e^{-20(b+2)}.
\]

Using \(\pi<22/7\), \(e<87/32\), and \(\sqrt2>140/99\) gives
\(\pi e(c-1)/8<6/5\). For \(b\ge4\), the tail is below \(2^{-101}\).
For example its constant is below \(2^7\), and \(N<2^b\),
\(\sqrt{b+2}\le2^{b/2}\), \(e>2\) bound it by
\(2^{-33-(35/2)b}\le2^{-103}\).

Since \((4899/10000)^2>6/25\),

\[
\frac6{5\sqrt6}+2^{-101}
<\frac{4899}{10000}+\frac1{10000}=0.49.
\]

Thus this independent route proves an absolute error below \(0.49\) for the
original ratio formula. Replacing the ratio by the centered single-integral
formula adds at most

\[
\frac{1.002(c-1)(c-2)}{20(b+2)}<0.01
\]

to the distance error after projection, giving an independent bound below
\(0.5\). Section 10 proves the stronger \(1/32\) bound.

## 12. Relation to asymptotic analysis and remaining work

The leading term \(1/\sqrt{\pi B}\) is consistent with classical Laplace
asymptotics and the universal arclength Hessian \(E''(0)=2\pi^2\). The NIST
Digital Library of Mathematical Functions, Section 2.3(iii), is a primary
reference for Laplace's method:

https://dlmf.nist.gov/2.3#iii

The explicit bounds in this note are proved directly above. The cited
asymptotic method is background, not a substitute for the uniform finite
tail and endpoint analysis. No claim of novelty relative to all literature
is made.

The earlier factor-dependent correction coefficient in
\(\sqrt{\pi B}Z_B=1+c_N/B+O_N(B^{-2})\) is compatible with this result. The
new enclosure has uncertainty of order \(1/B\); it does not determine that
coefficient to vanishing error and does not extract its factor information.

The denominator subproblem has a certified factor-independent approximation
at the precision needed here. The remaining centered integral still ranges
over the full oscillatory hyperbola arc. None of the proof locates its dominant
point or supplies a polynomial-time evaluator for it.

## Paths forward

1. Use the explicit normalizer enclosure in a bounded interval implementation
   of the single centered integral, with root and multiplication rounding
   included in the final sum or distance interval.
2. Preserve the distinction between this theorem's uniform analytical bound
   and any future finite numerical experiment. The proof above performs no
   factor search or large-modulus recovery.
3. Prove a smaller global evaluation cost for the centered integral;
   eliminating one integral alone does not change the established exponential
   candidate-enumeration scale.
