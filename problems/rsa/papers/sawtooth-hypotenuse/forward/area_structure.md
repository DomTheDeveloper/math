# Selected Area: Coarse Recovery and Candidate Geometry

**Dom the Developer** · December 7, 2026

## Scope

Let \(N=pq\), where \(p>q\ge3\) are distinct odd primes, and put
\[
b=\pi(q)-1,\qquad h=N-2p,\qquad E=bh.
\]
Here \(E\) is both the selected rectangle's area and the reflected super triangle's area. The original right triangle has area \(E/2\).

This note strengthens the conditional accuracy requirement for a supplied selected area and analyzes two candidate-area constructions. The general arguments are written proofs. No arbitrary-input factor solver or large-key experiment is supplied, and no fast evaluator of the selected area is established.

## 1. The area determines the base without prime-rank inversion

The elementary bound \(1\le b\le(q-1)/2\) gives
\[
\frac EN=b-\frac{2b}{q},\qquad 0<\frac{2b}{q}<1.
\]
Consequently,
\[
\boxed{b=\left\lceil\frac EN\right\rceil},
\qquad
\boxed{p=\frac{bN-E}{2b}},
\qquad
\boxed{q=\frac{2bN}{bN-E}}.
\]
This recovers the legs and factors from the area without evaluating the prime whose rank is \(b+1\). It is a one-way recovery reduction from the supplied area; evaluating that area from factors still involves the prime rank in its definition.

The distances from \(E\) to its rank-interval boundaries are
\[
\boxed{E-(b-1)N=p(q-2b)\ge p>2b},
\qquad
\boxed{bN-E=2bp>2b}.
\]
Thus \(E\) lies strictly inside \(((b-1)N,bN)\), with both margins exceeding \(2b\). Both margins also exceed \(\sqrt N\).

## 2. A larger area-error tolerance

**Theorem 1.** If a supplied rational estimate satisfies
\[
|\widehat E-E|<2b,
\]
then \(\lceil\widehat E/N\rceil=b\), and the nearest odd integer to
\[
\widetilde p=\frac{bN-\widehat E}{2b}
\]
is \(p\).

**Proof.** The boundary margins preserve the ceiling. Moreover,
\[
|\widetilde p-p|=\frac{|\widehat E-E|}{2b}<1.
\]
Distinct odd integers are two units apart, so \(p\) is the unique nearest odd integer. \(\square\)

The lattice interpretation is
\[
\boxed{E\equiv b(N-2)\pmod{4b}},
\]
because \(p\) is odd. For a fixed recovered \(b\), this area lattice has spacing \(4b\).

The previous absolute error below \(1/2\) was sufficient for rounding the area itself. The new theorem tolerates an error growing with the base and recovers the factor directly. It is sufficient, not an optimality claim.

**Relative-error corollary.** Certified relative error at most \(2/N\) suffices, since
\[
|\widehat E-E|\le\frac{2E}{N}<2b.
\]
This is a precision guarantee on a selected-area estimate, not a way to obtain it.

## 3. A known \(N\)-only tolerance of order \(\sqrt N\)

Let
\[
n=\lfloor\log_2N\rfloor+1,\qquad s=\lfloor\sqrt N\rfloor.
\]

**Theorem 2 (coarse area and a short factor interval).** Suppose an integer or ordinarily encoded rational \(M\) satisfies
\[
\boxed{|M-E|\le\sqrt N/2.}
\]
The computable finite guarantee \(|M-E|\le s/2\) is a convenient sufficient special case.
Then the selected base is exactly \(b=\lceil M/N\rceil\). Define
\[
\widetilde p=\frac{bN-M}{2b},\qquad
\widetilde q=\frac{N}{\widetilde p}.
\]
The smaller factor obeys
\[
\boxed{|\widetilde q-q|<n/2}.
\]
It therefore belongs to an explicitly known interval containing at most \(n+1\) integers.

**Proof.** Both rank-interval margins exceed \(\sqrt N\), while the allowed error is at most \(\sqrt N/2\), so the ceiling is unchanged. Write \(e=M-E\). Then
\[
\widetilde p=p-\frac e{2b},\qquad
|\widetilde p-p|\le\frac{\sqrt N}{4b}<\frac p4.
\]
Thus \(\widetilde p>3p/4>0\), and
\[
|\widetilde q-q|
=\frac{q|\widetilde p-p|}{\widetilde p}
<\frac{q\sqrt N}{3bp}
<\frac q{3b}.
\]

We use
\[
\boxed{b>\frac{q}{3\log q}}.
\]
For \(q\ge17\), Rosser and Schoenfeld's explicit bound \(\pi(q)>q/\log q\) gives this after subtracting one: \(q/\log q>3/2\), so \(q/\log q-1>q/(3\log q)\). The five smaller odd primes \(3,5,7,11,13\) satisfy it directly with \(b=1,2,3,4,5\). The cited result is Corollary 1, equation (3.5), page 69 of [Rosser and Schoenfeld (1962)](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6).

