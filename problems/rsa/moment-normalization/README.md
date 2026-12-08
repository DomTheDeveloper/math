# Universal Normalization of Hyperbola Moments

**Dom the Developer — December 8, 2026**

**Revision 3: sharper accuracy, cover costs, and bounded diagnostics.**
The title, original date, canonical project, and earlier scientific evidence are preserved.
[Revision note](revision-3.md) · [Historical revision 2](revision-2.md)

[Reading page](index.html) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Complete package](source.zip) · [Verification scope](verification.md)

## Result

Revision 3 develops three parts of the same question: how accurately the moment defines squared distance, what a certified evaluator would need to do, and what small numerical experiments actually establish.

| Direction | Result | Remaining obligation |
|---|---|---|
| Sharper analysis of the original formula | Exact-expression error below $3/[400(b+2)]$, with no change to its integrand | Evaluate and certify the full integral efficiently |
| A different energy-coordinate weight | Exact-expression error below $9/(100B)$ | Construct and validate an evaluator for the new weight; it is unimplemented |
| Global cover and numerical diagnostics | A conditional cover-cost theorem, a restricted panel lower bound, and four fixed original-form calculations | Produce a cheap global cover with a quantitative omitted-contribution bound |

For a **2048-bit product of distinct 1024-bit odd primes**, the original formula's analytical error is below **$3/820000$**. The existing numerical accuracy conditions would imply total error below **0.0254**. These are mathematical guarantees under the stated hypotheses. No 2048-bit integral, numerical distance, or factor recovery has been computed.

The largest centered-integral numerical input is now **143, eight bits**. The fixed list **15, 35, 77, 143** contains three additional unique inputs and a repetition of the earlier N = 15 case. Four separate cancellation-free ablation runs use the same list. Their interval backend remains experimental **mpmath.iv**; no formal verification or general efficient evaluator is claimed.

## The original estimator and its sharper bound

Assume

$$
N=pq,\qquad p>q\ge3\text{ distinct odd primes},\qquad p<2q.
$$

Set $r=\sqrt N$, $S=p+q$, $b=\operatorname{bitlength}(N)$, $B=20N(b+2)$, $c=3/\sqrt2$, and $I=[r/\sqrt2,r]$. Define

$$
E(x)=\sin^2(\pi x)+\sin^2(\pi N/x),\qquad
w(x)=\sqrt{1+(N/x^2)^2},\qquad H(x)=x+N/x.
$$

The arclength normalizer $Z_B=\int_Iw e^{-BE}\,dx$ satisfies the earlier uniform finite enclosure

$$
1-\frac1{1000B}<\sqrt{\pi B}\,Z_B<1+\frac{501}{1000B}.
$$

The original centered formula is

$$
Y_B=\int_I(H-2r)w e^{-BE}\,dx,\qquad
S_0=2r+\sqrt{\pi B}\,Y_B.
$$

Let $S_*=\Pi_N(S_0)$, where $\Pi_N$ projects onto $[2r,cr]$, and define $Q_*=S_*(S_*-2r)$. The geometric squared distance is $Q=(p-r)^2+(q-r)^2$. Revision 3 proves

$$
\boxed{|S_0-S|<\frac r{15B}},\qquad
\boxed{|Q_*-Q|<\frac{c-1}{150(b+2)}<\frac3{400(b+2)}}.
$$

The gain comes from signed cancellation on a symmetric **arclength** interval around the integer point. Curvature bounds the second-order remainder of $H$. The odd linear term integrates to zero against the symmetric Gaussian before absolute values are taken. Explicit quartic energy, Gaussian-moment, outer-arc, and normalizer bounds control what remains. The unknown factor point is used in the proof, not in the defining integral.

