# Angles, Reflections, and Certified Precision

**Dom the Developer** · December 6, 2026

## 1. Domain, coordinates, and the chosen metric

Let \(N=pq\), where \(p>q\ge3\) are distinct odd primes. Put

\[
b=\pi(q)-1,\qquad h=N-2p=p(q-2),\qquad H=\sqrt{b^2+h^2}.
\]

Here \(b\) is the horizontal base, \(h\) the vertical height, and \(H\) the straight hypotenuse of the selected left-cavity triangle. This deliberately differs from the earlier convention that used a different letter for the horizontal leg. After translating coordinates, its vertices may be written

\[
A=(0,0),\qquad L=(0,-h),\qquad V=(b,0).
\]

The right angle is at \(A\). All lengths and angles use the numerical coordinate metric \(dx^2+dy^2\), with unit scale on both axes. If a displayed graph stretches the axes by different factors \(s_x,s_y\), its displayed slope is \(s_yh/(s_xb)\), so its displayed angle is different. Known scaling must be undone before applying the formulas below.

The even case \(q=2\) has \(b=h=H=0\), and these angle ratios are undefined; its factor 2 is already available from parity. A prime square is also outside this distinct-prime row convention and can be recognized by an exact integer-square-root test.

Define the acute inclination and its complement by

\[
\theta=\arctan(h/b),\qquad
\phi=\arctan(b/h),\qquad
\theta+\phi=\pi/2.
\]

The angle \(\theta\) is at the horizontal-base endpoint \(V\), and \(\phi\) is at \(L\).

## 2. Elementary bounds and coprimality

The odd primes at most \(q\) are among the odd integers from 3 through \(q\), hence

\[
1\le b\le(q-1)/2\le q-2<q<p.
\]

The middle inequality is an equality only at \(q=3\). Therefore

\[
\boxed{\gcd(N,b)=1},\qquad
\boxed{\gcd(N,h)=p}.
\]

Indeed, neither prime factor of \(N\) can divide the positive integer \(b<q\). Also \(h=p(q-2)\), and the odd prime \(q\) does not divide \(q-2\).

The heights and slopes satisfy

\[
N/3\le h<N,\qquad
\sqrt N<p\le h/b<N.
\]

For the lower slope bound, \(b\le q-2\) gives \(h/b\ge p\); for the upper bound, use \(b\ge1\) and \(h<N\). Consequently

\[
\boxed{\frac1N<\frac bh<\frac1{\sqrt N}},
\qquad
\boxed{\arctan(1/N)<\phi<\arctan(1/\sqrt N)<1/\sqrt N}.
\]

These are bounds computed from \(N\). They do not supply the selected slope or angle itself.

## 3. Exact trigonometric values encode a factor

The ordinary right-triangle formulas are

\[
\sin\theta=h/H,\qquad \cos\theta=b/H,\qquad
\tan\theta=h/b,\qquad \cot\theta=b/h.
\]

Let \(g=\gcd(b,h)\), and write

\[
u=h/g,\qquad v=b/g.
\]

Then \(\gcd(u,v)=1\), \(\tan\theta=u/v\), and \(\cot\theta=v/u\). Since \(g\mid b\) and \(\gcd(N,b)=1\), cancellation by \(g\) removes neither prime factor of \(N\) from \(h\). Thus

\[
\boxed{\gcd(N,u)=p},\qquad \gcd(N,v)=1.
\]

**Exact-ratio recovery.** If the reduced positive rational \(\tan\theta=A/B\) is supplied, then \(\gcd(N,A)=p\). If the reduced positive rational \(\tan\phi=\cot\theta=A/B\) is supplied, then \(\gcd(N,B)=p\). This includes \(q=3\), where \(b=1\), \(h=p\), and \(\tan\theta=p\).

The same applies to squared sine and cosine. Coprimality of \(u,v\) shows that

\[
\sin^2\theta=\frac{u^2}{u^2+v^2},\qquad
\cos^2\theta=\frac{v^2}{u^2+v^2}
\]

are reduced fractions. Consequently:

