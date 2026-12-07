# Calculus, certified recovery, and the cost of the prescribed mesh

**Dom the Developer**  
**Expanded edition, December 6, 2026**

This supplement extends the original universal-selector paper with explicit
derivatives, the fresh 12-bit computation, a matching sample-count bound for
the prescribed quadrature rule, and conservative bit-operation accounting.
The arguments are paper-level proofs. They are not new Lean theorems, and
the guaranteed quadrature construction is distinct from the adaptive Arb
program used in the recorded experiments.

## 1. Energy, slope, and curvature

For N>=2 and t>0, let

\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t).
\]

The chain rule gives

\[
E_N'(t)=\pi\sin(2\pi t)-\frac{\pi N}{t^2}\sin(2\pi N/t),
\]

and

\[
E_N''(t)=2\pi^2\cos(2\pi t)
+\frac{2\pi N}{t^3}\sin(2\pi N/t)
+\frac{2\pi^2N^2}{t^4}\cos(2\pi N/t).
\]

At a positive integer divisor d, both sine phases are integer multiples of
pi, so

\[
E_N(d)=E_N'(d)=0,\qquad
E_N''(d)=2\pi^2(1+N^2/d^4)>0.
\]

Taylor's theorem consequently yields

\[
E_N(d+h)=\pi^2(1+N^2/d^4)h^2+O(h^3).
\]

The converse from a vanishing derivative is false. An exact example is
N=45 and t=5/2:

\[
E_{45}(5/2)=1,\quad E_{45}'(5/2)=0,\quad
E_{45}''(5/2)=2\pi^2(1296/25-1)>0.
\]

This point is a strict local minimum with positive energy, not a divisor.
For the selector objective F_N(t)=t+N^3 E_N(t), the derivatives are
F_N'=1+N^3 E_N' and F_N''=N^3 E_N''. For odd N, F_N'(2)=1 and
F_N(2)=N^3+2; t=2 is a strict constrained local minimum, while F_N(N)=N.
The global-minimum theorem therefore cannot be replaced by an arbitrary
stationary-point or local-optimization calculation.

![Energy, analytic derivatives, and local quadratic behavior](../../papers/universal-selectors/figures/energy-derivatives.png)

The figure is a resolved small-input illustration. Its zero and local
minimum markers are analytical landmarks, not data supplied to a factor
search.

## 2. Shaded area and the fundamental theorem of calculus

Set n=bitlength(N), beta=4N^2 n, and w_N(t)=exp(-beta E_N(t)). For a real
upper endpoint x>=3/2, define

\[
C_N(x)=\int_{3/2}^{x}w_N(t)\,dt.
\]

The integrand is continuous and positive, so

\[
C_N'(x)=w_N(x)>0,\qquad
C_N''(x)=-\beta E_N'(x)w_N(x).
\]

The discrete query in the paper is J_N(B)=C_N(B+1/2). Extending this
definition to real B gives J_N'(B)=w_N(B+1/2). The half-unit translation
must be retained when comparing a prefix-endpoint plot with an energy plot.
The actual smooth integral is strictly increasing; its apparently flat
sections are tiny positive slopes, unlike the exact flat pieces in the
separate triangular divisor-map area.

The calculus identity proves the slope of the area curve. It does not give
a fast evaluable antiderivative: computing C_N(x) with its certified error
remains part of the problem.

Near a divisor d, the local Gaussian width is

\[
\sigma_d=\frac1{\sqrt{\beta}\,\pi\sqrt{1+N^2/d^4}}.
\]

The local approximation is w_N(d+h) approximately exp(-(h/sigma_d)^2).
The integral figure uses an explicitly labeled local window and numerical
samples around the known small illustrative divisor d=3 of N=45. Its
shaded area and cumulative curve illustrate the derivative identity; they
are not interval certificates and are not used to time the selector.

![Resolved peak, shaded local area, and cumulative integral](../../papers/universal-selectors/figures/integral-local-peak.png)

## 3. Fresh measured computation: 4087

The retained receipt certified-4087-result.json records the actual call of
the bounded adaptive Arb helper on N=4087 with a per-query evaluation
budget of 250000. The selector received N and its numerical budget. After
the integral search terminated, exact divisibility checks validated its
answer.

