# RSA-2048 fold experiment: ten ordinary generated moduli

**By Dom the Developer**

## Outcome

The fixed-depth fold method recovered **0 factors from 10 newly generated RSA-2048 moduli**. All 180 distinct modulus/depth combinations produced both signed-power gcds equal to 1. The exact displacement evaluator ran successfully, but none of those values supplied a proper divisor.

Sharing repeated squarings reduced the sum of per-modulus median batch times from **0.867029 s** to **0.254038 s**, a measured **3.413x** speedup on the same schedule. Factor recovery remained 0/10.

The factors in the accompanying JSON are known generation witnesses. They were not recovered by the tested method. These are disposable, fully disclosed mathematical fixtures.

## Fixture quality and experimental separation

Ten separate calls to the cryptography/OpenSSL RSA generator used key_size=2048 and public_exponent=65537. Every output was retained; no sample was selected because the fold succeeded. All ten passed:

- N has exactly 2048 bits; p and q each have exactly 1024 bits.
- The factors are distinct and p*q=N. All twenty generated factors are distinct.
- Independent SymPy probable-prime checks passed for every factor.
- p^2 and q^2 are at least 2^2047; both factors are below 2^1024.
- |p-q| > 2^924; observed prime-gap bit lengths range from 1019 to 1022.
- gcd(65537,p-1)=gcd(65537,q-1)=1.

These checks are consistent with the corresponding size, interval, exponent, and separation conditions in FIPS 186-5. This experiment does not claim complete FIPS validation or certificate-proved primality. Ordinary cryptographic probable-prime generation was used, without constructing close factors or tailoring factors to the tested depths.

The schedule was written before key generation. A separate evaluator process received only N, the fixed schedule, repetition count, and identifiers. Its inspected code read no factor witness file. The generator and later validator held p and q. No factor-dependent exponent, factor sum, totient, factor order, CRT mirror, or private exponent was supplied to the evaluator. This is separation by code and interface, not a claim of operating-system isolation.

## Fixed schedule

Six ordinary depths:

```text
1024, 2048, 4096, 8192, 65536, 1000000
```

Twelve additional depths: k=2^j-1 and k=2^j+1 for:

```text
j = 32, 64, 128, 512, 1024, 2048
```

The maximum depth is 2^2048+1, represented by 2049 bits. There are 18 depths per modulus and 180 distinct modulus/depth pairs. Both implementations ran three times, with their order alternating, giving 1,080 repeated evaluations. The 180 pairs are not 180 independent key samples.

Protocol SHA-256: `6bfc571f8fe84e16897e3aa28312af217447fa3a9b931def1ccdb9691d850591`.

## Mathematical quantities

For the tent map T(x)=1-|2x-1|, odd N >= 3, and integer depth k >= 1, define D_k(N) as the sum of |N T^k(a/N)-a| over a=0,...,N. The previously proved full-grid displacement identity is

$$
\mathcal D_k(N)=\frac{4N^2+6N+4-d_-^2-d_+^2}{12},
\qquad d_\pm=\gcd(2^k\pm1,N).
$$

At depth k=0, the map is the identity and D_0(N)=0; the displayed positive-depth formula does not apply.

The 2048-bit computations evaluate this closed expression. They do not enumerate the N+1 grid points and are not a new exhaustive proof of the identity.

The revised diagnostic stores the integer signal directly:

$$J_k=d_-^2+d_+^2-2.$$

For N=pq with distinct odd primes, gcd(d_-,d_+)=1. The possible divisor pairs give this exact classification:

| Signal | Meaning |
|---|---|
| J=0 | Both gcds are 1; no proper divisor returned. |
| 0<J<N^2-1 | At least one gcd is a proper divisor. |
| J=N^2-1 | One gcd is N and the other 1; trivial collapse. |

All 180 tested cases had J=0. Consequently, throughout this tested schedule for each modulus,

$$\mathcal D_k(N)=\frac{(N+1)(2N+1)}6.$$

Outcomes at untested depths remain unknown. Computing J exactly avoids subtracting large floating-point approximations. At a useful depth with balanced factors, J is of order N against a displacement of order N^2. A plot of the uncentered, normalized displacement can obscure that correction. The exact diagnostic improves interpretation and precision; it does not create a successful depth.

## Evaluator improvement

For the paired depths, set z_0=2 mod N and z_(j+1)=z_j^2 mod N. Induction gives z_j=2^(2^j) mod N. Therefore

$$2^{2^j+1}\bmod N=2z_j\bmod N,$$

$$2^{2^j-1}\bmod N=2^{-1}z_j\bmod N.$$

Inverse doubling is exact: use z_j/2 if z_j is even, and (z_j+N)/2 otherwise. Doubling needs at most one subtraction of N. One chain of 2,048 modular squarings supplies the twelve paired depths, instead of separate exponentiations. The six ordinary depths still use ordinary modular powers.

For b=bitlength(N), maximum checkpoint Jmax, and t output depths, this paired-depth evaluator uses O(b^2*(Jmax+t)) schoolbook bit work, including gcd calculations. The chain is per-modulus work and is fully included in online timings. It cannot be reused across different N. Checkpoint residues and output records consume working storage; there is no persistent factor lookup index.

