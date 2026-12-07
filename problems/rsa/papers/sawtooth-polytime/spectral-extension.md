# Spectral compression after the first selector paper

**Dom the Developer — December 6, 2026**  
**Scope:** Further paper-level results for the Fourier and Lambert directions. No cryptographic-scale execution, no claim of a polynomial-time classical factoring algorithm, and no novelty claim over the literature.

Let \(N\ge2\), \(n=\lfloor\log_2N\rfloor+1\), and \(2\le B\le N\) be integers. Write
\[
D_N(B)=\sum_{k=2}^B[k\mid N],\qquad P_N(B)=[D_N(B)>0].
\]
The preceding note used a normalized Fejér filter of order \(B^2\) to approximate the divisor count. It also established that deep-interior Lambert evaluation is easy, while generic Cauchy extraction can be badly conditioned. This extension gives four advances:

1. The single Fejér order can be reduced to \(\Theta(B^{3/2})\) at the same sufficient count accuracy.
2. A powered filter reduces the Fourier degree further to \(O(B\log B)\). This order is optimal within a precisely stated uniform-suppression model.
3. A product of these filters gives a bounded Boolean selector with a constant gap, without requiring the full count as output.
4. Exact pole grouping converts Lambert coefficient extraction into a finite Ramanujan transform with only logarithmic precision needs. The remaining cost is arithmetic aggregation over the groups.

An explicit certificate for linearized reciprocal-phase blocks is also derived. Its conservative guarantee does not compress the complete small-divisor range at constant absolute error. This is a statement about that certificate, not a lower bound for all oscillatory-sum algorithms.

## 1. Reducing the filter order

For a positive integer \(M\), define
\[
\Phi_M(x)=\left|\frac1M\sum_{j=0}^{M-1}e^{2\pi ijx}\right|^2
=\begin{cases}
\left(\dfrac{\sin(\pi Mx)}{M\sin(\pi x)}\right)^2,&x\notin\mathbb Z,\\
1,&x\in\mathbb Z.
\end{cases}
\tag{1}
\]
It is a real nonnegative trigonometric polynomial of degree \(M-1\), and \(0\le\Phi_M\le1\). Expanding the squared geometric sum gives
\[
\Phi_M(x)=\frac1{M^2}\sum_{h=-(M-1)}^{M-1}(M-|h|)e^{2\pi ihx}.
\tag{2}
\]
If \(k\nmid N\), then \(\operatorname{dist}(N/k,\mathbb Z)\ge1/k\). Since \(|\sin\pi x|\ge2\operatorname{dist}(x,\mathbb Z)\),
\[
\Phi_M(N/k)\le\frac{k^2}{4M^2}.
\tag{3}
\]

### Proposition 1. A smaller unpowered filter

Put
\[
S_2(B)=\sum_{k=2}^B k^2=\frac{B(B+1)(2B+1)}6-1,
\qquad M_B=\left\lceil\sqrt{2S_2(B)}\right\rceil.
\]
Then
\[
0\le\sum_{k=2}^B\Phi_{M_B}(N/k)-D_N(B)\le\frac18.
\tag{4}
\]
The Fourier degree of each filter is \(\Theta(B^{3/2})\), improving the previous order \(B^2\).

**Proof.** Every divisor contributes exactly one. Sum (3) over the nondivisors, enlarge to all indices, and use \(M_B^2\ge2S_2(B)\). The asymptotic degree follows from the explicit cubic polynomial for \(S_2(B)\). \(\square\)

This changes a sufficient parameter; it does not eliminate the outer \(B-1\) terms. The parameters themselves have \(O(n)\)-bit descriptions.

## 2. A powered filter of degree O(B log B)

Define
\[
r_B=\left\lceil\log_4(8(B-1))\right\rceil,
\qquad G_B(x)=\Phi_B(x)^{r_B},
\qquad U_N(B)=\sum_{k=2}^B G_B(N/k).
\tag{5}
\]
The integer \(r_B\) can be constructed without floating-point logarithms by choosing the least \(r\) with \(4^r\ge8(B-1)\).

### Proposition 2. Powered spectral count

For all integers \(N\ge2\) and \(2\le B\le N\),
\[
\boxed{0\le U_N(B)-D_N(B)\le\frac18.}
\tag{6}
\]
The trigonometric degree of \(G_B\) is exactly
\[
\boxed{d_B=r_B(B-1)=O(B\log B).}
\tag{7}
\]
An approximation to \(U_N(B)\) with absolute error at most \(1/8\) rounds uniquely to \(D_N(B)\). Comparing that approximation with \(1/2\) decides \(P_N(B)\).

