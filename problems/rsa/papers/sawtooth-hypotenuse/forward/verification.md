# Proof and verification scope

**Dom the Developer** · December 7, 2026

## General written arguments

The [paper](paper.pdf) and three notes contain the general proofs:

- [Area structure](area_structure.md): rank recovery, larger area-error tolerance, short factor intervals, candidate monotonicity, residue identities, and false areas near integers.
- [Perimeter structure](perimeter_structure.md): gcd classification, the fixed-bank obstruction, arithmetic enclosures, an explicit prime-counting-oracle comparison, and the rational perimeter equivalence.
- [Invariant analysis](invariant_analysis.md): normalized area, rational reconstruction, moments, centroids, the cumulative-area parabola, and centered lattice tolerances.

The promise is \(N=pq\), with distinct odd primes \(p>q\ge3\). The earlier hypotenuse bound is cited from the [original paper](../paper.pdf). No new Lean formalization or compilation is claimed.

## External theorem dependencies

The coarse-area proof uses \(\pi(x)>x/\log x\) for \(x\ge17\), from J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois Journal of Mathematics 6(1), 1962, 64–94. Corollary 1, equation (3.5), page 69 of the [primary scan](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6) was checked directly. The five smaller odd primes are handled separately.

The false-near-integer family uses the established bounded-prime-gap theorem in James Maynard's [Small gaps between primes](https://arxiv.org/abs/1311.4600). It assumes no twin-prime conjecture. The constructed family has smaller factor \(3\), and proves no balanced-input lower bound.

Direct rational reconstruction uses Legendre's criterion, recorded in the [official Mathlib documentation](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/DiophantineApproximation/Basic.html). That existing theorem is not a formal verification of this paper.

The fixed-bank theorem includes an elementary proof using divergence of the reciprocal-prime sum. It needs neither the prime number theorem nor Dirichlet's theorem. The bank is fixed before the input; failures occur at infinitely many factor bit lengths, with no claim at every specified size.

## Exact finite controls

[verify_forward.py](verify_forward.py) accepts no arguments and constructs targets from fixed supplied primes through \(97\). All factors are known in the fixtures. The shared sweep contains **276 distinct odd-prime pairs**; category counts in [verification.json](verification.json) are not additional distinct inputs.

| Category | Exact controls |
| --- | ---: |
| Direct area perturbations | 1,380 |
| Relative-error endpoints | 552 |
| Floor-based coarse-area perturbations | 1,380 |
| Rational perimeter endpoints | 552 |
| Hybrid error corners | 1,104 |
| Independently expanded triangle moments | 4,416 |
| Normalized parabola samples | 1,380 |
| Fixed candidate rows | 9 |
| Smaller-candidate residue recodings | 12 |
| Consecutive normalized-area gaps | 23 |

Additional checks cover rectangle and super-triangle moments, the exact derivative jump \(-35/4\), the complete mod-\(3\) obstruction table, and a fixed same-bit-length polynomial-bank example with supplied primes \(71,67\).

The coarse-area controls use rational perturbations based on \(\lfloor\sqrt N\rfloor/2\) and check that the supplied \(q\) lies in its proved interval. They do not search that interval. The full \(\sqrt N/2\) theorem follows from the written proof.

Arithmetic is exact: integers, reduced fractions, gcd, integer square root, and finite binomial expansions. These controls check consistency at fixed fixtures; they do not prove universal claims or certify every possible perturbation. No arbitrary-input evaluator or large-key runtime benchmark is included.

## Figures

[make_forward_figures.py](make_forward_figures.py) produces three vector graphics and PNG previews. [illustration_data.json](illustration_data.json) records supplied examples; [FIGURES.md](FIGURES.md) explains their meaning.

The candidate curve uses \(N=91=13\cdot7\), with its target supplied. The continuous interpolation is an analytic extension between prime rows; every real plotted point is not asserted to be a physical row. The normalized parabola is shown only for \(0\le u\le1\). Decimal plotting coordinates illustrate exact formulas.

## Complexity and 2048-bit interpretation

The conservative conditional bound is
\[
T_{\rm total}=T_{\rm selected\ area}(N,\sqrt N/2)+O(n^3),
\qquad n=\operatorname{bitlength}(N).
\]
It uses schoolbook arithmetic and an ordinarily encoded \(O(n)\)-bit supplied estimate. The first term has no new efficient bound in this release.

The normalized-area accuracy \(2^{-1025}\) and at-most-2049-integer interval at 2048 bits are symbolic consequences. The direct continued-fraction budget \(2^{-2049}\) is a different sufficient guarantee. Neither is a 2048-bit experiment.

The rational perimeter equivalence has polynomial overhead in both directions because its reverse approximation can omit the bounded prime-rank term. It does not assume efficient exact prime counting.

## Reproduction and release integrity

Run:

    python3 verify_forward.py

The standard-library script writes its JSON report beside its source. Figure generation additionally uses [requirements.txt](requirements.txt).

The [archive](source.zip) includes the paper, figures, source, proof notes, reports, and [manifest](publication_manifest.json). The manifest hashes its listed files and excludes itself and the enclosing archive. Temporary build products and review pages are excluded.

## Paths forward

The open obligation is an evaluator of a true selected measurement with certified accuracy and complete cost accounting, including ranks, index construction, precision, preprocessing, and verification.
