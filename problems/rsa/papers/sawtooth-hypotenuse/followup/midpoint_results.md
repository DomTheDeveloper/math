# Midpoint geometry: exact comparators and false crossings

**By Dom the Developer**

## Scope and coordinates

Assume throughout that \(N=pq\), where \(p>q\ge3\) are distinct odd primes. The even case has the immediate factor 2. All Euclidean lengths below use the mathematical coordinates with unit scales on both axes, rather than distances measured in a stretched chart.

Write \(P_r\) for the \(r\)-th prime and define
\[
B_r=\frac{(r-1)(r-2)}2,\qquad C_r=\frac{r(r-1)}2.
\]
Row \(r\) consists of the samples
\[
(B_r+j,P_rP_j),\qquad 1\le j<r.
\]
Straight segments interpolate consecutive samples within the row. With \(r_*=\pi(p)\) and \(s_*=\pi(q)\), the true product vertex is
\[
V=(x_*,N),\qquad x_*=B_{r_*}+s_*.
\]

For a candidate row prime \(m=P_{r_0}\), set
\[
l=B_{r_0}+1,\qquad t=C_{r_0}.
\]
The known row anchors are
\[
L_m=(l,2m),\quad T_m=(t,mm_-),\quad R_m=(t+1,2m_+),
\]
where \(m_-\) and \(m_+\) are the preceding and following primes.

There are two different eligibility conditions:

1. The odd-semiprime factor range is
   \[
   \sqrt N<p\le N/3.
   \]
   Thus the candidate-prime domain is
   \[
   \mathcal D_N=\{m\text{ prime}:\sqrt N<m\le N/3\}.
   \]
2. An ascending candidate row crosses the line \(y=N\) exactly when
   \[
   2m\le N\le mm_-.
   \]
   Within \(\mathcal D_N\), the lower inequality holds automatically; the upper one is an additional condition.

The true row satisfies both conditions, because \(q\le p_-\). A candidate row can satisfy both without containing a product sample of height \(N\).

When a crossing exists, denote it by \(W_m=(w_m,N)\). If
\[
mP_j\le N\le mP_{j+1},
\]
then
\[
w_m=B_{r_0}+j+
\frac{N-mP_j}{m(P_{j+1}-P_j)}.
\]
At an endpoint this agrees with the corresponding integer sample address. The top endpoint is handled directly by \(w_m=t\).

All counterexamples below grant exact construction of \(W_m\). Their failure is independent of numerical implementation or the cost of locating the neighboring primes.

## 1. Two-anchor distance cancellation

**Proposition 1.** Let \(A=(a,\alpha)\) and \(B=(b,\beta)\) be known anchors with \(b>a\). If \(d_A,d_B\) are their distances from the true point \(V=(x_*,N)\), then
\[
K_{A,B}:=d_A^2-d_B^2-
\big[(N-\alpha)^2-(N-\beta)^2\big]
=2(b-a)\left(x_*-\frac{a+b}{2}\right).
\]
Consequently,
\[
x_*=\frac{a+b}{2}+\frac{K_{A,B}}{2(b-a)}.
\]

**Proof.** Expand
\[
d_A^2=(x_*-a)^2+(N-\alpha)^2,\quad
d_B^2=(x_*-b)^2+(N-\beta)^2.
\]
Subtracting removes \(x_*^2\), and removing the known vertical terms leaves
\[
(x_*-a)^2-(x_*-b)^2
=2(b-a)x_*+a^2-b^2.
\]
This is the asserted identity. \(\square\)

For distances to the vertical guide lines \(x=a\) and \(x=b\), the vertical correction is absent:
\[
\operatorname{dist}(V,x=a)^2-\operatorname{dist}(V,x=b)^2
=2(b-a)\left(x_*-\frac{a+b}{2}\right).
\]

Two measured distances therefore determine the horizontal coordinate on the already known line \(y=N\). A third distance can check consistency. The anchors themselves do not provide the measured radii.

### Precision

Put \(\Delta=b-a\). An estimate satisfying
\[
|\widehat K-K|<\Delta
\]
determines the integer \(x_*\) by rounding, because the induced coordinate error is less than \(1/2\).

