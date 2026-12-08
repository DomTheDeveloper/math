# Verification scope

**Dom the Developer · December 8, 2026**

**Revision 2.** The publication date and all earlier numerical evidence are
preserved. [Revision note](revision-2.md).

## Analytical result

The uniform normalizer and first-moment theorems assume N is the product of
**distinct odd primes p > q >= 3 with p < 2q**. Their proofs cover endpoint
clearance, curvature, the local quartic energy error, Gaussian tails, and all
other rounding cells. The final statements are uniform finite inequalities,
not asymptotic formulas with undisclosed factor-dependent remainder constants.

The paper proves the normalizer enclosure, the single-centered-integral sum
error below 1/(8 sqrt(B)), and projected squared-distance error below 1/32.
It also gives a numerical scalar allocation and a separate allowance for final
projection and quadratic arithmetic. These accuracy theorems do not bound the
work needed to evaluate the remaining integral.

## The explicit 2048-bit specialization

The additional hypotheses are that N has 2048 bits and is the product of two
distinct 1024-bit odd primes. Equal factor lengths imply p < 2q; the separate
modulus length gives B = 41000N. Specializing the all-size theorem proves
exact-integral squared-distance error below 277/200000 = 0.001385.

A numerical output has error below 27/1000 = 0.027 **if** two certificates hold:
the complete computation of S0 has absolute error at most 1/(128 sqrt(N)),
and the final projection and quadratic stage has error at most 1/128 relative
to its exact value with the true sqrt(N). The paper proves this conditional
implication; it does not supply an efficient evaluator meeting its hypotheses.

The [independent corollary audit](proofs/2048-corollary.md) checks the hypothesis
transition, constants and error propagation. [Thirteen fixed exact comparisons](code/bit2048_constants_check.py)
reproduce the [saved record](data/bit2048_constants_results.json) byte for byte.
These checks contain no constructed modulus, prime generation, integral
evaluation or factor search. A 2048-bit integer's length alone is not enough to
assert the equal-prime-length promise. The standard's relevance is confined to
the two-prime setting of [FIPS 186-5 §5.1](https://doi.org/10.6028/NIST.FIPS.186-5).

**No 2048-bit integral, numerical distance value, or factor recovery has been
computed.** The largest and only centered-integral numerical input remains
N = 15. Build, setup, online evaluation, final verification, index storage and
peak storage have not been measured for a complete 2048-bit evaluation.

## Review of the uniform theorem

An independent review found no blocking issue and added explicit explanations
for the swapped-rounding-pair exclusion and total arclength bound. Both are in
the final paper. [Review](audits/normalizer-independent-audit.md) ·
[Receipt](audits/normalizer-independent-audit.json).

## Exact fixed checks

| Check | Supported scope |
|---|---|
| Normalizer constants | 19 exact rational comparisons, reproduced exactly |
| Revision-2 constants | 13 fixed exact comparisons for the stated specialization; zero modulus trials and zero integral evaluations |
| Independent proof diagnostics | 21 supplemental exact comparisons; the full theorem rests on the written proof |
| Block certificates | Two fixed certificates for N=5353: exclude [57,63] and retain the factor-containing [52,54] |
| Rational grid certificate | 89 exact checks for the known N=2491 example; all non-timing fields replay exactly |
| Supplemental arithmetic audit | 484 exact endpoint and known-value comparisons; no correctness fault found for the fixed certificate |

The block and grid certificates use Python integer/Fraction arithmetic and
integer square roots, with explicitly proved real-analysis inequalities. They
use no numerical transcendental library. The grid program's Machin identity
also needs a first-quadrant branch argument; the paper supplies it explicitly.
The continuous-moment comparison invokes the written concentration theorem.
These certificates do not formally verify Python, the mathematical lemmas, or
an arbitrary input family.

[Block source](code/block_fixture.py) · [Grid source](code/rational_counterexample.py) ·
[484-check source](code/rational_audit_checks.py) · [Audit](audits/rational-audit.json).

## One bounded single-integral illustration

The sole and largest centered-integral numerical trial is **N=15**. Revision 2
adds no integration trial and preserves the earlier result bytes. The program directly encloses the
centered integral Y_B and computes no normalizer integral. It uses a complete
dyadic partition, interval scalar propagation, a fresh endpoint accumulation,
and exact rational coverage checks. The known factors appear only after the
integration, when sign-aware rational inequalities verify the algebraic value
64 - 16 sqrt(15).

The saved run uses 327 panels and 653 interval evaluations. The final interval
contains Q and has midpoint radius below 0.047892. The exact decimal estimate
2.03267 has a separately checked error below 0.047894 < 1/16. All non-timing
and non-RSS fields reproduce in fresh processes.

This calculation uses **mpmath.iv 1.3.0 at 50 decimal digits**, an experimental
arithmetic backend. Its interval and transcendental operations remain trust
assumptions. Exact post-checks do not make the calculation formally verified.
The fixed four-bit run supports no runtime scaling inference.

[Explanation](proofs/single-integral-fixture.md) · [Source](code/single_integral_fixture.py) ·
[Result](data/single_integral_fixture_results.json) · [Replay](audits/single-integral-replay-audit.json) ·
[Independent review](audits/single-integral-root-review.json).

## Reproduction and publication review

Run `python reproduce.py` after installing `requirements.txt`. It stages all
four unchanged scientific programs in a temporary directory, compares every
non-timing/non-RSS field, and verifies that frozen inputs remain unchanged.
The separate command `python code/rational_audit_checks.py` repeats the 484
bounded arithmetic checks. Neither helper accepts target arguments.

The revision's additional command `python reproduce_revision.py` copies its
fixed small-constant program to a temporary directory, verifies the full JSON
byte for byte, and checks that its frozen inputs are unchanged. It accepts no
arguments. The original four-program helper and scientific evidence remain
unchanged.

Tectonic compiled the revised manuscript without warnings, errors, or
box overflow alerts. Every revised page was reviewed visually. The original
uniform proof and the new corollary received independent mathematical review. The
[PDF review record](pdf-review.json) preserves the source-workspace paths of
temporary render images; those images are not public package members.

The [publication manifest](publication-manifest.json) maps the preserved
source files to this organized layout and identifies the unchanged prior
evidence. [Publication checks](publication-checks.json) record the local link,
hash and archive checks. The root homepage and all earlier projects are
preserved. The prior collision-distance packaging repair is already part of
the base revision and receives no further change here.

The reading page is responsive by construction. Browser rendering was not
visually checked because the available Chromium launcher lacks its binary.
MathJax uses a CDN; its runtime loading was not tested here.

## Limits and attribution

Laplace analysis is classical background. The rational-tangent short-interval
method is explicitly attributed to Hiary (2016); no new N^(1/3) factoring
algorithm or exponent is claimed. The local block results are not universal
lower bounds on evaluators or factorization.

No large-modulus or 2048-bit recovery trial, formal-verification result,
literature-priority result, or general efficient classical factoring algorithm
is claimed. The all-size mathematical guarantee and its 2048-bit specialization
do not establish feasible integration at cryptographic sizes.

[Reading page](index.html) · [Paper](paper.pdf) · [Detailed note](README.md) · [Complete archive](source.zip)