**Proof.** At a divisor, \(G_B(N/k)=1\). At a nondivisor, (3) with \(M=B\) gives
\[
0\le G_B(N/k)\le\left(\frac{k^2}{4B^2}\right)^{r_B}\le4^{-r_B}.
\]
The total excess is at most \((B-1)4^{-r_B}\le1/8\). The highest positive Fourier coefficient of \(\Phi_B\) is nonzero; raising it to the \(r_B\)-th power leaves a nonzero highest coefficient at frequency \(r_B(B-1)\). Thus the degree in (7) is exact. The total error from the mathematical approximation and a numerical approximation is at most \(1/4\), so rounding is unambiguous. \(\square\)

### Precision and total work

Each term remains inexpensive in the bit model. Exact remainder reduction gives \(a=N\bmod k\). If \(a=0\), the term is one. Otherwise the denominator in the sine quotient is separated from zero by \(|\sin(\pi a/k)|\ge2/k\). The numerator phase can likewise be reduced using the exact residue \(Ba\bmod k\). Thus large phase values need not be represented as uncontrolled floating-point angles.

For \(0\le u,v\le1\), \(|u^r-v^r|\le r|u-v|\). Evaluating the underlying \(\Phi_B\) to error of order \(1/(Br_B)\), with suitable rounding guards, therefore suffices to evaluate the sum to a fixed absolute error. The required working precision is \(O(\log B+\log r_B+n)=O(n)\) bits; polynomial-time sine evaluation on a reduced bounded argument is sufficient. Exponentiation by squaring adds \(O(\log r_B)\) multiplications per term.

The direct sequential evaluation still has \(B-1\) leaves and costs
\[
B\,\operatorname{poly}(n).
\tag{8}
\]
Expanding all Fourier coefficients is unnecessary and may be worse. A low-degree representation improvement does not by itself prove an equally large runtime improvement. In particular, (1) and (5) are short circuits even when their expanded Fourier degree is exponentially large in \(n\).

## 3. An optimal degree statement for a specific uniform filter model

The powered construction guarantees a property stronger than merely suppressing the particular rational phases arising for a supplied \(N\). It suppresses every real phase whose distance from an integer is at least \(1/B\). For that model, its degree order is optimal.

### Lemma 3. Chebyshev growth outside an interval

If a real polynomial \(p\) has degree at most \(D\) and \(|p(t)|\le1\) on \([-1,1]\), then for \(a>1\),
\[
|p(a)|\le T_D(a)=\cosh(D\operatorname{arcosh}a).
\tag{9}
\]

**Proof.** The assertion is immediate for \(D=0\). For \(D\ge1\), assume after changing sign that \(p(a)>T_D(a)\), and set \(c=p(a)/T_D(a)>1\). At the \(D+1\) Chebyshev extrema \(x_j=\cos(j\pi/D)\), the polynomial \(p-cT_D\) has alternating signs opposite to \(T_D(x_j)=(-1)^j\). It therefore has at least \(D\) roots in \((-1,1)\), plus the root \(a\). This contradicts its degree bound. The identity for \(T_D\) follows from its standard explicit representation [S2]. \(\square\)

### Proposition 4. Uniform suppression needs degree Ω(B log(1/epsilon))

Let \(B\ge4\), \(0<\epsilon<1\), and let \(Q\) be a possibly complex trigonometric polynomial of degree at most \(D\) satisfying
\[
Q(0)=1,
\qquad |Q(x)|\le\epsilon
\quad\text{whenever}\quad\operatorname{dist}(x,\mathbb Z)\ge1/B.
\tag{10}
\]
Then
\[
\boxed{
D\ge
\frac{\operatorname{arcosh}(1/\epsilon)}
{2\operatorname{arsinh}(\tan(\pi/B))}
\ge\frac B8\operatorname{arcosh}(1/\epsilon).
}
\tag{11}
\]

**Proof.** Replace \(Q\) by the real even polynomial
\[
\widetilde Q(x)=\frac{\operatorname{Re}Q(x)+\operatorname{Re}Q(-x)}2.
\]
It retains degree at most \(D\), value one at zero, and the suppression bound. It can be written \(p(\cos2\pi x)\) for a real polynomial \(p\) of degree at most \(D\). Put \(c=\cos(2\pi/B)\). Then \(p(1)=1\) and \(|p(u)|\le\epsilon\) on \([-1,c]\).