It follows that
\[
|\widetilde q-q|<\log q
<\frac{\log N}{2}
<\frac n2.
\]
The closed interval \([\widetilde q-n/2,\widetilde q+n/2]\) has length \(n\), hence contains at most \(n+1\) integers. Intersecting it with \(3\le t\le\lfloor\sqrt N\rfloor\) retains \(q\). Under the semiprime promise, \(q\) is the unique divisor of \(N\) in that range. \(\square\)

### Cost and interpretation

For an \(O(n)\)-bit finite encoding of \(M\), the postprocessing has polynomial bit cost. The interval contains at most \(n+1\) integer candidates; exact divisibility can identify the promised factor within it. Schoolbook arithmetic gives a conservative \(O(n^3)\) bit-cost bound for this conditional postprocessing.
\[
T_{\rm total}
=T_{\rm selected\ area}(N,\sqrt N/2)+\operatorname{poly}(n).
\]
The first term has not been evaluated or bounded efficiently here. At 2048 bits, the interval contains at most 2049 integers **if the required selected-area approximation has already been supplied**. This is an analytical consequence, not a 2048-bit run.

**Normalized corollary.** Write \(\mu=E/N\). If a supplied estimate \(z\) satisfies
\[
\boxed{|z-\mu|\le\frac1{2\sqrt N}},
\]
then \(M=Nz\) meets the full \(\sqrt N/2\) area bound. The same polynomial-size factor interval follows. For an \(n\)-bit input, error at most
\[
2^{-(\lceil n/2\rceil+1)}
\]
suffices. At 2048 bits, this is \(2^{-1025}\), or **1,025 binary fractional places**. This uses the semiprime structure and a short integer interval; it is a different sufficient guarantee from direct rational reconstruction of \(\mu\). It is not an optimality claim or an evaluator.

The \(2^{-1025}\) guarantee meets the full square-root bound. It is not asserted to meet the slightly stronger floor-based bound \(s/(2N)\) for every input. Fixed finite checks of perturbations bounded by \(s/2\) do not test all real endpoints of the full theorem.

The theorem improves the area oracle specification from subunit absolute accuracy to a known tolerance of order \(\sqrt N\). It does not remove selection or establish a polynomial reverse reduction from factoring to selected-area evaluation, because the area contains an exact prime-rank term.

## 4. Interpolated candidate areas form a monotone curve

Let \(\rho(t)\) be the piecewise linear prime-rank interpolation:
\[
\rho(t)=j+\frac{t-P_j}{P_{j+1}-P_j}
\quad(P_j\le t\le P_{j+1}).
\]
It is continuous and strictly increasing. For fixed \(N\), define
\[
\boxed{C_N(x)=(N-2x)[\rho(N/x)-1]},
\qquad \sqrt N<x<N/2.
\]
For an admissible prime row \(m\) whose ascending samples cross height \(N\), this equals the interpolated candidate rectangle area. Admissibility includes \(N\le m\,p_-(m)\). Elsewhere the formula is an analytic extension; no physical prime-row crossing is asserted.

**Proposition 3.** \(C_N\) is continuous and strictly decreasing.

**Proof.** Both factors are positive, continuous, and strictly decreasing on the stated interval. Their product therefore has the same properties. \(\square\)

On a segment with gap \(\gamma=P_{j+1}-P_j\), put \(c=j-1-P_j/\gamma\). Then
\[
C_N(x)=\frac{N^2}{\gamma x}-2cx+Nc-\frac{2N}{\gamma},
\]
\[
C'_N(x)=-2[\rho(N/x)-1]
-\frac{N(N-2x)}{\gamma x^2}<0,
\qquad
\boxed{C''_N(x)=\frac{2N^2}{\gamma x^3}>0}.
\]
Each segment is convex, but the complete curve need not be globally convex.

At \(x_0=N/P_j\), the derivative jump is
\[
C'_N(x_0+)-C'_N(x_0-)
=P_j(P_j-2)
\left(\frac1{P_{j+1}-P_j}-\frac1{P_j-P_{j-1}}\right).
\]
For \(N=91\), \(P_j=7\), and \(x_0=13\), the neighboring gaps are \(2\) and \(4\). The jump is \(-35/4\), ruling out global convexity in this example.

This monotonicity follows the candidate order. Comparing with the unknown selected value \(C_N(p)=E\) would locate \(p\); the curve does not supply that threshold. Its exact evaluation also requires the relevant prime rank and neighboring primes.

## 5. Candidate integrality is a residue test

For a prime candidate row \(m\) with an admissible crossing between \(P_j,P_{j+1}\), put
\[
\gamma=P_{j+1}-P_j,\qquad K=(j-1)\gamma-P_j.
\]
Its candidate base and area are
\[
b_m=\frac{N+mK}{m\gamma},\qquad
E_m=\frac{(N+mK)(N-2m)}{m\gamma}.
\]
Therefore
\[
\boxed{\gamma E_m=\frac{N^2}{m}+N(K-2)-2Km},
\qquad
\boxed{\{\gamma E_m\}=\frac{N^2\bmod m}{m}}.
\]
The braces denote fractional part. The scaled fractional pattern is exactly a quadratic residue of the input.

