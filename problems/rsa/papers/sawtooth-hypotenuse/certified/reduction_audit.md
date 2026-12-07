# Certified Perimeter Recovery and the Cost of Selection

**Dom the Developer** · December 7, 2026

## Scope and computational model

Let \(N=pq\), where \(p>q\ge3\) are distinct odd primes. Set
\[
n=\lfloor\log_2N\rfloor+1,\qquad
b=\pi(q)-1,\qquad h=N-2p,
\]
\[
c_N=\lceil\sqrt N\rceil,\qquad C_N=2c_N,\qquad
R(N)=h+\frac b{C_N}.
\]
The scalar \(R\) is the normalized half-perimeter of a rectangle with sides \(b,C_Nh\). It is uniquely defined by the promised input \(N\), but this definition does not give an efficient evaluator.

All integers have ordinary binary encodings. A supplied rational estimate is \(a/d\), with integer \(a\) and positive integer \(d\); its encoding length is denoted by \(B\). Numerators and denominators need not be reduced. Arithmetic is exact unless an additional error is explicitly included in the guarantee. No exact-real oracle is charged a unit cost.

The earlier quarter-accuracy perimeter equivalence is valid. This note sharpens its geometric bound, states the endpoint convention, distinguishes integer and rational output protocols, and gives the complete conditional bit-cost statement. All new results here are written proofs; no arbitrary-input solver, cryptographic-size run, or new formalization is supplied.

## 1. A sharp elementary bound for the perimeter excess

**Theorem 1.** For every promised input,
\[
\boxed{0<R(N)-h=\frac b{2c_N}\le\frac16.}
\]
Equality occurs, for example, at the supplied inputs \(N=35=7\cdot5\) and \(N=77=11\cdot7\). The constant \(1/6\) is therefore the exact maximum over this promised family.

**Proof.** The base \(b\) counts odd primes at most \(q\). For \(q=3\), one has \(b=1\) and \(c_N\ge4\), so \(b/(2c_N)\le1/8\).

Every larger prime \(q\) is congruent to \(-1\) or \(1\) modulo \(6\).

If \(q=6k-1\), the odd primes counted by \(b\) consist of \(3\) and a subset of the \(2k-1\) integers between \(5\) and \(q\) coprime to \(6\). Thus
\[
b\le2k,\qquad 3b\le6k=q+1.
\]
Since \(p>q\), \(\sqrt{pq}>q\), hence \(c_N\ge q+1\). Therefore \(3b\le c_N\).

If \(q=6k+1\), the analogous candidate count gives
\[
b\le2k+1,\qquad 3b\le6k+3=q+2.
\]
Here \(q+2>3\) is divisible by \(3\), so the next possible odd prime \(p\) is at least \(q+4\). Consequently
\[
pq\ge q(q+4)>(q+1)^2,
\]
and \(c_N\ge q+2\). Again \(3b\le c_N\). This proves \(b/(2c_N)\le1/6\) in every case.

At \(N=35\), \(b=2,c_N=6\); at \(N=77\), \(b=3,c_N=9\). Both attain equality. Positivity follows from \(b\ge1\). \(\square\)

The equality cases can also be classified exactly:
\[
\boxed{R-h=1/6\quad\Longleftrightarrow\quad
N\in\{35,77,143,221,323,437\}.}
\]
For \(q\ge29\), the composite candidate \(25\) is included in the residue-class count, making \(3b<c_N\) in either case above. For the remaining odd primes \(q\le23\), equality requires \(p\le(3b)^2/q\). The respective integer upper bounds for \(q=3,5,7,11,13,17,19,23\) are \(3,7,11,13,17,19,23,25\). The primes strictly above \(q\) and at most those bounds give precisely the six displayed products.

The lower endpoint is not attained: for the family \(q=3\) and unbounded primes \(p\), the excess is \(1/(2\lceil\sqrt{3p}\rceil)\), which tends to zero.

This proof needs no analytic prime-count estimate. It uses only the elementary prime residue classes modulo \(6\).

## 2. The known height lattice and its endpoint convention