If the raw distances are estimated with errors at most \(\epsilon_A,\epsilon_B\), the error in their squared difference is at most
\[
2d_A\epsilon_A+\epsilon_A^2+
2d_B\epsilon_B+\epsilon_B^2.
\]
This must be included when an algorithm supplies ordinary lengths rather than squared lengths or their corrected difference directly.

## 2. An exact signed row-boundary comparator

**Proposition 2.** For the adjacent anchors \(T_m,R_m\), define
\[
K_{T,R}
=d_T^2-d_R^2-
\big[(N-mm_-)^2-(N-2m_+)^2\big].
\]
Then
\[
K_{T,R}=2x_*-2t-1,
\]
which is an odd integer, and
\[
K_{T,R}<0\iff p\le m,\qquad
K_{T,R}>0\iff p>m.
\]

**Proof.** Proposition 1 applies with \(a=t,b=t+1\). Rows are ordered by their larger prime; every address through row \(r_0\) is at most \(t\), and every subsequent address is at least \(t+1\). Thus \(p\le m\) is equivalent to \(x_*\le t\). \(\square\)

An error strictly below 1 in this statistic suffices for its sign. A divisibility check \(m\mid N\) should be performed first: if it succeeds, a factor has already been found. Otherwise the negative case means \(p<m\).

The exact oracle target is therefore a function of the current input and candidate:
\[
(N,m)\longmapsto\operatorname{sgn}K_{T,R}(N,m).
\]
The candidate \(m\) is an input or part of the search state; calling the adaptive comparator a function of \(N\) alone would leave that state implicit.

## 3. Wider anchors give a larger signed gap

**Proposition 3.** Suppose \(r_0\ge3\), and put
\[
d=t-l=r_0-2>0,\qquad c=(l+t)/2.
\]
For the candidate \(L/T\) anchors,
\[
K_{L,T}
=d_L^2-d_T^2-
\big[(N-2m)^2-(N-mm_-)^2\big]
=2d(x_*-c).
\]
If \(m\nmid N\), then
\[
p<m\Longrightarrow K_{L,T}\le-d(d+2),
\]
\[
p>m\Longrightarrow K_{L,T}\ge d(d+2).
\]

**Proof.** The identity is Proposition 1. Since \(m\) is not a factor, the true point is outside the candidate row. An earlier row has \(x_*\le l-1\), while a later row has \(x_*\ge t+1\). Substitution gives the two bounds. \(\square\)

Hence additive error below \(d(d+2)\) is enough for this sign after the divisibility check. Choosing wider anchors improves the conditioning of the desired measurement. It does not supply the unknown true-point distances.

## 4. Substituting a candidate crossing changes the answer

Applying the preceding formulas to \(W_m=(w_m,N)\) gives
\[
K_{A,B}(W_m)
=2(b-a)\left(w_m-\frac{a+b}{2}\right).
\]
This reconstructs \(w_m\), not \(x_*\). All three distances from a false crossing are internally consistent, so an additional anchor does not identify the substitution.

A crossing inside a segment has a noninteger address and is not a product sample. Within a row, integer crossing addresses occur only at sample endpoints. Verifying a candidate sample or checking divisibility does not by itself supply a direction toward a different row.

### A boundary counterexample

For \(N=115=23\cdot5\), the true point is
\[
V=(31,115).
\]
The first ascending row that reaches height 115 is the candidate \(m=13\): row 11 stops at 77, while row 13 reaches 143. Its crossing is
\[
W_{13}=\left(14+\frac6{13},115\right),
\]
between \((14,91)\) and \((15,143)\). Since \(t=15\),
\[
K_{T,R}(V)=31>0,\qquad
K_{T,R}(W_{13})=-\frac{27}{13}<0.
\]
The easy crossing gives the opposite search direction.

### A center counterexample

For \(N=77=11\cdot7\), the true address is \(x_*=10\). Candidate row 13 has \(l=11,t=15,c=13,d=4\), and
\[
w_{13}=13+\frac6{13}.
\]
Thus
\[
K_{L,T}(V)=-24,\qquad K_{L,T}(W_{13})=\frac{48}{13}>0.
\]
Substituting the crossing also reverses the center-based direction.

## 5. The near-integer hypotenuse property extends to every crossing

Let
\[
c_0=\sqrt{26}-5=0.099019513592784\ldots.
\]

