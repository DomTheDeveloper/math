# Same-Row Chords, GCD Recovery, and Squared-Distance Invariants

**Dom the Developer**

## 1. Coordinates and metric

Let \(N=pq\), where \(p>q\) are distinct primes. Write \(P_j\) for the \(j\)-th prime, and put

\[
r=\pi(p),\qquad s=\pi(q),\qquad
B=\frac{(r-1)(r-2)}2,\qquad C=B+r-1.
\]

The samples in row \(p\) are

\[
W_j=(B+j,pP_j),\qquad 1\le j<r.
\]

In particular, with \(p_-\) and \(p_+\) denoting the preceding and following primes,

\[
L=(B+1,2p),\quad V=(B+s,N),\quad
T=(C,pp_-),\quad R=(C+1,2p_+).
\]

All lengths below use the coordinate metric \(dx^2+dy^2\). A plot may stretch its axes differently; its pixel lengths must be calibrated before they are identified with these lengths. A hypotenuse from \(V\) to another sample means the straight chord between the endpoints, not the piecewise sawtooth path.

## 2. A uniform theorem for every other sample on the selected row

**Theorem 1 (same-row chord recovery).** Let \(1\le j<r\) and \(j\ne s\). Set

\[
t=P_j,\qquad a=|j-s|,\qquad d=|t-q|,\qquad b=pd,
\]

and let

\[
H_j=|VW_j|=\sqrt{a^2+b^2}.
\]

Then

\[
\boxed{0<H_j-b<\frac18.}
\]

Consequently,

\[
\boxed{\lfloor H_j\rfloor=\operatorname{round}(H_j)=p|P_j-q|,}
\qquad
\boxed{\gcd\!\left(N,\operatorname{round}(H_j)\right)=p.}
\]

The result includes \(q=2\), whenever another sample exists in the row.

**Proof.** Since \(j\ne s\), both \(a\) and \(d\) are positive. Rationalizing the excess gives

\[
H_j-b=\frac{a^2}{H_j+b}<\frac{a^2}{2pd}.
\]

First suppose that \(q\) and \(t\) are both odd. Each consecutive prime gap between them is at least \(2\), so \(a\le d/2\). Both primes are smaller than \(p\), hence \(d<p\). Therefore

\[
H_j-b<\frac{d}{8p}<\frac18.
\]

Otherwise one of \(q,t\) equals \(2\), and the other equals \(d+2\). The number of primes from \(3\) through \(d+2\) is at most the number of odd integers in that interval, giving \(a\le(d+1)/2\). The larger prime \(p\) satisfies \(p\ge d+4\). Thus

\[
H_j-b<\frac{(d+1)^2}{8pd}
\le\frac{(d+1)^2}{8d(d+4)}<\frac18,
\]

where the last inequality follows from

\[
d(d+4)-(d+1)^2=2d-1>0.
\]

The excess lies strictly between \(0\) and \(1/8\), so both flooring and nearest-integer rounding recover the integer \(b\). Finally,

\[
\gcd(pq,p|t-q|)=p\gcd(q,t-q)=p,
\]

because the distinct primes \(q,t\) satisfy \(q\nmid t\). \(\square\)

**Corollary 2 (certified approximation).** If

\[
|\widehat H_j-H_j|\le\frac14,
\]

then \(\operatorname{round}(\widehat H_j)=b\), and the same gcd recovers \(p\).

**Proof.** The estimate obeys

\[
-\frac14<\widehat H_j-b<\frac38.
\]

Both endpoints lie strictly inside the rounding interval for \(b\). \(\square\)

The approximation guarantee is an absolute error bound on the raw length. Flooring an approximate length is not uniformly reliable: \(H_j-b\) can be arbitrarily small. Nearest-integer rounding avoids this problem.

### The sharp bound and its extension to interpolated crossings

**Proposition (sharp uniform excess).** Every distinct pair of samples on any prime row satisfies

\[
0<H-b\le c,\qquad c=\sqrt{26}-5<\frac1{10},
\]