Because \(p\) is odd,
\[
\boxed{h\equiv N-2\pmod4.}
\]
Let \(r\in\{0,1,2,3\}\) be the residue of \(N-2\), and put
\[
\mathcal L_N=r+4\mathbb Z.
\]
Define \(D_N(x)\) to be the nearest point of \(\mathcal L_N\), choosing the smaller point if \(x\) is exactly halfway between consecutive points. An exact formula is
\[
D_N(x)=r+4\left\lceil\frac{x-r-2}{4}\right\rceil.
\]
For any \(h\in\mathcal L_N\),
\[
\boxed{D_N(x)=h\quad\Longleftrightarrow\quad -2<x-h\le2.}
\]
The half-open interval is essential to the endpoint theorem below.

## 3. A rational estimate with error at most \(23/12\)

**Theorem 2.** If a supplied rational \(\widehat R\) satisfies
\[
\boxed{|\widehat R-R(N)|\le\frac{23}{12},}
\]
then
\[
\boxed{h=D_N(\widehat R-1/12).}
\]
Consequently the identities \(p=(N-h)/2\) and \(q=N/p\) recover the promised ordered factors.

**Proof.** Write \(\delta=R-h\) and \(e=\widehat R-R\). Theorem 1 gives \(0<\delta\le1/6\), while the estimate promise gives \(-23/12\le e\le23/12\). Therefore
\[
-2<e+\delta-1/12\le2.
\]
This is exactly the decoding interval for \(D_N\). The upper endpoint is permitted because ties are assigned to the smaller lattice point. \(\square\)

### Exact sharpness of this centered rounding rule

At the supplied input \(N=35\), \(h=21\) and \(R=127/6\). At the permitted upper error endpoint,
\[
\widehat R=R+23/12=277/12,
\qquad \widehat R-1/12=23=h+2.
\]
The two neighboring lattice points are \(21\) and \(25\). The stated tie rule returns \(21\).

For any larger error budget, choose a sufficiently small positive \(\eta\) within the additional allowance and set \(\widehat R=R+23/12+\eta\). The same centered rule then rounds upward to \(25\), so it no longer always recovers the selected height. Thus \(23/12\) is sharp for this particular centered nearest-lattice rule on the specified family.

At \(N=35\), that wrong height happens to give the smaller factor through \((35-25)/2=5\). This coincidence does not restore exact height recovery. A supplied example with failure of the direct factor output as well is \(N=77\): here \(h=55\), \(R=331/6\), and the analogous upward misrounding gives \(59\), hence \((77-59)/2=9\), which does not divide \(77\).

This is not an optimality theorem for all algorithms using \(N\). A wider measurement error can be handled by checking several lattice candidates, as shown below. It is also not a lower bound for factoring.

## 4. An integer output protocol permits error \(2\)

The allowed output representation changes the rounding statement.

**Theorem 3.** Suppose the supplied estimate is an integer \(m\), and
\[
\boxed{|m-R(N)|\le2.}
\]
Then the nearest point of \(\mathcal L_N\) to \(m-1/2\) is uniquely \(h\).

**Proof.** Since \(0<R-h<1\), the integer \(m-h\) satisfies
\[
-2<m-h<3.
\]
Thus \(m-h\in\{-1,0,1,2\}\), and
\[
m-1/2-h\in\{-3/2,-1/2,1/2,3/2\}.
\]
Every value is strictly inside the nearest-lattice interval, so no tie occurs. \(\square\)

In fact, the admissible integers are exactly \(h-1,h,h+1,h+2\). This theorem must not be applied to arbitrary rational estimates with error \(2\): a rational output need not lie on the integer grid. The rational and integer protocols are separate sufficient guarantees.

## 5. Wider errors give an explicit lattice-candidate bound

**Theorem 4.** Let \(\varepsilon\ge0\) be a known rational error bound. If
\[
|\widehat R-R(N)|\le\varepsilon,
\]
then the selected height belongs to
\[
\boxed{
\mathcal H=
[\widehat R-\varepsilon-1/6,\,\widehat R+\varepsilon)
\cap\mathcal L_N.
}
\]
This set contains at most
\[
\boxed{K=\left\lceil\frac\varepsilon2+\frac1{24}\right\rceil}
\]
points.