**Endpoint lemma.** For a row prime \(m\) and a prime \(q<m\), let
\[
a=\pi(q)-1,\qquad b=m(q-2),\qquad H=\sqrt{a^2+b^2}.
\]
Then
\[
0\le H-b\le c_0.
\]
The lower equality holds at \(q=2\). The upper equality holds only at \(m=5,q=3\).

**Proof.** At \(q=2\) both legs vanish. For \(q\ge3\), rationalization gives
\[
H-b=\frac{a^2}{H+b}<\frac{a^2}{2b}.
\]
For \(q=3\), \(a=1\), and \(\sqrt{m^2+1}-m\) decreases with \(m\ge5\); its maximum is \(c_0\). For \(q=5\), \(a=2,m\ge7\), so \(H-b<2/21<c_0\). For \(q=7\), \(a=3,m\ge11\), so \(H-b<9/110<2/21\).

For prime \(q\ge11\), counting the possible residue classes modulo 6 gives \(a\le(q+2)/3\), while \(m\ge q+2\). Therefore
\[
H-b<
\frac{(q+2)^2}{18m(q-2)}
\le\frac{q+2}{18(q-2)}
\le\frac{13}{162}<\frac2{21}<c_0.
\]
This proves the claim and the equality case. \(\square\)

**Proposition 4 (convex extension).** Every interpolated crossing of an ascending candidate row satisfies
\[
0\le |L_mW_m|-(N-2m)\le c_0.
\]

**Proof.** On one segment, parameterize the vector from \(L_m\) to the segment point as \(u(\lambda)=(a(\lambda),b(\lambda))\), \(0\le\lambda\le1\), with both coordinates affine. The function
\[
\delta(\lambda)=\|u(\lambda)\|-b(\lambda)
\]
is convex, since a norm is convex and \(b\) is affine. Consequently,
\[
\delta(\lambda)\le
(1-\lambda)\delta(0)+\lambda\delta(1)\le c_0
\]
by the endpoint lemma. The lower bound follows from \(b(\lambda)\ge0\) and \(\|u(\lambda)\|\ge b(\lambda)\). Apply this to every segment. \(\square\)

For integer \(N\), the vertical leg \(N-2m\) is an integer. Hence
\[
\left\lfloor|L_mW_m|\right\rfloor
=\operatorname{round}|L_mW_m|
=N-2m.
\]
The inversion
\[
\frac{N-\operatorname{round}|L_mW_m|}{2}
\]
therefore returns the already selected candidate \(m\), whether or not it divides \(N\).

For example,
\[
N=115,\ m=13:\quad
|L_mW_m|^2=\frac{1340674}{169},\quad
|L_mW_m|=89.06729056461025\ldots;
\]
rounding returns 89 and inversion returns the nonfactor 13. Likewise,
\[
N=91,\ m=17:\quad
|L_mW_m|^2=\frac{940330}{289},\quad
|L_mW_m|=57.041537709124334\ldots;
\]
inversion returns the nonfactor 17.

Even selecting the crossing with the smaller correction need not select the true row. For \(N=91\), the wrong row-17 correction is approximately \(0.041538\), smaller than the true row-13 correction
\[
\sqrt{4234}-65=0.069193939990\ldots.
\]
The near-integer property is therefore not a fingerprint of the correct product sample.

## 6. A counterexample at the unique literal middle: N = 51

Let \(N=51=17\cdot3\). The candidate domain is exactly
\[
\mathcal D_{51}=\{11,13,17\},
\]
because \(\sqrt{51}<m\le17\). All three rows cross \(y=51\): their lower endpoints are 22, 26, 34, and their peaks are 77, 143, 221. Filtering to rows that cross the target height does not change the list.

Thus \(m=13\) is the unique literal middle candidate. The true point is
\[
V=(17,51).
\]
Candidate row 13 has
\[
L=(11,26),\quad T=(15,143),\quad R=(16,34),
\]
and its crossing, between \((12,39)\) and \((13,65)\), is
\[
W=\left(12+\frac6{13},51\right)=\left(\frac{162}{13},51\right).
\]

The row-center comparator has \(c=13,d=4\):
\[
K_{L,T}(V)=8(17-13)=32>0,
\]
\[
K_{L,T}(W)=8\left(\frac{162}{13}-13\right)
=-\frac{56}{13}<0.
\]
The row-boundary comparator also reverses:
\[
K_{T,R}(V)=2(17)-31=3>0,
\]
\[
K_{T,R}(W)=2\left(\frac{162}{13}\right)-31
=-\frac{79}{13}<0.
\]
Both false-crossing comparisons discard the later true row 17.

