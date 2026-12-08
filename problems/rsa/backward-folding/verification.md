# Verification and claim scope

by Dom the Developer

## Proof scope

The paper contains complete written proofs, not Lean kernel verification.
The triangle wave, modular arithmetic, and multiplicative-order framework
are classical. No universal fast factoring algorithm is claimed.

The inverse theorem covers every positive odd denominator and attainable
target. The first-gap theorem covers distinct odd primes and a multiplier
coprime to their product. The 2047 obstruction concerns same-seed, base-2
pairwise sums and differences across depths; other shifts and bases are
explicitly outside that family.

## Independent checks

| Dataset | Domain and checks |
|---|---|
| Original inverse grid | Every odd N from 1 through 201, depths 1–20; 103,020 attainable outputs, 103,020 impossible odd outputs, 206,040 forward points and 206,040 inverse gcd checks |
| Large inverse arithmetic | Nine generic odd denominators across 2048, 4096, and 8192 bits; two depths; three calls per case; target 2; both preimages independently checked |
| Depth comparisons | All 276 pairs of odd primes 3–97; N < 10,000; depths 1–33; 1,020,096 forward and 728,640 inverse depth-pair cases, each checking both signed identities |
| Additional complete grids | Labeled products N ≤ 221, depths 1–16; 42,224 inverse/collision cases |
| General multipliers | Odd N from 3 through 101, coprime multipliers 2–12, depths 1–8; 82,736 odd and 54,488 even inverse output cases; 191,712 gcd checks |
| Affine shifts | Odd N from 3 through 201, target 2, depths 1–24, shifts -5 through 5, both signs; 52,800 affine identities and 52,800 parity normalizations |
| Final small-product audit | Six labeled products; 13,028 residue candidates and 5,285 complete-period depth checks; 27,858 grid points for three aggregate examples |
| Generated RSA-2048 diagnostic | Ten disposable moduli, 18 prescribed depths each, three runs of two implementations; 180 distinct cases and 1,080 repeated evaluations; 0/10 factor recoveries |

The reference grid computations use literal one-fold recurrences. Nonunit
and endpoint seeds in the structural checks are not counted as discoveries.
No primality or semiprimality is asserted for the large generic denominators.

The separate generated RSA-2048 diagnostic uses ordinary `cryptography` /
OpenSSL generation with public exponent 65537. All ten products have 2048
bits and distinct 1024-bit factors. The twenty factors are distinct across
the cohort. Shape, separation, product, and exponent checks passed; independent
SymPy probable-prime checks passed. These are not primality certificates or
full FIPS validation. The saved factors are generation witnesses, not recovered
answers. The evaluator receives only N and the fixed schedule through its
interface; this is not a claim of operating-system isolation.

All 180 saved cases have both signed gcds equal to one. Independent residue
checks modulo the supplied factors and 40 forward/inverse checks passed.
The N = 35, k = 6 positive control is excluded from the large-input count.
Large displacement values evaluate a proved formula; their N + 1 summands
were not enumerated. The final proof audit added no new large-input trial.

## Original budget and follow-up

The original 32-gap budget separates 269 of 276 small labeled products.
A separate fixed scan through 96 performs 26,496 additional probes and 276
first-gap comparisons. All 275 unequal-order pairs match their predicted
first gap. Six original misses first succeed at 33, 33, 33, 35, 35, and 39.

The equal-order pair 2047 is different: the all-depth obstruction follows
from a proof using its certified orders 11 and 11. Finite failure through 96
alone would not prove that statement.

Prime factors are known labels for validation and order diagnosis. The gap
probes use the product and gap; order computation from labels is not an
N-only parameter-selection algorithm.

## Cost and timing

The original CPython 3.12.16 inverse timings are retained with their exact
source hash. The reported median is the median of three fixture medians,
each from three calls. Setup and verification are recorded separately.
These are inverse-call timings, not unknown-factor recovery times.

The uniform bound is O(b²(1+ell)) bit operations and O(b+ell) working bits.
Caching and modular halving reduce arithmetic overhead; neither bounds
the number of targets before success. Full accounting includes build,
setup, online work, verification, stored advice, and peak space.
A fold round trip and a proper-divisor check certify different claims.

For the generated RSA-2048 diagnostic, shared squarings reduce the sum of ten
per-modulus median 18-depth batch times from **0.867028788 s** to
**0.254038483 s**, a **3.412982× evaluator speedup**. These sums of medians
are not elapsed times of contiguous passes. All timed repetitions total
3.432061 s. The evaluator child peaks at 52,215,808 bytes (49.796875 MiB);
this excludes the parent's memory. The recorded 6.124300 s experiment
interval starts after initial standard-library imports and directory setup
and ends before final result-file writes. Generation, setup, verification,
and memory scopes are itemized in the paper and experiment report.

The revised evaluator reproduced the same zero-success result. No
factor-recovery speedup is measured, and ten correlated schedules do not
establish a population success probability.

## Integrity and reproduction

The publication verifier checks source hashes, recomputes timing aggregates
from raw calls, and checks all 276 route records against the reported
baseline and follow-up counts. Source archives include SHA-256 manifests.
Replay scripts write receipts beside their source; frozen publication
receipts remain in experiments/.

`verify_final_results.py` separately verifies the frozen protocol and driver
hashes, fixture products and fingerprints, the 180 saved residues against
their supplied witnesses, all signed gcds and displacement outputs, the 40
round trips, timing aggregates, and the bounded small enumerations. It does
not generate a new benchmark, rerun primality tests, or accept arbitrary
targets. Its receipt is
[final_publication_verification.json](experiments/final_publication_verification.json).

The final written proofs cover both multiplier parities, adaptive unit-fold
collision invariants, complete-period depth probabilities, uniform-unit
counts, factor-sensitive means, their dependence relation, and the exact
divisor-sum reduction. The unit-target inverse is explicitly conditioned on
an attainable target. The displacement formula for original tent iterates
requires positive depth; depth zero is the identity with zero displacement.
Uniform-sampling bounds are distribution-specific, not general factoring
lower bounds. No Lean verification of these new proofs is claimed.

## Paths forward

Proved: exact arithmetic, displacement and aggregate identities, and the
stated structural classification and sampling counts.

Measured: the finite checks, large inverse arithmetic, and 0/10 recoveries
on the saved generated RSA-2048 cohort, with a 3.41× evaluator speedup.

Open: a uniform fast N-only target, parameter, or interval selector, or a
certified efficient evaluator for a factor-sensitive aggregate.
No unknown RSA factor recovery, general polynomial factorization bound,
or improvement over GNFS is established.