| Exact reduced value supplied | Nontrivial factor recovery |
| --- | --- |
| \(\tan\theta=A/B\) | \(\gcd(N,A)=p\) |
| \(\tan\phi=\cot\theta=A/B\) | \(\gcd(N,B)=p\) |
| \(\sin^2\theta=A/B\) | \(\gcd(N,A)=p\) |
| \(\cos^2\theta=A/B\) | \(\gcd(N,B-A)=p\) |

The exact value of \(\cos^2\theta\) is useful through its complement, not generally through the gcd of its numerator. In fact its numerator is coprime to \(N\). Nor does its denominator always have a nontrivial gcd with \(N\).

These are one-way recovery reductions from the stated measurement. They are not an evaluator for that measurement from \(N\). Exact computation of these ratios from supplied factors also requires \(b=\pi(q)-1\); no polynomial-time prime-counting or nth-prime claim is implicit.

The ordinary sine and cosine are generally presented algebraically with the square root \(H\), rather than as rational values. Their squares eliminate that square root. In this family \(H\) is irrational: the proved hypotenuse bound puts it strictly between the consecutive integers \(h\) and \(h+1\).

## 4. Reflection and the super-triangle apex

To make one isosceles super triangle from the displayed right triangle, reflect it across the altitude line \(x=0\). The reflected base endpoint is \(V'=(-b,0)\), while \(A\) and \(L\) remain fixed. The union is the triangle with vertices

\[
V'=(-b,0),\quad V=(b,0),\quad L=(0,-h).
\]

Its base has length \(2b\), its height is \(h\), its equal sides have length \(H\), its two base angles are \(\theta\), and its apex angle is

\[
\boxed{\gamma=2\phi=\pi-2\theta}.
\]

The doubled base has midpoint \(A\). Reflection across \(x=b\) would instead produce two triangles meeting only at \(V\), not this isosceles union. A half-turn about the midpoint of the original hypotenuse \(LV\) completes the rectangle with corners \((0,0),(b,0),(b,-h),(0,-h)\). These are distinct geometric constructions.

The doubled angle has rational sine, cosine, and tangent:

\[
\boxed{\sin\gamma=\frac{2bh}{b^2+h^2}},\qquad
\boxed{\cos\gamma=\frac{h^2-b^2}{b^2+h^2}},\qquad
\boxed{\tan\gamma=\frac{2bh}{h^2-b^2}}.
\]

Here \(h>b\), so every displayed denominator is positive. These are the usual rational parametrization formulas with parameter \(b/h\).

**Apex-angle recovery.** If \(\sin\gamma=A/B\) is reduced, then \(\gcd(N,A)=p\). The same holds for the numerator of reduced \(\tan\gamma\). If \(\cos\gamma=A/B\) is reduced, then

\[
\boxed{\gcd(N,B+A)=p}.
\]

**Proof.** In the original sine fraction, the numerator \(2bh\) is divisible by \(p\) and not by \(q\). Its denominator \(h^2+b^2\) is congruent to \(b^2\not\equiv0\pmod p\), so reduction cannot cancel \(p\). The tangent denominator is congruent to \(-b^2\not\equiv0\pmod p\), giving the same argument. For cosine, let \(D=\gcd(h^2-b^2,h^2+b^2)\). Neither \(p\) nor \(q\) divides \(D\): the assertion for \(p\) follows from the same congruences; a common divisor \(q\) would divide \(2h^2\), impossible for odd \(q\nmid h\). After reduction,
\[
B+A=\frac{2h^2}{D},
\]
which retains \(p\) and excludes \(q\). \(\square\)

Reflection therefore produces a clean rational trigonometric representation. It does not make the hidden ratio \(b/h\) available from the input.

## 5. The angle-area connection

Let \(A_\triangle=bh/2\), and let \(A_{\rm rect}=bh\) denote the enclosing rectangle's area. Then

\[
\boxed{A_\triangle=\frac{H^2}{4}\sin\gamma
=\frac{H^2}{2}\sin\theta\cos\theta},
\]

\[
\boxed{A_{\rm rect}=\frac{H^2}{2}\sin\gamma=bh}.
\]

The super triangle also has area \(bh\). Thus the rectangle and super triangle have equal area, and each has twice the original right triangle's area. These ratios are known from the construction without knowing \(N\).

The selected area itself is factor-revealing:

\[
\gcd(N,2A_\triangle)=\gcd(N,bh)=p.
\]

This uses \(\gcd(N,b)=1\) and \(\gcd(N,h)=p\). The normalized area \(4A_\triangle/H^2=\sin\gamma\) is the same exact ratio already treated above. It is an alternative representation of the shape, not a separately obtained measurement.

## 6. How close the angle is to a right angle

Since \(\phi<1/\sqrt N\),

\[
0<\cos\theta=\sin\phi<\phi<1/\sqrt N.
\]

Using \(1-\cos x\le x^2/2\),

\[
\boxed{0<1-\sin\theta=1-\cos\phi<\frac1{2N}}.
\]

The sharper squared-cosine bound also follows directly from \(h/b\ge p\):

\[
\cos^2\theta\le\frac1{1+p^2}<\frac1{N+1}.
\]

Let \(n=\lfloor\log_2N\rfloor+1\). For a 2048-bit modulus, \(N\ge2^{2047}\), so

\[
\boxed{\phi,\cos\theta<2^{-1023.5}},\qquad
\boxed{1-\sin\theta<2^{-2048}}.
\]

The angles are mathematically distinct from a right angle, but ordinary fixed-precision arithmetic near \(\pi/2\) or 1 cannot resolve these differences. Computing the small complementary angle directly, or storing a scaled ratio, avoids cancellation from subtracting two nearly equal floating-point numbers. It does not provide the unknown ratio itself.

These are exact bounds with no prime-distribution approximation. They do not assert that every 2048-bit input has the same small angle or that every cosine must underflow in a particular numerical format.

## 7. A sufficient precision theorem for the complement

An exact ratio is not necessary if a sufficiently accurate complement angle can be obtained.

**Theorem (certified complement-angle recovery).** Let \(N=pq\) satisfy the odd distinct-prime promise above. Suppose an angle estimate satisfies

\[
|\widehat\phi-\phi|\le\frac1{16N^2},
\]

and a rational numerical evaluation \(z\) satisfies

\[
|z-\tan\widehat\phi|\le\frac1{16N^2}.
\]

Then the reduced rational \(t=\tan\phi=b/h\) is uniquely determined by \(z\), the denominator bound \(N\), and the stated error budget. Its denominator \(c\) satisfies \(\gcd(N,c)=p\).

**Proof of the error bound.** Here \(N\ge15\) and \(0<\phi<1/\sqrt N\). The interval between \(\phi\) and \(\widehat\phi\) is contained in \((-1/2,1/2)\). For \(|x|\le1/2\),

\[
\cos x\ge1-x^2/2\ge7/8,
\qquad \sec^2x\le64/49<2.
\]

The mean value theorem gives

\[
|\tan\widehat\phi-\tan\phi|\le2|\widehat\phi-\phi|
\le\frac1{8N^2}.
\]

Adding the numerical evaluation error yields

\[
\boxed{|z-t|\le\frac3{16N^2}<\frac1{2N^2}}.
\]

Write \(t=a/c\) in lowest terms. The denominator is \(c=h/\gcd(b,h)<N\). Two distinct reduced fractions with positive denominators below \(N\) differ by more than \(1/N^2\), because their cross-product difference is a nonzero integer. Both cannot lie within \(3/(16N^2)\) of \(z\); the interval diameter is only \(3/(8N^2)<1/N^2\). This proves uniqueness.

Moreover,

\[
|z-a/c|<\frac1{2N^2}<\frac1{2c^2}.
\]

This is the usual Legendre condition for a reduced fraction to occur among the continued-fraction convergents of \(z\). The convergents can therefore identify the unique fraction satisfying the denominator and error bounds. When \(z\) is represented with \(O(n)\) bits, as in the fixed-precision prescription below, the Euclidean algorithm and exact interval comparisons provide polynomial bit-cost postprocessing. Finally \(c=h/g\), where \(g\mid b\) is coprime to \(N\), so \(\gcd(N,c)=p\). \(\square\)

For the classical Legendre theorem, see the [official Mathlib documentation](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/DiophantineApproximation/Basic.html) and [Ben Lynn's Stanford notes](https://crypto.stanford.edu/pbc/notes/contfrac/converge.html). This paper uses that established theorem; no new formalization of the angle-recovery argument is claimed.

Since \(N<2^n\), absolute errors at most \(2^{-(2n+4)}\) in each of the two supplied approximations satisfy the theorem. For \(n=2048\), this is **4,100 binary fractional places**, as a conservative sufficient bound. This is not a lower bound or an optimal-precision claim.

If the supplied quantity is \(\theta\) rather than \(\phi\), one may compute \(\pi/2-\theta\) with enough precision that the combined error stays within the first budget. The precision needed for \(\pi/2\) must be included; subtracting ordinary machine approximations does not meet that requirement.

The theorem does not produce \(\widehat\phi\) from \(N\). It states what an evaluator would need to supply and proves that polynomial-cost postprocessing then recovers a factor. No executable general factor-recovery implementation or large-input test accompanies this statement.

## 8. What actually scales with bit length

Once \(b,h\) are supplied, their binary lengths are \(O(n)\). Products, squares, gcds, rational reductions, and certified square roots at \(O(n)\)-bit precision have polynomial bit cost. The small-angle series for \(\arctan(b/h)\) also converges geometrically because \(b/h<1/\sqrt{15}\); polynomially many bit operations suffice for any prescribed polynomial number of output bits. No fixed-width floating-point representation should be treated as an exact 2048-bit computation.

The missing operation is the selected measurement. In particular:

| Quantity | Available without selecting the hidden tooth? |
| --- | --- |
| Right angle \(\pi/2\), square/rectangle angles, \(\sin^2+\cos^2=1\) | Yes; construction constants or identities |
| Bounds such as \(0<\phi<1/\sqrt N\) | Yes; directly from \(N\) |
| Actual \(b,h,\theta,\phi\) of the selected triangle | Not supplied by these identities |
| Exact rational slope, squared trigonometric value, or apex ratio | Factor-revealing once obtained; no fast general evaluator is established here |
| Reflected/doubled angles and normalized areas | Algebraic functions of the same hidden ratio |

There is no precision impossibility here: the sufficient precision grows linearly with the input bit length. There is also no proved fast evaluator here: manageable output size and postprocessing do not obtain the selected input measurement.

## 9. A supplied toy example

For \(N=91=13\cdot7\), one has \(b=3\), \(h=65\), and \(H^2=4234\). The exact values are

\[
\tan\theta=65/3,\quad \tan\phi=3/65,
\quad \sin^2\theta=4225/4234,
\quad \cos^2\theta=9/4234,
\]

\[
\sin\gamma=195/2117,\quad
\cos\gamma=2108/2117,\quad
\tan\gamma=195/2108.
\]

The relevant numerator or complementary-numerator gcds all give 13. The area relationship is \(A_\triangle=195/2\), while the rectangle and super triangle have area 195. These are fixed supplied-factor illustrations, not unknown-input performance measurements.

## 10. Whole-tooth caution

The complete ascending tooth has width \(w=\pi(p)-2\) and rise \(g=p(p_--2)\). Although \(w<p\), it need not be smaller than \(q\), and \(q\) can divide \(p_--2\). Its reduced slope numerator therefore need not give a nontrivial gcd with \(N\).

For example, with \(N=21=7\cdot3\), the full row has \(w=2\), \(g=21\), and slope \(21/2\). The numerator gcd is 21, not a factor. The selected-triangle theorem relies on its specific base \(b=\pi(q)-1<q\); it must not be transferred to a different whole-tooth construction without checking its hypotheses.

## Paths forward

The exact ratios and the complement-precision theorem give concrete specifications for a future evaluator. A valid next result must obtain one of them from \(N\), with a uniform accuracy guarantee and complete total-cost accounting. Shape reflection, doubling, trigonometric rewriting, and area normalization preserve or repackage the hidden measurements; they do not by themselves perform the selection. The formulas remain valid for a 2048-bit modulus, but this note does not establish a fast general 2048-bit factorization method.
