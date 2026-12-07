# What a Selected Rectangle Perimeter Contains

**Dom the Developer** · December 7, 2026

## Scope

Assume \(N=pq\), with distinct odd primes \(p>q\ge3\), and put
\[
b=\pi(q)-1,\qquad h=N-2p=p(q-2),\qquad
S=b+h=P_{\rm rect}/2.
\]
The preceding note proves \(1\le b\le(q-1)/2<q<p\), \(\gcd(N,b)=1\), and \(\gcd(N,h)=p\).

This continuation proves new classifications and conditional recovery statements. Its main positive result is a rational, normalized rectangle-perimeter target whose constant-accuracy evaluation is polynomially equivalent to factoring the promised input, without assuming cheap prime counting in the reverse direction. It does not evaluate that target from \(N\).

No arbitrary-input solver, large-key experiment, or new Lean formalization accompanies this note. Numerical examples below use fixed supplied small factors.

## 1. A sum loses the larger factor

**Theorem 1 (exact gcd classification).** For every integer \(\lambda\), let
\[
S_\lambda=b+\lambda h.
\]
Then
\[
\boxed{
\gcd(N,S_\lambda)=
\begin{cases}
q,&2\lambda p\equiv b\pmod q,\\
1,&2\lambda p\not\equiv b\pmod q.
\end{cases}
}
\]
In particular, the gcd can never equal the larger prime \(p\), nor the entire input \(N\).

**Proof.** Modulo \(p\), the height vanishes and \(S_\lambda\equiv b\not\equiv0\). Modulo \(q\), one has \(h=p(q-2)\equiv-2p\), so \(S_\lambda\equiv b-2\lambda p\). These are the only two prime divisors of \(N\). The conclusion holds even for negative \(S_\lambda\), with the usual nonnegative gcd. \(\square\)

For the ordinary rectangle, \(\lambda=1\). Since \(N\) is odd, multiplication by \(2\) does not change its gcd:
\[
\gcd(N,P_{\rm rect})=\gcd(N,S).
\]
Thus the rectangle-perimeter gcd succeeds exactly when \(2p\equiv b\pmod q\). This differs from the selected-area identity \(\gcd(N,bh)=p\), which works uniformly under the promise.

| Supplied \(N=pq\) | \(b\) | \(h\) | \(S=b+h\) | \(\gcd(N,S)\) |
| --- | ---: | ---: | ---: | ---: |
| \(15=5\cdot3\) | 1 | 5 | 6 | 3 |
| \(21=7\cdot3\) | 1 | 7 | 8 | 1 |
| \(91=13\cdot7\) | 3 | 65 | 68 | 1 |
| \(143=13\cdot11\) | 4 | 117 | 121 | 11 |

## 2. Polynomial height weights cannot make this gcd universal

**Theorem 2 (a restricted obstruction).** Let \(f\in\mathbb Z[X]\) be any fixed integer polynomial. The rule
\[
\gcd\bigl(N,b+f(N)h\bigr)
\]
fails to return a nontrivial factor on at least one of the two supplied inputs \(N=15\) and \(N=21\).

**Proof.** Both inputs have \(q=3,b=1\). Their heights are \(5\) and \(7\). Since both inputs are divisible by \(3\),
\[
f(15)\equiv f(21)\equiv f(0)=c\pmod3.
\]
The two gcd arguments therefore have residues \(1+2c\) and \(1+c\) modulo \(3\). For \(c=0\), neither vanishes; for \(c=1\), only the first vanishes; for \(c=2\), only the second vanishes. Theorem 1 excludes the larger factor in both cases. At least one gcd is \(1\). \(\square\)

This theorem applies only to the displayed family: a unit coefficient on \(b\) and an integer-polynomial weight \(f(N)\) on \(h\). It is not an impossibility theorem for arbitrary functions of \(N\), nonlinear combinations of measurements, algorithms using additional data, or factoring itself. The case distinction cannot be generalized to those classes without a separate proof.

One special case is immediate: choosing a weight divisible by \(N\), such as \(f(N)=N^k\) for \(k\ge1\), always leaves gcd \(1\), since the argument is congruent to \(b\) modulo \(N\).

### A fixed finite bank also fails on balanced pairs

**Theorem 2A (balanced failures for every fixed finite bank).** Fix \(K\ge1\) and integer polynomials \(f_1,\ldots,f_K\). For infinitely many factor bit lengths \(\ell\), there are distinct odd primes
\[
2^{\ell-1}<q<p<2^\ell
\]
such that, with \(N=pq\) and the corresponding selected \(b,h\),
\[
\boxed{\gcd\bigl(N,b+f_j(N)h\bigr)=1
\quad\text{for every }1\le j\le K.}
\]
The two factors have the same bit length and satisfy \(p<2q\).

**Elementary prime-count lemma.** For every fixed integer \(M\), infinitely many dyadic intervals \([2^k,2^{k+1})\) contain more than \(M\) primes.