**Proof.** The lower estimate error and \(\delta\le1/6\) give \(h\ge\widehat R-\varepsilon-1/6\). The upper estimate error and \(\delta>0\) give \(h<\widehat R+\varepsilon\). The interval has length \(2\varepsilon+1/6\). A half-open interval of length \(L\) contains at most \(\lceil L/4\rceil\) points of a spacing-\(4\) lattice. \(\square\)

At \(\varepsilon=23/12\), this bound is \(K=1\), recovering Theorem 2's uniqueness statement including its half-open endpoint. At \(\varepsilon=2\), the general rational protocol allows at most two lattice candidates, while Theorem 3 uses the integer-output promise to select the height immediately.

For a larger known budget, intersect with the physical range \(0<h<N\). Each candidate yields an odd integer \(a=(N-h)/2\). Under the semiprime promise, exact divisibility together with \(\sqrt N<a<N\) identifies the unique larger factor. This is conditional postprocessing of supplied measurement information, not an evaluator of that information.

In particular, any error budget bounded by a polynomial in \(n\) permits polynomially many conditional candidates. The constant \(23/12\) is the one-height threshold above; it is not the maximum error allowing polynomial-time conditional recovery.

## 6. Complete finite-encoding complexity

Let \(B\) be the rational estimate's encoding length. In Theorem 2, forming \(\widehat R-1/12\), applying the exact ceiling formula, and extracting \(p,q\) use a constant number of integer operations on \(O(n+B)\)-bit operands. Schoolbook multiplication and division therefore give
\[
\boxed{T_{\mathrm{decode}}=O((n+B)^2),\qquad
S_{\mathrm{decode}}=O(n+B).}
\]
These are conservative bit bounds for ordinary integer arithmetic. They do not count division or an arbitrarily precise real number as a unit-cost operation.

The final identities \(pq=N\), \(p>q>1\), and the expected height can be checked in \(O(n^2)\) bit time. Under the input promise, nontrivial factors are automatically the promised primes; no additional primality-testing assumption is needed for this verification statement.

For Theorem 4, let \(L\) denote the total encoding length of \(N\), \(\widehat R\), and \(\varepsilon\). Exact endpoint calculations and lattice bounds take \(O(L^2)\) time. Sequential verification of at most \(K\) candidates takes
\[
\boxed{T_{\mathrm{decode}}=O(L^2+Kn^2),\qquad
S_{\mathrm{decode}}=O(L+n).}
\]
Clipping to the physical range ensures that candidate values and factor checks use \(O(n)\)-bit numbers. The space bound does not store every candidate simultaneously.

The integer protocol of Theorem 3 naturally has an \(O(n)\)-bit output and an \(O(n^2)\) decoding bound. A rational protocol can likewise require a polynomially bounded, or specifically \(O(n)\)-bit, output encoding. Without such a convention, the returned numerator and denominator can have arbitrarily long encodings, and their reading and processing costs must remain visible.

## 7. A precise equivalence theorem

Let \(\mathcal P\) be the family of products of two distinct odd primes. Consider the following uniform search tasks on \(N\in\mathcal P\):

1. Return the ordered factors \(p>q\).
2. Return a rational \(\widehat R\) whose combined numerator and denominator encoding has length at most \(4n+16\), with \(|\widehat R-R(N)|\le23/12\).
3. Return an integer \(m\) with \(|m-R(N)|\le2\).

**Theorem 5.** These three tasks have deterministic reductions to one another with polynomial bit-cost overhead. The measurement-to-factor overhead is \(O(n^2)\) for the stated \(O(n)\)-bit representations.

**Proof.** Theorem 2 reduces task 2 to task 1, and Theorem 3 reduces task 3 to task 1. Conversely, task 1 computes \(h=N-2p\) in \(O(n)\) bit time. Outputting \(h\) satisfies both measurement promises because
\[
|h-R(N)|\le1/6.
\]
This output has \(O(n)\) bits. No evaluation of \(\pi(q)\), \(b\), or even the scale \(C_N\) is needed in the reverse reduction. \(\square\)

The tasks are relations with potentially several valid estimates. The forward guarantees hold for every estimate satisfying the selected protocol, not just a favorable estimate chosen using the factors. The explicit bound \(4n+16\) is a convenient fixed linear encoding convention; it is not a minimality claim, and the integer output \(h\) always satisfies it.