The false triangle has legs \(19/13\) and 25:
\[
|LW|^2=25^2+\left(\frac{19}{13}\right)^2
=\frac{105986}{169}.
\]
It rounds to 25, so its hypotenuse inversion returns 13, which does not divide 51.

This example requires no choice between upper and lower median conventions.

## 7. A balanced example that fails after a correct first step: N = 143

Let \(N=143=13\cdot11\). Its candidate-prime domain is
\[
[13,17,19,23,29,31,37,41,43,47].
\]
Every listed row crosses \(y=143\): the first peak is \(13\cdot11=143\), subsequent peaks increase, and every lower endpoint is below 143.

Use the lower median, meaning zero-based index \(\lfloor(M-1)/2\rfloor\) in a sorted list of length \(M\).

The initial lower median is \(m=29\). Here \(l=37,t=45,c=41\), and the candidate crossing is
\[
w_{29}=38+\frac{28}{29}<41,
\]
between heights \(29\cdot3=87\) and \(29\cdot5=145\). The center-crossing heuristic sends the search earlier, which is correct. Its remaining candidate list is
\[
[13,17,19,23].
\]

The lower median is now \(m=17\), with \(l=16,t=21,c=18.5\). Its crossing is
\[
w_{17}=19+\frac6{17}>18.5,
\]
between heights \(17\cdot7=119\) and \(17\cdot11=187\). The heuristic sends the search later.

But the true vertex is \(V=(15,143)\), in the earlier row 13. The exact statistics are
\[
K_{L,T}(V)=10(15-18.5)=-35,
\]
\[
K_{L,T}(W_{17})
=10\left(19+\frac6{17}-18.5\right)
=\frac{145}{17}>0.
\]
The second step discards the correct factor, despite an initially correct step and balanced prime factors.

## 8. Exact connection with the finite integral selector

For a candidate prime \(m\in\mathcal D_N\), so that
\(\sqrt N<m\le N/3\), define
\[
b=\left\lfloor\frac{N-1}{m}\right\rfloor.
\]
These domain assumptions ensure \(2\le b<\sqrt N\); the displayed prefix integral below therefore has correctly ordered limits.
Then
\[
p>m
\iff q<\frac Nm
\iff q\le b.
\]
Since \(b<\sqrt N<p\), the interval \([2,b]\) contains a divisor of \(N\) exactly when it contains \(q\).

An elementary exact reference for this same predicate is
\[
G_N(b)=\gcd(N,b!)=
\begin{cases}
q,&q\le b,\\
1,&q>b.
\end{cases}
\]
Indeed, \(p>b\) means the prime \(p\) does not divide \(b!\), while the prime \(q\) divides it exactly when \(q\le b\). The squarefree semiprime promise gives the displayed gcd values. Consequently \(G_N(b)>1\) is equivalent to \(p>m\). This is an exact arithmetic specification, not a constant-cost evaluation claim for the factorial or its needed residue. The input and current threshold determine the expression without true-vertex coordinates.

Thus the true distance-based HILO sign is equivalent to the divisor-prefix decision already proved in the calculus paper. With
\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t),\quad
n=\lfloor\log_2N\rfloor+1,\quad \beta=4N^2n,
\]
and
\[
J_N(b)=\int_{3/2}^{b+1/2}e^{-\beta E_N(t)}\,dt,
\]
the paper's finite-gap theorem gives
\[
p\le m\Longrightarrow J_N(b)\le N^{-7},
\]
\[
p>m\Longrightarrow J_N(b)\ge2N^{-7}.
\]
Certified absolute error at most \(1/(4N^7)\) permits comparison with \(3/(2N^7)\).

This supplies an exact mathematical bridge between the geometric and integral formulations. It does not establish a fast certified evaluator for either formulation.

## 9. Query count and proof obligations

Given an ordered candidate list and a correct comparator, binary search needs logarithmically many comparisons. Since the number of candidates is at most \(N\), this is \(O(n)\) queries for an \(n\)-bit input. That is a query bound.

