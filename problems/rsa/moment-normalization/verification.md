# Verification scope

**Dom the Developer · December 8, 2026 · Revision 3**

This record distinguishes analytical statements, conditional cost specifications,
finite arithmetic checks, and numerical observations.
[Revision note](revision-3.md) · [Reading page](index.html) · [Paper](paper.pdf)

## Analytical accuracy and its hypotheses

The factor-sum and distance theorems assume

$$
N=pq,\qquad p>q\ge3\text{ distinct odd primes},\qquad p<2q,
$$

with $r=\sqrt N$, $b=\operatorname{bitlength}(N)$, $B=20N(b+2)$, and
$c=3/\sqrt2$. The original uniform normalizer proof covers endpoint clearance,
curvature, a local quartic energy comparison, Gaussian tails, and all other
rounding cells.

Revision 3 strengthens the original centered estimator without changing its
definition:

$$
|S_0-(p+q)|<\frac r{15B},\qquad
|Q_*-Q|<\frac{c-1}{150(b+2)}<\frac3{400(b+2)}.
$$

The proof subtracts an odd Gaussian term on a genuinely symmetric arclength
interval before taking absolute values. It does not assume an arbitrary
horizontal panel is symmetric.

The alternative weight $J_N=|E'|/(2\sqrt E)$ gives a separate exact expression,
with $|\widetilde S_0-(p+q)|<1/(25rB)$ and
$|\widetilde Q_*-Q|<9/(100B)$. Its proof establishes local monotonicity,
Gaussian mass under a change of variable, paired-branch error, and uniform
outside mass. It does not construct the branches efficiently. **The new
Jacobian weight has no numerical implementation in this package.**

[Refinement proofs](proofs/global-moment-refinements.md) ·
[Independent review](audits/global-refinements-independent-audit.md) ·
[Separate cancellation review](audits/sharper-bound-cross-review.md) ·
[Original normalizer review](audits/normalizer-independent-audit.md)

## What the 2048-bit statements mean

For a product stipulated to have 2048 bits and two distinct 1024-bit odd prime
factors, the factor lengths imply $p<2q$, while the product length gives
$B=41000N$. The exact original estimator then has error below $3/820000$.
The new Jacobian expression has error below $9/(4100000N)$.