For prime \(m\), \(m\mid N^2\) iff \(m\mid N\). If \(m\nmid N\), the displayed fractional part is nonzero, so \(E_m\) cannot be integral. If \(m\mid N\), the semiprime promise and admissible ascending-crossing conditions make \(m=p\), with an integral selected base and height. Hence
\[
\boxed{E_m\in\mathbb Z\iff m\mid N}.
\]
This is an exact membership predicate, not a monotone lower/upper predicate.

For the fixed supplied example \(N=51=17\cdot3\):

| Candidate \(m\) | Candidate area \(E_m\) | Integer? |
| --- | ---: | --- |
| \(13\) | \(475/13\) | No |
| \(17\) | \(17\) | Yes |
| \(19\) | \(169/19\) | No |
| \(23\) | \(25/23\) | No |

The area decreases, while membership follows false–true–false. The nearest-integer residual is negative at both \(m=13<p\) and \(m=19>p\), so its sign also fails as a universal direction test.

An alternative smaller-prime candidate \(t\), with \(b_t=\pi(t)-1\), gives
\[
F_N(t)=Nb_t(1-2/t),\qquad
\boxed{\{F_N(t)\}=\frac{-2Nb_t\bmod t}{t}}.
\]
Since \(0<2b_t<t\), multiplication by \(-2b_t\) permutes residues modulo the odd prime \(t\). This fractional datum is an invertible recoding of \(N\bmod t\); its integrality is again divisibility. This concerns the specified predicates, not every possible use of the area function.

## 6. False areas can approach integers arbitrarily closely

**Theorem 4.** For every \(\varepsilon>0\), there exist distinct odd primes \(p>3\), \(N=3p\), and an admissible wrong prime row \(m\ne p\), such that
\[
0<\operatorname{dist}(E_m,\mathbb Z)<\varepsilon.
\]

**Proof.** The established bounded-prime-gap theorem supplies arbitrarily large prime pairs \(m<p=m+d\) with bounded positive even \(d\). Maynard's [Small gaps between primes](https://arxiv.org/abs/1311.4600) supplies, for example, the finite bound \(600\); any fixed finite bound suffices.

Take \(N=3p=3(m+d)\). For sufficiently large \(m\), \(3<N/m<5\), so the crossing is between the smaller primes \(3\) and \(5\). Its base and height are
\[
b_m=1+\frac{3d}{2m},\qquad h_m=m+3d.
\]
Multiplication gives
\[
\boxed{E_m=m+\frac{9d}{2}+\frac{9d^2}{2m}}.
\]
The first two terms are integers because \(d\) is even. The final term is positive and tends to zero along bounded-gap pairs. Once it is below \(1/2\), it equals the distance to the nearest integer. Also \(m\nmid3p\), so the area is nonintegral. For sufficiently large \(m\), \(m>\sqrt N\) and the row contains the smaller-prime samples \(3,5\), proving admissibility. \(\square\)

A fixed positive near-integrality acceptance threshold therefore cannot distinguish all true and false crossings. This is an unconditional consequence of an established theorem, not an appeal to the twin-prime conjecture.

The family has the known small factor \(3\). It is not a lower bound for balanced RSA semiprimes, a claim about their difficulty, or an attack experiment.

A small exact illustration is
\[
N=249=83\cdot3,\qquad m=79,\qquad
E_m=\frac{7735}{79}=98-\frac7{79}.
\]
The wrong candidate area is less than \(0.1\) from an integer. The supplied example illustrates the formula; it does not prove the infinite-family statement.

## 7. Evidence and sources

The displayed candidate examples were checked with exact rational arithmetic on supplied primes through \(97\). No unknown-factor input was submitted to a solver. The written general proofs use two established external results:

1. J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois Journal of Mathematics **6**(1), 1962, 64–94, DOI [10.1215/ijm/1255631807](https://doi.org/10.1215/ijm/1255631807). The bound used is Corollary 1, equation (3.5), page 69. [Primary paper scan](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf).
2. James Maynard, *Small gaps between primes*, [arXiv:1311.4600](https://arxiv.org/abs/1311.4600). Only the existence of a finite bound for infinitely many consecutive prime gaps is used.

The short-interval theorem counts postprocessing after a certified selected-area estimate is supplied. It does not make prime counting free, assign unit cost to an exact-real oracle, or claim that monotone candidate values supply a hidden-target comparator.

## Paths forward

The sharper objective is to obtain a true selected-area approximation within \(\sqrt N/2\), with a proved total evaluation cost; \(\lfloor\sqrt N\rfloor/2\) is a convenient stronger finite specification. Such a value would reduce the remaining factor interval to polynomial size. A separate route could provide a rigorous comparison threshold for the monotone candidate curve. Either route must distinguish the selected object from near-integral false candidates and include prime-rank, index, precision, and setup costs.