To prove the lemma, first recall the elementary divergence of the sum of reciprocal primes, with its proof included here. If \(\sum_p1/p\) converged, then
\[
-\log(1-1/p)\le2/p
\]
would bound all finite Euler products \(\prod_{p\le X}(1-1/p)^{-1}\). Expanding their geometric series and using unique prime factorization gives
\[
\sum_{n\le X}\frac1n
\le\prod_{p\le X}(1-1/p)^{-1}.
\]
The harmonic sum is unbounded, a contradiction. Now if every sufficiently late dyadic interval contained at most \(M\) primes, its reciprocal-prime contribution would be at most \(M/2^k\), making the reciprocal-prime sum converge. This proves the lemma.

**Proof of Theorem 2A.** Apply the lemma with \(M=K+1\). Choose an interval containing at least \(K+2\) primes, and let \(q\) be its smallest prime. There are at least \(K+1\) larger prime choices \(p\) in the same interval. All are in \((q,2q)\), so their residues modulo \(q\) are distinct.

For each \(j\), because \(q\mid N\),
\[
f_j(N)\equiv f_j(0)\pmod q.
\]
By Theorem 1, the \(j\)-th gcd can be nontrivial only if
\[
2f_j(0)p\equiv b\pmod q.
\]
If \(f_j(0)\equiv0\pmod q\), this has no solution because \(b\not\equiv0\). Otherwise it specifies exactly one residue class, eliminating at most one of the available prime choices. The \(K\) polynomials eliminate at most \(K\) choices; at least one of the \(K+1\) choices remains, and every gcd is \(1\). Infinitely many qualifying dyadic intervals give the asserted infinitely many bit lengths. \(\square\)

The polynomials and their number are fixed independently of \(N\); evaluating those fixed polynomials at \(N\) is allowed. The outputs covered are exactly these weighted-measurement gcds. The theorem does not cover a bank whose polynomials or membership are chosen from the input, growing banks, weights depending on other measurements, nonlinear combinations, or additional computations. It gives no explicit failure at a prescribed bit length such as exactly 2048; the elementary infinitude argument supplies no effective numerical threshold here. It is not a general factoring lower bound.

## 3. A rank-free interval from the selected perimeter

Suppose the exact selected integer \(S\) is supplied. Define
\[
D=N-S=2p-b.
\]
Because \(b<p/2\), one has
\[
\frac32p<D<2p,\qquad D>0.
\]
The elementary base bound gives a certified interval without any prime-counting query.

**Theorem 3 (arithmetic enclosure).**
\[
\boxed{
\frac D2<p\le
U(N,D):=
\frac{2D-1+\sqrt{(2D-1)^2+16N}}8.
}
\]
In addition,
\[
0<p-\frac D2=\frac b2<\frac{\sqrt N}{4},
\qquad
b\equiv2-D\pmod4.
\]

**Proof.** The lower bound follows from \(b>0\). Since \(b\le(q-1)/2\) and \(q=N/p\),
\[
2p-D=b\le\frac{N/p-1}{2}.
\]
Multiplying by \(2p>0\) gives
\[
4p^2+(1-2D)p-N\le0.
\]
The positive root is \(U(N,D)\), proving the enclosure. The width statement uses \(b\le(q-1)/2<\sqrt N/2\). Finally \(2p=D+b\) and \(p\) is odd, so \(D+b\equiv2\pmod4\). \(\square\)

The enclosure is inexpensive to represent and certify using integer arithmetic and square-root bounds. The guaranteed width supplied here is only \(O(\sqrt N)\), not a polynomial-in-\(\log N\) guarantee. This is not a lower bound on every possible way to decode the sum. Stronger analytic information about \(b\) could tighten the interval, but its evaluation cost and absolute error would have to be supplied.

More generally, if an independent certified bound \(b\le B\) is available, the possible odd \(p=(D+b)/2\) correspond to at most \(\lfloor B/4\rfloor+1\) base values in one residue class modulo \(4\). This is a bound on an explicitly restricted candidate set. No claim is made that a polynomial-size \(B\) is available for every input.

An approximation to the raw rectangle perimeter with error strictly below \(1\) already gives \(S\) by dividing by \(2\) and rounding. The challenge in this section is decoding the sum, not representing it to many fractional places.

## 4. A monotone decoder with an explicit prime-counting oracle

The sum is sufficient if the cost of prime counting is made an explicit additional assumption.

For integers \(m\) with \(3\le m\le\lfloor\sqrt N\rfloor\), define
\[
J_{N,D}(m)=m\bigl(D+\pi(m)-1\bigr)-2N.
\]
At the true smaller prime,
\[
J_{N,D}(q)=q(D+b)-2N=0.
\]
Moreover,
\[
J_{N,D}(m+1)-J_{N,D}(m)
=D+\pi(m)-1+(m+1)(\pi(m+1)-\pi(m))>0.
\]
Thus \(J\) is strictly increasing, and its unique zero is \(q\).

**Conditional consequence.** A supplied selected \(S\), together with an oracle evaluating \(\pi(m)\) on the stated interval, identifies \(q\) with \(O(\log N)\) monotone comparisons. Each comparison uses \(O(\log N)\)-bit arithmetic in addition to the prime-counting call.

