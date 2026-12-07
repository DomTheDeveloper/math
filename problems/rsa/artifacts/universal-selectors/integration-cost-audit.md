# Certified evaluation cost of the all-N integral selector

## Main findings

The finite prefix integral is a correct universal selector, but its short formula does not supply a fast evaluator. This audit gives a substantial, rigorous improvement over the first midpoint bound:

\[
\boxed{\text{At most }O\!\left(N\,n^{3/2}\right)
\text{ elementary-function samples suffice,}\quad
n=\lfloor\log_2N\rfloor+1.}
\]

This bound uses a change of variable, an explicit bound for discarded tails, and composite Gaussian quadrature. It requires only polynomially many precision bits per sample. It is nevertheless exponential in the input bit length: \(N=2^{\Theta(n)}\). It does not establish a competitive factoring algorithm, and none of the arguments below gives a lower bound for every possible evaluator.

The useful new coordinate is

\[
z=t-\frac Nt,\qquad
t(z)=\frac{z+\sqrt{z^2+4N}}2.
\]

It equalizes the curvature at every divisor peak, and the transformed energy has the compact, genuinely N-only expression

\[
\boxed{\widetilde E_N(z)
=1-\cos(\pi z)\cos\!\left(\pi\sqrt{z^2+4N}\right).}
\]

No faster closed-form integral evaluation follows from this identity or from the Fourier–Bessel expansion examined below. The outstanding issue remains the total certified integration work, rather than the number of bits needed to state the answer.

## 1. The finite target and what is being costed

For integer \(N\ge2\), define

\[
\beta=4N^2n,\qquad
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t),\qquad
w(t)=e^{-\beta E_N(t)}
\]

and

\[
J_N(k)=\int_{3/2}^{k+1/2}w(t)\,dt,\qquad 1\le k\le N.
\]

The companion all-N selector audit proves

\[
\begin{array}{ll}
\text{no divisor in }\{2,\ldots,k\}:&J_N(k)\le N^{-7},\\
\text{some divisor in }\{2,\ldots,k\}:&J_N(k)\ge2N^{-7}.
\end{array}
\]

An absolute error of at most \(\epsilon_N=1/(4N^7)\) therefore permits a strict comparison with \(3/(2N^7)\). Binary search returns the least prime divisor, returning \(N\) for a prime input. Its \(O(n)\) oracle-query count is separate from the cost of an oracle call.

These claims concern the padded prefix integral. The previous weighted mean over \([2,\sqrt N]\) is not an all-N selector: several divisors can produce an average that is not a divisor, and primes have no zero on that interval.

## 2. A better elementary midpoint bound

Put

\[
K(t)=\pi\sqrt{1+(N/t^2)^2}.
\]

On \(t\ge3/2\), \(K(t)\le3N\), and Cauchy–Schwarz gives

\[
|E_N'(t)|\le2K(t)\sqrt{E_N(t)}.
\]

Maximizing \(x^{1/2}e^{-\beta x}\) yields

\[
|w'(t)|\le K(t)\sqrt{2\beta/e}\le6N^2\sqrt n.
\]

This already improves the initial Lipschitz estimate. A second derivative gives a more useful improvement. Writing the phases as \(\phi_1=\pi t\) and \(\phi_2=\pi N/t\),

\[
|E_N''|\le2K^2+|\phi_2''|
\le18N^2+\frac{16\pi N}{27}\le19N^2.
\]

Since \(xe^{-x}\le1/e\),

