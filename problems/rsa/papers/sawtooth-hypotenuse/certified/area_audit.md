# A Full Square-Root Area Budget

**Dom the Developer** · December 7, 2026

## Scope and audit result

Assume \(N=pq\), where \(p>q\ge3\) are distinct odd primes, and define
\[
b=\pi(q)-1,\qquad h=N-2p,\qquad E=bh,
\qquad n=\lfloor\log_2N\rfloor+1.
\]
The input has at least four bits. The selected rectangle and reflected super triangle have area \(E\).

The previous theorem with area error \(\sqrt N/2\) is valid. This note strengthens the sufficient budget to \(\sqrt N\), sharpens the factor interval, and makes rational-encoding cost explicit. The statements are conditional on a supplied estimate satisfying its accuracy promise. No evaluator of that estimate from \(N\), cryptographic-input experiment, or new Lean formalization is supplied.

## 1. Rank stability at both error endpoints

Counting odd candidates gives
\[
1\le b\le(q-1)/2,
\qquad E/N=b-2b/q\in(b-1,b).
\]
The distances to the rank-cell boundaries are
\[
L=E-(b-1)N=p(q-2b)\ge p>\sqrt N,
\qquad U=bN-E=2bp>\sqrt N.
\]
Thus every rational \(M\) satisfying the closed error condition \(|M-E|\le\sqrt N\) obeys \((b-1)N<M<bN\), and
\[
\boxed{b=\lceil M/N\rceil.}
\]
The strict boundary margins make equality in the error allowance harmless. Postprocessing need not represent the real square root: it appears only in the accuracy hypothesis.

## 2. The full square-root theorem

**Theorem 1.** Under the stated promise, let a rational \(M\) satisfy \(|M-E|\le\sqrt N\). Set
\[
\beta=\lceil M/N\rceil,
\qquad \widetilde p=(\beta N-M)/(2\beta),
\qquad \widetilde q=N/\widetilde p.
\]
Then \(\beta=b\), \(\widetilde p>0\), and
\[
\boxed{|\widetilde q-q|<n/2.}
\]
The open interval \((\widetilde q-n/2,\widetilde q+n/2)\) contains \(q\), at most \(n\) integers, and at most \(\lceil n/2\rceil\) odd integers. The preceding paper's closed interval permits the weaker count \(n+1\).

**Proof.** Section 1 proves \(\beta=b\). Put \(e=M-E\) and \(r=\sqrt{q/p}<1\). Then
\[
\widetilde p=p-e/(2b)
\ge p-\sqrt N/(2b)>p/2>0.
\]
The error transfer is
\[
|\widetilde q-q|
=\frac{q|e|}{2bp-e}
\le\frac{q\sqrt N}{2bp-\sqrt N}
=\frac{qr}{2b-r}
<\frac q{2b-1}.
\tag{1}
\]
Both denominators are positive, and the final inequality is strict since \(r<1\).

For \(q\ge17\), Rosser and Schoenfeld give \(\pi(q)>q/\ln q\), hence \(b>q/\ln q-1\). The function \(x/\ln x\) increases for \(x>e\), and \(17/\ln17>3\), so \(2b-1>2q/\ln q-3>q/\ln q\). Consequently
\[
|\widetilde q-q|<\ln q<\tfrac12\ln N<n/2.
\]
For \(q=5,7,11,13\), the respective ratios \(q/(2b-1)\) are \(5/3,7/5,11/7,13/9\), all below \(2\), while \(n\ge6\).

For \(q=3\), one has \(b=1,p\ge5\), and \(r\le\sqrt{3/5}<4/5\). Since \(3r/(2-r)\) increases on \((0,1)\),
\[
|\widetilde q-3|\le\frac{3r}{2-r}
<\frac{3(4/5)}{2-4/5}=2\le n/2.
\]
This handles every remaining input. The interval counts follow from the open endpoints and lattice spacings. \(\square\)

### Explicit smallest-input endpoints

