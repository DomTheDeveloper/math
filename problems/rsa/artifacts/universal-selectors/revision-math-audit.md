# Mathematical audit of the selector revision

## Scope and current status

This is a read-only audit of the planned additions to the universal-selectors companion. The audit covers derivative identities, the relation between the cumulative integral and the padded prefix, the prescribed-panel sample count, the conservative Clenshaw–Curtis bit bound, the fresh bounded experiment, and comparison qualifications. It does not introduce a new factoring investigation, run factoring, alter the manuscript, or add Lean theorems.

**Final mathematical verdict: pass.** The stable manuscript additions, the complete calculus-and-cost supplement, the fresh receipt, and the figure-generation formulas have now been read. No substantive theorem or numerical-reporting correction is required. Two wording clarifications were sent to the manuscript agent; they do not change a theorem or a measured result.

## Derivatives and the fundamental theorem of calculus

For positive real t,
\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t)
\]
has derivatives
\[
E_N'(t)=\pi\sin(2\pi t)-\frac{\pi N}{t^2}\sin(2\pi N/t)
\]
and
\[
E_N''(t)
=2\pi^2\cos(2\pi t)
+\frac{2\pi N}{t^3}\sin(2\pi N/t)
+\frac{2\pi^2N^2}{t^4}\cos(2\pi N/t).
\]
The two positive terms from differentiating the reciprocal-phase contribution have the displayed signs. At an integer divisor d, both sine terms vanish, both cosine terms equal one, and
\[
E_N(d)=E_N'(d)=0,\qquad
E_N''(d)=2\pi^2[1+(N/d^2)^2]>0.
\]