A complete runtime must include candidate construction, prime indices and anchor coordinates, evaluation of the true-point statistic or a proved substitute, certified precision, preprocessing, and verification. No polynomial runtime for those operations is established by the distance-cancellation identity.

The remaining proof target is concrete:

- Construct an efficiently evaluated function of \(N\) and the current candidate \(m\) whose sign agrees uniformly with \(K_{T,R}\), or with the widened-gap \(K_{L,T}\) after the divisibility check.
- Alternatively, evaluate the equivalent finite prefix integral with its certified gap at a proved efficient total cost.
- If a constructed crossing, surrogate curve, or approximate point is used, prove that its resulting sign agrees with the true target sign on every allowed input. The canonical interpolated crossing fails this requirement, including at the unique literal middle.

The convex-extension theorem rules out the shared near-integer hypotenuse property as a selector. It does not rule out a different global measurement with a new, proved selection guarantee.

## 10. Squared-hypotenuse integrality is an exact membership test

**Proposition 5.** Let \(N=pq\) satisfy the odd distinct-prime assumptions, let \(m\in\mathcal D_N\), and suppose its ascending row crosses \(y=N\) at \(W_m=(w_m,N)\). Put
\[
K=|W_m-L_m|^2.
\]
Then
\[
\boxed{
K\in\mathbb Z
\iff w_m\in\mathbb Z
\iff m\mid N
\iff m=p.
}
\]

**Proof.** Write \(a=w_m-l\) and \(b=N-2m\). Linear interpolation between integer samples makes \(a\) rational; \(b\) is an integer. Thus \(K=a^2+b^2\) is an integer exactly when \(a^2\) is an integer. A rational number whose square is an integer is itself an integer: writing it in lowest terms \(a=u/v\), \(v>0\), the condition \(v^2\mid u^2\) forces \(v=1\). Hence \(K\in\mathbb Z\) is equivalent to \(w_m\in\mathbb Z\).

Each segment joins consecutive integer addresses. Its only integer addresses are its endpoints. Therefore an integer crossing address is a sample \(N=mt\), where \(t<m\) is prime, and in particular \(m\mid N\).

Conversely, \(m\mid pq\) and \(m>\sqrt N>q\) force \(m=p\). The quotient \(N/m=q\) is a prime below \(m\), so the crossing is a row sample and its address is an integer. \(\square\)

The proposition includes a crossing at the top endpoint. Under the odd-\(N\) assumptions it does not meet the bottom endpoint \(N=2m\). The same endpoint reasoning handles that bottom endpoint if even products are considered separately.

The semiprime promise matters for the converse. For example, \(N=117\), \(m=13\) gives \(m\mid N\), but the quotient is the composite 9. Its crossing is \(w_m=14.5\), between heights 91 and 143, and
\[
|W_m-L_m|^2=91^2+(7/2)^2=33173/4
\]
is not an integer.

For the stated semiprime domain, integrality is therefore an exact test that the candidate is the selected row. It supplies no earlier/later direction after a negative answer. Directly checking \(N\bmod m\) already performs the same membership test. An approximate noninteger squared length is not an exact integrality certificate without a separate error analysis.

## 11. The convex extension holds relative to every sample anchor

**Lemma 6 (sharp sample-chord bound).** For two distinct samples in any prime row \(m\), let \(H\) be their Euclidean distance and \(b\) their vertical separation. Then
\[
0<H-b\le c_0=\sqrt{26}-5.
\]

**Proof.** If one smaller-prime label is 2, this is the endpoint lemma in Section 5. Otherwise let the two labels be odd primes \(u<v<m\), and write
\[
d=v-u,\qquad a=\pi(v)-\pi(u),\qquad b=md.
\]
In the interval \((u,v]\), every three consecutive odd integers include a multiple of 3 greater than 3. Thus \(a\le(d+2)/3\). Also \(m\ge v+2\ge d+5\). Rationalization gives
\[
H-b<\frac{a^2}{2md}
\le\frac{(d+2)^2}{18d(d+5)}
\le\frac4{63}<c_0.
\]
Here \(d\ge2\); the penultimate inequality is equivalent to
\((d-2)(d+14)\ge0\). The only sharp equality case comes from the row-5 samples with labels 2 and 3, as already established. \(\square\)