If an evaluator for task 2 or 3 has total bit cost \(T_R(n)\), then
\[
\boxed{T_{\mathrm{factor}}(n)\le T_R(n)+O(n^2).}
\]
This is the full conditional bound. No new bound for \(T_R(n)\) is established here. If only a general \(B(n)\)-bit rational output is promised, the correct overhead is instead \(O((n+B(n))^2)\).

The wider-error statement similarly retains the evaluator and error-specification costs:
\[
T_{\mathrm{factor}}(n)
\le T_{R,\varepsilon}(n)+O(L(n)^2+K(n)n^2).
\]
Polynomial error, encoding size, and evaluator time would imply polynomial factoring. The implication is a reduction theorem, not a construction of the evaluator.

## 8. A conditional corollary for 1024-bit factors

The universal results already apply to every promised 2048-bit input, without assumptions on closeness, smoothness, or a small factor. With the additional explicit condition \(q\ge2^{1023}\), the perimeter excess has a smaller sufficient bound.

Rosser and Schoenfeld's Corollary 1, equation (3.6), gives
\[
\pi(x)<1.25506\frac{x}{\log x}\qquad(x>1).
\]
Using this established bound, \(q<\sqrt N\), and \(b<\pi(q)\), we obtain
\[
0<R-h<\frac{0.62753}{\log q}
\le\frac{0.62753}{1023\log2}
<\frac1{1024}.
\]
For the final strict inequality, \(\log2>2/3\) gives \(1023\log2>682\), and the exact integer comparison is
\[
62753\cdot1024=64259072<68200000.
\]
The elementary logarithm inequality follows, for example, by differentiating \(\log x-2(x-1)/(x+1)\), whose derivative is positive for \(x>1\).

**Corollary 6.** Under this additional size condition, a rational estimate satisfying
\[
\boxed{|\widehat R-R|\le\frac{4095}{2048}}
\]
recovers the height by nearest-lattice rounding of
\[
\boxed{\widehat R-\frac1{2048}.}
\]
The total distance to \(h\) is strictly below \(2\), so there is no tie. This is a convenient dyadic sufficient budget, not a sharp bound for the size-restricted family.

The cited source is J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois Journal of Mathematics 6(1), 1962, 64–94, [DOI 10.1215/ijm/1255631807](https://doi.org/10.1215/ijm/1255631807). Equation (3.6) on page 69 was checked in the [primary scan](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6).

The corollary applies, in particular, when both distinct prime factors have 1024 bits. It supplies no measurement evaluator or runtime measurement. Calling an input cryptographically secure does not provide the additional selected measurement required by the reduction.

## 9. What a complexity comparison must prove

Let \(F(n)\) be a comparison algorithm's stated complexity in an agreed model. A strict asymptotic improvement from this route requires a bound on
\[
T_R(n)+O(n^2),
\]
or on the complete wider-error expression. A bound on the decoder alone cannot establish the comparison.

For example, if a new evaluator had a proved polynomial uniform bound and polynomial output length, the reductions would yield a polynomial uniform factoring algorithm. Such a result would asymptotically beat any benchmark that grows faster than every fixed polynomial. The premise concerning the new evaluator is the unresolved part.

An asymptotic statement compares a family as \(n\to\infty\). The single size \(n=2048\) is a finite domain: an unrestricted hardwired lookup table could make its online cost constant while concealing enormous construction and storage. Therefore a meaningful claim must state uniformity and count preprocessing, setup, online work, verification, index size, and peak working space. A theorem about a fixed input length alone supplies neither a polynomial scaling result nor a concrete runtime advantage.

No impossibility of a better evaluator is proved here. The scoped sharpness results concern the stated rounding rules and information bounds; they are not general algorithmic lower bounds.

## Paths forward

The mathematical recovery statement now includes its input promise, exact excess bound, representation protocol, endpoint convention, encoding size, and conditional bit cost. Its applicability to ordinary 2048-bit semiprime inputs follows from the same universal hypotheses; the size-restricted corollary gives an additional sufficient accuracy budget.

The remaining theorem would have to construct a uniform evaluator of the selected measurement, prove its accuracy for every promised input, and bound all of its costs. Only that complete result could establish an improvement over a factoring benchmark. The present equivalence identifies this obligation precisely and does not claim to have discharged it.