Map \([-1,c]\) affinely to \([-1,1]\). The point \(u=1\) maps to
\[
a=\frac{3-c}{1+c}=1+2\tan^2(\pi/B)>1.
\]
Lemma 3 gives \(1/\epsilon\le\cosh(D\operatorname{arcosh}a)\), and
\[
\operatorname{arcosh}a=2\operatorname{arsinh}(\tan(\pi/B)).
\]
For \(B\ge4\), convexity of tangent on \([0,\pi/4]\) gives \(\tan(\pi/B)\le4/B\). Since \(\operatorname{arsinh}u\le u\), the denominator is at most \(8/B\). This proves (11). \(\square\)

Taking \(\epsilon=1/(8(B-1))\) gives degree \(\Omega(B\log B)\). Proposition 2 has degree \(O(B\log B)\) and satisfies the required uniform suppression because \(\Phi_B(x)\le1/4\) whenever \(\operatorname{dist}(x,\mathbb Z)\ge1/B\). Hence this degree order is optimal within model (10).

**Scope matters.** This is not a lower bound for arbitrary \(N\)-dependent filters that only need to work on a finite collection of rational phases. It is not a lower bound on arithmetic-circuit size or on compressed summation. It is not a lower bound on integer factorization. Its conclusion is specifically that a normalized trigonometric polynomial uniformly suppressing the entire indicated phase region cannot have degree polynomial in \(\log B\).

## 4. A Boolean selector with a constant gap

The preceding sum approximates a full count. The following product directly targets the Boolean question.

### Proposition 5. Bounded product selector

With \(G_B\) from (5), define
\[
V_N(B)=1-\prod_{k=2}^B\bigl(1-G_B(N/k)\bigr).
\tag{12}
\]
Then \(0\le V_N(B)\le1\), and
\[
\boxed{
P_N(B)=1\implies V_N(B)=1,\qquad
P_N(B)=0\implies V_N(B)\le1/8.
}
\tag{13}
\]
Absolute evaluation error at most \(1/8\), followed by comparison with \(1/2\), decides the predicate.

**Proof.** Every factor in the product lies in \([0,1]\). If \(k\mid N\), its corresponding factor is zero. If there is no divisor, apply
\[
1-\prod_j(1-u_j)\le\sum_j u_j\quad(0\le u_j\le1)
\]
and Proposition 2's nondivisor bound. The displayed product inequality follows inductively from \(1-(1-u)(1-v)=u+v-uv\le u+v\). \(\square\)

This gives a bounded output and constant separation without requesting the full divisor count. A direct evaluation still requires \(B-1\) factors. A balanced product tree has logarithmic parallel depth but linear leaf work; sequential runtime must charge all leaves. The multivariate product after substituting \(N/k\) is not a single low-degree filter in the common variable \(N\).

The product is stable under absolute input perturbations within \([0,1]\): a telescoping expansion bounds the output difference by the sum of the input differences. Certified intervals or clipping approximations to \([0,1]\) therefore allow a constant total error with \(O(\log B)\) accuracy bits per factor. The unresolved issue is total evaluation work, not an exponentially large precision requirement.

## 5. Stable Lambert extraction by primitive-root grouping

Let
\[
\mathcal L_B(z)=\sum_{k=2}^B\frac{z^k}{1-z^k}
=\sum_{m\ge1}D_m(B)z^m,
\quad |z|<1.
\tag{14}
\]
The coefficient identity is the finite Lambert-series divisor identity [S1]. Define the harmonic numbers \(H_j=\sum_{i=1}^j1/i\), and the Ramanujan sums
\[
c_d(N)=\sum_{\substack{1\le a\le d\\(a,d)=1}}e^{2\pi iaN/d}.
\tag{15}
\]
These are integers, with the exact arithmetic formula
\[
c_d(N)=\sum_{e\mid(d,N)}e\mu(d/e)
\tag{16}
\]
given in DLMF §27.10 [S3].

### Proposition 6. Finite Ramanujan extraction

For all integers \(N\ge1\), \(B\ge2\),
\[
\boxed{
D_N(B)=(H_B-1)+
\sum_{d=2}^B\frac{H_{\lfloor B/d\rfloor}}d\,c_d(N).
}
\tag{17}
\]
The sum of the absolute values of its exact contributions is at most \(B-1\).