For \(N=15\), the worst positive-error endpoint has error at most \(3\sqrt{15}/(10-\sqrt{15})<2\), equivalent to \(\sqrt{15}<4\). For \(N=21\), its counterpart is \(3\sqrt{21}/(14-\sqrt{21})<2\), equivalent to \(5\sqrt{21}<28\); in particular \(\sqrt{21}<5<28/5\). In each case the negative-error endpoint has a larger denominator and smaller absolute error. These are exact inequalities.

## 3. A sharper rational radius

**Theorem 2.** Let \(R_n=\max\{2,n/5\}\). Under Theorem 1's hypotheses,
\[
\boxed{|\widetilde q-q|<R_n.}
\]
The open interval of this radius contains at most \(\lceil2R_n\rceil\) integers and at most \(\lceil R_n\rceil\) odd integers. Intersecting with \([3,\lfloor\sqrt N\rfloor]\) preserves \(q\) and cannot increase either count.

**Proof.** For \(q\ge53\), let \(t=q/\ln q\). Monotonicity and \(\ln53<4\) give \(t>53/4>12\). Hence \(2b-1>2t-3>7t/4\), and (1) yields
\[
|\widetilde q-q|<\tfrac47\ln q
<\tfrac27\ln N
<\tfrac{2\ln2}{7}n<n/5,
\tag{2}
\]
using \(\ln2<7/10\). For \(5\le q\le47\), the finite exact rank table gives a ratio below \(2\). The \(q=3\) case was bounded by \(2\) above.

| \(q\) | \(b\) | \(q/(2b-1)\) |
| ---: | ---: | ---: |
| 5 | 2 | 5/3 |
| 7 | 3 | 7/5 |
| 11 | 4 | 11/7 |
| 13 | 5 | 13/9 |
| 17 | 6 | 17/11 |
| 19 | 7 | 19/13 |
| 23 | 8 | 23/15 |
| 29 | 9 | 29/17 |
| 31 | 10 | 31/19 |
| 37 | 11 | 37/21 |
| 41 | 12 | 41/23 |
| 43 | 13 | 43/25 |
| 47 | 14 | 47/27 |

An open interval of length \(w\) containing \(k\) integers has extreme points at least \(k-1\) apart and strictly less than \(w\) apart. Thus \(k\le\lceil w\rceil\). Rescaling odd-integer spacing by two proves the odd count. \(\square\)

The elementary logarithm bounds follow from
\[
e^{7/10}>\sum_{j=0}^4(7/10)^j/j!=482921/240000>2,
\qquad e^4>\sum_{j=0}^8 4^j/j!=16831/315>53.
\]
At \(2048\) bits, Theorem 2 gives radius \(2048/5\), at most \(820\) integers, and at most \(410\) odd integers.

## 4. An exact 2048-bit specialization

**Corollary 3.** For every promised \(2048\)-bit input and every supplied \(M\) with \(|M-E|\le\sqrt N\),
\[
\boxed{|\widetilde q-q|<355.}
\]
The open radius-\(355\) interval, intersected with \([3,\lfloor\sqrt N\rfloor]\), contains \(q\), at most \(710\) integers, and at most \(355\) odd integers.

**Proof.** For \(q<53\), the error is below \(2\). For \(53\le q<2^{20}\), (2) gives \(|\widetilde q-q|<(4/7)\ln q<(80/7)\ln2<8\).

For \(q\ge2^{20}\), retain \(|\widetilde q-q|<\ln q/(2-3\ln q/q)\). Since \(\ln x/x\) decreases for \(x>e\), and \(q<\sqrt N<2^{1024}\),
\[
\ln q<1024\ln2,
\qquad 3\ln q/q\le60\ln2/2^{20}<42/2^{20}.
\]
The convergent series
\[
\ln2=2\sum_{k=0}^{\infty}\frac{3^{-(2k+1)}}{2k+1}
<\frac{56}{81}+\frac1{540}=\frac{1123}{1620}
\]
gives an exact upper bound: the first two terms sum to \(56/81\), and replacing every later denominator by \(5\) bounds the geometric tail strictly by \(1/540\). Therefore
\[
|\widetilde q-q|
<\frac{1024(1123/1620)}{2-42/2^{20}}<355.
\]
The final comparison is rational. An open interval of length \(710\) contains at most \(710\) integers and at most \(355\) odd integers. Closed endpoints would permit the weaker counts \(711\) and \(356\). \(\square\)