where \(b\) is their vertical separation. Equality occurs only on row \(5\), for the samples with smaller primes \(2\) and \(3\).

**Proof.** First suppose both smaller primes are odd, and call them \(u<v\). Put \(d=v-u\) and \(a=\pi(v)-\pi(u)\). In the interval \((u,v]\), every block of three consecutive odd integers contains a multiple of \(3\) greater than \(3\), which cannot be prime. Counting the possible remainder gives \(a\le(d+2)/3\). The row prime satisfies \(p\ge v+2\ge d+5\). Therefore

\[
H-pd<\frac{(d+2)^2}{18d(d+5)}
\le\frac4{63}<c.
\]

The middle inequality is equivalent to \((d-2)(d+14)\ge0\), and \(d\ge2\).

If one smaller prime is \(2\), write \(u\) for the other. For \(u=3\), the excess is \(\sqrt{p^2+1}-p\), which strictly decreases with \(p\ge5\); its maximum is \(c\) at \(p=5\). For \(u=5\), the excess is less than \(2/21<c\), using \(a=2\) and \(p\ge7\). For \(u=7\), it is less than \(9/110<c\), using \(a=3\) and \(p\ge11\). Finally, for \(u\ge11\), counting residues \(1,5\pmod6\) gives \(\pi(u)-1\le(u+2)/3\). Consequently,

\[
H-p(u-2)<\frac{u+2}{18(u-2)}
\le\frac{13}{162}<c.
\]

This proves the bound and the equality characterization. \(\square\)

**Proposition (interpolated-crossing decoder).** Fix any candidate prime row \(m\), any sample anchor \(A_j=(B_m+j,mt)\) on that row, and any point \(W=(x,N)\) on its ascending piecewise linear graph. Then

\[
0\le |W-A_j|-|N-mt|\le c.
\]

If the crossing height \(N\) is an integer, this implies

\[
\boxed{\operatorname{round}|W-A_j|=|N-mt|,}
\qquad
\boxed{\gcd\!\left(N,\operatorname{round}|W-A_j|\right)=\gcd(N,mt).}
\]

**Proof.** On each sample-to-sample segment, the vertical displacement from the fixed sample anchor has a constant sign; if necessary, split the graph at the anchor. The function

\[
W\longmapsto |W-A_j|-|y_W-mt|
\]

is convex on that segment: the norm is convex and the subtracted absolute vertical displacement is affine there. Its value is therefore at most the larger endpoint value. At either endpoint, the preceding proposition bounds that value by \(c\), with value zero when the endpoint is the anchor. The nonnegative lower bound is the elementary inequality that a distance is at least its vertical component. Integer height makes the vertical component an integer, so nearest-integer rounding recovers it. The gcd identity follows from \(\gcd(N,N-mt)=\gcd(N,mt)\). \(\square\)

Thus near-integer diagonals also occur on candidate rows that are not the selected row. The resulting gcd tests the chosen anchor's prime factors \(m,t\). It can reveal a factor when either happens to divide \(N\), but this does not give a higher/lower direction or select the anchor. For the left anchor \(t=2\) and odd \(N\), it gives \(p\) on the selected row and \(1\) on any other ascending row crossing the same height.

If \(j=s\), then \(W_j=V\), \(H_j=0\), and \(\gcd(N,0)=N\). This excluded case is a degenerate triangle, not a nontrivial factor recovery. When \(p=3,q=2\), the row contains only \(V\), so Theorem 1 has no eligible \(j\).

## 3. The left, top, and right triangles

For each endpoint \(X\), the right angle is obtained by projecting \(X\) onto the horizontal line \(y=N\). Let \(a_X\) and \(b_X\) be the nonnegative horizontal and vertical leg lengths.

| Endpoint | Horizontal leg \(a_X\) | Vertical leg \(b_X\) | Hypotenuse \(H_X\) | Degeneration |
|---|---:|---:|---|---|
| \(L\) | \(s-1\) | \(N-2p=p(q-2)\) | \(\sqrt{(s-1)^2+(N-2p)^2}\) | \(V=L\) exactly when \(q=2\) |
| \(T\) | \(r-1-s\) | \(p(p_--q)\) | \(\sqrt{(r-1-s)^2+p^2(p_--q)^2}\) | \(V=T\) exactly when \(q=p_-\) |
| \(R\) | \(r-s\) | \(|N-2p_+|\) | \(\sqrt{(r-s)^2+(N-2p_+)^2}\) | None under the distinct-prime assumptions |