**Proposition 7 (any-anchor decoder).** Fix any sample anchor
\[
A_j=(B_{r_0}+j,mt),\qquad t=P_j<m,
\]
and any point \(W=(w,N)\) on the same ascending interpolated row. Then
\[
0\le |W-A_j|-|N-mt|\le c_0.
\]
For integer \(N\),
\[
\boxed{\operatorname{round}|W-A_j|=|N-mt|},
\]
\[
\boxed{
\gcd\!\left(N,\operatorname{round}|W-A_j|\right)
=\gcd(N,mt).
}
\]

**Proof.** On any sample-to-sample segment, the vertical displacement from the fixed sample anchor has a constant sign. The anchor is itself a sample, so its height cannot lie strictly inside any other segment's height interval. On each segment, therefore, \(|y-mt|\) is affine.

The norm \(|W-A_j|\) is convex along that segment. Subtracting the affine vertical displacement preserves convexity. The excess is at most the larger endpoint excess, bounded by Lemma 6, with excess zero when an endpoint is the anchor. The lower bound follows because Euclidean distance is at least the absolute vertical component.

When \(N\) is an integer, \(|N-mt|\) is an integer. Since \(c_0<1/2\), nearest-integer rounding recovers it. Finally,
\[
\gcd(N,|N-mt|)=\gcd(N,mt).
\]
\(\square\)

A certified raw-length error of at most \(1/4\) still suffices for the same rounding, since \(1/4+c_0<1/2\).

### What this decoder tests

The gcd is determined by the prime factors of the supplied anchor height \(mt\). For the current odd-semiprime domain:

- If \(m=p\) and \(t\ne q\), the gcd is \(p\).
- If \(m=p\) and \(t=q\), then \(W=A_j\), the length is zero, and the gcd is \(N\).
- If \(m\ne p\), then \(m\) is not a factor and the gcd is \(\gcd(N,t)\). It can equal \(p\) or \(q\) when the chosen anchor label \(t\) happens to be that factor; otherwise it is 1.
- For the left anchor \(t=2\), odd \(N\) gives gcd \(p\) on the selected row and 1 on every false eligible row.

Thus a wrong row can still produce a nontrivial gcd through an anchor whose label is already a factor. This is a test of the chosen primes \(m,t\), and it is directly evaluable as \(\gcd(N,mt)\) once those anchors are supplied. The identity does not select an anchor or provide a higher/lower direction.

## 12. Scope of the bounded exact verification

The verifier uses 25 fixed primes from 2 through 97; 101 serves only as a next-prime sentinel. Every target is constructed from supplied factors. Its 300 target pairs have largest product \(97\cdot89=8633\).

A read-only recomputation reproduced the reported sections of the verification record:

| Check | Reported scope |
|---|---:|
| Ordered target/anchor nonzero same-row checks | 4,600 |
| Such chords with target \(q=2\) | 276 |
| Ordered adjacent-sample checks | 552 |
| Odd target pairs in the crossing sweep | 276 |
| Height-eligible candidate crossings | 3,186 |
| Correct / false crossing rows | 276 / 2,910 |
| Sample-anchor diagonals at those crossings | 54,266 |
| Three-anchor invariant combinations | 6,300 |
| Selected / wrong candidate rows in those combinations | 294 / 6,006 |

The crossing sweep uses the fixed-prime condition \(m\le97\) and the height condition \(2m\le N\le mm_-\). It is not restricted to the narrower possible-factor bound \(m\le N/3\). The literal-middle \(N=51\) and \(N=143\) traces separately enforce \(m^2>N\) and \(3m\le N\), and confirm that every listed row crosses the target height.

All calculations use integers, rational fractions, integer square roots, and gcds. The sharp \(c_0\) inequality is checked directly on sample chords. The interpolated-diagonal sweep checks the \(1/8\) excess inequality and exact rounding/gcd identities; the sharper \(c_0\) extension is established by the convexity proof. These finite checks audit the formulas and examples. They are not runtime benchmarks or proofs by exhaustive search.

## 13. Paths forward

The two additions sharpen what is available: squared-length integrality supplies an exact membership test, and every sample-anchor gcd reduces to divisibility by its supplied anchor primes. A fast selector still needs a uniformly justified direction or a certified interval exclusion when the current candidate fails. The next evaluator must retain information about the true product sample and account for anchor construction, precision, and total work; the false-crossing and literal-middle counterexamples specify concrete tests that any proposed replacement must pass.