The leading normalizer agrees with classical [Laplace analysis in DLMF §2.3(iii)](https://dlmf.nist.gov/2.3#iii). The finite uniform proof also controls moving endpoints and all other wells. The tighter bound changes neither the integral nor its evaluation cost; no priority claim is made.

[Refinement proofs](proofs/global-moment-refinements.md) · [Independent refinement audit](audits/global-refinements-independent-audit.md) · [Separate signed-cancellation review](audits/sharper-bound-cross-review.md) · [Original normalizer proof](proofs/normalizer.md)

## What is proved at 2048 bits

Assume separately that $N$ has 2048 bits and that its two distinct odd prime factors each have 1024 bits. Then

$$
2^{1023}\le q<p<2^{1024}\le2q,\qquad B=41000N.
$$

The equal factor lengths supply the balance promise; the product length sets $b=2048$. Neither assumption can be inferred from the other alone. The original estimator therefore has

$$
\boxed{|Q_*-Q|<\frac3{820000}<0.000003659.}
$$

The equal-length two-prime setting is the one specified in [FIPS 186-5 §5.1](https://doi.org/10.6028/NIST.FIPS.186-5). The corollary does not cover arbitrary unbalanced or multiprime constructions merely because their product has 2048 bits.

A numerical guarantee remains conditional. Suppose the complete calculation of $S_0$ has certified error

$$
|\widehat S_0-S_0|\le\frac1{128\sqrt N},
$$

and the final output has separately certified error at most $1/128$ relative to $g_r(\Pi_N(\widehat S_0))$, where $g_r(s)=s(s-2r)$ uses the **exact** $r=\sqrt N$. The latter certificate must include numerical projection, root use, and quadratic rounding. Then

$$
\boxed{|\widehat Q-Q|<\frac3{820000}+\frac{13}{512}<0.0254.}
$$

Projection is nonexpansive, and $|g_r'|\le2(c-1)r$ on the known sum range. The exact final comparison has margin $3/524800$. Obtaining these numerical certificates efficiently at 2048 bits remains unresolved. The older 0.001385 analytical bound is still valid, but the new proof is sharper; this is a comparison of proved upper bounds, not measured errors or runtimes.

## A different weight: energy-coordinate normalization

Where $E(x)>0$, set

$$
J_N(x)=\frac{|E'(x)|}{2\sqrt{E(x)}}.
$$

Assigning any finite value at the isolated zero does not change the integral. Cauchy–Schwarz gives $0\le J_N\le\pi w$ almost everywhere. Define

$$
\widetilde Y_B=\int_I(H-2r)J_Ne^{-BE}\,dx,\qquad
\widetilde S_0=2r+\sqrt{B/\pi}\,\widetilde Y_B.
$$

After projection onto the same sum range and the same quadratic map, the corresponding $\widetilde Q_*$ obeys

$$
\boxed{|\widetilde S_0-S|<\frac1{25rB}},\qquad
\boxed{|\widetilde Q_*-Q|<\frac9{100B}}.
$$

For the stated 2048-bit family, the last bound is **$9/(4100000N)$**.

The proof uses two local branches of $t=\sqrt E$. The Jacobian makes each branch's mass an exact Gaussian integral. Pairing the branches cancels the leading signed contribution, and uniform bounds control their asymmetry and the outside mass.

**This weight is unimplemented.** The branches are proof devices centered at the unknown factor point; an efficient procedure for constructing or evaluating them has not been supplied. Globally, the absolute Jacobian still counts every monotone energy branch. Its absolute value creates cusps at positive-energy critical points, and a direct interval quotient can meet $0/0$ near the zero. The analytic Taylor/DFT cover theorem below does **not** automatically apply to this different integrand.

[Full Jacobian proofs](proofs/global-moment-refinements.md) · [Independent review of all three refinement theorems](audits/global-refinements-independent-audit.md) · [17 exact review comparisons](data/global_refinements_audit_results.json)

## A cover criterion with the global cost included

For the **original** analytic integrand, normalize $C_N=Y_B/r=\int_I f_N(x)\,dx$, with

$$
f_N(x)=\left(\frac{H(x)}r-2\right)w(x)e^{-BE(x)}.
$$

A sufficient certificate supplies $m$ retained intervals with total length $L$ and proves

$$
0\le\int_{I\setminus\mathcal R}f_N(x)\,dx\le\epsilon/4.
$$

The certificate's construction and verification are charged in full. Retained endpoints must have explicit rational or quadratic-algebraic descriptions of at most $P_c$ bits. Their representation errors, including any boundary slivers, belong in the error budget.

Writing $K_B=\lceil\sqrt B\rceil$, an explicit analytic-neighborhood and Taylor/DFT construction uses at most

$$
K\le m+128K_B L
$$

local panels. Conditional on polynomial-cost validated scalar and complex arithmetic, its additional bit cost is

$$
O\!\left((m+K_B L)\,
\operatorname{poly}\bigl(b+\log(1/\epsilon)+P_c+\log(m+1)\bigr)\right).
$$

Thus a polynomial-time cover construction and verification, polynomial endpoint descriptions, and $m+K_B L=\operatorname{poly}(b)$ would suffice for polynomial additional integration work at a tolerance $\epsilon=2^{-\operatorname{poly}(b)}$. **No cover meeting those conditions has been constructed here.** A small retained length alone does not control the component count, certificate cost, or omitted contribution.

There is also a lower bound for one explicitly restricted method: independently enclosing the two sine-squared ranges on each panel, then summing nonnegative panel upper bounds. To certify $C_N\le1/\sqrt B$, that model needs

$$
K>\frac{\sqrt N}{25},
$$

which exceeds $2^{1018}$ at 2048 bits. The proof excludes wide panels on a band where the centered amplitude is bounded away from zero. This is **not** a lower bound for correlated block certificates, arbitrary integrators, or factorization.

[Full cost proof and model definition](proofs/cost-certificate.md) · [Independent cost cross-review](audits/global-cost-cross-review.md) · [12 exact cost comparisons](data/cost_constants_results.json)

## Four fixed numerical profiles

The four original-form calculations all meet the earlier complete error budget within predeclared caps of 20,000 panels and 30 online seconds per input.

| $N$ | Bits | $B$ | Panels | Panel evaluations | Final $Q$-radius below |
|---:|---:|---:|---:|---:|---:|
| 15 | 4 | 1,800 | 327 | 653 | 0.047892 |
| 35 | 6 | 5,600 | 325 | 649 | 0.047302 |
| 77 | 7 | 13,860 | 1,296 | 2,591 | 0.047676 |
| 143 | 8 | 28,600 | 334 | 667 | 0.046943 |

Radius displays are rounded upward from exact rational endpoints. Every radius is below $1/16$. The saved calculations retain the **older analytical allowance $1/32$**; they have not been relabeled as numerical realizations of the sharper 2048-bit bound.

The N = 15 endpoints, dyadic partition, and evaluation count match the original published record. A fresh endpoint sum and exact dyadic coverage checks verify each completed domain partition. Known factor witnesses appear only in the final algebraic containment checks. The exact-check program verifies **48** finite parameter, accounting, budget, mass, and omission comparisons.

[Diagnostic report](proofs/bounded_profiles_report.md) · [Original-form program](code/bounded_centered_profiles.py) · [Frozen main record](data/bounded_centered_profiles_results.json) · [48-check record](data/profile_exact_checks_results.json) · [Replay receipt](audits/bounded_centered_profiles_replay.json)

### One zero-retaining panel does not justify discarding the rest

Each completed partition has exactly one panel whose interval energy range retains zero, with width below $1/(100\sqrt B)$. Nevertheless, the panels with strictly positive energy lower bounds carry most of the mass:

| $N$ | Positive-region mass fraction exceeds | Zero-retaining fraction below | Error from omission, in sum-tolerance units, exceeds |
|---:|---:|---:|---:|
| 15 | 0.971817 | 0.020241 | 122.412 |
| 35 | 0.968078 | 0.024135 | 123.047 |
| 77 | 0.990384 | 0.007622 | 500.673 |
| 143 | 0.967490 | 0.024801 | 123.622 |

These are outward-rounded bounds derived from exact interval endpoints and the uniform normalizer theorem. The classification describes enclosures after integration; it is not a factor-location output.

[![Certified mass bounds and unchanged panel counts on four fixed inputs. Positive-energy regions contain over 96% of mass; original and cancellation-free counts are identical.](figures/profiles.png)](figures/profiles.pdf)

The figure's mass bounds are rounded outward to 0.01 percentage point. Blue bars are **lower** bounds; orange bars are **upper** bounds, so their heights need not sum to 100%. The panel counts are exact. [Figure source](figures/figures.py).

If $A$ is the discarded positive-energy region, keeping only the zero-retaining region changes $S_0$ by $\sqrt{\pi B}\,Y_A$. The recorded lower bounds exceed 100 times the sufficient tolerance $1/(128r)$ in all four cases. Positive energy alone therefore cannot replace the cover theorem's quantitative omitted-contribution certificate. This finite failure is not an asymptotic lower bound.

## Cancellation-free arithmetic ablation

A separate four-input calculation uses the exact identities

$$
H(x)-2r=\frac{(r-x)^2}{x},\qquad
t=\min\{(c-2)r,\max\{0,\sqrt{\pi B}Y_B\}\},\qquad
Q_*=t(2r+t).
$$

The identities avoid subtracting nearly equal terms. They define the same exact estimator, with unchanged precision, fixed inputs, caps, and stopping requirements.

All four ablation calculations pass. **Every dyadic partition, panel count, and evaluation count is unchanged.** The new $S_0$ and $Q$ intervals are nested in the originals, but each positive $Q$-radius reduction is less than $10^{-40}$ at 50 decimal digits. The **47** ablation/comparison checks include exact enclosure relations and a fresh replay.

This is a rounding-level improvement on these examples. It establishes no reduction in integration work, runtime gain, or scaling law. The four ablation runs introduce no additional unique input and do not implement the Jacobian weight.

[Ablation program](code/cancellation_free_profiles.py) · [Frozen ablation record](data/cancellation_free_profiles_results.json) · [Comparison program](code/compare_profile_forms.py) · [47-check comparison record](data/profile_forms_comparison.json)

## Costs, trust, and reproduction

| $N$ | Setup, ms | Online integration, ms | Verification, ms | Process RSS high-water mark, KiB |
|---:|---:|---:|---:|---:|
| 15 | 0.192 | 155.209 | 7.326 | 14,604 |
| 35 | 0.135 | 222.422 | 6.278 | 14,604 |
| 77 | 0.089 | 623.710 | 27.196 | 16,908 |
| 143 | 0.166 | 155.292 | 6.381 | 16,908 |

All six cost categories are recorded. Build/import means interpreted Python with no compilation; the numerical-library import alone took 35.968 ms. Interpreter startup and standard-library imports were unmeasured. Setup covers roots, parameters, and prefactors. Online time includes all adaptive evaluations, queue updates, and stored profiles. Verification includes fresh sums, exact coverage and budgets, profiles, and algebraic post-checks. Index storage is zero. Peak storage is whole-process RSS, including Python and libraries; later inputs may inherit an earlier maximum.

Output serialization and separate fresh-process replay are excluded. The ablation has its own frozen timing record. These observations do not provide a cryptographic-size cost estimate. All six costs of a completed 2048-bit evaluation remain unmeasured.

The numerical calculations use **experimental mpmath.iv 1.3.0 at 50 decimal digits**. Its interval/transcendental arithmetic and the written analytic theorem remain trust assumptions. Exact endpoint comparisons do not formally verify either.

To replay the new fixed records without overwriting evidence:

    python -m pip install -r requirements.txt
    python reproduce_revision3.py

The wrapper accepts no arguments. It stages unchanged scientific files in their expected flat layout inside a temporary directory, checks the three constant programs and both profile replay helpers, and verifies saved evidence is unchanged. New checks retain separate scopes: **30 global constants, 12 cost constants, 17 independent refinement comparisons, 48 profile comparisons, and 47 ablation comparisons**. They are not one combined formal proof.

The historical [reproduce.py](reproduce.py) and [reproduce_revision.py](reproduce_revision.py) remain available for earlier records. Build the manuscript with *tectonic paper.tex*. The optional figure source additionally requires Matplotlib.

[Verification scope](verification.md) · [Diagnostic inventory](audits/diagnostics-inventory.json) · [Independent diagnostic review](audits/root-diagnostics-review.json) · [Global constants](data/global_constants_results.json) · [Publication provenance](publication-manifest.json) · [Publication checks](publication-checks.json)

## Preserved foundations and attribution

The earlier whole-block projection certificates, rational grid counterexample, normalizer proof, original N = 15 evidence, and revision-2 audit remain intact. The grid certificate's five exact finite sums differ pairwise by less than $2\cdot10^{-10000}$ while missing the continuous moment by more than 2.7812; that statement does not claim a ten-thousand-digit numerical integration.

The reciprocal rational-tangent short-interval method has an established antecedent in [Hiary's 2016 paper](https://arxiv.org/abs/1408.2608). The present block results do not claim a new $N^{1/3}$ factoring algorithm or exponent. Classical Laplace and analytic quadrature background does not replace the stated finite proofs or justify a literature-priority claim.

[Block proof](proofs/blocks.md) · [Exact grid program](code/rational_counterexample.py) · [Grid certificate](data/rational_counterexample_results.json) · [Original N = 15 record](data/single_integral_fixture_results.json) · [Historical 2048-bit audit](proofs/2048-corollary.md) · [Preceding moment-evaluation note](../moment-evaluation/)

## Paths forward

The original formula now has a sharper analytical error bound. The alternative weight has a stronger exact-expression theorem but no numerical implementation. The cover theorem identifies sufficient cost and error conditions, while the four tiny diagnostics show why a small zero-retaining set is not enough.

The remaining task is to construct and verify a global cover, or another evaluator, that controls omitted contribution, retained work, scalar accuracy, and all resource costs. The present work does not establish feasible 2048-bit evaluation or factor recovery. The largest numerical input remains 143, and no universal factoring lower bound or general efficient classical factoring algorithm is claimed.

[Paper](paper.pdf) · [Revision 3 note](revision-3.md) · [PDF review record](pdf-review.json) · [SHA-256 sums](SHA256SUMS)
