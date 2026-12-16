# RSA, factorization and cryptography

## How much does one halving cost?

[Cost model](interval-cuts/) · [Paper](interval-cuts/Interval_Cuts.pdf) · [Interactive timings](interval-cuts/Cut_Timings.html) · [Code and evidence](interval-cuts/README.md)

The study covers 6,300 measured decisions and an interval certificate for the final step. A separate 2,048-bit analysis distinguishes supplied comparisons from product-only recovery and asks when more comparisons save time.

## Matching 1,494,108 recorded relations

[Interactive report](relation-matcher/) · [Paper](relation-matcher/Relation_Matcher.pdf) · [Source and evidence](https://github.com/DomTheDeveloper/math/tree/main/problems/rsa/relation-matcher)

A packed graph matcher reproduced all 76,129 cycle closures. It took 46.36 ms in the first timing session, 11.63 times faster than a reserved hash map on this replay. A separate chronological test evaluates which pending rows to keep in cache. The effect on the complete solver remains unmeasured.

## A 332-bit semiprime in 356.83 seconds

[Benchmark](siqs-332/) · [Paper](siqs-332/SIQS_332.pdf) · [Witnesses](siqs-332/results/Witnesses.csv) · [Verifier](siqs-332/verify.py)

A nine-worker SIQS run split a synthetic 100-digit product from the product alone. The release includes recursive primality certificates, 7,113 checkpoints and comparisons with published CPU and GPU results. Relation collection took 98.8% of the fastest run.

## The fastest route to both factors

[Interactive lab](transition-costs/) · [Paper](transition-costs/Factor_Routes.pdf) · [Original note](transition-costs/Factor_Transitions.pdf) · [Checks](transition-costs/checks.py)

An exact result for choosing among isolated routes with a short, possibly corrupted hint. Six matched solver runs per method, one detailed SIQS timing breakdown and 82 supplied-value controls illustrate why the cost of finding an intermediate value matters.

## What 2,047 halvings can guarantee

[Research and experiments](sawtooth-sum/halving-2047/) · [Paper](sawtooth-sum/halving-2047/paper.pdf) · [Reproduce the tests](sawtooth-sum/halving-2047/checks.zip)

A counter can reach one position without revealing the surviving prime sum. The decoder needs additional comparison answers, and the paper gives explicit error budgets.

## A compact filter for prime sums

[Reading page](sawtooth-sum/compact-sum-filter/) · [Original paper](sawtooth-sum/compact-sum-filter/paper.pdf) · [Mixed congruences](sawtooth-sum/compact-sum-filter/extension.pdf) · [Bit explorer](sawtooth-sum/compact-sum-filter/explorer.html) · [Code and data](sawtooth-sum/compact-sum-filter/extension.zip)

The variable window recovers 105,885 of 219,587 distinct-prime products below 2²⁰ at budget one. A separate classical completion step covers every promised input with exponential worst-case cost in bit length.

## How much of the product is enough?

[Reading page](sawtooth-sum/fast-sawtooth/) · [Paper](sawtooth-sum/fast-sawtooth/paper.pdf) · [LaTeX](sawtooth-sum/fast-sawtooth/paper.tex) · [Checks](sawtooth-sum/fast-sawtooth/checks.zip)

A 36-bit prefix identifies the exact row in one restricted family. Two consecutive 2,048-bit products have disjoint guide sets. The paper distinguishes exact results under promises from general enclosures.

## From coarse estimates to the exact jump

[Precision calculator](sawtooth-sum/jump-amplification/) · [Paper](sawtooth-sum/jump-amplification/paper.pdf) · [LaTeX](sawtooth-sum/jump-amplification/paper.tex) · [Checks](sawtooth-sum/jump-amplification/checks.zip)

Under a stated prime-counting bound, three estimates of a single guide suffice to recover the exact jump with polynomial additional work. Computing those estimates for all products remains open.

## Sixteen branches from N

[Interactive curves](sawtooth-sum/sixteen-branches/) · [Proof](sawtooth-sum/sixteen-branches/paper.pdf) · [Animation](sawtooth-sum/sixteen-branches/animation.mp4) · [Reproducible checks](sawtooth-sum/sixteen-branches/checks.zip)

Four curves approach each of four sawtooth guides. The paper derives the exact stage at which these bounds agree and proves a parameter-length lower bound for this construction.

## How many multipliers find a prime sum?

[Interactive chart](sawtooth-sum/coverage/) · [Companion](sawtooth-sum/coverage/paper.pdf) · [Original paper](sawtooth-sum/coverage/original.pdf) · [LaTeX](sawtooth-sum/coverage/paper.tex) · [Checks](sawtooth-sum/coverage/checks.zip)

For distinct 24-bit primes, a single height per multiplier reaches 90% of pairs by 40,602 and every pair by 4,014,012. The companion derives a limiting coverage curve, proves a bound for fixed lists, and tests unequal windows from the product alone.

## Prime sums at 256 bits

[Reading page](sawtooth-sum/256/) · [Paper](sawtooth-sum/256/paper.pdf) · [LaTeX](sawtooth-sum/256/paper.tex) · [Code and data](sawtooth-sum/256/checks.zip)

Both weighted searches missed all 32 ordinary products. A quadratic sieve and continued fraction recovered all 32 sums in a median of 8.32 seconds per product.

## Prime sums in sawtooth order

[Reading page](sawtooth-sum/) · [Paper](sawtooth-sum/paper.pdf) · [LaTeX](sawtooth-sum/paper.tex) · [Code and data](sawtooth-sum/checks.zip)

The finite search covers every product of distinct primes with $N<2^{64}$ and $1<p/q<2$. Its fixed plans missed all 100 ordinary 128-bit samples.

## How far does balance take us?

[Reading page](balanced-products/) · [Paper](balanced-products/paper.pdf) · [LaTeX](balanced-products/paper.tex) · [Measurements and checks](balanced-products/checks.zip)

The complete search recovered 832 independent synthetic products from 32 to 80 bits. At 2,048–8,192 bits, the first sum comparison settled 146 of 192 cases. The bounded tests recovered none of those 192 products.

## One bit of a semiprime

[Reading page](one-bit/) · [Paper](one-bit/paper.pdf) · [Timing supplement](one-bit/benchmark.pdf) · [Paired experiments](one-bit/paired.zip)

A root-count criterion for the first adjacent answer comes with a restricted degree bound. The new comparison recovered 960 ordinary 60–96-bit products. At 2,048–8,192 bits, fast conversion used supplied factors. Neither large structural shortcut recovered a pair in 96 trials.

## One quadratic for a short interval

[Reading page](hilo-interval/) · [Paper](hilo-interval/paper.pdf) · [LaTeX](hilo-interval/paper.tex) · [Data and checker](hilo-interval/checks.zip)

A supplied interval of width up to $5N^{1/6}$ can be decided with at most one quadratic. The single-height rule decided none of the 1,536 broad first splits.

## Which products split quickly?

[Reading page](sum-reconstruction/) · [Paper](sum-reconstruction/paper.pdf) · [LaTeX](sum-reconstruction/paper.tex) · [Reproduction package](sum-reconstruction/source.zip)

The wider continued-fraction shortcut splits 589 of 793 small balanced products, up from 58. It misses all 12 ordinary large controls. The paper proves an explicit coverage bound for the tested predictions and includes a separate complete algorithm.

## Parity answers from weighted factor congruences

[Reading page](weighted-parity/) · [Paper](weighted-parity/paper.pdf) · [Code and data](weighted-parity/source.zip) · [Paired measurements](weighted-parity/matched-summary.csv)

The weighted test covers 136 low-bit ratios. It recovered 39 constructed products and returned no answer on 40 controls. The complete scan has exponential cost.

## Prime sums from parity coefficients

[Reading page](parity-coefficients/) · [Paper](parity-coefficients/paper.pdf) · [LaTeX](parity-coefficients/paper.tex) · [Exact counts](parity-coefficients/counts.csv)

For balanced products, 925, 1,871 and 3,777 binary answers suffice at 2,048, 4,096 and 8,192 bits respectively. Efficient evaluation of those answers remains open. The paper separates product-only tests on 7,995 small cases from six large controls using supplied answers.

## Classical Semiprime Recovery and the Cost of a Checkpoint

[Reading page](pq-solver/) · [Paper](pq-solver/paper.pdf) · [LaTeX](pq-solver/paper.tex) · [Original study](pq-solver/source.zip) · [Benchmark](pq-solver/benchmark.zip)

One screening gcd retains all 3,764 successful inputs. On six synthetic 60–70 digit products, the archived solver beat CADO-NFS in four cases and used 25.2% less total time. Independent msiqs won all six. The comparison does not establish a general advantage over GNFS.

## From Coordinates to Certificates

[Reading page](certificate-construction/) · [Paper](certificate-construction/paper.pdf) · [LaTeX](certificate-construction/paper.tex) · [Complete package](certificate-construction/source.zip) · [Verification scope](certificate-construction/verification.md)

An exact carry rule recovers all 12 existing shared-base public products from N alone, including both 4096-bit examples. The result depends on their explicit algebraic format. A controlled Riccati flow has a finite-time rounding theorem and a bounded-state normalization with stated precision costs. A separate binary multiplier formation has zero energy exactly at valid factor assignments; its polynomial logical size does not establish fast state preparation. The evidence includes 10,416 coefficient cases and 5,440 canonical toy multiplier inputs. General fast factor retrieval remains unresolved.

## The Sawtooth Index as a Geometric Boundary Difference

[Reading page](geometric-index/) · [Paper](geometric-index/paper.pdf) · [LaTeX](geometric-index/paper.tex) · [Complete source](geometric-index/source.zip) · [Verification](geometric-index/verification.md)

The exact N-only identity I(N)=W(N)−W(N−1) returns the original prime-pair index. The paper proves complete-column and block sums, cancellation before prime counting, a smooth cumulative asymptotic, and failure of differencing that main term on two infinite semiprime families. All 65,536 cutoff comparisons and 65,535 cancelled-index checks pass; the separately measured 20-bit inverse table is retained. A fast general boundary evaluator remains unresolved, and no new Lean kernel verification or RSA-size recovery is claimed.

## Exact Semiprime Coordinates

[Reading page](semiprime-coordinates/) · [Paper](semiprime-coordinates/paper.pdf) · [LaTeX](semiprime-coordinates/paper.tex) · [Complete package](semiprime-coordinates/source.zip) · [Verification scope](semiprime-coordinates/verification.md)

The December 9 revision proves that a coarse coordinate prefix suffices for exact conditional decoding, and classifies the symmetry equilibrium with integer arithmetic at every input size. All 300 small cases and 12 certified constructed products through 4096 bits pass. Both 4096-bit fixtures decode from supplied 2048-bit prefixes; general fast prefix construction and unknown-factor recovery remain unresolved.

## Universal Normalization of Hyperbola Moments

[Reading page](moment-normalization/) · [Revised paper](moment-normalization/paper.pdf) · [LaTeX](moment-normalization/paper.tex) · [Complete package](moment-normalization/source.zip) · [Verification scope](moment-normalization/verification.md)

Revision 3 sharpens the original estimator to analytical error below 3/820000 for the stated 2048-bit two-prime family. A separate Jacobian-weight theorem remains unimplemented, while a conditional cover theorem charges global construction, omitted mass, and retained work. Four fixed original-form inputs through N=143 (eight bits) pass the earlier numerical budget; a four-run cancellation-free ablation preserves every partition and evaluation count. Feasible 2048-bit evaluation and factor recovery remain unresolved.

## Certifying the Moment: Numerical Evidence and Evaluation Costs

[Reading page](moment-evaluation/) · [Eight-page paper](moment-evaluation/paper.pdf) · [LaTeX](moment-evaluation/paper.tex) · [Complete package](moment-evaluation/source.zip) · [Verification scope](moment-evaluation/verification.md)

Six fixed known inputs of 4–13 bits pass complete-domain interval integration, unique-integer sum checks and exact rational squared-distance containment. A grid counterexample proves that apparently converged ratios can miss the true moment. Explicit Fourier and sampling costs accompany an unimplemented Taylor construction with a conditional bit-cost bound. The numerical certificates trust experimental mpmath.iv; general polynomial-time evaluation remains unresolved, and no large-modulus recovery trial is reported.

## Collision Geometry of Semiprimes

[Reading page](collision-distance/) · [Paper](collision-distance/paper.pdf) · [LaTeX](collision-distance/paper.tex) · [Interactive geometry](collision-distance/collision-demo.html) · [Exact checks](collision-distance/code/verify.py) · [Verification scope](collision-distance/verification.md)

The paper distinguishes segment crossings, vertical-post hits and exact product vertices. It proves a stable distance-to-sum reduction, a sufficient squared-distance uncertainty bound and many positive local minima in the N-only wave potential. The finite geometry check contains 325 unique products, with 268 targets crossed earlier by connecting segments. General fast N-only recovery, including arbitrary 2048-bit semiprimes, remains unresolved.

## Backward Folding and the Cost of Factor Selection

[Reading page](backward-folding/) · [Paper](backward-folding/paper.pdf) · [LaTeX](backward-folding/paper.tex) · [Python and data](backward-folding/source.zip) · [Verification](backward-folding/verification.md)

The exact inverse has two grid preimages and a uniform polynomial bit bound. The final audit adds exact global displacement, complete-period depth density, adaptive collision and aggregate identities. All 276 earlier small labeled prime pairs remain retained. The original inverse measurements through 8192 bits use generic odd denominators and are distinct from the actual 2048-bit diagnostic.

The final fixed schedule recovered **0 factors from 10 generated disposable RSA-2048 moduli**, with 18 depths per modulus. Shared squaring produced identical outputs about **3.41× faster**: the sum of ten per-modulus median batch times fell from **0.867028788 s to 0.254038483 s**. This improves evaluation cost only. A fast N-only selector or certified factor-sensitive aggregate evaluator remains unresolved.

[Final report](backward-folding/rsa2048_fold_report.md) · [Full 2048-bit records](backward-folding/experiments/rsa2048_fold_results.json) · [Selector proofs](backward-folding/fold_selection_theorems.md) · [Evaluator timing figure](backward-folding/figures/final-evaluation-timings.svg)

## Exact Folding at Cryptographic Bit Lengths

[Reading page](exact-folding/) · [Nine-page paper](exact-folding/paper.pdf) · [LaTeX](exact-folding/paper.tex) · [Python evaluator](exact-folding/code/exact_tent.py) · [Complete package](exact-folding/source.zip) · [Verification](exact-folding/verification.md)

The paper proves exact tent-map evaluation for every positive denominator, with schoolbook cost O(b²(1+ell)); depth 2^b+1 has cost O(b³). Reproducible 2048-, 4096-, and 8192-bit arithmetic, 70,752 recurrence checks, and parity-sensitive denominator invariants accompany the exact divisor/index expression. Efficient unknown prime-pair selection remains open.

## Locating the Sawtooth: The Polynomial-Time Question

[Reading page](papers/sawtooth-polytime/) · [Eight-page IEEE-style PDF](papers/sawtooth-polytime/paper.pdf) · [LaTeX](papers/sawtooth-polytime/paper.tex) · [Complete proof notes](papers/sawtooth-polytime/research.zip)

The follow-up proves a smaller sufficient penalty, necessary kernel scales, strict real projection of the natural complex and hypercomplex energy, and an exact quotient-block area evaluator. It separates compressed function evaluation from coefficient extraction, gives a Fourier sum with constant sufficient accuracy, and states the remaining Boolean, certificate, and factor-sum obligations. A uniform polynomial-time classical evaluator remains open. The results have paper-level proofs; the original coordinate Lean artifact remains separate.

## Certified Recovery and the GNFS Comparison

[Reading page](papers/sawtooth-hypotenuse/certified/) · [Eight-page PDF](papers/sawtooth-hypotenuse/certified/paper.pdf) · [LaTeX](papers/sawtooth-hypotenuse/certified/paper.tex) · [Complete source](papers/sawtooth-hypotenuse/certified/source.zip) · [Verification scope](papers/sawtooth-hypotenuse/certified/verification.md)

The follow-up doubles the selected-area error allowance to sqrt(N), proves strict factor intervals and a conditional 2048-bit bound of 355 odd candidates, and fixes the rational-perimeter error budget and tie convention. Full proofs, exact bounded controls, and two figures separate conditional recovery from the unresolved measurement evaluator. The complexity comparison includes standard GNFS, the many-polynomial constant, and explicit preprocessing qualifications; no unconditional improvement or RSA security break is established.

## Sharper Measurements and the Selection Test

[Reading page](papers/sawtooth-hypotenuse/forward/) · [Six-page PDF](papers/sawtooth-hypotenuse/forward/paper.pdf) · [LaTeX](papers/sawtooth-hypotenuse/forward/paper.tex) · [Complete source](papers/sawtooth-hypotenuse/forward/source.zip) · [Verification scope](papers/sawtooth-hypotenuse/forward/verification.md)

A selected-area estimate within sqrt(N)/2 recovers the prime-rank base and places the smaller factor in an interval containing at most n+1 integers, where n is the input bit length. The paper also proves a quarter-accuracy rational-perimeter equivalence, sharper parity bounds, moment identities, and a universal normalized cumulative-area parabola. Candidate-area monotonicity does not provide its missing selected threshold; residue identities, arbitrarily close false crossings, and a fixed finite polynomial-bank theorem delimit specific shortcuts. These are conditional measurement results and written proofs, with exact controls on 276 supplied small prime pairs. A fast N-only selected-measurement evaluator remains unresolved.

## Base, Height, and Reflected Shapes

[Reading page](papers/sawtooth-hypotenuse/measures/) · [Six-page PDF](papers/sawtooth-hypotenuse/measures/paper.pdf) · [LaTeX](papers/sawtooth-hypotenuse/measures/paper.tex) · [Complete source](papers/sawtooth-hypotenuse/measures/source.zip) · [Verification scope](papers/sawtooth-hypotenuse/measures/verification.md)

This Selecting the Sawtooth companion uses horizontal base b and height h to compare the original triangle, its rectangle, a reflected triangle of base 2b, and a square of perimeter 4b. It proves gcd(N,bh)=p, exact perimeter cancellation, rational trigonometric recovery, and sufficient precision bounds. Seven figures and exact checks on 276 supplied prime pairs distinguish selected geometry from whole-tooth areas. The identities and conditional arithmetic extend to 2048 bits; fast evaluation of a selected measurement from N remains unresolved.

## Triangles and the Middle-Tooth Test

[Reading page](papers/sawtooth-hypotenuse/followup/) · [PDF](papers/sawtooth-hypotenuse/followup/paper.pdf) · [LaTeX](papers/sawtooth-hypotenuse/followup/paper.tex) · [Complete source](papers/sawtooth-hypotenuse/followup/source.zip) · [Exact verification](papers/sawtooth-hypotenuse/followup/verification.json)

The Selecting the Sawtooth follow-up proves the sharp sqrt(26)-5 excess bound for every nonzero same-row sample chord and extends it to arbitrary sample anchors at interpolated crossings. It derives an odd-integer higher/lower distance target, supplies exact middle-tooth counterexamples at 51 and 143, and records 4,600 same-row chord checks and 54,266 crossing-anchor checks. These are written proofs and fixed supplied-factor controls; the fast N-only evaluator remains unresolved.

## Selecting the Sawtooth: hypotenuse and calculus companions

[An Almost-Integer Hypotenuse](papers/sawtooth-hypotenuse/) · [PDF](papers/sawtooth-hypotenuse/paper.pdf) · [LaTeX](papers/sawtooth-hypotenuse/paper.tex) · [Proof and figure sources](papers/sawtooth-hypotenuse/README.md)

For distinct odd primes p > q, the selected left-cavity triangle has H = N-2p+delta with 0 < delta <= sqrt(26)-5. The maximum occurs at N=15, and a certified quarter-unit approximation to H recovers the factors. The paper proves the sharp bound and the equivalence between constant-accuracy hypotenuse evaluation and factoring this promised family. The illustrations use supplied small prime pairs; a fast general N-only evaluator is not supplied.

[Curves, Calculus, and the Missing Coordinate](papers/sawtooth-calculus/) · [Five-page PDF](papers/sawtooth-calculus/paper.pdf) · [LaTeX](papers/sawtooth-calculus/paper.tex) · [Complete source](papers/sawtooth-calculus/source.zip)

The visual companion retains the four original geometric plots and adds six panels on derivatives, energy, weighted integrals, and sampling cost. It includes complete paper-level recovery and threshold proofs and separates exact selectors from their evaluation costs. Both companions retain the sole public byline Dom the Developer and the December 6, 2026 manuscript date.

## Exact Recovery, Explicit Costs

[Complexity audit](papers/factorial-audit/) · [PDF](papers/factorial-audit/paper.pdf) · [LaTeX](papers/factorial-audit/paper.tex) · [Fresh verification](papers/factorial-audit/artifacts/verification.json) · [Existing formal scope](papers/factorial-audit/lean/README.md)

The final supported general evaluation bound is soft-O(N^(1/4)), with leading growth 2^(b/4). The companion audit distinguishes that bound from one-call symbolic selectors and polynomial-time routines with restricted success. It compares established deterministic one-fifth methods and heuristic GNFS, with 157,411 fresh bounded checks and no new general factoring-speedup claim.

## Locating the Sawtooth: universal selectors from N

[Reading page](papers/universal-selectors/) · [IEEE PDF](papers/universal-selectors/paper.pdf) · [LaTeX](papers/universal-selectors/paper.tex) · [Complete report](papers/universal-selectors/REPORT.md) · [Research archive](papers/universal-selectors/research.zip) · [Code](code/universal-selectors/) · [Proof and computation records](artifacts/universal-selectors/)

For every integer N >= 2, a smooth global-minimum value within absolute error 1/4 recovers the least divisor. Finite prefix integrals and a continuous triangular area give monotone existence predicates. The expanded paper plots energy, derivatives, and shaded integrals; proves a matching Theta(N n^(3/2)) sample count for its prescribed mesh; and gives a conservative O(N n^6) bit realization. Certified experiments cover N=2,...,64 and five additional examples through 4087, whose factors 61 and 67 were recovered in 3.823 seconds. No 2048-bit recovery was performed. These analytic proofs are not yet Lean formalized. A fast general classical evaluator remains open.

## Factor Recovery: modular sequences and exact selectors

[Reading page](papers/factor-recovery/) · [PDF](papers/factor-recovery/paper.pdf) · [LaTeX](papers/factor-recovery/paper.tex) · [Complete source](papers/factor-recovery/source.zip) · [Lean companion](lean/projects/factor-recovery/) · [Original record and replay](artifacts/factor-recovery/) · [Python program](code/factor-recovery/implementation/factor_recovery.py)

The recovered Prove Factor Recovery framework, with exact residue lifting, factorial and binomial selectors, the balanced p < 4q theorem, a binomial-gcd reduction, polynomial-time promised families, and a counterfamily against fixed polynomial-width terminal windows. All 1,501,715 assertions reproduce, covering 15,658 semiprimes. Lean checks 66 theorems and 4 definitions, including arithmetic contracts for the bounded Python implementation and proofs of its evaluator limitations. Its independent replay passes 20 tests and matches 335 deterministic fields across six cases, including a complete 2048-bit terminal-window miss. General classical polynomial-time factoring and RSA-2048 recovery/security claims remain unproved.

**[Verified 120-bit N-only recovery benchmark](experiments/n-only-120-bit-recovery/)** — complete fixed-seed six-case experiment using a conventional single-polynomial quadratic sieve. One exact 120-bit semiprime was factored from N alone in 4.713 s; five other exact-width holdouts exhausted the same bounded search. [Paper source](experiments/n-only-120-bit-recovery/paper.tex) · [Replay and independent audit](experiments/n-only-120-bit-recovery/) · [Raw results](experiments/n-only-120-bit-recovery/results.json). A reproducible benchmark, not a new factoring algorithm or RSA-280 solution.

## Locating the Sawtooth: coordinates and rotations

[Reading page](papers/locating-sawtooth/) · [IEEE-style PDF](papers/locating-sawtooth/paper.pdf) · [LaTeX](papers/locating-sawtooth/paper.tex) · [39-theorem Lean companion](lean/projects/locating-sawtooth/) · [Figure code](code/locating-sawtooth/make_figures.py) · [Exact coordinates](artifacts/locating-sawtooth/exact-data.json)

The same prime-product map at 0° and 90°, with four feature lines and exact conditional factor-recovery formulas. The paper distinguishes the known product line from the selected row-start coordinate, includes all nine eligible rows for 91, and shows why the first eligible row can be wrong for 115. The Lean core checks coordinate algebra, ordered prime-product injectivity, rotation, and conditional recovery; prime enumeration and efficiency arguments have separate scope. An efficient general N-only selector is not established.

This is a distinct coordinates-and-rotations note; the earlier [Locating the Sawtooth](papers/candidate-location/) paper on candidate-budget windows is retained.

## Master proofs and efficiency questions

The root [master Lean project](../../lean/) consolidates the active proof graph and preserves source provenance. [Master.lean](../../lean/Master.lean) imports the checked results; [better.lean](../../lean/better.lean) states open questions about faster algorithms, literal L[1/3], polynomial time and linear time. The [result map](../../lean/RESULTS.md) records proved statements, cost models and remaining obligations.

[Generated 20-bit semiprimes: a fixed recovery experiment](experiments/bounded-semiprimes/README.md) — 100 separately labelled products, public-input-only elementary scans, and independent replay. Plain and modular-filtered scans each recover 66/100 within the same finite window. Filtering reduces exact square-root calls from 81,727 to 2,729 but takes 1.95 times as long in the instrumented Python run. Shared-product reuse is tested separately as a component identity; no cryptographic-size performance claim is made.

[Generalized finite sieves and equation families](lean/projects/generalized-sieve/README.md) — 337 completed public Lean theorems in twenty Std-only modules for certified filtering, weighted equations, exact floor crossings, reconstruction, periodic aggregation, and explicit cost accounting. [Kernel audit](lean/projects/generalized-sieve/receipts/axioms.txt) · [Source mapping](lean/projects/generalized-sieve/SOURCES.md)

The Std-only arithmetic proofs give the sharp positive shared-coordinate collision threshold under coprime natural factor parameters, the exact support endpoint for integer discriminant squareness, and the least raw residue period for every positive modulus. The integrated result rules out a positive global period for an exact squareness test with positive discriminant product. These statements distinguish raw residues, modular necessary conditions, and exact integer acceptance; they establish no factoring speedup. [Completed results and assumptions](lean/projects/generalized-sieve/README.md#13-arithmetic-restrictions-on-coordinate-and-period-reuse)

[Quadratic residue counts, periods, and interval information](lean/projects/quadratic-residue-structure/README.md) — 220 completed public theorems in a separate twenty-three-module Mathlib project. The classical prime-field count is `(p + χ(K))/2` for odd prime `p` and nonzero `K`. CRT gives exact product counts, and the Boolean square-acceptance predicate has least positive period `m` for every odd squarefree modulus `m` with unit `K`. Exact interval identities retain their residual boundary terms, with sharp count-only bounds. An actual modulo-seven example proves that equal complete-period counts can conceal different prefix counts.

The [exact-decision extension](lean/projects/quadratic-residue-structure/DECISION_CRITERIA.md) proves that neighboring floor sums count actual divisors, certified paired-error precision gives exact divisor decisions, and supplied genuine-witness interval decisions support logarithmic isolation with construction and verification costs retained. These conditional results do not supply an efficient evaluator.

The [certified-block extension](lean/projects/quadratic-residue-structure/EVALUATOR_AUDIT.md) proves finite affine progression exclusions, including arbitrarily long blocks in a constructed family, and identifies the limits of equal-quotient grouping and harmonic substitution. The [implicit-family extension](lean/projects/quadratic-residue-structure/IMPLICIT_FAMILIES.md) supplies endpoint interpolation and exact distinct-image counting. A common-step, common-drop group still has clipped distinct cardinality squared below `16*t`; the [varying-family extension](lean/projects/quadratic-residue-structure/VARYING_FAMILIES.md) now proves finite changing-step certificates, bilinear block-product identities, and balanced construction size bounds. Inexpensive useful-family construction and global coverage remain separate obligations.

The guide distinguishes the incomplete character sum needed for a structured quadratic interval from the query lower bound for a deterministic tree that must count **every arbitrary Boolean predicate**. That oracle hypothesis is essential and supplies no lower bound for structured arithmetic evaluators or factoring. [Verified sources and inventory](lean/projects/quadratic-residue-structure/receipts/verification.json) · [501-case modular count/period checks](lean/projects/quadratic-residue-structure/receipts/bounded-checks.json). This package changes no Std dependency and establishes no novel factoring algorithm or practical speedup.

The [separate external proof and rate audits](lean/projects/generalized-sieve/SOURCES.md#completed-explicit-rate-audit) now contain 29 theorems and 42 public declarations: 20 rate-audit theorems and nine sufficient-cutoff growth theorems. The growth lower bound concerns one particular sufficient binary-input-length cutoff; it is neither a necessary threshold nor a lower bound on actual running time. These inventories remain separate from both packages. [Growth replay](lean/projects/generalized-sieve/receipts/external-growth-verification.json)

## From Repeated Addition to the Factor Sum

[Reading page](factor-sum/) · [PDF](factor-sum/paper.pdf) · [LaTeX](factor-sum/paper.tex) · [Original text](factor-sum/paper.md) · [Lean proofs](factor-sum/lean/) · [Exact checks](factor-sum/verification.json)

Repeated addition connects the factor sum and gap to Euler's totient and the count of non-coprime integers. The requested explanation is preserved as written, with complete elementary proofs, the 77 example, and an explicit distinction between an exact N-only formula and efficient evaluation.

## Main papers

[The seven-paper collection](main/) brings together binary restoration, prime-product hulls, power-sum fibers, small-width reversible circuits, full-period barriers, geometric aggregation, and known-product reversible dynamics. Each has a PDF, editable LaTeX, and an explicit account of its proof and evidence scope. [Download all seven](main/rsa-main-papers.zip) · [Reading page](https://domthedeveloper.com/math/problems/rsa/main/)

## Knowing N: exact reversible dynamics

[Knowing N: Exact Reversible Dynamics and the Missing Factor Selector](main/known-n-reversibility/) · [PDF](main/known-n-reversibility/paper.pdf) · [LaTeX](main/known-n-reversibility/paper.tex) · [Lean](main/known-n-reversibility/lean/) · [Exact controls](main/known-n-reversibility/verification/)

Complete orbit classification, a public seed with factor coverage, efficient jumps and inverse coordinates, and an exact low-bit correspondence. New conditional results give short-gap recovery and completion from mixed high-bit and low-bit boxes. A matching argument bounds candidate lists restricted to a low-product signature. The 26 Lean theorems certify the algebraic core and product-window certificate; full modular orbit formalization and efficient general selection remain open.

## Faster Bounded Factor Recovery

[Paper and web page](papers/reverse-route-speed/) · [PDF](papers/reverse-route-speed/paper.pdf) · [LaTeX](papers/reverse-route-speed/paper.tex) · [Recomputed evidence](papers/reverse-route-speed/evidence.json)

[Code](code/reverse-route-speed/) · [Fixed experiments and receipts](artifacts/reverse-route-speed/) · [Main Lean file](lean/RSA.lean) · [Proof scope](lean/RSA/BoundedRecovery/README.md) · [172-theorem verification receipt](lean/receipts/bounded-recovery.json)

Faster affine-row traversal is evaluated alongside a separate classical Fermat residue-wheel control. The fixed synthetic experiments extend through **32 product bits**, with only `N` passed to each solver. The **172 public Lean theorems** (151 additions and 21 ported certificates) are imported by the main file and prove finite N-only recovery, square-test comparison, wheel limits and declared arithmetic-model bounds. Program cost correspondence and timings remain separate from these proofs. No polynomial-time or cryptographic-scale factor recovery is claimed.

## Euclidean Descent in Reverse Multiplication

[Euclidean Descent in Reverse Multiplication](papers/reverse-route-blocks/) · [PDF](papers/reverse-route-blocks/paper.pdf) · [LaTeX](papers/reverse-route-blocks/paper.tex) · [Code](code/reverse-route-blocks/) · [Lean project](lean/projects/reverse-route-blocks/) · [Data and receipts](artifacts/reverse-route-blocks/)

Exact affine rectangle counting and direct selection of the least compatible witness operate on compressed modular extensions, with measurements through **4096-bit coordinate precision**. All **4,042 fixed small `N`-only controls** recover their factors. The new project adds **43 public Lean theorems** for count and moment identities, conditional exact-factor certificates, and the behavior of a specific grid update; the [integrated receipt](artifacts/reverse-route-blocks/lean-verification.json) records their compilation and axiom audits. No 4096-bit factorizer or polynomial-cost global selector is claimed.

## Precision doubling and the cost of reverse multiplication

[Precision Doubling and the Cost of Reverse Multiplication](papers/reverse-route-scaling/) · [Lean project](lean/projects/reverse-route-scaling/) · [Integrated verification receipt](artifacts/reverse-route-scaling/lean-verification.json)

This publication closes the earlier degree proof's formal gaps and separates modular arithmetic scaling from ordinary factor selection. Its **196 new public Lean theorems** are audited in three groups:

| Group | New public theorems | Proved scope and exact sources |
| --- | ---: | --- |
| Degree | 128 | The actual odd modular-partner degree law, end to end at every precision at least three, including the 8192-bit corollary: [OddPartnerDegree.lean](lean/projects/reverse-route-scaling/OddPartnerDegree.lean). |
| Routing | 37 | Four-bit top-slot code 14 cannot pack all routes at their individual shortest lengths; a complete current-word decoder attains the exact aggregate optimum of 64 edges: [obstruction](lean/projects/reverse-route-scaling/FourBitTopObstruction.lean), [repair](lean/projects/reverse-route-scaling/FourBitTopRemedy.lean). |
| Precision | 31 | Exactly `2^d` modular-compatible block extensions, the affine doubling formula, and Newton evaluation of a supplied operand's partner: [BlockLifting.lean](lean/projects/reverse-route-scaling/BlockLifting.lean), [BlockFormula.lean](lean/projects/reverse-route-scaling/BlockFormula.lean), [NewtonPartner.lean](lean/projects/reverse-route-scaling/NewtonPartner.lean). |

The four-bit repair covers all 15 promised prime pairs in the existing eight-bit word, using 79 words and at most seven steps. The Newton theorem holds at every doubling stage; [measurements through 8192-bit precision](artifacts/reverse-route-scaling/arithmetic/kernel_benchmark.json) receive the odd operand as input. Thirteen updates at that precision are arithmetic stages, not bit operations or factor-selection steps. An efficient uniform selector of ordinary factors from `N` alone remains open. The earlier papers and their original verification receipts are retained below.

## Exact degree laws and optimal autonomous routes

[Exact Degree Laws and Optimal Autonomous Routes for Prime Multiplication](papers/reverse-route-followup/) · [PDF](papers/reverse-route-followup/paper.pdf) · [LaTeX](papers/reverse-route-followup/paper.tex) · [Lean](lean/projects/reverse-route-followup/) · [Code](code/reverse-route-followup/) · [Data and receipts](artifacts/reverse-route-followup/)

The follow-up originally proved the observed all-width Boolean-degree classification in writing and constructs a complete five-bit decoder using only its current ten-bit word. All 55 routes are shortest, use 316 active edges, and finish within nine steps. Lean proves the exact 316 optimum over all 32 constant codes for the smaller prime two, with the odd-prime code fixed; it also proves all-width endpoint encoding and the four modular graph classes under odd multiplicative relabelling. Its original 225 new public Lean theorems include components of the degree argument; the [new scaling project](papers/reverse-route-scaling/) supplies the final formal connections. Efficient uniform factor selection remains open.

## Exact routes and the next-bit equation

[Exact Routes for Reverse Prime Multiplication](papers/reverse-route-atlas/) · [PDF](papers/reverse-route-atlas/paper.pdf) · [LaTeX](papers/reverse-route-atlas/paper.tex) · [Lean project](lean/projects/reverse-route-atlas/) · [Reproduction code](code/reverse-route-atlas/) · [Data and receipts](artifacts/reverse-route-atlas/)

The low-bit atlas explicitly lists 1,632,333 shortest paths through operand width five and gives exact compact catalogs through width eight. A complete three-bit decoder uses only the current six-bit word, reaches all six factor encodings in at most four steps, and attains the minimum total of 17 route edges. Lean verifies the shortest-path count, decoder, unique-mask equation, separated-encoding cost, all-width next-bit recurrence, and modular-partner nonlinearity. The branch selector required for efficient general recovery remains open; the claim register distinguishes formal proofs from measured patterns.

## Reversible ordered-prime multiplication

[Reversible Ordered-Prime Multiplication](papers/reversible-prime-multiplication/) · [PDF](papers/reversible-prime-multiplication/paper.pdf) · [LaTeX](papers/reversible-prime-multiplication/paper.tex) · [Verifier](code/reversible-prime-multiplication/) · [Checks](artifacts/reversible-prime-multiplication/)

A same-register permutation exists for every ordered prime pair, with canonical cycles of length at most `k + ceil(log2 k) + 1`. Finite NCT circuits need no temporary data wires. Uniform polynomial-time synthesis and polynomial gate count remain conjectural.

## Algebraic sequences and exact compression

[Algebraic Sequences for Prime Products](papers/algebraic-sequences/) proves an exact cutoff sequence, its run-length compression, an eventually correct rational-polynomial family, and precise construction-cost distinctions. [PDF](papers/algebraic-sequences/paper.pdf) · [TeX](papers/algebraic-sequences/paper.tex) · [Lean core](lean/projects/algebraic-sequences/) · [Fixed checks](code/algebraic-sequences/) · [Exact records](artifacts/algebraic-sequences/). Existence and compression are proved. Follow-up notes add product-only XOR features through five bits on specified residue classes, 44 Lean theorems, and synthetic feature checks through 4096 product bits. A fast general constructor remains open.

## Cancellation before construction

**[Cancellation Before Construction](papers/adjacent-quotient-cancellation/)** · [PDF](papers/adjacent-quotient-cancellation/paper.pdf) · [LaTeX](papers/adjacent-quotient-cancellation/paper.tex) · [Lean](papers/adjacent-quotient-cancellation/lean/AdjacentCancellation.lean) · [Evidence](papers/adjacent-quotient-cancellation/experiment/cancellation-results.json)

Exact adjacent-floor cancellation removes the summatory base table. All 140 fixed counts pass independent verification; the largest 24-bit case takes 2.016831 ms versus 283.339535 ms for a fresh paired summatory baseline. The paper proves exact divisor-dependent work counts and a sharp square-root arithmetic bound for this evaluator on distinct semiprimes. This is classical divisor enumeration, with full costs and formalization limits stated.

## Exact collision counts and constructive aggregation

**[Beyond the Truth Table](papers/sparse-collision-graphs/)** · [PDF](papers/sparse-collision-graphs/paper.pdf) · [LaTeX](papers/sparse-collision-graphs/paper.tex) · [Sparse Lean](papers/sparse-collision-graphs/lean/SparsePrefix.lean) · [Quotient Lean](papers/sparse-collision-graphs/lean/QuotientBlocks.lean)

A sparse constructor avoids the quadratic truth table and reproduces all 768 prior dense graphs, with 54 further order instances. A separate classical summatory-totient recurrence computes the scalar with O(N^(2/3) log N) arithmetic operations, including base construction. Full timing and storage accounting is retained. The bound remains exponential in input bit length; no fast general factorization is claimed. [Scalar experiment](papers/sparse-collision-graphs/scalar/) · [Sparse experiment](papers/sparse-collision-graphs/experiment/)

**[Exact Binary Collision Graphs](papers/binary-collision-graphs/)** · [PDF](papers/binary-collision-graphs/paper.pdf) · [LaTeX](papers/binary-collision-graphs/paper.tex) · [Lean](papers/binary-collision-graphs/lean/BinarySplit.lean)

The dense baseline: parity splitting, semantic residual merging, a blocked-order width theorem, and 768 fixed small graphs with full construction costs.

## Collective evaluation

[Experiment and reproduction](experiments/collective-evaluation/) · [Original research record](artifacts/research-record/)

The small-ring identity passed 215,595 exact output comparisons. All five generated 1,024-bit products pass a supplied-factor structural audit for 2,048 geometric evaluation points, although none supports the earlier roots-of-unity transform at that length. The package preserves the original fixed-field benchmark and 65 historical research files, with source hashes, scoped proofs and executable validation. Point count, modulus bits, proof, runtime and recovery status are distinguished. It is separate from the existing batched-evaluation study below; no unknown-factor recovery or higher-bit speedup is claimed.

## Reversible prime-pair graphs

[All-Width Existence and the Cost of Recovery](papers/reversible-prime-graphs/) proves a reversible realization for every distinct prime pair with p > q. [PDF](papers/reversible-prime-graphs/paper.pdf) · [LaTeX](papers/reversible-prime-graphs/paper.tex) · [Lean](papers/reversible-prime-graphs/lean/) · [C++ verification](papers/reversible-prime-graphs/verification/) · [Current comparison](papers/reversible-prime-graphs/SOURCES.md). Explicit construction is exponential; efficient uniform routing remains open.

## Geometric aggregation and curved centers

[Geometric Aggregation and the Cost of Curved Centers](main/geometric-aggregation/) · [PDF](main/geometric-aggregation/paper.pdf) · [LaTeX](main/geometric-aggregation/paper.tex) · [Code](code/geometric-aggregation/) · [Evidence](artifacts/geometric-aggregation/)

Complete rectangular and box-product constructions, exact affine center enclosures, and a quadratic-phase reduction to published multivariate evaluation. The bounded 1024 × 1024 algebra test measured **19.16×** over independent row-wise compressed products. The quadratic-phase bit bound is theoretical; a competitive global cover and proper-divisor localization remain open.

## Batched evaluation and ten 1024-bit trials

[Batched Public Evaluation and the Remaining Factoring Bottlenecks](papers/batched-evaluation/) · [PDF](papers/batched-evaluation/paper.pdf) · [LaTeX](papers/batched-evaluation/paper.tex) · [Code](code/batched-evaluation/) · [Evidence](artifacts/batched-evaluation/)

Complete scoped proofs, a construction-inclusive implicit-product benchmark, and ten generated 1024-bit products. The fixed-budget recovery trials found **0 of 10 factors**. The 24.47-fold algebra speedup was measured over a 40-bit modulus; global family compression remains open. The theory incorporates the 2026 large-order theorem for unit stride. [Experiment report](papers/batched-evaluation/validation_1024.pdf)

**[The Full-Period Barrier](main/full-period-barrier/)** · [PDF](main/full-period-barrier/paper.pdf) · [LaTeX](main/full-period-barrier/paper.tex) · [Lean](main/full-period-barrier/lean/FullPeriodBarrier.lean)

Complete normalization and true-period theorems for shifted quadratic collisions. An exact parity identity proves that aggregation retains the full odd-modulus period. The scope is explicit period-table compression; alternative summation laws remain open.

[The Geometry of Semiprime Factorization](papers/constant-floors/) · [PDF](papers/constant-floors/paper.pdf) · [LaTeX](papers/constant-floors/paper.tex) · [Exact verifier](papers/constant-floors/verify.py)

Sharp floor spectra for shared prime prefixes, midpoint bounds, and local sieve equivalence.

[Harvey–Hittmeir full-family coverage in Lean](lean/RSA/CoverageCore.lean) proves that each proper split with unequal factors has a row whose finite window contains the true weighted sum. The decoder recovers the split at that index. [A Window for Every Factor Pair](papers/coverage-core/) · [PDF](papers/coverage-core/paper.pdf) · [LaTeX](papers/coverage-core/paper.tex)

## Exact candidate location

- [The Intersection Principle: A Unified Certificate Framework for Sawtooth Geometry](papers/intersection-principle/) · [Complete proof](papers/intersection-principle/paper.md) · [LaTeX](papers/intersection-principle/paper.tex). Sound composition and conditional singleton uniqueness; no efficient completeness or factoring speedup claimed.

- [The Geometry of Arithmetic Fluctuations](papers/window-variance/) · [LaTeX proof](papers/window-variance/paper.tex) · [Exact verification](papers/window-variance/verify.py). Exact window variance, its asymptotic constant and translation ambiguity; no pointwise speedup is claimed.

- [From Cavity Geometry to Batched Collision Certificates](papers/cavity-collision/) · [Complete proofs](papers/cavity-collision/paper.md) · [C/GMP](papers/cavity-collision/geometric.c) · [Exact RSA-280 replay](papers/cavity-collision/reproduce_target.py). Verified local interval products and adaptive weighted collision certificates; no general factoring exponent improvement.


- [The Geometry of Empty Cavities](papers/cavity-lattice/) · [Complete paper](papers/cavity-lattice/paper.md) · [C/GMP](papers/cavity-lattice/count.c) · [Measured evidence](papers/cavity-lattice/results.json) — Exact modular lattice counts and ranked local recovery; no general factoring exponent improvement.

[Locating the Sawtooth](papers/candidate-location/) proves the sharp partial-stationarity lift, exact progression geometry, complete quadratic recovery, inverse budget windows, and a geometric weight selector. The C/GMP interval and Hilo routines distinguish complete exclusion from exhausted work. [PDF](papers/candidate-location/paper.pdf) · [LaTeX](papers/candidate-location/paper.tex) · [C/GMP commands](code/candidate-location/) · [Correctness evidence](artifacts/candidate-location/). Performance benchmarking is deferred; no new global factoring exponent or challenge factor is claimed.

## Challenge trials and bounded recovery

[From Residues to Recovery](artifacts/challenge-solver/) records actual attempts
on 29 stored challenge targets, a verified and resumable `solve(x)`, and measured
multiplier filtering. No challenge factor was found. The two completed sum
windows exclude 33,554,432 consecutive positions per target; that finite
coverage does not settle global factoring. [Code](code/atlas-maps/) ·
[Targets](challenges.txt) · [Results](artifacts/challenge-solver/summary.csv)

## Prime-power lifts and compressed constraints

[The Residue Engine](papers/residue-lifts/) gives complete lifting and compression proofs, exact interval counts and ranked selection, measured adaptive CRT extraction, and certified recovery from supplied rounded hints. [PDF](papers/residue-lifts/paper.pdf) · [LaTeX](papers/residue-lifts/paper.tex) · [Code and exact checks](code/residue-lifts/) · [Measured evidence](artifacts/residue-lifts/)

## Index maps and multiplicative characters

[One Product, Many Characters](papers/index-map/) proves how discrete-log coordinates generate finite multiplicative characters, gives the exact residue-pair ambiguity, and explains the CRT mechanism behind elliptic-curve factoring. The results synthesize classical theory and include fresh exact checks; they do not establish a general factoring lower bound. [PDF](papers/index-map/paper.pdf) · [LaTeX](papers/index-map/paper.tex) · [Markdown](papers/index-map/paper.md) · [Verifier](code/index-map/) · [Measured evidence](artifacts/index-map/)

[The Missing Sum: Algebra, Residues, and the Road to RSA Factoring](papers/missing-sum/) · [PDF](papers/missing-sum/paper.pdf) · [LaTeX](papers/missing-sum/paper.tex) · [Proof checks](code/missing-sum/) · [Bounded factor solver and completed extraction results](artifacts/missing-sum-extraction/)

## Sawtooth Binary Search comparator subseries

The outer search is logarithmic. The difficult step is the exact `hilo(N, R)` decision. [Subseries index](sawtooth-search/) · [All formulas](sawtooth-search/FORMULAS.md) · [Research catalogue](sawtooth-search/paper.pdf) · [Current Python](sawtooth-search/code/sawtooth_search.py) · [Historical comparator implementations](sawtooth-search/code/hilo_catalog.py) · [Finite verifier](sawtooth-search/code/verify.py)

[Sawtooth Search III](papers/sawtooth-search-iii/) · [PDF](papers/sawtooth-search-iii/paper.pdf) · [TeX](papers/sawtooth-search-iii/paper.tex) · [Python](code/sawtooth-search-iii/) · [Lean](lean/RSA/ClassNumberMoments.lean)

[Counting sawtooth tips and the Riemann hypothesis](papers/sawtooth-tip-count/) · [Why nine eighths? The geometry of the Sawtooth window](papers/sawtooth-window-geometry/) · [Locating the Sawtooth survivor](papers/sawtooth-midpoint-decision/) · [Isolating the half-sum of a 1,000-bit semiprime](papers/sawtooth-isolation-tests/) · [Implicit midpoint counts in Sawtooth Search](papers/sawtooth-implicit-ranks/) · [Counting Sawtooth survivors without scanning the interval](papers/hurwitz-prefix-ranks/) · [Sawtooth Search IV](papers/sawtooth-search-iv/) · [Hurwitz Cutoff Proof](papers/hurwitz-cutoff/) · [Python checks](code/hurwitz-cutoff/) · [Lean](lean/RSA/CutoffEvaluator.lean)

[Certified sawtooth decisions for balanced semiprimes](papers/sawtooth-regulator/paper.pdf) · [TeX](papers/sawtooth-regulator/paper.tex) · [Markdown](papers/sawtooth-regulator/paper.md) · [Lean](lean/projects/sawtooth-regulator/) · [Evidence](artifacts/sawtooth-regulator/) · [Python](code/sawtooth-regulator/)

[Certified midpoint exclusions and signed measurements](papers/signed-midpoints/paper.pdf)

## Selected publications

- [Where the Sieve Stops: Exact residue barriers and the one-fifth factoring search](papers/sieve-barriers/) by @domthedeveloper · [PDF](papers/sieve-barriers/paper.pdf) · [LaTeX](papers/sieve-barriers/paper.tex) · [Sieve code](code/atlas-maps/hh_sieve.py) · [Batch code](code/atlas-maps/hh_collision.py) · [Verification and costs](artifacts/hh-sieve/verification.json) · [Batch checks](artifacts/hh-batch/collision-verification.json) — Complete proofs of residue-list costs over every modulus and redundant tests in stationary Harvey–Hittmeir rows, with a verified weighted sieve over finite windows. Includes exact mask orbits, an N-only HH cover generator, a certified union hierarchy, aligned batched collisions, and an order guard using block products. The $N^{1/5-o(1)}$ lower bound applies to complete explicit construction of the specified HH cell records and baby lists. No general factoring lower bound or factoring exponent improvement is claimed.

- [Residue crossings and the factor sum modulo eight](papers/residue-crossings/) · [PDF](papers/residue-crossings/paper.pdf) · [LaTeX](papers/residue-crossings/paper.tex) · [Solver and checks](code/atlas-maps/#residue-crossings)

- [What a product determines about its factor sum](papers/sum-residues/) · [PDF](papers/sum-residues/paper.pdf) · [75 residue rows](artifacts/sum-residues/residues.csv) · [Costs and measurements](artifacts/sum-residues/)
- [What Survives the Product?](main/power-sum-fibers/) · [PDF](main/power-sum-fibers/paper.pdf) · [LaTeX](main/power-sum-fibers/paper.tex) · [480 residue rows](artifacts/power-sum-fibers/quadratic-residues.csv) · [Costed holdouts](artifacts/power-sum-fibers/)
- [The fourth-root limit for Eisenstein arc certificates](papers/eisenstein-arcs/) · [PDF](papers/eisenstein-arcs/paper.pdf) · [TeX](papers/eisenstein-arcs/paper.tex) · [Atlas solver](code/atlas-maps/)
- [A Sixth-Root Bound for Finding a Small Prime Factor with Deterministic Factorial Blocks](small-factor-sixth-root/) · [PDF](small-factor-sixth-root/paper.pdf)
- [What Does It Cost to Break a Cryptosystem?](cryptographic-costs/) · [PDF](cryptographic-costs/paper.pdf)
- [Algorithmica-Resistant Password-Gated Records and Bounded-Copy Quantum Keys](one-time-pad-thesis/) · [PDF](one-time-pad-thesis/paper.pdf)
- [Equal Pairwise GCDs and LCMs in Families of Almost Primes](papers/gcd-sunflowers/paper.pdf) · [Markdown](papers/gcd-sunflowers/paper.md) · [Lean](lean/projects/gcd-sunflowers/) · [Witnesses and verification](artifacts/gcd-sunflowers/)
- [Original binary multiplication paper](binary-multiplication/)

## Seven-volume research series

Seven illustrated papers on integer multiplication, the information visible in a semiprime, and the complexity of predicting its factors. The November 28, 2026 edition includes editable TeX, figures and supporting evidence. [Seven-volume reading index](series.html) · [RSA collection and earlier notes](https://domthedeveloper.com/math/problems/rsa/).

| Volume | Paper | Sources |
| --- | --- | --- |
| I | [Binary multiplication with missing digits is NP-complete](missing-digits/paper.pdf) | [TeX](missing-digits/paper.tex) · [Evidence](missing-digits/data/) · [Lean](lean/RSA/Restoration.lean) |
| II | [What the middle bits of a semiprime reveal](middle-bits/paper.pdf) | [TeX](middle-bits/paper.tex) · [Evidence](middle-bits/data/) · [Lean](lean/RSA/MiddleBits.lean) |
| III | [A magnitude baseline for factor-prefix prediction](prefix-baselines/paper.pdf) | [TeX](prefix-baselines/paper.tex) · [Evidence](prefix-baselines/data/) · [Lean](lean/RSA/PrefixScores.lean) |
| IV | [The information in a semiprime sawtooth](sawtooth/paper.pdf) | [TeX](sawtooth/paper.tex) · [Evidence](sawtooth/data/) · [Lean](lean/RSA/Sawtooth.lean) |
| V | [Linear descriptions of prime multiplication](main/product-hulls/paper.pdf) | [TeX](main/product-hulls/paper.tex) · [Evidence](main/product-hulls/data/) · [Lean](lean/RSA/ProductHulls.lean) |
| VI | [Pascal counts and the cost of predicting them](pascal/paper.pdf) | [TeX](pascal/paper.tex) · [Evidence](pascal/data/) · [Lean](lean/RSA/Pascal.lean) |
| VII | [Multiplication carries and factor information](carries/paper.pdf) | [TeX](carries/paper.tex) · [Evidence](carries/data/) · [Lean](lean/RSA/Carries.lean) |

[The error curve of a semiprime factor estimate](papers/factor-error/paper.pdf) · [Markdown](papers/factor-error/paper.md) · [Lean proofs](lean/projects/factor-error/README.md) · [Experiment archive](artifacts/factor-error/README.md)

## What the results establish

The missing-digits paper gives an Exact Cover reduction for an explicit multiplication puzzle. The product-hull paper proves a lower bound for an exact linear representation of a family of binary strings. The middle-bits and sawtooth papers prove limits for particular observations of a prime product. The Pascal and carry papers identify extra information that suffices under stated hypotheses. The benchmark paper measures empirical gains over explicit baselines. These claims have different quantifiers. General polynomial-time classical factoring and a factorization of the public RSA-2048 challenge remain open in this collection.

[Project history by research question](RESEARCH-INDEX.md) · [Source evidence and prior work](SOURCES.md) · [Assumptions and open questions](lean/QUESTIONS.md) · [Formal source catalogue](lean/CATALOG.md)

## Which findings have a claim to novelty?

The clearest comparison with a published open question is Volume I. Tomomi Matsui identified the base-two case of arithmetical restoration as open in 2013. The paper gives a count-preserving reduction from Exact Cover to the binary puzzle. Its original Lean development proves the combinatorial printer, recovery and counting theorems. Connecting its explicitly encoded binary language to the external Turing-machine complexity library remains an open formalization task. The historical comparison establishes what Matsui left open. It cannot certify publication priority over all later work. [Original paper, p. 403](https://doi.org/10.2197/ipsjjip.21.402) · [Exact statements](lean/QUESTIONS.md)

Volume II gives a finite, numerical result about a specified product-bit observation and a specified prime sampling law. Volume IV gives an exact ceiling for a concrete observation made by the original sawtooth proposal. In Volume V the lower bound concerns the number of inequalities in exact linear extended formulations. These are precise candidate contributions because the family, observation and resource are specified. The baseline and carry measurements record reproducible findings on particular cohorts. They have a different bearing on novelty from a universal complexity theorem.

The [research index](RESEARCH-INDEX.md) connects named conversations to corrections and outcomes. The [source register](SOURCE-REGISTER.tsv) fingerprints 122 distinct records, including 82 original source files and 40 preserved text extractions. A set of conversations can revise one artifact, and a single conversation can produce many.

## Reproduce the edition

From this directory run the following commands with Python 3.10 or later, NumPy, Matplotlib, a C++17 compiler, TeX Live with the packages listed in the sources, and Lean via Elan.

~~~sh
python3 verify.py --full
python3 figures.py
python3 build_papers.py
cd lean
lake build
lake env lean Audit.lean
~~~

The figure script regenerates 14 plots. Six original figures are preserved in the edition. [Independent 68-bit baseline replay](prefix-baselines/data/replayed-68-bit.txt). The larger learning cohort uses its archived predictions and scores.

The self-contained Lean build checks 27 named theorems. A separate replay typechecked 40 original files across five historical projects. The [historical catalogue](lean/CATALOG.md) includes all 270 archived Lean sources from 48 collections.

The full verifier regenerates the complete 8,191-row sawtooth census and verifies the primality chains of the constructed full-width collision pairs. The [numerical receipt](verification.json) records the actual counts. The [formalization guide](lean/README.md) gives the pinned environments for the older versions. The [notebook](middle-bits/data/product-windows.ipynb) retains the controlled prime generators and benchmark definitions. Its full rerun also needs pandas, SymPy, threadpoolctl, and GMP or gmpy2 for fast prime generation.

Pages, experiments, analytic proofs, and original Lean console records are documented separately so a numerical confirmation is never counted as a proof of a universal statement.

[Historical studies on sawtooth paths, factor bands and carries](artifacts/sawtooth/README.md)

[Factoring and restoration research archive](artifacts/README.md) · [Lean statements](lean/FACTORING-STUDY.md) · [Python](code/README.md) · [Worked witnesses](witness/README.md)

## Experiments

[RSA experiment records and data](experiments/)

[Reciprocal exponents in semiprime factoring](papers/factoring-exponents/paper.pdf) · [Formal results](lean/projects/factoring-exponents/README.md) · [Data](artifacts/factoring-exponents/README.md)

[Prime-product rows, square forms and exact midpoint counts](papers/tooth-midpoint/paper.pdf) · [Formula sources](papers/README.md) · [Formal statements](lean/TOOTH-FORMULAS.md) · [Evidence and replay](artifacts/tooth-midpoint/)

[Pascal prediction on RSA-280](artifacts/pascal-prediction/README.md) · [One-bit claims, proofs and open statements](artifacts/pascal-prediction/claims.md)

## Function maps and residue formalizations

- [Prime-Pair Function Map](papers/pq-function-map/) · [Lean](lean/RSA/FunctionMap.lean) — Fixed-polynomial classification and rounded-norm recovery when N and an additional observation are supplied; no fast N-only evaluator is claimed.

- [Sawtooth Search V: A Map of 100 Functions of p and q](papers/sawtooth-search-v/) · [Lean](lean/RSA/FunctionMapResidues.lean) — A finite 100-row reconstruction map, local sum and gap residues, and explicit inverse inputs. The residue identities do not recover unknown factors.

For prime factors at least five, Sawtooth Search V proves gcd(p+q,24) = gcd(N+1,24) and gcd(p−q,24) = gcd(N−1,24), with N = pq. These are local residue observations.

- [Residue Crossings and the Factor Sum](papers/residue-crossings/) · [Formal companion](lean/projects/residue-crossings/) — 60 theorems and 70 audited declarations covering characters, CRT, two-squares criteria, and fixed-residue ambiguity.