**Proof.** The finite geometric projector gives
\[
\frac1{1-z^k}=\frac1k\sum_{\zeta^k=1}\frac1{1-z/\zeta}.
\]
Thus
\[
\mathcal L_B(z)=-(B-1)+
\sum_{k=2}^B\frac1k\sum_{\zeta^k=1}\frac1{1-z/\zeta}.
\]
Group roots by their primitive order \(d\). The weight of order one is \(H_B-1\); the weight for \(d\ge2\) is \(H_{\lfloor B/d\rfloor}/d\). At positive coefficient index \(N\), the inner primitive-root coefficient is \(c_d(-N)=c_d(N)\), the equality following by complex conjugation and the integer formula (16). This proves (17).

To bound absolute contributions, use \(|c_d(N)|\le\varphi(d)\). The sum of the positive root weights is
\[
(H_B-1)+\sum_{d=2}^B\frac{H_{\lfloor B/d\rfloor}}d\varphi(d)
=\sum_{k=2}^B\frac1k\sum_{d\mid k}\varphi(d)
=B-1.
\]
The identity \(\sum_{d\mid k}\varphi(d)=k\) also follows by partitioning the \(k\)-th roots according to their primitive order. \(\square\)

This is a constructive way around the generic \(r^{-N}\) boundary-error condition number: first use the exact algebraic structure to extract the coefficient, then evaluate the finite arithmetic expression. There is no factor \(r^{-N}\) in (17).

### Precision and a fully charged direct realization

The transform has \(B\) arithmetic groups. Expanding every primitive root would have \(\sum_{d\le B}\varphi(d)=\Theta(B^2)\) terms; that expansion is unnecessary because (16) evaluates each group arithmetically.

A simple uniform construction is as follows. Build smallest-prime-factor, Möbius, and totient tables up to \(B\), charging this preprocessing. For each \(d\), compute \(g=(d,N)\) and use the equivalent formula
\[
c_d(N)=\mu(d/g)\frac{\varphi(d)}{\varphi(d/g)}.
\tag{18}
\]
This follows from (16) by prime powers and multiplicativity. It requires no factorization of \(N\). All these exact integers have \(O(n)\) bits. A basic sieve has at most \(O(B\log B)\) marking operations; conservative schoolbook arithmetic, table construction, and ordinary Euclidean gcd evaluation fit within
\[
\boxed{O(Bn^3)\text{ bit operations and }O(Bn)\text{ bits of table storage}.}
\tag{19}
\]
This is an upper bound for a straightforward realization, not an optimized arithmetic-function algorithm.

Only logarithmic fractional precision is needed for the harmonic weights. If every used \(H_j\) has absolute error at most \(\delta\), then its contribution to (17) has total error at most \(B\delta\), since \(|c_d(N)|/d\le1\). Choosing \(\delta=1/(64B)\), and allocating comparable budgets to products and additions, gives error below \(1/8\). All \(H_j\) may be accumulated sequentially with \(O(\log B)\) additional rounding guards; for example \(2\lceil\log_2(B+1)\rceil+10\) fractional bits are sufficient for elementary fixed-point error accounting. The magnitude of a harmonic number is at most \(1+\log B\), so the integer part adds only \(O(\log\log B)\) bits.

Rounding then recovers the integer coefficient. The method removes the earlier generic precision obstruction, but it does not compress the \(B\) arithmetic groups to polynomially many bit operations in \(n\). In particular, (19) is weaker than the preceding quotient-block divisor-count evaluator. Its purpose is to identify where structured Lambert extraction succeeds and where its cost remains.

Precomputation may be reused for several inputs with the same \(B\), but the first answer pays for it. The stated online gcd/group work also remains linear in \(B\) in this direct realization.

## 6. A certified reciprocal-phase block calculation

Fourier expansion leads to sums of reciprocal phases. There is a simple exact remainder formula for linearizing one such phase; it shows what a basic local compression certificate does and does not achieve.

Let \(A\) be an integer, \(K\ge1\), and \(H\ge1\). Define
\[
T_A(K,H)=\sum_{j=0}^{H-1}e^{2\pi iA/(K+j)}
\]
and its geometric-sum approximation
\[
\widetilde T_A(K,H)=e^{2\pi iA/K}
\sum_{j=0}^{H-1}e^{-2\pi iAj/K^2}.
\tag{20}
\]
The finite sum in (20) can be evaluated by its geometric formula, treating the removable integer-phase case exactly.

### Proposition 7. Explicit linear-phase certificate

For the stated integers,
\[
\boxed{
|T_A(K,H)-\widetilde T_A(K,H)|
\le\frac{2\pi|A|}{K^3}
\frac{(H-1)H(2H-1)}6.
}
\tag{21}
\]

