# Revision 3: sharper accuracy, cover costs, and bounded diagnostics

**Dom the Developer — December 8, 2026**

This revises **Universal Normalization of Hyperbola Moments** at the same
canonical project. The title, public byline, and original publication date
are preserved. Earlier scientific source, results, proofs, and audit records
remain unchanged. [Historical revision 2](revision-2.md).

## Three directions and their actual results

The unchanged original centered estimator now has proved squared-distance
error below $3/[400(b+2)]$. The improvement uses signed cancellation on a
symmetric arclength interval and explicit remainder bounds. For a 2048-bit
product of distinct 1024-bit odd primes, it gives

$$
|Q_*-Q|<\frac3{820000}.
$$

The same numerical hypotheses used previously would give total error below
0.0254: certified $S_0$ error at most $1/(128\sqrt N)$, followed by a separate
error at most $1/128$ relative to $g_r(\Pi_N(\widehat S_0))$ using the exact
$r=\sqrt N$. Integration, scalar, projection, root, and quadratic errors
must be included in their stated allowances. This implication does not supply
an efficient numerical evaluator.

A different weight $J_N=|E'|/(2\sqrt E)$ gives exact-expression distance error
below $9/(100B)$, or $9/(4100000N)$ for that 2048-bit family. Its local
energy branches establish the theorem but have not been constructed
efficiently. **The Jacobian-weighted evaluator is unimplemented.**

A conditional global-cover theorem charges certificate construction and
verification, endpoint descriptions, omitted contribution, and retained
integration. It requires omitted normalized integral at most $\epsilon/4$.
With polynomial-cost validated arithmetic, a polynomially constructible and
verifiable cover with $m+\lceil\sqrt B\rceil L$ and endpoint descriptions
polynomial in input length would suffice for polynomial additional local work.
No such cover is supplied.

The separate $K>\sqrt N/25$ panel lower bound, hence $K>2^{1018}$ at 2048
bits, applies only to the explicitly defined independent-sine upper-sum
model. It is not a universal integration or factoring lower bound.
The original analytic Taylor/DFT criterion does not automatically transfer to
the new weight's absolute-value cusps or its near-zero interval behavior.

[Full refinements](proofs/global-moment-refinements.md) ·
[Independent refinement audit](audits/global-refinements-independent-audit.md) ·
[Cost specification](proofs/cost-certificate.md) ·
[Independent cost review](audits/global-cost-cross-review.md)

## Numerical evidence added

The four predeclared original-form inputs are **15, 35, 77, 143**.
This is a repeated N = 15 case plus **three additional unique inputs**.
The largest is **143, eight bits**. All meet the earlier complete error
budget within the declared caps, with panel counts 327, 325, 1,296, and 334.

Every final partition has one small zero-retaining panel. Nevertheless,
the positive-energy panels carry more than 96% of mass, and discarding
them exceeds 100 allowed sum-error units in all four examples. This
diagnostic demonstrates why a retained-set count cannot replace an
omitted-contribution certificate.

Four separate cancellation-free ablation runs use the same list. They
preserve every dyadic partition and evaluation count. Their nested
enclosures improve Q-radius only at the rounding level, by a positive
amount below $10^{-40}$. No runtime gain is claimed.

The frozen numerical records retain the older analytical allowance of 1/32
and report total Q-radii below 1/16. They are not reinterpreted as numerical
realizations of the sharper 2048-bit bound.

[Diagnostic report](proofs/bounded_profiles_report.md) ·
[Main evidence](data/bounded_centered_profiles_results.json) ·
[Ablation evidence](data/cancellation_free_profiles_results.json) ·
[Diagnostic figure](figures/profiles.pdf)

## Checks and unresolved work

The new records have separate finite scopes: 30 global constant comparisons,
12 cost comparisons, 17 independent refinement comparisons, 48 profile
comparisons, and 47 ablation comparisons. Temporary-directory wrappers
preserve the scientific source and saved evidence while replaying the fixed
programs.

The interval calculations trust experimental mpmath.iv 1.3.0 and the written
analytical theorems. No formal verification, cryptographic-size numerical
input, general target interface, factor search, or factor recovery is supplied.
Feasible 2048-bit integration remains unresolved; all six costs of a completed
evaluation at that size are unmeasured.

The preceding revision is repository commit
**19d5fceae16f0562d6b4f4fa34daad50370a94dc**.
Its PDF SHA-256 is
**d49d88da971c4bacac5bd10626d7c6aa9f82c28e622ec3c9bdd2f98d1616c529**.
Current artifact hashes and preservation records are in the
[publication manifest](publication-manifest.json) and [checksums](SHA256SUMS).

[Reading page](index.html) · [Revised paper](paper.pdf) ·
[Verification scope](verification.md) · [Detailed note](README.md)