For \(L\), Theorem 1 applies when \(q>2\), and

\[
\operatorname{round}(H_L)=N-2p,
\qquad
p=\frac{N-\operatorname{round}(H_L)}2.
\]

The displayed recovery equation also holds in the degenerate case \(q=2\), when \(H_L=0\) and \(p=N/2\); the gcd decoder alone then returns \(N\).

For \(T\), Theorem 1 applies when \(q<p_-\), and

\[
\operatorname{round}(H_T)=p(p_--q),
\qquad
\gcd\!\left(N,\operatorname{round}(H_T)\right)=p.
\]

If \(q=p_-\), this length is zero and its gcd with \(N\) is \(N\).

The endpoint \(R\) belongs to the next row. The uniform rounding theorem does not apply. For example, \(N=21=7\cdot3\) gives

\[
V=(5,21),\qquad R=(7,22),\qquad
a_R=2,\quad b_R=1,\quad H_R=\sqrt5.
\]

Here \(\operatorname{round}(H_R)=2\ne b_R\). Even exact recovery of its vertical leg would not give the same factor decoder. For odd \(N\),

\[
\gcd\!\left(N,|N-2p_+|\right)
=\gcd(pq,2p_+)=1.
\]

For \(q=2\), that gcd is \(2\), which is already known from parity. These facts concern this particular vertical-leg decoder; they are not a claim that every use of \(R\) is uninformative.

## 4. Adjacent samples and the one-unit identity

**Corollary 3 (incident chord).** Suppose \(j=s-1\) or \(j=s+1\), with \(1\le j<r\). Let \(g=|P_j-q|\) be the corresponding prime gap. Then

\[
\boxed{H_j^2=(pg)^2+1.}
\]

In particular, the squared hypotenuse is exactly one more than an integer square. Its rounded raw length gives \(pg\), whose gcd with \(N\) is \(p\). Equivalently, an exact squared length gives

\[
\gcd\!\left(N,\sqrt{H_j^2-1}\right)=p.
\]

**Proof.** Adjacent addresses differ by one, so \(a=1\) in Theorem 1. \(\square\)

For the illustrative value \(N=91=13\cdot7\), the neighboring smaller primes are \(5\) and \(11\). The two lengths are

\[
\sqrt{26^2+1}=\sqrt{677},\qquad
\sqrt{52^2+1}=\sqrt{2705},
\]

and both rounded lengths have gcd \(13\) with \(91\).

## 5. Three anchors remove the target point from a squared-distance combination

Let \(m>7\) be a candidate row prime, with row offset \(B_m\). Its samples at smaller primes \(3,5,7\) are

\[
A_3=(B_m+2,3m),\quad
A_5=(B_m+3,5m),\quad
A_7=(B_m+4,7m).
\]

For any target point \(Q=(x,y)\), define the squared distances

\[
K_t(Q;m)=|Q-A_t|^2,\qquad t\in\{3,5,7\}.
\]

**Theorem 4 (row-scale invariant).** For every target point \(Q\),

\[
\boxed{
\mathcal C(Q;m)=K_3(Q;m)-2K_5(Q;m)+K_7(Q;m)=2+8m^2.
}
\]

**Proof.** Write \(A=A_5\) and \(D=(1,2m)\). Then \(A_3=A-D\) and \(A_7=A+D\). Expanding squared norms gives

\[
|Q-A+D|^2-2|Q-A|^2+|Q-A-D|^2
=2|D|^2=2+8m^2.
\]

The expansion uses no assumption on \(Q\). \(\square\)

For the selected row \(m=p\), the identity yields

\[
\boxed{p=\sqrt{\frac{\mathcal C-2}{8}}.}
\]