**Proof.** The exact identity
\[
\frac1{K+j}=\frac1K-\frac j{K^2}+
\frac{j^2}{K^2(K+j)}
\]
and \(|e^{iu}-e^{iv}|\le|u-v|\) bound the \(j\)-th error by \(2\pi|A|j^2/K^3\). Summing squares gives (21). \(\square\)

Partition a dyadic interval of \(K\) integer indices in \([K,2K)\) into blocks of length at most \(H\le K\). Using the same certificate independently on every block gives total error at most
\[
\frac{4\pi|A|H^2}{3K^2}.
\tag{22}
\]
Thus, for \(A\ne0\), the simple sufficient rule
\[
H\le K\sqrt{\frac{3\epsilon}{4\pi|A|}}
\tag{23}
\]
certifies absolute error at most \(\epsilon\). Exact one-point blocks have zero approximation error and can always be used as a fallback. The case \(A=0\) is the exact sum \(H\).

The geometric ratio in (20) has rational phase denominator \(K^2\). Exact remainder reduction either detects ratio one or gives a sine denominator separated from zero by at least \(2/K^2\). Hence a block value can be evaluated to a requested error with polynomial bit work and appropriate logarithmic guards; the phase magnitude alone is not a precision obstruction.

For the complete small-divisor range \(K\le\sqrt N\), frequencies \(|A|\ge N\), and a per-dyadic absolute error budget \(\epsilon\le1\), the right-hand side of (23) is below one. Consequently this particular conservative block rule falls back to individual terms throughout that range. It does not provide the desired compression there.

This observation is deliberately narrow. Failure of the sufficient rule is not proof that the actual block error is large. Correlated error, cancellation across blocks, higher-order phase sums, stationary-phase methods, arithmetic grouping, or a different transform could change the analysis. In particular, (21) is an upper error bound and must not be read as a lower bound for all approximations.

## 7. Paths forward: the remaining polynomial-time obligations

The new explicit targets are
\[
U_N(B)=\sum_{k=2}^B\Phi_B(N/k)^{r_B},
\qquad
V_N(B)=1-\prod_{k=2}^B(1-\Phi_B(N/k)^{r_B}),
\]
and the stable Ramanujan transform (17).

A uniformly certified evaluator for \(V_N(B)\) with absolute error \(1/8\) in \(\operatorname{poly}(n)\) bit operations would directly decide the Boolean prefix. An evaluator for \(U_N(B)\) or (17) to the same accuracy would also suffice, but asks for more output information. All setup, index construction, arithmetic precision, summation or product work, and verification must be included.

Completed gains are the filter-order improvement, the matching uniform-suppression degree statement, the bounded Boolean target, and the stable structured coefficient extraction. The unresolved operation is compression of the arithmetic aggregation. Neither a short formula nor logarithmic parallel depth establishes the required sequential cost.

## 8. Bounded exact identity validation

The accompanying fixed-input program `spectral_identity_checks.py` checked (17) using exact Python integers and `fractions.Fraction`, with Ramanujan sums evaluated independently by (16). It covered every pair \(1\le N\le256\), \(2\le B\le64\): **16,128 pairs, zero failures**. Of these, 3,004 had zero divisor count and 13,124 had positive count; the largest observed count was 16. This includes \(B>N\), which is allowed by Proposition 6's broader identity statement.

The result is recorded in `spectral-identity-checks.json`. This finite validation checks the implementation and transcription of the exact identity; it is not an asymptotic benchmark or a replacement for its proof. It accepts no target from the command line. No cryptographic-size computation was performed. The separate powered-filter illustrations are prepared by the root task and are not duplicated here.

## Primary sources

- **[S1] NIST Digital Library of Mathematical Functions, §27.7, equation 27.7.2.** Lambert-series divisor identity. <https://dlmf.nist.gov/27.7>
- **[S2] NIST Digital Library of Mathematical Functions, §18.5(i), equation 18.5.1.** Explicit Chebyshev representation. The extremal bound needed here is proved in Lemma 3 rather than assumed. <https://dlmf.nist.gov/18.5>
- **[S3] NIST Digital Library of Mathematical Functions, §27.10, equations 27.10.4–27.10.5.** Ramanujan sum definition and Möbius/gcd formula. <https://dlmf.nist.gov/27.10>

All sources were opened during this investigation. The new statements in this note are derived explicitly, with no claim of literature-wide novelty. Numerical illustrations, if supplied separately, do not replace these proofs.
