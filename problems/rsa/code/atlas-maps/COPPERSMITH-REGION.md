# Coppersmith region recovery: checked emptiness and conditional coverage

**Correction, December 7, 2026 — Dom the Developer.**

A classical Coppersmith/Howgrave-Graham small-root construction provides a local
factor-recovery method near the fourth-root scale for balanced factors. The
asymptotic statement is not a guarantee that this repository's finite-dimensional
LLL implementation finds every root whenever an interval's width is at most
floor(N^(1/4)). In particular, failure to recover a factor cannot certify an
empty interval.

## Verified counterexample

At main commit `4c7412b35ce1d1e7289aa6a2c9aead796836b05b`, the default
`region_oracle(N, lo, hi, m=6)` returned `("empty", None)` for:

- N = 1057353606337323335272073
- lo = 1070487453182, hi = 1070488467220
- p = 1070488423799, q = 987730070527

Direct multiplication and exact division verify the factors, and p is in the
closed interval. Its width is 1014039 = floor(N^(1/4)); the exhaustive scan
cutoff is exceeded. Two additional counterexamples at m=1 and m=2 are in
`verify_certified_region.py`. The old dispatcher and lattice functions were
replayed from source extracts at that pinned commit, with only comments,
docstrings and blank lines removed and the extracts fingerprinted. These are
failures of the finite implementation's emptiness inference, not
counterexamples to Coppersmith's theorem.

## Sound region contract

The replacement returns **found** with an independently divisible integer
inside [lo,hi], **empty** only with an exhaustive scan or an exact certificate,
and **unknown** otherwise. A wider interval may or may not be certified;
there is no success guarantee from a numeric width threshold alone.

Proof: let d be any proper divisor in [lo,hi], let c be the integer midpoint
and R the maximum distance to an endpoint. Use the scaled coefficient rows of
the polynomials

    N^max(0,m-i) (c+x)^i,  i = 0,...,2m.

For z=d-c, each polynomial is a multiple of d^m: if i<=m use d|N and c+z=d;
if i>m use the power of d. Their integer combinations have the same
divisibility. The row basis is triangular. Exact integer back substitution
checks that a proposed reduced vector belongs to the basis lattice. Unscaling
its j-th coordinate by R^j gives integer coefficients a_j. If

    sum_j |a_j| R^j < lo^m,

then |sum_j a_j z^j| < d^m, since |z|<=R and d>=lo. Divisibility by d^m
therefore forces the polynomial to vanish. This holds for every divisor in
the interval, without assuming which factor is larger.

Every such certified polynomial has all possible divisor offsets as roots.
A constant common polynomial gcd rules out all roots. Removing repeated
factors from a nonconstant gcd preserves its roots; a linear squarefree gcd
has exactly one possible rational root. Check integrality, interval membership
and exact division. If that root does not correspond to a divisor, the region
is empty. Higher-degree unresolved gcds and absence of qualifying rows yield
unknown. The optional existing root heuristic may return a verified factor,
but its failure cannot justify empty.

Reproduce: `python problems/rsa/code/atlas-maps/verify_certified_region.py`.
The bounded local replay passed 215 checks: three false-empty regressions
(now unknown), 200 literal small-region checks, nine wider literal comparisons
(three found, six empty), and three certificate/invalid-input checks. The
regression cases are public synthetic controls, not RSA challenge factors.

## Historical measurements and scope

The previous 170-bit cohort recorded 4/4 successes at beta=0.18 and 0.22
and 0/4 at beta=0.26 and 0.30. These finite measurements are not a sharp
complexity boundary. The earlier 15/15 empty-window report used the unsound
dispatcher and is withdrawn as a certification result. Its test on windows
known in advance to be empty could not detect false negatives.

The supplied-residue technique is unchanged: if a divisor q satisfies
q=r (mod M), gcd(N,M)=1, and q=r+Mz, then z+r*M^(-1) is zero modulo q.
For a balanced-factor small-root construction this can expand the conditional
window scale by M. This does not provide the correct residue from N alone.
The earlier 12-bit-residue cohort recorded 4/4 recoveries at both 128 and
170 bits; these are historical conditional recovery measurements, not new
public localization evidence.

A hypothetical complete cover of a balanced domain by fourth-root-sized
intervals still has about N^(1/4) windows. Unknown results require additional
work; no global coverage, new factoring exponent, GNFS improvement, or
RSA-280 factorization follows. The fourth-root scale is not a lower bound
against all region algorithms.

Sources: Coppersmith, J. Cryptology (1997); Howgrave-Graham (1997); May's
survey of Coppersmith's method (2010). This is a correctness fix to a local
oracle, not a new small-root theorem.