| Quantity | Recorded result |
|---|---:|
| Input | 4087 |
| Input bits | 12 |
| Least divisor q | 61 |
| Complementary factor p | 67 |
| Exact product | 67*61=4087 |
| Integral decisions | 12 |
| Integrand callbacks | 957135 |
| Elapsed seconds, including post-search validation | 3.8228649180018692 |
| All returned radii below the sufficient tolerance | true |
| Python / python-flint | 3.12.16 / 0.9.0 |

The decisive queries were false at B=60 and true at B=61. Their returned
enclosures were, respectively,

\[
J_{4087}(60)\in[-3.38\,10^{-153},3.38\,10^{-153}],
\]

and an enclosure centered at
1.34139926417677098764311582457564042*10^-5 with displayed radius
2.48*10^-41. The true integral is nonnegative; a symmetric enclosing ball
may extend slightly below zero. The certified comparisons, not the
displayed rounded decimal strings, decide the predicate.

The program still caps inputs at N<=4096. No 2048-bit recovery was
performed, and no RSA-2048 runtime was measured. The replay script writes
a new receipt and preserves this original measurement.

![Actual certified binary-search trace for 4087](../../papers/universal-selectors/figures/selector-search-4087.png)

## 4. Matching sample complexity for the prescribed panels

For 2<=B<=N, retain the intervals [a-1/N,a+1/N], a=2,...,B, and use
z=t-N/t. Their transformed lengths are exactly

\[
\ell_a=\frac2N+\frac2{a^2-N^{-2}}.
\]

The existing proof bounds their total length by 10/3. Write

\[
s=\lceil\sqrt n\rceil,\quad h_0=\frac1{32Ns},\quad m=4n+4,
\quad P_B=\sum_{a=2}^B\left\lceil\frac{\ell_a}{h_0}\right\rceil.
\]

The upper bound is

\[
P_B<\frac{10}{3h_0}+N<108Ns.
\]

The interval at a=2 already satisfies ell_2>1/2, hence

\[
P_B\ge\ell_2/h_0>16Ns.
\]

If the m-node Gaussian rule evaluates every prescribed node, Q_B=mP_B.
Therefore

\[
\boxed{16Nsm<Q_B<108Nsm},\qquad
\boxed{Q_B=\Theta(Nn^{3/2})=\Theta(2^n n^{3/2})}.
\]

The cosine-based 2m-node Clenshaw-Curtis realization doubles the node-visit
constants and has the same asymptotic order. Reusing adjacent endpoint
values can change constants but not this order.

This is a lower bound for the prescribed partition and node-visiting
procedure. It is not a lower bound for adaptive Arb, other integral
evaluators, or all factoring algorithms. Additional certified pruning
would define a different algorithm.

## 5. Explicit conservative bit-operation realization

In this section, Q is the actual total number of node visits, including
the factor of two for the Clenshaw-Curtis realization.

The reviewed numerical budget requires sample-location error at most
rho/(256N^7), function-value error at most 1/(128N^7), global weight error
at most 1/(64 Q N^7), and a global accumulation error at most 1/(32N^7),
where rho=1/(8*pi*N*sqrt(n)). All tolerances require O(n) fractional bits
because log(Q)=O(n). Operand magnitudes have O(n) integer bits.

Multiplication by beta=4N^2n adds O(n) internal guard bits to energy
evaluation. Trigonometric argument reduction for arguments of magnitude
O(N) adds O(n) guard bits. Rounded dyadic accumulation adds O(log Q)=O(n)
bits. Thus a sufficiently large fixed multiple of n, with logarithmic
guards, suffices throughout.

An explicit elementary realization can be charged conservatively as
follows:

| Component | Construction | Bit cost |
|---|---|---:|
| Fixed-precision multiplication / division | Schoolbook arithmetic on O(n)-bit operands | O(n^2) |
| Sine / cosine / exponential | Certified range reduction and O(n)-term bounded-argument series | O(n^3) |
| Square root | O(n) dyadic bisection steps | O(n^3) |
| One Clenshaw-Curtis weight | O(n) cosine terms | O(n^4) |
| One complete node contribution | Including conservative regeneration of its weight | O(n^4) |

