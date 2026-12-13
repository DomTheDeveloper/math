# Fixed comparison set

Dom the Developer · 13 December 2026

The six primary inputs have 60, 60, 60, 65, 65 and 70 decimal digits. Each is the product of two independent equal-bit draws, conditioned on primality, distinctness and decimal length. The seed is 202612130719. The seventh product, at 86 digits, is a separate calibration for the two external packages. It exceeds the archived solver's 256-bit sieve ceiling. Keep it separate from any primary aggregate.

- Canonical inputs SHA-256 is `d6bd39194d69c86777c78e8be8fa9536d24cb1bb75a89ebe4694706a415b7e8e`.
- Use a new process for each measurement and a new work directory for every CADO-NFS run. Run one method at a time with six logical CPUs available. Rotate the method order. Time process launch through exit, including all phases. Exclude building, generating fixtures, checking the answers and independent primality proofs.
- Compare the unmodified archived bounded solver with CADO-NFS in explicit NFS mode. Report Dana Jacobsen's msiqs separately as an external SIQS baseline. Report every result, including misses. No precomputed factors are inputs to these programs.
- Use ordinary elapsed seconds. Define the paired ratio as CADO time divided by comparator time. Report both sums of seconds and median paired ratios. A win concerns this implementation, configuration and sample. It does not establish a crossover point, a complexity improvement or results at larger sizes.
- The [CADO-NFS documentation](https://github.com/cado-nfs/cado-nfs/tree/692ecb7e62f0f3bdab88ee44cc60b8ded0ea1a1b) specifies optimization above 85 digits. The entire primary group falls below this range. It is deliberately in the overlap with the archived study.

The copy of the original archive is byte-for-byte unchanged. Its SHA-256 is `fb31bff21c32cc2b8c6d3fd5817835374fd83ef074adfbd409f8d2cecf87d7bd`. The separate one-gcd audit here is a subsequent mathematical improvement. It does not change the archived timing baseline.
