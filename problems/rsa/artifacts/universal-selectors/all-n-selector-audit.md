# A universal finite-integral divisor selector

**Dom the Developer — December 6, 2026**

**Result.** The original mean integral does not extend directly to all integers:
several divisors can contribute incompatible peaks, and primes have no peak in
the original interval. A padded prefix integral fixes both issues. For every
integer \(N\ge2\), explicit finite parameters and O(log N) absolute-accuracy
bits suffice to decide whether a divisor lies below a supplied threshold.
Binary search then selects the smallest divisor, including \(N\) itself for a
prime input. The unresolved speed issue is certified integral evaluation.

## 1. Specify what “all N” means

The prime-pair sawtooth A339116 represents products of two **distinct** primes.
Primes, prime squares, and integers with three or more prime factors have
no vertex in that map. A universal extension must change
the output specification.

The selector audited here returns
\[
d_*(N)=\min\{d\in\mathbb Z:2\le d\le N,\ d\mid N\}.
\]
This exists for every \(N\ge2\). It is prime: if it were composite, one of its
proper factors would be a smaller divisor of \(N\). For prime \(N\),
\(d_*(N)=N\). For composite \(N\), it is a proper divisor, and repeated division
by \(d_*\) produces the complete prime factorization.

The value \(N=1\) has an empty prime factorization; negative inputs contribute
their sign and reduce to \(|N|\). Zero has no finite prime factorization of this
kind. These are separate domain cases, not failures of the \(N\ge2\) theorem.
For a general composite, \(N/d_*(N)\) may itself be composite, so the first
returned pair is not necessarily a vertex of the original prime-pair map.

## 2. Why a mean of all divisor peaks fails

Let
\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t).
\]
For \(N>4\), the zeros on \([2,\sqrt N]\) are exactly
\[
D_N=\{d\in\mathbb Z:2\le d\le\sqrt N,\ d\mid N\}.
\]
At such a zero,
\[
E_N(t)=\pi^2\left(1+(N/d^2)^2\right)(t-d)^2+O((t-d)^3).
\]
Local Gaussian integration therefore gives
\[
\lim_{\beta\to\infty}
\frac{\int_2^{\sqrt N}t e^{-\beta E_N(t)}\,dt}
{\int_2^{\sqrt N}e^{-\beta E_N(t)}\,dt}
=\frac{\sum_{d\in D_N}d\,w_d}{\sum_{d\in D_N}w_d},
\]
where
\[
w_d=\frac{\kappa_d}{\sqrt{1+(N/d^2)^2}},\qquad
\kappa_d=
\begin{cases}
1/2,&d=2\text{ or }d=\sqrt N,\\
1,&\text{otherwise}.
\end{cases}
\]
The common local factor \(1/\sqrt{\pi\beta}\) cancels. The half-weights are
necessary because an endpoint contributes only one half of its Gaussian
neighborhood. Away from the finitely many zeros, compactness supplies a positive
energy minimum, and that remaining contribution is exponentially small. This
justifies the displayed limit.

### Exact composite counterexample: N=16

The two zeros are 2 and 4, both endpoints. Their weights are
\[
w_2=\frac1{2\sqrt{17}},\qquad w_4=\frac1{2\sqrt2}.
\]
The limiting mean is
\[
\mu_{16}=\frac{2\sqrt2+4\sqrt{17}}{\sqrt2+\sqrt{17}}
=3.4892064140\ldots.
\]
It satisfies \(3<\mu_{16}<7/2\): the upper inequality is equivalent to
\(\sqrt{17}<3\sqrt2\), or \(17<18\). Thus its nearest integer is **3**,
which does not divide 16. Convergence shows that the same incorrect rounding
occurs at every sufficiently large finite \(\beta\).

A 60-digit floating-point integration at
\(\beta=16^2\ln16\) gave \(Q=3.4849911684025742\ldots\), also rounding to 3.
This numerical check is illustrative, not an interval-certified proof; the
exact limiting inequality already establishes the failure.