Machin's identity pi = 16 arctan(1/5) - 4 arctan(1/239) supplies
geometrically convergent alternating series. Thus O(n) terms and
schoolbook fixed-precision arithmetic generate a certified pi enclosure
in O(n^3) bit work. After trigonometric argument reduction the argument is bounded.
For exp(-u), u>=0, a certified sufficiently large u permits returning a
negligible enclosing interval. Otherwise u=O(n), and halving, a bounded
series, and repeated squaring need only polynomial work and O(n) total
precision. Stable rationalized coordinates avoid cancellation for z<0.
All sums use the allocated rounded dyadic error budget, not growing
exact-rational denominators.

Consequently the prescribed full-prefix construction admits

\[
T_{\rm build}=O(Nn^{3/2})O(n^4)
=O(Nn^{11/2})\subseteq O(Nn^6).
\]

Exact panel endpoints and individual rational panel positions have O(n)
bit descriptions. Generating them, writing O(Nn) prefix-table bits, and
even performing sequential scans for later bisection comparisons fit
inside the bound. Reference nodes and weights could instead be reused;
the estimate above deliberately charges their regeneration.

Thus the first answer with reused interval work has conservative bit cost
O(2^n n^6). Independently recomputing all O(n) bisection queries instead
gives O(Nn^(13/2)), contained in O(2^n n^7). These are theoretical
implementation bounds, not fitted exponents from the adaptive timings.
The general successful-runtime bound for the adaptive program remains
unproved.

## 6. The 2048-bit specialization is a count, not an execution

For n=2048, s=46 and m=8196. The literal Gaussian construction satisfies

\[
6{,}032{,}256N<Q_B<40{,}717{,}728N.
\]

Since 2^2047<=N<2^2048, these are approximately 9.75*10^622 to
1.32*10^624 node evaluations. The Clenshaw-Curtis node-visit counts double.
No seconds estimate follows without a realized implementation and a
computation-rate model. These are not hardness bounds for RSA generally.

The sufficient output accuracy 2^(-(7n+2)) becomes 2^-14338. Linear
precision growth does not remove the exponentially many prescribed nodes.

## 7. Comparison with established methods

Use L_N[alpha,c]=exp((c+o(1))(ln N)^alpha (ln ln N)^(1-alpha)).

| Method | Asymptotic statement | Scope |
|---|---|---|
| Prescribed selector mesh with reused interval work | O(2^n n^6) bit upper bound | Explicit conservative classical realization |
| Rigorous deterministic factorization | N^(1/5+o(1)) | Established general upper bound |
| Standard GNFS | L_N[1/3,(64/9)^(1/3)] | Heuristic general-purpose classical benchmark |
| Multiple number field sieve | L_N[1/3,1.9019...] | Improved heuristic asymptotic constant |
| Shor | Polynomial in n | Quantum computation model |

The November 2026 Fan Factories working paper studies improvements with
shared preprocessing or batches. An example uses preprocessing
L_N[1/3,1.9230...] and subsequent per-input work L_N[1/3,1.7929...]. The
first answer includes both costs. Neither such leading-order constants
nor the present sample formulas are measured RSA-2048 running times.

The prescribed selector does not beat the state of the art. Its exact
recovery formulation is useful, but a fast general classical evaluator
remains open. A certified prefix decision in O(n^c) time would give
least-divisor recovery in O(n^(c+1)+n^2) time; a certified global-minimum
value within 1/4 would require only one such value computation followed
by rounding. These are conditional reductions, not completed fast
evaluators.

## References

1. NIST DLMF, Quadrature, section3.5. https://dlmf.nist.gov/3.5
2. R.P.Brent, Fast multiple-precision evaluation of elementary functions.
   https://maths-people.anu.edu.au/~brent/pub/pub034.html
3. D.Harvey and M.Hittmeir, A log-log speedup for exponent one-fifth
   deterministic integer factorisation. https://arxiv.org/abs/2105.11105
4. D.Harvey and M.Hittmeir, Deterministic methods for finding elements of
   large multiplicative order, December1,2026.
   https://link.springer.com/article/10.1007/s40993-026-00824-0
5. K.Dvijotham et al., Fan Factories: Multiple Number Fields in
   Factorization Factories and Batch NFS, working paper, November5,2026.
   https://storage.googleapis.com/deepmind-media/papers/Fan_Factories_Multiple_Number_Fields_in_Factorization_Factories_and_Batch_NFS.pdf
6. P.W.Shor, Polynomial-Time Algorithms for Prime Factorization and
   Discrete Logarithms on a Quantum Computer.
   https://arxiv.org/abs/quant-ph/9508027
