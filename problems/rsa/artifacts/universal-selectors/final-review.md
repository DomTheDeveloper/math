# Independent final review

December 6, 2026. Static mathematical/code review only; no new numerical experiments were run.

Reviewed: global-minimum-audit.md, certified_toy_integrals.py, the supporting prefix-integral theorem in all-n-selector-audit.md, and the proposed triangular-map extension.

## Verdict

**No correctness defect found in the global-minimum theorem for any integer \(N\ge2\), or in the interval-decision logic for the implementation's intended integer inputs.** The triangular scheme extends correctly to primes and prime powers on \([2,N+1]\). One overstatement about the full triangular area being equivalent to factoring was corrected in alternatives-audit.md §5, as specifically authorized; the proved reduction for the full area is one-way.

## 1. Global-minimum theorem

The proof of
\[
d_*(N)-\frac1{16N^3}\le
\min_{2\le t\le N}\bigl(t+N^3E_N(t)\bigr)
\le d_*(N)
\]
is valid.

The decisive steps withstand the endpoint and prime-input cases:

* A minimizer has objective at most \(d_*(N)\le N\), hence \(E_N(t_*)<N^{-2}\).
* Its nearest integer \(a\) belongs to \(\{2,\ldots,N\}\). If \(ab\ne N\), where \(b\) is nearest to \(N/t_*\), then \(1\le N(r+s)\), so \(E_N(t_*)\ge2/N^2\), a contradiction.
* Therefore a is a divisor. Completing the square gives the stated value loss \(1/(16N^3)\). If \(a>d_*\), the integer separation of at least 1 contradicts the available upper bound.
* With \(a=d_*\), the inequality \(\delta+4N^3\delta^2\le0\) gives the stated minimizer location \(d_*-1/(4N^3)\le t_*\le d_*\).

The \(N=2\) singleton interval is handled correctly. The fixed-error rounding bound is also correct:
\[
\frac14+\frac1{16N^3}\le\frac{33}{128}<\frac12.
\]
Conversely returning the known least divisor approximates the minimum within the required tolerance, so this particular fixed-accuracy minimum-value task is indeed polynomial-time equivalent to least-divisor computation.

The false local minimum at \(t=2\) for odd \(N\ge3\) is valid: the right derivative is 1, while its objective exceeds the value at N. It establishes failure of a local certificate, not a lower bound for all global optimization methods.

## 2. Analytic callback and interval certificate

The Python program implements the **prefix integral**, not the global-minimum objective. Its parameters match the proved prefix gap: \(\beta=4N^2\operatorname{bitlength}(N)\), endpoints \(3/2\) and \(B+1/2\), threshold \(3/(2N^7)\).

The callback
\[
z\longmapsto
\exp\{-\beta[\sin^2(\pi z)+\sin^2(\pi N/z)]\}
\]
is holomorphic on \(\mathbb C\setminus\{0\}\). The reciprocal introduces the only excluded location; sine and exponential are entire, and the powers are integer squares. Rejecting every rectangular input ball containing zero with a non-finite result therefore satisfies the analytic-callback contract. Ignoring the Boolean flag after applying this guard is safe: the guard is conservative in both callback modes. There is no unhandled logarithm or square-root branch cut. See the official [python-flint callback contract](https://python-flint.readthedocs.io/en/latest/acb.html#flint.acb.integral).

The computation uses integer constants and Arb arithmetic rather than binary floating-point approximations to endpoints or thresholds. Arb comparisons return true only when the inequality is certain for the whole input enclosures. Consequently, the tests “result.real > threshold” and “result.real < threshold” certify the desired side of the exact rational threshold; overlapping balls return no decision. The finite-result and imaginary-zero checks are conservative. See [python-flint comparison semantics](https://python-flint.readthedocs.io/en/latest/general.html#inexact-numbers-and-numerical-evaluation).

A requested tolerance is a goal, not evidence that it was achieved. The program correctly bases acceptance on the returned enclosure's strict threshold separation. It need not additionally require its diagnostic radius flag: separation alone suffices. Resource-limited nonconvergence does not invalidate a returned enclosure under FLINT's documented contract; it may instead leave the result too wide to decide. The code returns an incomplete outcome in that case. See [FLINT integration contract](https://flintlib.org/doc/acb_calc/integrate.html).

The supporting prefix-gap proof also checks out for \(N\ge2\), including its padding, \(N^{-4}\) neighborhood, no-divisor lower bound on energy, and sufficient midpoint-rule error budget.

**Minor input-contract wording only:** the docstring says only the fixed listed inputs are accepted, while the assertion accepts the bounded range \(2\le N\le4096\), \(1\le B\le N\). The theorem additionally assumes integer N and B; all listed and binary-search calls satisfy that assumption, but the function does not explicitly type-check B. These are not certificate defects for the intended calls.

## 3. Triangular extension through N

For every integer \(N\ge2\), use
\[
\delta_N(k)=\lfloor N/k\rfloor-\lfloor(N-1)/k\rfloor=[k\mid N],
\]
\[
W_N(x)=\delta_N(\lfloor x\rfloor)
\max(1-|2(x-\lfloor x\rfloor)-1|,0),
\qquad 2\le x\le N+1,
\]
with the right endpoint set to zero. For integer \(1\le B\le N\),
\[
A_N(B)=\int_2^{B+1}W_N(x)\,dx
=\tfrac12\#\{d:2\le d\le B,\ d\mid N\}.
\]

Thus \(A_N(1)=0\), \(A_N(N)\ge1/2\), and its first positive prefix is \(B=d_*(N)\). Binary search initialized at 1 and N returns N for a prime and the prime base for a prime power. Including the full interval \([N,N+1]\) is necessary to include the prime-input tooth. For a simple certified comparison, error at most \(1/8\) and threshold \(1/4\) give a strict gap.

This piecewise-linear W is not the analytic callback above. An Arb integration implementation for it must respect its integer and half-integer knots, for example by interval splitting or analytic-aware piecewise evaluation. The current “reject zero only” guard would not certify holomorphic continuation of W across those knots.

**Reduction distinction:** the threshold predicate \(A_N(B)>1/4\) is equivalent to least-divisor existence, and it is polynomial-time reducible both to and from factoring. Full sufficiently accurate area evaluation gives a prefix divisor count and implies factoring. This review establishes no reverse polynomial-time reduction from that full counting task to known factorization. The authorized correction in alternatives-audit.md now states this explicitly.

The original prime-pair map retains its narrower domain. Neither this extension nor the numerical certificates establish a new fast all-input factoring algorithm.
