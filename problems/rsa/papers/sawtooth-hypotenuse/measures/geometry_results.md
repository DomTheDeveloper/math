# Base, Height, Reflections, and Whole-Tooth Measures

**Dom the Developer** · December 6, 2026

## 1. Scope and notation

For \(N=pq\), distinct odd primes \(p>q\), put
\[
b=\pi(q)-1,\quad h=N-2p=p(q-2),\quad H=\sqrt{b^2+h^2},\quad\delta=H-h.
\]
The earlier sharp theorem gives \(0<\delta\le\sqrt{26}-5<1/10<1/8\). The old paper's horizontal \(a\) is now \(b\); its vertical \(b\) is now \(h\). Also
\[
1\le b\le(q-1)/2<q<p,\qquad \gcd(N,b)=1,\qquad N/3\le h<H<N.
\]
For \(q=2\), the left triangle degenerates: \(b=h=H=0\), and \(p=N/2\) is immediate.

Use translated coordinates \(L=(0,-h),A=(0,0),V=(b,0)\). All distances use the numerical coordinate metric, not stretched display pixels.

| Shape | Dimensions | Area | Perimeter |
| --- | --- | --- | --- |
| Selected right triangle | base \(b\), height \(h\) | \(bh/2\) | \(b+h+H\) |
| Completed rectangle | \(b\) by \(h\) | \(bh\) | \(2(b+h)\) |
| Reflected super triangle | base \(2b\), height \(h\), equal sides \(H\) | \(bh\) | \(2b+2H\) |
| Super square of side \(b\) | \(b\) by \(b\) | \(b^2\) | \(4b\) |
| Square of side \(2b\) | \(2b\) by \(2b\) | \(4b^2\) | \(8b\) |