Among nondegenerate composite inputs below 16, only 12 has two distinct zeros.
Its limiting mean rounds to the divisor 3; the others have a single zero.
Thus 16 is the smallest composite counterexample to this limiting-rounding
rule. Primes give an even more basic domain obstruction: for example, for
\(N=5\), every mean in \([2,\sqrt5]\) rounds to 2, which is not a divisor.
At \(N=4\), the original integration interval has zero length.

## 3. A prefix integral with an exact existence gap

Fix an integer \(N\ge2\), and let
\[
n=\lfloor\log_2N\rfloor+1,\qquad \beta=4N^2n.
\]
Both \(n\) and \(\beta\) are exact integers computable from \(N\).
For integer \(1\le k\le N\), define
\[
J_N(k)=\int_{3/2}^{k+1/2}\exp(-\beta E_N(t))\,dt.
\]
In particular, \(J_N(1)=0\). The half-unit padding places every integer
divisor \(2\le d\le k\) strictly inside the integration interval, eliminating
endpoint half-weight issues.

**Existence-gap theorem.**
\[
\boxed{
\begin{array}{ll}
\text{No divisor }2\le d\le k:&J_N(k)\le N^{-7},\\[2mm]
\text{Some divisor }2\le d\le k:&J_N(k)\ge2N^{-7}.
\end{array}
}
\]

### No-divisor case

The case \(k=1\) is immediate. For \(k\ge2\), every point
\(t\in[3/2,k+1/2]\) has a nearest integer \(a\) in \(\{2,\ldots,k\}\).
At a boundary tie, choose the integer in that set. Choose any nearest integer
\(b\) to \(N/t\), and put
\[
r=|t-a|,\qquad s=|N/t-b|,\qquad r,s\le1/2.
\]
If no divisor lies in \([2,k]\), then \(ab\ne N\). Since \(a\le N\) and
\(N/t\le2N/3\le N\),
\[
1\le |N-ab|
\le \frac Nt r+as
\le N(r+s).
\]
Therefore \(r^2+s^2\ge1/(2N^2)\). The elementary inequality
\(\sin(\pi u)\ge2u\) for \(0\le u\le1/2\) yields
\[
E_N(t)\ge4(r^2+s^2)\ge2/N^2.
\]
The interval length is \(k-1\le N\). Since \(n\ge\ln N\),
\[
J_N(k)\le N e^{-2\beta/N^2}
=N e^{-8n}\le N^{-7}.
\]

### Divisor-present case

Suppose \(d\mid N\) with \(2\le d\le k\), and set \(\eta=N^{-4}\).
The whole interval \([d-\eta,d+\eta]\) lies inside
\([3/2,k+1/2]\), since \(\eta\le1/16\).
Writing \(m=N/d\in\mathbb Z\), for every point of this neighborhood,
\[
|t-d|\le\eta,\qquad
|N/t-m|=\frac{N|d-t|}{td}\le N\eta/3.
\]
Here \(t\ge3/2\) and \(d\ge2\). Hence
\[
E_N(t)\le\pi^2(1+N^2/9)\eta^2\le4N^2\eta^2.
\]
The last inequality holds for all \(N\ge2\), since
\[
\pi^2\left(\frac1{N^2}+\frac19\right)
<10\left(\frac14+\frac19\right)=\frac{65}{18}<4.
\]
Using \(n\le N\),
\[
\beta E_N(t)\le\frac{16n}{N^4}
\le\frac{16}{N^3}\le2<3\ln N.
\]
The final strict inequality follows from \(N\ge2\) and
\(\ln2>2/3\). Thus the integrand is at least \(N^{-3}\) throughout a
neighborhood of length \(2N^{-4}\), proving
\[
J_N(k)\ge2N^{-7}.
\]

## 4. Certified comparison and universal selection