For \(w_N(t)=e^{-\beta E_N(t)}\), the unshifted cumulative integral
\[
C_N(x)=\int_{3/2}^{x}w_N(t)\,dt
\]
satisfies \(C_N'(x)=w_N(x)\). The published padded prefix is \(J_N(k)=C_N(k+1/2)\). Its continuous extension therefore satisfies
\[
J_N'(x)=w_N(x+1/2),
\]
not \(w_N(x)\). A cumulative rise centered at upper integration limit d is centered at padded-prefix parameter \(d-1/2\). The manuscript and figure agents were informed of this distinction before their additions were completed.

The tilted objective is a different function: \(F_N(t)=t+N^3E_N(t)\), so \(F_N'(d)=1\). A divisor is a minimum of the energy, but an interior divisor is not a stationary point of the tilted objective.

The proposed energy-derivative figure's nondivisor example also checks: for N = 45 and t = 5/2, \(E=1\), \(E'=0\), and
\[
E''=2\pi^2[(36/5)^2-1]=(2542/25)\pi^2>0.
\]
Thus this point is a strict local minimum with positive energy, not a divisor zero.

For the local integral plot, the figure agent defines \(L(t)=C_{45}(t)-C_{45}(3-6w)\). With horizontal coordinate \(x=(t-3)/w\) and ordinate \(L(t)/w\), the derivative of the plotted ordinate with respect to x is exactly \(w_{45}(t)\). This normalized presentation is consistent with the fundamental theorem.

## Prescribed-panel sample count

For \(n=\operatorname{bitlength}(N)\), set
\[
s=\lceil\sqrt n\rceil,\quad q_G=4n+4,\quad
h_0=\frac1{32Ns},\quad
\ell_a=\frac2N+\frac2{a^2-N^{-2}}.
\]
The specified equal subdivision gives
\[
P_k=\sum_{a=2}^k\left\lceil\frac{\ell_a}{h_0}\right\rceil.
\]
The reviewed upper bound is \(P_k<108Ns\). For every nonempty prefix \(k\ge2\), the retained interval centered at 2 supplies
\[
\ell_2>\frac12,\qquad
P_k\ge\left\lceil\frac{\ell_2}{h_0}\right\rceil>16Ns.
\]
Consequently, literal evaluation of every prescribed Gaussian node has
\[
16Ns(4n+4)<Q_k=P_kq_G<108Ns(4n+4),
\]
so \(Q_k=\Theta(Nn^{3/2})\). The Clenshaw–Curtis construction uses twice as many listed nodes per panel and has the same order; sharing adjacent panel endpoints changes only constants.

This lower bound applies to the specified panel construction with all prescribed nodes evaluated. It is not a lower bound for adaptive Arb integration, another certified evaluator, or integer factorization generally.

At \(n=2048\), \(s=46\), \(q_G=8196\), and the Gaussian coefficients are
\[
6{,}032{,}256N<Q_k<40{,}717{,}728N.
\]
A full prefix table performs the interval work once, retains \(O(Nn)\) bits, and supports later comparisons. The first answer must include construction. Recomputing all bisection queries independently adds a factor \(O(n)\); the literal node count then has order \(\Theta(Nn^{5/2})\). A table's \(O(n)\) comparisons are not automatically \(O(n)\) bit operations.

## Conservative schoolbook bit bound: confirmed realization

The proposed \(O(Nn^{11/2})\subseteq O(Nn^6)\) first-answer bound is arithmetically consistent with \(O(Nn^{3/2})\) samples and an \(O(n^4)\) certified cost per sample, with polynomial setup charged. Independently recomputed bisection queries then give \(O(Nn^{13/2})\subseteq O(Nn^7)\).

The manuscript and corrected supplement support that specific exponent by explicitly accounting for:

- O(n)-bit working precision, including argument magnitudes and guard bits.
- Schoolbook multiplication and division at O(n²) bit cost.
- Certified elementary-function evaluation using bounded or reduced arguments and finite series, with its arithmetic count.
- The finite cosine-sum generation of Clenshaw–Curtis nodes and weights.
- Certified treatment of negligible exponentials, rather than silently treating underflow as exact zero.
- Dyadic or otherwise budgeted accumulation over exponentially many samples, without allowing exact rational denominators to grow unboundedly with the number of terms.

The \(11/2\) and 6 exponents are conservative theoretical upper bounds for a specified implementation. They are not measured exponents and must not be promoted to matching Theta bit bounds. The older published proof used an unspecified polynomial per-sample cost; the more explicit argument is a new paper-level addition.

The final manuscript uses the actual assigned Clenshaw–Curtis node count in the per-weight error denominator. Its Machin identity
\[
\pi=16\arctan(1/5)-4\arctan(1/239)
\]
provides geometric convergence, hence O(n) terms at O(n)-bit precision. Bounded-argument series, square-root bisection, and the certified exponential cutoff support O(n³) conservative elementary-function costs. A Clenshaw–Curtis weight contains O(n) cosine terms, supporting O(n⁴) even when regenerated for each node. Multiplying by O(Nn^(3/2)) nodes yields the stated bound.

The full paper also charges complete factorization correctly. If successive quotients satisfy \(N_{j+1}\le N_j/2\), then
\[
\sum_j N_j n_j^{11/2}\le n^{11/2}\sum_jN_j\le2Nn^{11/2}.
\]
Thus rebuilding a complete prefix table after each extraction does not add another multiplicative n to that full-table upper bound. Independent bisection evaluation remains the separate extra-n case.

## Fresh N = 4087 receipt

The source receipt is artifacts/universal-selectors/certified-4087-result.json in the revision checkout. Read-only aggregation confirms:

| Field | Recorded value |
|---|---|
| N and bit length | 4087, 12 bits |
| Completed search | true |
| Least divisor | 61 |
| Verified ordered factors | p = 67, q = 61 |
| Integral queries | 12 |
| Sum of callback evaluations | 957,135 |
| Search result.seconds | 3.8228551629981666 |
| Outer elapsed including validation | 3.8228649180018692 |
| Accepted radii below sufficient tolerance | true for all 12 queries |

The queried prefixes are 2044, 1022, 511, 256, 128, 64, 32, 48, 56, 60, 62, and 61. Their accepted truth values are consistent with the first divisor 61. Both timings round to 3.823 seconds; the more precise 3.822864918 value must be labeled elapsed including validation.

This is a fresh bounded adaptive-Arb experiment. It does not measure the prescribed high-order scheme, and it is not RSA-2048 factor recovery. The receipt explicitly records that no 2048-bit recovery was performed. The helper's small-input cap remains part of its documented scope.

## Comparison and formalization qualifications

The comparison should use distinct rows for:

- Actual adaptive-Arb toy measurements, with no proved all-N successful-runtime bound.
- The unimplemented prescribed-panel construction and its proved sample count and conservative bit upper bound.
- Standard GNFS with heuristic \(L_N[1/3,(64/9)^{1/3}]\), whose constant is about 1.9230.
- Multiple-number-field variants with the separate asymptotic constant about 1.9019.
- Fan Factories' shared-precomputation or batch tradeoffs, including their construction costs instead of presenting amortized per-target work as first-answer runtime.
- The rigorous deterministic \(N^{1/5+o(1)}\) classical upper bound.
- Polynomial quantum factoring in its separate computation model.

An asymptotic expression with an omitted lower-order term or hidden constant is not a calibrated RSA-2048 runtime in seconds. The stated fixed-panel sample lower bound must not be attributed to GNFS, Arb, or all factoring methods.

All additions are paper-level proofs. The earlier Lean artifact and its count of 39 compiled proofs do not cover these calculus, complexity, or experiment additions. No new Lean verification should be claimed.

## Final manuscript and figure read

The complete manuscript diff at papers/universal-selectors/paper.tex was read after the manuscript agent declared the text stable. Existing global-minimum, finite-gap, and triangular-map theorem statements remain unchanged. The new derivatives, kernel identities, prescribed sample sandwich, explicit bit realization, first-answer accounting, 2048-bit count interpretation, experiment section, comparison section, and Paths Forward were checked.

The complete artifacts/universal-selectors/calculus-and-cost.md supplement was read as well. Its small proof clarifications were applied: Q is explicitly the actual number of node visits including the Clenshaw–Curtis factor of two, and the Machin identity is written out.

The figure generator code was inspected without execution. It evaluates the stated analytic derivatives, uses the exact stable local identity
\[
E_N(d+h)=\sin^2(\pi h)+\sin^2\!\left(-\frac{\pi Nh}{d(d+h)}\right)
\]
only with a supplied illustrative divisor, and labels the local trapezoidal area as noncertified. Its normalized cumulative curve has the correct derivative. The 4087 trace uses the existing receipt and does not call the integral evaluator. The figure names and manuscript captions agree.

The manuscript's Fan Factories implementation disclaimer and its approximately 1.7929 per-additional-target constant at a GNFS-sized preprocessing budget were checked against the [primary working paper](https://storage.googleapis.com/deepmind-media/papers/Fan_Factories_Multiple_Number_Fields_in_Factorization_Factories_and_Batch_NFS.pdf), especially its table of exponent constants and discussion of implementation scope. Its first-target versus amortized distinction is accurate. The other comparison rows preserve their deterministic, heuristic, or quantum scope.

Two small editorial clarifications were requested from the manuscript agent:

1. Say stationarity does not force **both** phases to be integers, aligning the sentence directly with the supplied example, where N/t = 18 is an integer.
2. Describe the 4087 **final certified bracket** as false at 60 and true at 61; this avoids calling 61 the first chronologically true query, since the initial query 2044 was already true.

Neither point changes the mathematics. No factorization was run, no input cap was changed, no new polynomial-time investigation was started, and no manuscript or publication file was edited by this audit.

## Release integration

Both requested editorial clarifications were applied before the final ten-page build. The published source now says "without both phases being integers" and identifies the final certified false/true bracket at 60 and 61. The mathematical verdict is unchanged.
