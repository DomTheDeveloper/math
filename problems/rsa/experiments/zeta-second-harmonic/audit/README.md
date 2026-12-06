# Audit of Existing Coefficient and Locator Evaluators

**Dom the Developer**  
December 6, 2026

This bounded source review found genuine identities, exact local computations, and conditional reductions, but no generally applicable cheap certified evaluator for the individual ordinary-zeta coefficient or a broad factor-location decision. The strongest implemented improvement inspected is classical consecutive-product interpolation on a supplied interval.

All primary links pin the RSA suite's main commit [d103e028189c](https://github.com/DomTheDeveloper/math/commit/d103e028189cea65a4b2587039c6519686cf57e6), dated December 4, 2026. Blob identifiers below are twelve-character prefixes. This was **source review**, without Lean replay, experimental execution, target searches, or certified evaluation of an integral. Recorded performance remains the source's reported evidence.

## 1. Efficiency contracts in better.lean

[better.lean](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/lean/better.lean), blob 10330f251ca2, defines the faster, polynomial-time, and linear-time goals as explicitly open propositions. Their statements require one fixed machine, correctness on every admitted input containing only N, and bounds on actual executions.

The theorem charged_phases_suffice_for_main requires both all-input phased execution certificates and a FasterThanConventionalGNFS rate proof. Neither is constructed by that implication. The proved rate equivalences organize the questions without supplying an evaluator.

Dynamic preprocessing is charged. Fixed program description and offline synthesis are outside this asymptotic model; the source therefore requires additional program-size and construction-cost accounting for finite-range claims.

## 2. Spectral identities and conditional decoders

[SpectralCancellation.lean](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/problems/rsa/papers/spectral-cancellation/lean/SpectralCancellation.lean), blob afb06f7ce066, proves shifted_count:

$$
\#\{(x,y)\bmod n:x^2-y^2=1\}=\varphi(n)
$$

for nonzero odd n. Its semiprime_decoder derives the factor sum from that cardinality under primality, coprimality, and oddness assumptions. No fast cardinality evaluator accompanies the statement.

The collision decoder is a polynomial identity; the mixed-conic decoder assumes opposite sign cases; the Dedekind decoder assumes its decisive scalar identity. These are useful reconstruction interfaces. The [paper](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/problems/rsa/papers/spectral-cancellation/paper.md), blob 8a7858576f93, explicitly describes the spectral coefficient as an oracle identity.

## 3. A genuine local improvement: interval products

That paper and [interval.c](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/problems/rsa/papers/spectral-cancellation/interval.c), blob e6bc6b2c7a79, give consecutive-product interpolation with exact GMP convolution. For a supplied interval of width $W$, the written scalable construction uses softly $O(\sqrt W)$ arithmetic work. It is cheaper than scanning every position.

The implementation validates inversions and distinguishes an empty interval, a verified divisor, and unresolved work. Its block parameter is capped at 65,536. Reusable setup constructs an N-specific polynomial rather than stored factor locations; setup, storage, and query costs are disclosed separately.

The scope is local. Covering the full interval below $\sqrt N$ returns the classical softly $O(N^{1/4})$ scale. Efficient selection or coverage of useful intervals remains a separate obligation; this construction establishes no new general factoring exponent.

## 4. Ordinary-zeta extraction and arithmetic correction

[ordinary_zeta.py](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/problems/rsa/code/signed-midpoints/first-harmonic/ordinary_zeta.py), blob e2a40be17568, uses approximately 480N nonnegative-height samples at its defaults, with an approximately 48N-term dense sum at each height. Its numerical checks compare meshes and three mpmath values. The file supplies no certified Euler–Maclaurin remainder or complete quadrature error.

[verify.py](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/problems/rsa/code/signed-midpoints/first-harmonic/verify.py), blob 79409290798d, checks the two tiny numerical reconstructions by exact division. That validates those outputs without certifying the numerical procedure generally.

[corrected_filter.py](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/problems/rsa/code/signed-midpoints/first-harmonic/corrected_filter.py), blob cd75620da83c, loads a selected case and an existing neighbor-primality receipt, screens nearby offsets, and certifies a reduced smoothing-bias envelope. The subtraction depends on the separately established neighboring coefficient. The script supplies neither a full integral evaluation nor a sublinear-in-N height scale.

## 5. Sawtooth decisions, prime ranks, and saved work

[Research/Hilo.lean](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/lean/Research/Hilo.lean), blob ad9d0beec059, proves exact isolation with b queries assuming test(t) is true exactly when t is at most the target. Its bC query-charge bound also assumes every query costs at most C. Comparator construction and arithmetic overhead remain separate.

The actual [sawtooth_search.py](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/problems/rsa/sawtooth-search/code/sawtooth_search.py), blob 5b87397438ce, performs cofactor batches and wheel-filtered half-sum tests, preserving certified state across cuts. Exhausted finite work raises an exception.

The large-input default avoids exact prime ranks. Explicit rank requests can invoke costly prime counting; historical rank selection enumerates primes. The [formula catalogue](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/problems/rsa/sawtooth-search/FORMULAS.md), blob 2dfd296de15a, charges quadratic-size inverse tables and records $O(N^{3/4})$ sieve updates with $O(\sqrt N)$ table entries for the archived cumulative-rank implementation.

## 6. Prime counts and Hurwitz cutoffs

[SawtoothTipCount.lean](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/lean/Research/SawtoothTipCount.lean), blob c169fcb0058c, uses canonical Mathlib primes and proves that the tip count differs from the prime count at $\sqrt y$ by at most one. It provides no execution-cost theorem. Its final RH equivalence takes the classical von Koch equivalence as an explicit premise.

The [Hurwitz cutoff paper](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/problems/rsa/papers/hurwitz-cutoff/paper.tex), blob a926b5fb7ba9, proves in writing that a suitably padded truncated moment rounds to a value changing when its prime cutoff reaches a divisor. Trial division computes this value. Below the smaller factor, the omitted normalized contribution still contains the factor sum; direct trace enumeration is exponential in padded bit length.

[CutoffEvaluator.lean](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/problems/rsa/lean/RSA/CutoffEvaluator.lean), blob 8c74fe347392, contains elementary arithmetic results, including a prefix comparison assuming a unique accepted candidate. It does not supply the full analytic proof or an efficient evaluator.

## A specific first-harmonic summary discrepancy

The [first-harmonic README](https://github.com/DomTheDeveloper/math/blob/d103e028189cea65a4b2587039c6519686cf57e6/problems/rsa/artifacts/signed-midpoints/first-harmonic-README.md), blob 0535cb327e40, says in its opening: “Both of those certificates crossed the first midpoint threshold.” Its cohort table instead reports: “Two certified first readings, zero certified first directions.”

The displayed public enclosures start at zero and have upper endpoints 0.005627884 and 0.003266056. Their respective cutoff values, approximately 0.00141330248 and 0.00081925966, lie inside them. Thus those enclosures certify neither direction. Later withheld-factor comparisons establish the true sides, but cannot turn these coarse intervals into direction certificates. The accompanying documentation correction makes the opening agree with these intervals and the cohort table.

These findings identify the remaining computational obligations in the inspected routes. They neither exclude other representations nor prove a lower bound for general factoring.