For \(N=91\), taking \(Q=V\) on row \(13\) gives

\[
K_3=2708,\qquad K_5=677,\qquad K_7=0,
\]

so \(\mathcal C=1354\) and \((\mathcal C-2)/8=169\).

### Precision in squared distances

If each squared-distance estimate has absolute error at most \(1/4\), then

\[
|\widehat{\mathcal C}-\mathcal C|\le1.
\]

Thus \((\widehat{\mathcal C}-2)/8\) differs from \(p^2\) by at most \(1/8\). Nearest-integer rounding recovers \(p^2\), followed by an exact integer square root.

A considerably wider error bound also suffices when the selected row is \(p\). Suppose each squared-distance estimate has absolute error at most \(\sqrt N\). Then

\[
|\widehat{\mathcal C}-\mathcal C|\le4\sqrt N.
\]

Writing \(z=(\widehat{\mathcal C}-2)/8\), and using \(p>\sqrt N\), gives

\[
|z-p^2|\le\frac{\sqrt N}{2}<\frac p2.
\]

In particular \(z>0\), and

\[
|\sqrt z-p|
=\frac{|z-p^2|}{\sqrt z+p}<\frac12.
\]

Therefore \(\operatorname{round}(\sqrt z)=p\). A direct estimate of \(\mathcal C\) with absolute error at most \(\sqrt N\) also suffices by the same argument.

These guarantees concern errors in \(K_t\), which are squared lengths. If a raw length \(h\) has error \(\varepsilon\), squaring it introduces an error bounded by \(2h|\varepsilon|+\varepsilon^2\); a constant raw-length error must not be silently treated as a constant squared-length error.

### What the invariant selects

The identity holds for every target point and for every candidate row \(m\):

\[
\mathcal C(Q;m)=2+8m^2.
\]

It records the scale of the row whose anchors were supplied. It cancels the target location, including the target height \(N\), and therefore does not itself decide which candidate row is the factor-bearing row. Given \(m\), its right-hand side is already directly computable. Obtaining the value for the unknown selected row \(m=p\) remains a separate evaluation problem.

## 6. A classification for fixed weighted squared-distance identities

Let \(A_i=(a_i,b_i)\) be fixed, known anchors, and let \(w_i\) be fixed, known weights. For a target \((x,N)\), define

\[
K_i(x,N)=(x-a_i)^2+(N-b_i)^2.
\]

Then

\[
\boxed{
\sum_iw_iK_i(x,N)=\alpha x^2-2\beta x+\gamma(N),
}
\]

where

\[
\alpha=\sum_iw_i,\qquad
\beta=\sum_iw_i a_i,
\]

and

\[
\gamma(N)=\alpha N^2-2N\sum_iw_i b_i
+\sum_iw_i(a_i^2+b_i^2).
\]

This follows by expansion. If \(\alpha=\beta=0\), the weighted quantity is independent of the target's horizontal position \(x\). It consequently cannot distinguish two target points with the same height \(N\) and different horizontal positions. If additionally \(\sum_iw_i b_i=0\), it is independent of the target height as well. The three-anchor invariant is an example of this complete cancellation.

If \(\alpha\) or \(\beta\) is nonzero, a separately obtained value can instead impose a linear or quadratic equation on \(x\). The identity alone does not supply that measured value. This classification applies only to the stated fixed weighted sums of squared Euclidean distances. It is not an impossibility theorem for other geometries, nonlinear combinations, adaptive anchors, or algorithms.

## 7. Paths forward

The same-row theorem gives a precise sufficient output: any nonzero selected-row hypotenuse to certified absolute error \(1/4\). Rounding and one gcd then recover a factor. The adjacent-edge identity and the three-anchor invariant give additional exact targets with explicit precision requirements.

The remaining proof obligation is an evaluator using \(N\) alone that reaches one of these selected quantities with a justified total cost. Selecting the correct row, obtaining any required coordinates, evaluating the quantity, and certifying its error all belong in that cost. The gcd can verify a successful geometric selection; the results above do not yet supply a general higher/lower comparator or a fast row-selection procedure.