The stated equal-length two-prime assumption is the setting specified by
[FIPS 186-5 §5.1](https://doi.org/10.6028/NIST.FIPS.186-5). A public integer's
bit length alone does not establish it; the statement is not extended to
arbitrary unbalanced or multiprime constructions.

A numerical output for the original formula has error below 0.0254 **if**:

1. The complete computation of $S_0$ has certified absolute error at most
   $1/(128\sqrt N)$, including integration and scalar operations.
2. The final output has separately certified error at most $1/128$ relative
   to $g_r(\Pi_N(\widehat S_0))$, where $g_r(s)=s(s-2r)$ uses the exact
   $r=\sqrt N$. Numerical projection, root use, and quadratic rounding belong
   in this second allowance.

The conditional bound is $3/820000+13/512<127/5000$; its exact margin is
$3/524800$. Neither certificate has been supplied for a 2048-bit numerical
evaluation. No 2048-bit integral, numerical distance, or factor recovery is
reported. The older revision-2 audit remains preserved as historical evidence
for its weaker, still valid bounds.

## Cost theorem and restricted lower bound

The cover theorem applies to the **original analytic** normalized integrand
$f_N=(H/r-2)w e^{-BE}$. It requires a verified retained union with $m$ components,
total length $L$, and omitted integral at most $\epsilon/4$.
Construction and verification are charged. Endpoints need explicit rational
or quadratic-algebraic descriptions of at most $P_c$ bits, and boundary errors
must be included.

The local panel bound is $m+128\lceil\sqrt B\rceil L$. Polynomial additional
bit cost is conditional on validated polynomial-cost arithmetic and on a
cover whose construction, verification, descriptions, and
$m+\lceil\sqrt B\rceil L$ are polynomial in input length. No such global
cover or implemented Taylor/DFT evaluator is supplied.

The separate $K>\sqrt N/25$ bound concerns only independently summed
sine-range panel upper certificates with the stated target. Its
$K>2^{1018}$ consequence at 2048 bits is not a lower bound for arbitrary
integrators, correlated certificates, or factorization.

The Taylor/DFT criterion does not automatically extend to $J_N$: absolute-value
cusps at positive-energy critical points and the limiting behavior near an
energy zero require additional branch, regularity, and numerical analysis.

[Cost proof and exact model](proofs/cost-certificate.md) ·
[Independent cost review](audits/global-cost-cross-review.md) ·
[Cost review receipt](audits/cost-review-receipt.json)

## New finite checks, with separate scopes

| Record | Scope |
|---|---|
| [30 global constant checks](data/global_constants_results.json) | Exact integer/rational coefficients and margins in the written refinement proofs |
| [12 cost constant checks](data/cost_constants_results.json) | Exact comparisons for the restricted panel model and conditional cover specification |
| [17 independent refinement comparisons](data/global_refinements_audit_results.json) | Constants supplementing an independent written review of all three refinement theorems |
| [48 profile comparisons](data/profile_exact_checks_results.json) | Parameters, complete accounting, error budgets, mass fractions, retained width, and omission-error inequalities on four fixed inputs |
| [47 ablation comparisons](data/profile_forms_comparison.json) | Nested enclosures, unchanged partitions/counts, known-value post-checks, and replay on the same four inputs |

The first three programs construct no modulus and evaluate no integral.
Their finite comparisons supplement written real/complex analysis; they do
not formally verify the calculus or an arbitrary input family.

The previous 19 normalizer checks, 21 independent diagnostics, two block
certificates, 89 rational grid checks, 484 supplemental arithmetic checks,
original N = 15 numerical record, and 13 revision-2 comparisons retain their
original scopes. Their scientific source and result records are preserved.

## Actual numerical input range and observations

The new original-form input list is exactly **15, 35, 77, 143**. It repeats
N = 15 and adds **three unique inputs**. The largest is **143, eight bits**.
A separate **four-run** cancellation-free ablation uses the same list.
Neither program accepts a general target or generates cryptographic inputs.

All four original-form calculations finish within the predeclared
20,000-panel and 30-online-second caps per input. Panel counts are
327, 325, 1,296, and 334; evaluation counts are 653, 649, 2,591, and 667.
Every saved final Q-radius is below 1/16.

The numerical records retain the older analytical allowance of **1/32**.
They were not reprocessed under the stronger revision-3 theorem and are not
numerical realizations of the 2048-bit 0.0254 bound.

Each completed partition has one zero-retaining panel with width below
$1/(100\sqrt B)$. The other panels have strictly positive interval energy
lower bounds yet carry more than 96% of the total normalizer mass.
Omitting them exceeds 100 sufficient sum-error tolerances in every fixture.
These inequalities use recorded outward interval endpoints and the written
normalizer theorem. They show a finite omission-rule failure, not a universal
asymptotic lower bound.

The cancellation-free forms define the same exact estimator. Every partition,
panel count, and evaluation count remains unchanged. New intervals are nested,
with positive Q-radius reductions below $10^{-40}$. No integration-work
reduction or runtime-speedup claim follows.

[Diagnostic report](proofs/bounded_profiles_report.md) ·
[Main record](data/bounded_centered_profiles_results.json) ·
[Ablation record](data/cancellation_free_profiles_results.json) ·
[Diagnostic inventory](audits/diagnostics-inventory.json) ·
[Independent diagnostic receipt](audits/root-diagnostics-review.json)

## Arithmetic and resource trust boundaries

The interval calculations use **mpmath.iv 1.3.0 at 50 decimal digits**, an
experimental backend. Its interval/transcendental operations and the analytic
theorems remain trusted inputs. Exact endpoint and algebraic containment
checks do not formally verify them.

All six cost categories are documented in the diagnostic report. Timings are
observations on fixed tiny inputs. Interpreter startup, standard-library
imports, output serialization, and separate replay are excluded as stated.
RSS is a process-wide high-water mark and may be inherited by later fixtures.
No scaling inference is made. All six costs of a completed 2048-bit evaluation
remain unmeasured.

## Reproduction and publication records

Run the new wrapper after installing the listed dependency:

    python -m pip install -r requirements.txt
    python reproduce_revision3.py

It stages unchanged scientific files in a temporary flat layout, checks the
three constant programs and both profile replay helpers, compares their
records, and verifies saved evidence is unchanged. It accepts no arguments.
The historical [original helper](reproduce.py) and
[revision-2 helper](reproduce_revision.py) remain available.

Profile replays compare all non-timing/non-RSS numerical fields. The
exact-check replay excludes only the source-record hash changed by newly
measured times; the rational conclusions are identical. The saved main and
ablation replay receipts describe their precise comparison scopes.

The [publication manifest](publication-manifest.json) identifies preserved
scientific files and new artifacts. [Publication checks](publication-checks.json)
record final package/link/hash checks. The [PDF review record](pdf-review.json)
records the final build and rendered-page review; this document does not
substitute for that record.

The reading page uses responsive structure and MathJax. No rendered-browser
review or successful CDN loading is claimed. The curated homepage and earlier
projects are outside this revision's scientific changes.

## Attribution and limits

Laplace analysis is classical background, and the reciprocal rational-tangent
antecedent is attributed to Hiary (2016). No novel factoring exponent,
literature-priority claim, universal factoring lower bound, proof-assistant
verification, or general efficient classical factorization algorithm is
asserted.

[Paper](paper.pdf) · [Reading page](index.html) · [Detailed note](README.md) ·
[Complete source package](source.zip)