The proof does not require equal factor bit lengths. It therefore includes balanced distinct-odd-prime moduli under the same measurement promise. A cryptographic security designation does not produce that selected estimate.

### Normalized precision

For \(\mu=E/N\), error \(|z-\mu|\le1/\sqrt N\) implies \(|Nz-E|\le\sqrt N\). Since \(N<2^n\), a sufficient dyadic specification is
\[
\boxed{|z-\mu|\le2^{-\lceil n/2\rceil}.}
\]
At \(2048\) bits, error at most \(2^{-1024}\) suffices: **1024 binary fractional places of certified accuracy**. The integer part and rational encoding must also be stored. This improves the preceding \(2^{-1025}\) sufficient budget by one fractional bit, without a globally optimal-precision claim.

## 5. A parameterized precision--interval guarantee

Let \(0<\alpha\le1\), and suppose \(|M-E|\le\alpha\sqrt N\). The same ceiling is correct, and
\[
|\widetilde q-q|\le\frac{\alpha qr}{2b-\alpha r}
\le\alpha\frac{qr}{2b-r}<\alpha R_n.
\]
The open interval contains at most \(\lceil2\alpha R_n\rceil\) integers and \(\lceil\alpha R_n\rceil\) odd integers. At 2048 bits, the sharper radius is \(355\alpha\). For \(\alpha=0\), the supplied area is exact and the algebra gives \(\widetilde q=q\); an empty open interval is not used.

In finite postprocessing, \(\alpha\) can be a supplied rational or a specified rational function of \(n\), with its representation length included in the input-size accounting. These statements trade accuracy for interval size among already certified measurements; they give no bound on the cost of obtaining that accuracy.

## 6. An exact interval for a general rational error bound

Let \(M,\Delta\) be supplied rationals with \(\Delta\ge0\) and \(|M-E|\le\Delta\). Set \(\beta=\lceil M/N\rceil\). If the checkable inequalities
\[
(\beta-1)N<M-\Delta,
\qquad M+\Delta<\beta N
\]
hold, the uncertainty interval lies in one rank cell, so \(\beta=b\). Put \(D=bN-M>\Delta\). Exact propagation gives
\[
\boxed{\frac{2bN}{D+\Delta}\le q\le\frac{2bN}{D-\Delta}.}
\]
Its width is
\[
\boxed{W=\frac{4bN\Delta}{D^2-\Delta^2}.}
\]
The closed interval has at most \(\lfloor W\rfloor+1\) integers before clipping. This is an independent sufficient certificate; its strict rank-cell check is not required by the square-root theorems, and may fail even when their separate hypotheses hold. The width remains in the cost formula: a short description of an exponentially wide interval does not make all its candidates inexpensive to process.

## 7. Finite encodings and complete postprocessing complexity

Write \(M=a/d\), where \(a\in\mathbb Z\) and \(d>0\) are in binary. Let \(B\) be their total bit length, including a sign bit if needed; reducing the fraction is unnecessary. Put \(L=n+B\). The computations can use
\[
b=\left\lceil\frac{a}{dN}\right\rceil,
\qquad \widetilde q=\frac{2bNd}{bNd-a}.
\]
The denominator is positive under the promise. All these integers have \(O(L)\) bits. A constant number of schoolbook multiplications and divisions therefore costs \(O(L^2)\), as does forming strict integer interval endpoints from the rational center. A digit-by-digit integer square root costs \(O(n^2)\) with schoolbook arithmetic.

After clipping to \([3,\lfloor\sqrt N\rfloor]\), the uniform interval contains \(O(n)\) integers of \(O(n)\) bits. Conditional divisibility checks cost \(O(n^3)\) with schoolbook division. The semiprime promise makes \(q\) the unique divisor in that range; final multiplication verifies the pair in \(O(n^2)\). Sequential processing uses \(O(L)\) working bits. Hence
\[
\boxed{T_{\rm post}(n,B)=O((n+B)^2+n^3),
\qquad S_{\rm post}(n,B)=O(n+B).}
\]
For \(B=O(n)\), this is \(O(n^3)\) bit time and \(O(n)\) working space. The candidate counts \(820\), \(710\), and \(355\) are analytical bounds, not operation counts or measured runtimes.