The rectangle is completed by a half-turn about the hypotenuse midpoint \((b/2,-h/2)\). The super triangle is formed by reflecting across the altitude \(x=0\), adding \(V'=(-b,0)\). Reflection across \(x=b\) with these coordinates instead gives two triangles touching only at \(V\), not a filled isosceles triangle. One may translate the altitude to \(x=b\) first, in which case the full base endpoints become \(0,2b\).

## 2. Selected areas reveal a factor

**Theorem 1.**
\[
\boxed{\gcd(N,2A_\triangle)=\gcd(N,A_{\rm rect})=\gcd(N,A_{\rm super})=p.}
\]
All three integer gcd arguments equal \(bh=bp(q-2)\). Since \(q\) is odd, \(q\nmid q-2\), and \(1\le b<q\) implies \(q\nmid b\). Thus their gcd with \(pq\) is exactly \(p\). No separately supplied base is needed.

A triangle-area estimate with absolute error strictly below \(1/4\) gives the integer \(bh\) after doubling and rounding. Rectangle/super-triangle area error strictly below \(1/2\) suffices directly. Closed sufficient guarantees are \(1/8\) for the original triangle and \(1/4\) for the other two. Strict bounds avoid rounding ties.

The absolute product height \(y_V=N\) is known. The local triangle height \(h=N-2p\) is a different quantity. A rectangle grounded at \(y=0\), with width \(b\) and height \(N\), has area \(Nb\), which only returns \(b\) by division; \(\gcd(N,Nb)=N\). The selected-area theorem cannot transfer to that rectangle.

For the selected rectangle, perimeter and area together recover both legs. If \(S=P_{\rm rect}/2=b+h\), \(E=A_{\rm rect}=bh\), then
\[
b,h=\frac{S\mp\sqrt{S^2-4E}}2,
\]
with \(h\) the larger root. The perimeter alone supplies only \(S\); \(\gcd(N,S)\) is not uniformly useful. For \(N=91\), \(S=68\), and the gcd is \(1\). No standalone fast decoder from \(N,S\) is established here.

## 3. Perimeter combinations

\[
P_\triangle=b+2h+\delta,\qquad
P_{\rm super}=2(b+h)+2\delta.
\]
Hence
\[
P_{\rm super}-P_{\rm rect}=2\delta<0.2,\qquad
\operatorname{round}(P_{\rm super})=P_{\rm rect}.
\]
A super-perimeter estimate with error at most \(1/4\) still rounds to the rectangle perimeter, since \(1/4+2(\sqrt{26}-5)<1/2\).

More strongly,
\[
\boxed{h=P_\triangle-P_{\rm super}/2.}
\]
If both perimeter estimates have error at most \(1/4\), their combination has height error at most \(3/8<1/2\). Rounding recovers \(h\), then \(p=(N-h)/2\). This identity itself does not need the sharp hypotenuse theorem.

Also \(H=P_\triangle-P_{\rm rect}/2\). Quarter-unit estimates of those two perimeters give \(H\) error at most \(3/8\); combined with \(H-h<1/8\), ordinary rounding still recovers \(h\).

## 4. A single sufficiently precise perimeter

Put
\[
k=\operatorname{round}(P_\triangle)=b+2h,\qquad
\delta=P_\triangle-k.
\]
Since \(b^2=2h\delta+\delta^2=(k-b)\delta+\delta^2\),
\[
\boxed{
b=\frac{\sqrt{4k\delta+5\delta^2}-\delta}{2},\qquad
h=\frac{k-b}{2}.
}
\]
This uses the fractional part that rounding alone discards.

**Theorem 2 (sufficient accuracy).** A rational estimate satisfying
\[
|\widehat P_\triangle-P_\triangle|\le\frac1{32N}
\]
permits recovery of \(b,h,p,q\), with rational arithmetic, rounding, and a square root evaluated to absolute error at most \(1/8\).

**Proof.** Let \(\varepsilon=1/(32N)\). Rounding the estimate recovers \(k\), because \(\delta+\varepsilon<1/2\). Put \(\widehat\delta=\widehat P_\triangle-k\). Since
\[
\delta=\frac{b^2}{H+h}>\frac1{2N},
\]
one has \(\widehat\delta>0\). Moreover \(\delta<1/8\), \(\widehat\delta<1/4\), and the excess error is at most \(\varepsilon\).

Set \(R=4k\delta+5\delta^2=(2b+\delta)^2\) and \(\widehat R=4k\widehat\delta+5\widehat\delta^2\). Because \(k<3N\),
\[
|\widehat R-R|
\le[4k+5(\delta+\widehat\delta)]\varepsilon
<13N\varepsilon.
\]
Square-root rationalization has denominator at least \(\sqrt R=2b+\delta>2\). Therefore, with exact square roots, the induced base error is less than
\[
\frac12\left(\frac{13N\varepsilon}{2}+\varepsilon\right)
=\frac{13}{128}+\frac1{64N}<\frac18
\]
for \(N\ge15\). A further square-root error at most \(1/8\) changes the base estimate by at most \(1/16\). Its total error is below \(3/16<1/2\), so rounding recovers \(b\). Now \(h=(k-b)/2\), \(p=(N-h)/2\), \(q=N/p\). \(\square\)

The \(1/(32N)\) guarantee uses \(O(\log N)\) fractional bits and an \(O(\log N)\)-bit magnitude. An exponentially small absolute error in the input bit length is not an exponential requirement on the number of precision bits. The unresolved cost is producing the accurate selected perimeter.

The guarantee is sufficient, not a lower bound on all methods. It also does not establish a polynomial-cost reverse reduction from factors to the perimeter, since its exact base calls for \(\pi(q)\). An unspecified exact-real oracle should not be treated as a unit-cost implementation.

### Single super perimeter

Let \(K=\operatorname{round}(P_{\rm super})=2(b+h)\), \(S=K/2\), and \(\delta=(P_{\rm super}-K)/2\). Then
\[
\boxed{b=\sqrt{2\delta(S+\delta)}-\delta,\qquad h=S-b.}
\]
This follows by substituting \(h=S-b\) into \(b^2=2h\delta+\delta^2\).

The same conservative absolute input accuracy \(1/(32N)\) suffices. It recovers \(K\) by rounding and gives excess error \(e\le1/(64N)\). The radicand \(R=2\delta(S+\delta)=(b+\delta)^2\) has error below \(5Ne\), since \(S<2N\) and the true and estimated excesses are below \(1/4\). Rationalization has denominator at least \(b+\delta>1\), so the induced base error is below \((5N+1)e<3/32\). A square-root evaluation error at most \(1/8\) keeps the total below \(1/4\), allowing exact rounding.

## 5. Base multiples and the super square

The quantities \(b,2b,4b,b^2\) are interconvertible by constant multiplication, division, and an integer square root. They retain the same horizontal prime-rank information. An exact base mathematically determines
\[
q=P_{b+1}.
\]
This invokes prime-rank inversion. No polynomial-time bound in \(\log N\) for evaluating that inverse from a binary rank is supplied here. “The rank determines \(q\)” must be separated from a proved efficient evaluator.

For the square of side \(b\), the perimeter \(4b\) and area \(b^2\) satisfy
\[
A_{\rm square}=(P_{\rm square}/4)^2,
\]
so they do not add independent information. Doubling adds one output bit, not a new selected-tooth constraint. It changes tolerance: error below \(1\) in \(2b\), or below \(2\) in \(4b\), allows recovery of \(b\) by division and rounding.

A square with side \(2b\) instead has perimeter \(8b\) and area \(4b^2\); it cannot simultaneously have side \(2b\) and perimeter \(4b\).

If the intended letter \(b\) is the old paper's vertical leg, it is the present \(h\). Then \(2h,4h,h^2\) are interconvertible with \(h\), and each accurately supplied quantity yields \(p=(N-h)/2\). The distinction concerns the coordinate, not its label.

## 6. The whole rising tooth

Put \(r=\pi(p)\), \(B=(r-1)(r-2)/2\), and
\[
w=r-2,\qquad g=p(p_--2).
\]
The row starts at \(L=(B+1,2p)\) and ends at \(T=(B+r-1,pp_-)\). Thus its span is \(w\), its rise is \(g\), and its straight chord/projection triangle has
\[
H_{\rm tooth}=\sqrt{w^2+g^2},\quad
A_{\rm chord}=wg/2,\quad
P_{\rm chord}=w+g+\sqrt{w^2+g^2}.
\]
The rectangle has area \(wg\) and perimeter \(2(w+g)\). These are quantities of the tooth selected by the unknown \(p\); writing them has not evaluated them cheaply from \(N\).

### Actual polyline area

After subtracting the left baseline \(2p\), the sample heights are \(p(P_j-2)\). Unit-width trapezoids give
\[
\boxed{
A_{\rm row}=\frac p2\sum_{j=1}^{r-2}(P_j+P_{j+1}-4).
}
\]
Equivalently,
\[
2A_{\rm row}
=p\left[2\sum_{j=2}^{r-2}(P_j-2)+(p_--2)\right].
\]
This generally differs from the chord triangle's \(wg/2\). The samples are not collinear. The chord is not uniformly above all samples either: on row \(17\), the smaller-prime-\(11\) sample has displacement \((4,153)\), above the chord height \(4\cdot187/5=149.6\).

The selected-left-area gcd theorem does not automatically transfer:
\[
\gcd(N,wg)=p\,\gcd(q,w(p_--2))
\]
may equal \(N\). For \(N=39=13\cdot3\), \(w=4,g=117\), so \(\gcd(39,wg)=39\). Also \(2A_{\rm row}=351=13\cdot27\), whose gcd with \(39\) is \(39\). For \(N=85=17\cdot5\), the width itself is \(w=5\), so the whole chord's area product contains both factors.

When \(q=p_-\), the selected vertex is \(T\), hence \(b=w,h=g\), and the selected-area theorem applies to that particular family. It cannot be assumed for every semiprime.

## 7. Including the reset

Put \(\Delta=p_+-p\), \(d=2\Delta\), and translate \(L\) to the origin:
\[
L=(0,0),\quad T=(w,g),\quad R=(w+1,d).
\]
This triangle is generally not right-angled. Its sides are
\[
|LT|=\sqrt{w^2+g^2},\quad
|TR|=\sqrt{1+(g-d)^2},\quad
|RL|=\sqrt{(w+1)^2+d^2}.
\]
The determinant gives
\[
\boxed{A_{LTR}=\frac12|(w+1)g-wd|.}
\]
No neighboring-prime gap estimate is needed for that identity.

Keeping the actual rising polyline rather than replacing it by \(LT\), the signed area of the closed sawtooth path is
\[
\boxed{A_{\rm closed}^{\rm signed}=A_{\rm row}+g/2-wd/2.}
\]
It is the rising integral plus the reset trapezoid minus the closing baseline triangle. In a simple sawtooth picture its absolute value is the enclosed area; the supplied \(N=91\) picture has this configuration.

For \(p\ge5\), \(1\le w<p\), and
\[
(w+1)g-wd\equiv-2wp_+\pmod p.
\]
This is nonzero because \(p\) is odd, \(p\nmid w\), and \(p\nmid p_+\). The same residue holds for \(2A_{\rm row}+g-wd\). Therefore neither doubled full-tooth area is divisible by the larger factor \(p\). Its gcd with \(N\) can be \(1\) or \(q\); the selected-left-area decoder for \(p\) does not transfer.

### Supplied example N = 91

Here
\[
b=3,\ h=65,\ H=\sqrt{4234},\qquad w=4,\ g=117,\ d=8.
\]

| Object | Area | Perimeter or comparison |
| --- | ---: | --- |
| Selected right triangle | \(195/2\) | \(68+\sqrt{4234}\) |
| Selected rectangle | \(195\) | \(136\) |
| Reflected super triangle | \(195\) | \(6+2\sqrt{4234}\) |
| Square of side \(b=3\) | \(9\) | \(12\) |
| Square of side \(2b=6\) | \(36\) | \(24\) |
| Whole rising-tooth chord triangle | \(234\) | width \(4\), height \(117\) |
| Whole rising-tooth rectangle | \(468\) | \(242\) |
| Actual rising-polyline area above its left baseline | \(351/2\) | trapezoid sum |
| Three-endpoint triangle \(LTR\) | \(553/2\) | generally non-right |
| Actual closed sawtooth polygon | \(218\) | rising polyline, reset, baseline |

Thus \(\gcd(91,195)=13\), \(\gcd(91,553)=7\), but \(\gcd(91,436)=1\). Specifying the geometric object changes the factor-recovery claim.

## 8. Candidate measurements and exact membership

For a supplied candidate prime \(m\), the candidate height \(h_m=N-2m\) is inexpensive arithmetic. It is the selected height only when \(m=p\).

If the candidate crossing lies between smaller primes \(P_j,P_{j+1}\), put \(\gamma=P_{j+1}-P_j\). Its base is
\[
b_m=j-1+\frac{N-mP_j}{m\gamma}
=\frac{N+m[(j-1)\gamma-P_j]}{m\gamma}.
\]
Obtaining the neighboring primes and indices remains part of constructing that crossing.

If \(m\nmid N\), the numerator is nonzero modulo \(m\), so the reduced base denominator retains \(m\). The height \(N-2m\) is also nonzero modulo \(m\); hence \(b_mh_m\) is not integral. Conversely, under the semiprime promise and ascending-crossing condition, a dividing candidate is the true larger prime and its crossing is a sample. Therefore
\[
\boxed{b_mh_m\in\mathbb Z\iff b_m\in\mathbb Z\iff m\mid N.}
\]
Candidate rectangle-area integrality is another membership test. It supplies no earlier/later direction after membership fails, and the converse needs the semiprime promise.

## 9. Representation size versus evaluation cost

Let \(n=\lfloor\log_2N\rfloor+1\). Then
\[
b<\sqrt N/2,\quad 2b<\sqrt N,\quad 4b<2\sqrt N,\quad b^2<N/4,
\]
\[
h,H<N,\quad
A_\triangle<N^{3/2}/4,\quad
A_{\rm rect}=A_{\rm super}<N^{3/2}/2.
\]
All magnitudes require \(O(n)\) bits. The sufficient perimeter accuracy \(1/(32N)\) also requires \(O(n)\) fractional bits.

For a 2048-bit \(N\), meaning \(2^{2047}\le N<2^{2048}\), the explicit bounds are
\[
b<2^{1023},\quad h<2^{2048},\quad
bh<2^{3071},\quad b^2<2^{2046},\quad H^2<2^{4096}.
\]
Thus the geometry and its exact identities do not fail at 2048 bits. If a required true selected measurement is supplied, its final arithmetic decoder has polynomial bit cost. The bounds do not show that the measurement can be obtained quickly from the input.

This cost statement uses an ordinary finite encoding: exact integer/rational quantities or certified approximations with \(O(n)\)-bit magnitude and the stated \(O(n)\) precision. It does not charge an arbitrary exact-real oracle a unit cost, or assume an unnecessarily enormous rational encoding can be read in time polynomial in \(n\).

### What the current derivations establish

| Quantity | What is known from the present construction |
| --- | --- |
| \(N\), its bit length, elementary bounds, and fixed scale ratios | Directly available from the input |
| Candidate height \(N-2m\), once \(m\) is supplied | Direct arithmetic, but not necessarily the selected height |
| Selected \(h\), constant-accuracy selected \(H\) | Have direct factor decoders |
| Selected areas \(bh/2,bh\) | Have direct gcd decoders with fixed sufficient absolute error |
| Paired selected perimeters | Have a direct height decoder at constant absolute error |
| A single selected triangle or super perimeter | Has a factor decoder at the proved \(1/(32N)\) sufficient error |
| \(b,2b,4b,b^2\) | Encode the same prime rank; a fast rank evaluator/inverse is not supplied |
| Rectangle perimeter alone | Gives \(b+h\); no standalone fast decoder is proved here |
| Whole-tooth measures | Depend on \(p\), neighboring primes and ranks; their gcd behavior differs |

The table classifies demonstrated derivations, not impossibility. Every selected quantity is mathematically determined by the promised \(N\); the question is whether a uniform efficient evaluator has been constructed.

Known fixed small-factor families are easy. For example, after verifying \(3\mid N\) in the promised family with \(p>3\), one has \(q=3,b=1,h=N/3\). All selected shapes then follow. This is a family whose factor is already obtained by divisibility, not a general 2048-bit theorem.

## 10. Paths forward

The useful new targets are selected area \(bh\), sufficiently precise single perimeters, and pairs of perimeters whose combination cancels the base. Their recovery statements are constructive with explicit error budgets. The square based on \(b\), and its \(2b,4b\) scalings, retain the same rank information. Whole-tooth and reset-inclusive areas have different formulas and different gcd behavior.

A fast general result still needs an evaluator using \(N\) and internal search state that obtains a true selected quantity with a uniform total-cost bound. Any substitute requires a proof that it measures the intended selected object. Count candidate construction, prime ranks, neighboring-prime navigation, precision, preprocessing, and verification. The present note proves conditional recovery targets and geometric distinctions, not a fast general 2048-bit factor finder.