The shared evaluator computes exactly the same residues, gcds, displacements, and signals as the baseline. It changes evaluation cost, not the tested depths or the factor-recovery guarantee.

## Per-modulus results

Each timing covers all 18 depths and is the median of three runs for that modulus. The fingerprint is the first twelve hexadecimal characters of SHA-256 applied to the 256-byte unsigned big-endian N.

| ID | N fingerprint | N bits | p/q bits | Baseline ms | Shared ms | Recovery |
|---|---|---:|---|---:|---:|---|
| R01 | d4329f0e53d1 | 2048 | 1024 / 1024 | 85.670 | 28.317 | None |
| R02 | d3b4b000d381 | 2048 | 1024 / 1024 | 96.456 | 24.017 | None |
| R03 | ad6de3e32e7a | 2048 | 1024 / 1024 | 83.984 | 32.406 | None |
| R04 | 2188fff7eb58 | 2048 | 1024 / 1024 | 88.489 | 24.001 | None |
| R05 | ac03c8b65492 | 2048 | 1024 / 1024 | 84.740 | 23.517 | None |
| R06 | 51076649b43e | 2048 | 1024 / 1024 | 84.511 | 23.122 | None |
| R07 | f04780af5c92 | 2048 | 1024 / 1024 | 84.872 | 24.918 | None |
| R08 | afa749145949 | 2048 | 1024 / 1024 | 85.216 | 23.990 | None |
| R09 | 626d12ae7eb9 | 2048 | 1024 / 1024 | 85.979 | 25.465 | None |
| R10 | eccaee8dbd30 | 2048 | 1024 / 1024 | 87.110 | 24.285 | None |

## Verification

- All baseline/shared results agreed exactly across all repetitions.
- All 180 modular residues were checked separately modulo known p and q after evaluation.
- Forty forward/inverse checks passed at depth 2^2048+1, using four N-derived starting indices per modulus. The gcd invariant held; these sampled indices were all coprime to their respective moduli.
- A separate classroom positive control, N=35 and k=6, correctly returned gcds 7 and 5. It is excluded from the 2048-bit recovery count.

Forward/inverse checks return a supplied index from its image. They do not recover unknown prime factors from N.

## Cost record

| Quantity | Measured value | Scope |
|---|---:|---|
| Fixture generation | 0.623973 s | Ten ordinary RSA generator calls |
| Fixture validation | 0.281934 s | Probable-prime and structural checks |
| T_build | 0 s | No algorithmic index construction |
| T_setup | 0.000105 s | Evaluator input parsing and schedule preparation |
| T_online baseline | 0.867029 s | Sum of ten per-modulus median batch times |
| T_online shared | 0.254038 s | Sum of ten per-modulus median batch times |
| T_online all repetitions | 3.432061 s | Actual combined timed calls for both implementations |
| T_verify | 1.119877 s | Residue cross-checks and inverse/gcd checks |
| S_index | 0 bytes | No stored factor-search lookup index |
| S_peak | 49.797 MiB | Evaluator child peak RSS, including runtime/data overhead |
| Evaluator process wall time | 3.523473 s | Includes startup and result serialization |
| Script-measured experiment interval | 6.124300 s | Excludes initial standard-library startup and final artifact writing |
| First factor-answer time | Not observed | No proper divisor returned |

The average of the ten per-modulus median batch times was **86.703 ms** before and **25.404 ms** after. These are evaluation times, not factoring runtimes. The sum of medians is not the elapsed time of a contiguous single pass. The small fixed experiment establishes no general success rate or asymptotic factor-recovery bound.

Fixture generation is a disclosed experimental cost, not preprocessing that an evaluator handed N must perform. The reported process peak RSS is for the evaluator child only, not total parent-plus-child memory. The script-measured interval includes subsequent cryptography/SymPy imports, generation, validation, all repeated evaluations, and residue/inverse verification; it ends before final result-file writes and later report creation.

## Environment and provenance

- python: 3.12.16
- cryptography: 50.0.0
- openssl: OpenSSL 4.0.1 9 Jun 2026
- platform: Linux-6.18.64-x86_64-with-glibc2.41

All decisions use exact integers. The accompanying JSON contains the full moduli, generation witnesses, schedule, residues, displacement values, integer signals, classifications, and every timing repetition.

## Sources

1. [NIST FIPS 186-5, Appendix A.1.1](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf), printed page 35, for the corresponding RSA generation bounds and separation condition.
2. [cryptography RSA generation documentation](https://cryptography.io/en/latest/hazmat/primitives/asymmetric/rsa/), for the standard generator interface.
3. Experimental measurements come from this run and the attached records. The fold identity is supported by its prior mathematical proof and small exhaustive checks, not inferred from these large-input timings.

## Paths forward

**Proved:** shared squaring evaluates the specified depth family exactly, and the integer signal distinguishes the three gcd outcomes under the semiprime promise.

**Measured:** 0/10 moduli yielded a factor; 180/180 cases had zero signal; the evaluator was 3.413x faster on this run.

**Open:** a factor-revealing parameter rule computed from N alone, with a success guarantee and complete cost bound. Equal-order cases prevent a universal guarantee from increasing base-2 fold depth alone. A different aggregate or certified estimator also needs an actual efficient evaluator, beyond an identity involving the unknown factors.