If a hypothetical uniform evaluator returns \(M\) with output length \(B(N)\) at cost \(T_A(N)\), the complete bound is
\[
\boxed{T_{\rm total}(N)\le T_A(N)+O((n+B(N))^2+n^3).}
\]
The evaluator must provide its accuracy guarantee. Its construction, setup, preprocessing, output, workspace, and certification belong in its cost record. Exact-real oracles, unevaluated expressions, and unit-cost arithmetic on unbounded integers do not satisfy this finite-input specification.

For Section 6's general interval, if \(C\) is the actual integer candidate count after clipping and \(B\) also includes \(\Delta\)'s encoding, the bound is \(O((n+B)^2+C n^2)\), with sequential space \(O(n+B)\). A polynomial conclusion requires suitable bounds on those quantities.

## 8. Restricted endpoint sharpness of the ceiling rule

The full-square-root budget is sufficient, not asserted optimal. For the specific rule \(b=\lceil M/N\rceil\), let \(c_*=\sqrt{7/5}\). The strict bound \(|M-E|<c_*\sqrt N\) preserves that ceiling for every promised input.

Indeed,
\[
L/\sqrt N=(q-2b)\sqrt{p/q}.
\]
For \(q=3,5,7\), the least larger primes \(5,7,11\) give respective lower bounds \(\sqrt{5/3},\sqrt{7/5},\sqrt{11/7}\). For \(q\ge11\), the odd composite \(9\) is excluded, so \(b\le(q-3)/2\) and the ratio exceeds \(3\). The upper margin has \(U/\sqrt N=2b\sqrt{p/q}>2\).

The coefficient is sharp for this particular ceiling rule with a symmetric closed error allowance: at the supplied input \(N=35\), \(b=2,E=42\), the estimate \(M=35\) has error \(7=c_*\sqrt{35}\), but \(\lceil M/N\rceil=1\). This does not prove that another decoder cannot use the estimate, nor that this accuracy is optimal for large inputs. It only identifies the uniform endpoint limitation of the specified ceiling step.

## 9. Dependency, exact finite controls, and unresolved obligation

The external prime-counting input is J. B. Rosser and L. Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois Journal of Mathematics 6(1), 64--94 (1962), Corollary 1, equation (3.5), page 69: \(\pi(x)>x/\ln x\) for \(x\ge17\). The [primary scan](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6) was checked directly. DOI: [10.1215/ijm/1255631807](https://doi.org/10.1215/ijm/1255631807).

For bounded consistency checks on a supplied pair, the full irrational positive error endpoint can be checked using exact rational arithmetic:
\[
\frac{q\sqrt N}{2bp-\sqrt N}<R
\quad\Longleftrightarrow\quad (q+R)^2N<(2bpR)^2,
\qquad R>0.
\]
For \(0<\alpha\le1\), error endpoint \(\alpha\sqrt N\), and target radius \(\alpha R\), the equivalent comparison is \((q+\alpha R)^2N<(2bpR)^2\). All quantities before squaring are positive. The negative endpoint has smaller absolute error. Rank endpoint checks are \(L^2>N\) and \(U^2>N\). These finite controls check consistency; the written proofs establish the general bounds.

The logical statement is: for every promised \(N\), every supplied rational \(M\) meeting the accuracy condition admits the recovery and cost bounds. The separate missing statement is a uniform inexpensive evaluator that produces such an \(M\) from \(N\) alone. No bound on that evaluator is proved here. Thus the postprocessing theorem establishes no unconditional GNFS improvement or demonstrated fast recovery on secure 2048-bit RSA inputs.

## Paths forward

The refined sufficient target is a selected-area approximation within \(\sqrt N\), with an ordinary output encoding and a complete evaluator cost. The exact interval and parameterized bounds make future precision obligations explicit. A total-complexity result must supply the evaluator and its uniform accuracy proof, then add the postprocessing bound. This audit sharpens the conditional theorem and its endpoints while leaving that evaluation problem open.