This statement makes the missing cost explicit:
\[
T_{\rm decode}
=O\!\left((\log N)\,[T_\pi(\sqrt N)+\operatorname{poly}(\log N)]\right)
\]
if \(T_\pi(\sqrt N)\) is a uniform upper bound on the relevant oracle evaluations. The statement assumes neither that this bound is polynomial nor that the selected \(S\) is already an inexpensive function of \(N\).

The monotonicity is a proof about this selected-perimeter equation. It does not authorize substituting an unrelated candidate perimeter for \(S\); that substitution changes the zero being sought.

## 5. A normalized rational perimeter has a clean equivalence

The unscaled perimeter contains a full prime-rank term. An input-dependent change of scale makes that term uniformly small.

Let
\[
C_N=2\lceil\sqrt N\rceil
\]
and form the rectangle with side lengths \(b\) and \(C_Nh\). Define its normalized half-perimeter
\[
\boxed{
R(N)=\frac{2(b+C_Nh)}{2C_N}
=h+\frac b{C_N}.
}
\]
Here \(C_N\) is computable from \(N\) alone using an integer square root. Since \(b<\sqrt N/2\),
\[
\boxed{0<R(N)-h=\frac b{C_N}<\frac14.}
\]

**Theorem 4 (constant-accuracy equivalence).** Under the semiprime promise, the following tasks reduce to each other with polynomial bit-cost overhead:

1. Obtain the factors \(p,q\) from \(N\).
2. Obtain a rational estimate \(\widehat R\) satisfying
   \[
   |\widehat R-R(N)|\le\frac14.
   \]

**Proof, estimate to factors.** The triangle inequality gives
\[
|\widehat R-h|
\le|\widehat R-R|+|R-h|
<\frac12.
\]
Rounding gives the integer \(h\), and \(p=(N-h)/2\), \(q=N/p\).

**Proof, factors to estimate.** From the supplied factors compute \(h=N-2p\), and output \(\widehat R=h\). The bound above proves that this estimate has error strictly below \(1/4\). Computing \(\pi(q)\) is unnecessary because the required approximation may omit the entire bounded base term. \(\square\)

The reduction uses the ordinary finite bit model. A dyadic estimate with two fractional bits and \(O(\log N)\) total bits is sufficient to represent an acceptable answer; rounding \(R\) to the nearest multiple of \(1/4\) has error at most \(1/8\). Postprocessing cost includes the length of the returned representation, and no arbitrary exact-real oracle is charged a unit cost.

This differs from claiming that factors permit cheap *exact* evaluation of \(b\), \(S\), or \(R\): exact evaluation still calls for the rank. The approximation task is deliberately specified so that the reverse reduction has a proved cost without any prime-counting assumption.

The same statement may be given in raw perimeter units. If
\[
W(N)=2(b+C_Nh),
\]
then an estimate with
\[
|\widehat W-W|\le C_N/2
\]
suffices after division by \(2C_N\). Given the factors, \(\widehat W=2C_Nh\) satisfies the guarantee because \(2b<C_N/2\). Its magnitude is \(O(N^{3/2})\), so its binary representation still has \(O(\log N)\) bits.

For the supplied examples:

| \(N\) | \(C_N\) | \(R=h+b/C_N\) | \(R-h\) |
| --- | ---: | ---: | ---: |
| 15 | 8 | \(41/8\) | \(1/8\) |
| 21 | 10 | \(71/10\) | \(1/10\) |
| 91 | 20 | \(1303/20\) | \(3/20\) |
| 143 | 24 | \(703/6\) | \(1/6\) |

This establishes a simpler rational target with a two-way cost statement. It does not establish a fast evaluator for that target from \(N\). The unknown selected height remains the dominant term.

## 6. What changed in the classification?

| Measurement or proposal | New conclusion |
| --- | --- |
| Ordinary rectangle-perimeter gcd | Returns \(q\) under an exact congruence, otherwise \(1\); never returns \(p\) |
| Integer-polynomial height weighting followed by one gcd | Cannot work uniformly even on \(N=15,21\) |
| Supplied selected rectangle perimeter | Gives a certified factor interval and residue class without prime counting |
| Selected rectangle perimeter plus a prime-counting oracle | Gives a strictly monotone equation and logarithmically many oracle comparisons |
| Normalized stretched-rectangle perimeter to error \(1/4\) | Is polynomially equivalent to promised factor recovery; the reverse reduction does not need prime counting |

These conclusions concern the stated reductions and constructions. They do not prove a general lower bound on algorithms using perimeters, and they do not yield a fast \(N\)-only evaluator.

## Paths forward

The normalized rational target removes two avoidable complications: an irrational hypotenuse and an uncharged prime-rank computation in the reverse reduction. Its exact cost specification is now clear. The next theorem would have to evaluate \(R(N)\) within \(1/4\) from \(N\) with a uniform total-cost bound, or obtain another selected measurement under a similarly explicit guarantee.

For the ordinary perimeter, further work should target a justified way to tighten the arithmetic interval or to evaluate the required prime-counting comparisons. Any bound must count candidate construction, ranks, precision, preprocessing, and verification. The polynomial-weight obstruction prevents spending further effort on a simple class that already fails on two exact supplied examples.