Suppose an approximation satisfies
\[
|\widehat J_N(k)-J_N(k)|\le\epsilon_N,
\qquad \epsilon_N=\frac1{4N^7}.
\]
Compare it with the rational threshold
\[
\theta_N=\frac3{2N^7}.
\]
In the no-divisor case,
\[
\widehat J_N(k)\le\frac5{4N^7}<\theta_N.
\]
In the divisor-present case,
\[
\widehat J_N(k)\ge\frac7{4N^7}>\theta_N.
\]
There is therefore a strict, certified decision gap:
\[
\boxed{
\widehat J_N(k)>\theta_N
\quad\Longleftrightarrow\quad
\exists d\in\{2,\ldots,k\}:d\mid N.
}
\]

This predicate is monotone in \(k\). It is false at 1 and true at \(N\).
Binary search on these integer thresholds returns \(d_*(N)\) with at most
O(log N) calls to the integral evaluator.

The tolerance requires at most \(7n+2\) fractional binary bits. The integer
parameter \(\beta\) has O(n) bits. Removing the returned prime factor and
repeating yields the full prime factorization with O(n²) integral queries:
there are at most \(n\) removals and at most O(n) threshold calls per removal.
These are query and precision bounds, not bounds on integral-evaluation time.

## 5. A terminating certified baseline, and its cost

One can make the evaluator finite and explicit without obtaining a fast
algorithm. Set \(f(t)=e^{-\beta E_N(t)}\). On the padded domain,
\[
E_N'(t)=\pi\sin(2\pi t)-\frac{\pi N}{t^2}\sin(2\pi N/t),
\]
so
\[
|f'(t)|\le\beta\pi(1+4N/9)\le16N^3n=:L.
\]
The last inequality uses \(N\ge2\), \(1+4N/9\le N\), and \(\pi<4\).

On an interval of length \(\ell\le N\), the composite midpoint rule with
\(M\) equal subintervals has error at most
\[
\frac{L\ell^2}{4M}\le\frac{4N^5n}{M}.
\]
Taking
\[
M\ge32N^{12}n
\]
makes the discretization error at most \(1/(8N^7)\).
If every function value is evaluated with certified absolute error at most
\(1/(8N^8)\), the total additional integration error is at most
\(1/(8N^7)\). The combined error is then at most the required
\(\epsilon_N=1/(4N^7)\). Sum the rational function-value enclosures exactly,
or include arithmetic-rounding error in the same budget.

This baseline takes O(N¹² log N) function samples per query, before charging
the function evaluations themselves. It is exponential in the input bit length
and is far from a competitive factoring method. The estimate is a sufficient
bound for one simple quadrature rule, **not a lower bound** on every possible
integrator.

## 6. Why a tilt is less convenient here

Tilting by \(e^{-\lambda t}\) can favor the least divisor instead of averaging
all peaks. But for a prime input the only divisor in \([2,N]\) is \(N\), and
the desired mass then includes the potentially tiny factor \(e^{-\lambda N}\).
A direct absolute-error analysis can demand many more precision bits.
The prefix-existence construction avoids this normalization problem: every
positive query has an inverse-polynomial-in-N mass lower bound, and every
negative query has a separated upper bound.

## Paths forward

1. **Universal correctness is established for the prefix selector.** It covers
   primes, prime powers, and products with any number of prime factors; the
   original prime-pair map retains its narrower domain.
2. **Fast evaluation is the precise missing theorem.** A certified evaluator
   for these prefix integrals, at the stated tolerance and in time polynomial
   in \(n=\operatorname{bitlength}(N)\), would give polynomial-time prime
   factorization through the proved threshold reduction.
3. **Evaluate proposals against the finite baseline.** Report construction,
   function evaluation, quadrature work, requested precision, verification,
   and storage. A short integral expression or O(log N)-bit tolerance does not
   by itself supply a fast integral-evaluation algorithm.

All analytic arguments in this note are paper-level proofs. The published Lean
source and its theorem count are unchanged.