\[
\begin{aligned}
|w''|
&\le(\beta^2 E_N'^2+\beta|E_N''|)e^{-\beta E_N}\\
&\le(36/e+19)\beta N^2
<160N^4n.
\end{aligned}
\]

The composite midpoint rule on an interval of length \(L\le N\), with \(m\) equal panels, consequently has error

\[
|\operatorname{error}|
\le\frac{L^3\|w''\|_\infty}{24m^2}
\le\frac{20N^7n}{3m^2}.
\]

Taking \(m\ge8N^7\sqrt n\) makes the quadrature error at most \(1/(8N^7)\). Certified function values with absolute error at most \(1/(8N^8)\) contribute at most another \(1/(8N^7)\). Exact fixed-point accumulation, or a separately budgeted rounding enclosure, then gives the required total error.

Thus a fully finite midpoint baseline costs \(O(N^7\sqrt n)\) samples, an improvement over \(O(N^{11}\sqrt n)\) from the sharper first derivative and \(O(N^{12}n)\) from the original crude bound. These are sufficient counts for specified rules, not necessary counts.

## 3. A balanced coordinate and a uniform analytic bound

The substitution \(z=t-N/t\) is increasing, with

\[
J(z):=\frac{dt}{dz}
=\frac12\left(1+\frac z{\sqrt{z^2+4N}}\right)
=\frac{t(z)^2}{t(z)^2+N}.
\]

Also \(N/t=t-z\). The identity
\(\sin^2 A+\sin^2 B=1-\cos(A+B)\cos(A-B)\)
gives the displayed formula for \(\widetilde E_N\). The transformed integrand is

\[
G(z)=J(z)e^{-\beta\widetilde E_N(z)}.
\]

At a divisor \(d\), put \(z_d=d-N/d\) and \(j=d^2/(d^2+N)\). The original energy has curvature

\[
E_N''(d)=2\pi^2[1+(N/d^2)^2].
\]

The transformed energy instead satisfies

\[
\widetilde E_N''(z_d)=2\pi^2[j^2+(1-j)^2],
\qquad
\boxed{\pi^2\le\widetilde E_N''(z_d)\le2\pi^2.}
\]

Every divisor peak therefore has the same order of local width, \(\beta^{-1/2}\), in the z coordinate. The Jacobian changes its mass but does not change this curvature conclusion.

Here is a global complex bound, which avoids relying on local Gaussian approximations. For \(z=x+iy\), \(|y|\le1\), choose the square-root branch positive on the real axis. Its branch points are \(\pm2i\sqrt N\). Moreover,

\[
\left|\frac z{\sqrt{z^2+4N}}\right|^2
\le\frac{x^2+y^2}{x^2+4N-y^2}\le1.
\]

Consequently \(|J(z)|\le1\) and \(|J(z)-1|\le1\). Integrating vertically from the real axis gives

\[
|\Im t(z)|\le|y|,\qquad |\Im(t(z)-z)|\le|y|.
\]

For complex \(a+ib\), \(\Re\sin^2(a+ib)\ge-\sinh^2 b\). Set

\[
\rho=\frac1{4\pi\sqrt\beta}=\frac1{8\pi N\sqrt n}.
\]

Using \(\sinh u\le2u\) for \(0\le u\le1\), throughout \(|\Im z|\le\rho\),

\[
\Re\widetilde E_N(z)\ge-8\pi^2\rho^2=-\frac1{2\beta},
\qquad
\boxed{|G(z)|\le e^{1/2}<2.}
\]

This bound holds for all real parts of z, not just near known divisors.

## 4. Discarding tails reduces the sample count by a factor N

A uniform application of the preceding strip bound to the full transformed interval, whose length is less than \(2N\), would give \(O(N^2n^{3/2})\) samples. We can do better without knowing any factors.

Let \(r=1/N\), and retain only

\[
U_k=\bigcup_{a=2}^{k}[a-r,a+r].
\]

All these intervals lie inside the padded prefix. Outside \(U_k\), the distance to the nearest integer is at least \(1/N\). Therefore

\[
E_N(t)\ge\sin^2(\pi t)\ge4/N^2,
\qquad w(t)\le e^{-16n}.
\]

The omitted integral is nonnegative and at most

\[
N e^{-16n}<\frac1{16N^7}.
\]

For example, the inequality follows from \(n\ge\ln N\), \(n\ge2\), and
\(N^8e^{-16n}\le e^{-8n}<1/16\).

The transformed length of the interval centered at integer a is exactly

\[
\ell_a=z(a+r)-z(a-r)
=\frac2N+\frac2{a^2-N^{-2}}.
\]

Summing, and using the telescoping series

\[
\sum_{a=2}^{\infty}\frac1{a^2-1/4}
=\sum_{a=2}^{\infty}
\left(\frac1{a-1/2}-\frac1{a+1/2}\right)=\frac23,
\]

gives a bound independent of N:

\[
\boxed{\sum_{a=2}^{k}\ell_a
<2+\frac43=\frac{10}{3}.}
\]

Thus the total retained length in the balanced coordinate is bounded even though the original prefix can have length nearly N.

### Explicit high-order rule

Let \(s=\lceil\sqrt n\rceil\), choose the rational maximum panel width

\[
h_0=\frac1{32Ns}<\rho,
\]

and subdivide each transformed retained interval into
\(\lceil\ell_a/h_0\rceil\) equal panels. Their total number P satisfies

\[
P<\frac{10}{3h_0}+N<108Ns.
\]

All interval endpoints and panel widths are rational and computable from N.

On a panel centered at c, the bound \(|G|\le M=2\) on the complex circle of radius \(\rho\) gives, by Cauchy's coefficient bound, a Taylor polynomial of degree \(2q-1\) with error at most

\[
2M\,4^{-q}
\]

throughout the real panel, because its half-width is at most \(\rho/2\).

A q-node Gauss–Legendre rule is exact through degree \(2q-1\), has positive weights, and its weights sum to the panel length. These standard properties are recorded in [1]. Applying the integral and the rule to the Taylor remainder shows that the panel error is at most \(4M h\,4^{-q}\). Summing over all retained panels gives

\[
|\operatorname{quadrature\ error}|
<32\,4^{-q}.
\]

The explicit choice \(q=4n+4\) makes this at most \(1/(16N^7)\). Allocate an additional \(1/(8N^7)\) to certified node, weight, function-value, and accumulation errors. Together with the discarded-tail bound,

\[
|\widehat J_N(k)-J_N(k)|
<\frac1{16N^7}+\frac1{16N^7}+\frac1{8N^7}
=\epsilon_N.
\]

The promised sufficient sample count is therefore

\[
\boxed{Pq<108N\lceil\sqrt n\rceil(4n+4)
=O(Nn^{3/2}).}
\]

This theorem describes a guaranteed quadrature scheme. It is not a claim that the project has implemented or benchmarked this exact scheme.

## 5. Precision, preprocessing, and the first answer

The retained transformed length is less than four. Thus, for exact quadrature nodes and weights, per-sample absolute error \(1/(64N^7)\) contributes less than \(1/(16N^7)\) to the integral. Node and weight generation and summation receive the remaining rounding budget.

The elementary-function arguments and rational endpoints have O(n) integer bits, and the required absolute tolerances have O(n) fractional bits. Extra guard bits for the total number of terms are also O(n). In real arithmetic, evaluate t stably for negative z using

\[
t(z)=\frac{2N}{\sqrt{z^2+4N}-z},
\qquad J(z)=\frac{t(z)^2}{t(z)^2+N}.
\]

This avoids cancellation in the direct expressions. Large negative exponential arguments can be bounded by a certified negligible enclosure rather than expanded at unnecessary relative precision.

For an explicit numerical-error allocation, Cauchy's derivative bound gives
\(|G'(z)|\le2/\rho\) on the real axis. Let T be the total number of samples.
Choose each real sample position to error at most \(\rho/(256N^7)\),
each function value to absolute error at most \(1/(128N^7)\), and each
global affine-scaled weight to absolute error at most \(1/(64TN^7)\).
Allocate at most \(1/(32N^7)\) to all arithmetic accumulation. Since exact
weights are positive with sum below four and approximate function values
have magnitude below two, the four contributions are each at most
\(1/(32N^7)\). Their sum is at most \(1/(8N^7)\).
All these tolerances use O(n) fractional bits because
\(\rho^{-1}=O(N\sqrt n)\) and \(\log T=O(n)\).

Certified quadrature coefficients must be charged, not treated as free exact reals. An elementary alternative is to use a positive Clenshaw–Curtis rule with \(2q\) nodes, exact through degree \(2q-1\), in each panel. Its nodes and weights are explicit finite cosine sums [1]. The same Taylor argument applies, changing only the sample-count constant. This gives a direct polynomial-bit-cost construction of the rule. Standard multiple-precision elementary-function evaluation, with argument reduction and certified error control, costs polynomial time in the working bit precision; Brent's primary paper supplies a substantially sharper classical result on bounded argument ranges [2].

Consequently this construction yields an \(N\,\mathrm{poly}(n)\) bit-operation upper bound. No particular optimal polynomial exponent is claimed. The exponential factor is the amount of integration work, not an exponential demand for precision at each point.

For repeated prefix queries at the same N, compute each retained integer-centered interval once and store its cumulative sum. Every integer prefix is then a table lookup; the uniform omitted-tail bound remains valid. A full table uses \(O(Nn)\) bits at the required precision. Streaming is possible if only a sequential search is wanted. The numerical panel construction depends on N, so this preprocessing cannot be declared a one-time cost shared by arbitrary future inputs.

For that table, allocate the numerical budget globally across all retained
panels. Each prefix then inherits a no-larger sum of absolute panel errors;
the budget is not spent anew independently on every stored cell.

| Cost component | This explicit scheme |
|---|---|
| Define energy and finite parameters | Polynomial in n |
| Certified work for one prefix, worst case | \(O(Nn^{3/2})\) function samples, each with polynomial bit cost |
| Build all prefixes for one N | The same asymptotic sample bound |
| Binary search after building the table | O(n) table comparisons |
| Stored prefix index | \(O(Nn)\) bits |
| Verify a returned candidate | One exact divisibility check, polynomial in n |
| First answer including construction | \(N\,\mathrm{poly}(n)\) with this scheme |

Ordinary trial division only needs \(O(\sqrt N)\) candidate divisibility tests. The integral scheme's improved bound is therefore still not competitive with that elementary baseline.

## 6. Conditioning explains why ordinary adaptive sampling can fail

At a zero d, the original-coordinate Taylor expansion is

\[
E_N(t)=\pi^2[1+(N/d^2)^2](t-d)^2+O((t-d)^3).
\]

Its local Gaussian width is of order

\[
\frac1{\sqrt\beta\sqrt{1+(N/d^2)^2}}.
\]

For a fixed small divisor this is \(O(N^{-2}n^{-1/2})\); for a divisor near \(\sqrt N\), it is \(O(N^{-1}n^{-1/2})\). A quadrature routine whose probes all miss such a peak can report a tiny estimated error without a mathematical enclosure. The bounded, certified integration experiments in the project are separate empirical evidence; an exhausted work budget with a wide enclosure is a correct refusal to certify, not a false result.

The \(N^{-2}\) scale for small nonzero energies is also real. For odd \(N\ge5\), put

\[
t_0=\frac{2N}{N-1}=2+\frac2{N-1}.
\]

Then \(N/t_0=(N-1)/2\) is an integer, but \(t_0\) is not an integer divisor, and

\[
E_N(t_0)=\sin^2\!\left(\frac{2\pi}{N-1}\right)
\le\frac{4\pi^2}{(N-1)^2}.
\]

This is a low-energy nondivisor point, rather than an assertion that \(t_0\) is itself a stationary point. It shows why a global energy-gap argument naturally encounters an \(N^{-2}\) scale. It does not establish a lower bound on beta for every selector, or on the runtime of every integrator.

## 7. Fourier–Bessel expansion: a valid identity, no fast evaluator yet

The Jacobi–Anger identity [3] gives

\[
w(t)=e^{-\beta}
e^{(\beta/2)\cos(2\pi t)}
e^{(\beta/2)\cos(2\pi N/t)}.
\]

Expanding each factor produces an absolutely convergent double series of kernels

\[
\int e^{2\pi i(mt+\ell N/t)}\,dt.
\]

Absolute convergence follows from the nonnegative modified-Bessel coefficients and \(\sum_{m\in\mathbb Z}I_m(z)=e^z\) for \(z>0\). This permits termwise integration on the finite interval. It supplies neither a short truncation nor a small total evaluation cost.

There is a concrete limitation for direct uniform Fourier reconstruction. Write

\[
F_z(\theta)=e^{-z}e^{z\cos\theta}
=\sum_{m\in\mathbb Z}a_m e^{im\theta}.
\]

Its coefficients satisfy \(0\le a_m\le a_0\), while

\[
a_0
=\frac1{2\pi}\int_{-\pi}^{\pi}e^{-z(1-\cos\theta)}\,d\theta
\le\frac{\sqrt\pi}{2\sqrt{2z}}.
\]

The inequality uses \(1-\cos\theta\ge2\theta^2/\pi^2\) on this interval. Since \(F_z(0)=1\), truncation to \(|m|\le M\) cannot have uniform error at most \(1/4\) unless

\[
(2M+1)a_0\ge3/4,
\qquad M=\Omega(\sqrt z).
\]

Here \(z=\beta/2\), so each direct reconstruction needs \(\Omega(\sqrt\beta)\) modes. A literal tensor-product reconstruction of both factors has \(\Omega(\beta)\) coefficient pairs. This is a lower bound for that particular truncation strategy. It does not rule out cancellation-aware integration, compressed evaluation, other bases, adaptive certified methods, or a future fast arithmetic identity.

## Algebraic and bounded checks

The transformation preserves the toy divisor zeros exactly:

| N | d | \(z_d=d-N/d\) | \(\sqrt{z_d^2+4N}\) | \(\widetilde E_N''(z_d)/\pi^2\) |
|---|---:|---:|---:|---:|
| 91 | 7 | -6 | 20 | \(109/100\) |
| 115 | 5 | -18 | 28 | \(277/196\) |
| 97 | 97 | 96 | 98 | \(4705/2401\) |

All transformed energies are zero because the two cosine factors have matching parity. Exact rational calculations checked the retained-length and panel-count inequalities for every \(2\le N\le1000\), and the quadrature-order inequality was checked for the displayed cases and the edge cases \(N=2,4\). These checks support the implementation of the constants; the preceding derivations prove the unbounded statements.

## Paths forward

The strongest completed analytic result here is a certified \(N\,\mathrm{poly}(n)\) evaluator, with explicit finite parameters and an explicit quadrature-error budget. The balanced coordinate and support pruning are concrete improvements that can be implemented and compared with the bounded certified experiments.

A polynomial-in-n certified evaluator for these same prefix integrals would, through the already-proved threshold reduction, give polynomial-time integer factorization. Proving such an evaluator requires a new bound on total work. A closed expression, a small number of precision bits, successful toy cases, or an uncertified adaptive error estimate does not provide that bound.

All new analytic results in this audit are paper-level derivations; they do not change the published Lean theorem count or formalization scope.

## Primary references

[1] NIST Digital Library of Mathematical Functions, §3.5(iv)–(v), interpolatory and Gaussian quadrature. Equations 3.5.16, 3.5.19, and 3.5.20_1 give the positive Clenshaw–Curtis weights and Gaussian exactness facts used above. https://dlmf.nist.gov/3.5

[2] R. P. Brent, “Fast multiple-precision evaluation of elementary functions,” Journal of the ACM 23 (1976), 242–251. Author-hosted primary paper and abstract: https://maths-people.anu.edu.au/~brent/pub/pub034.html

[3] NIST Digital Library of Mathematical Functions, §10.35, especially equations 10.35.2 and 10.35.5, the modified-Bessel Jacobi–Anger expansion and coefficient sum. https://dlmf.nist.gov/10.35
