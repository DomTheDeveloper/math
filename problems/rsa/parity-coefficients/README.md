# Prime sums from parity coefficients

Dom the Developer · 13 December 2026 · Research draft

[Reading page](https://domthedeveloper.com/math/problems/rsa/parity-coefficients/) · [PDF](paper.pdf) · [LaTeX](paper.tex) · [Prime sets and exact counts](counts.csv)

For a product of two distinct odd primes of equal width, with the product using twice that width, the following binary answers suffice for reconstruction. Efficient evaluation of the answers from the product alone remains open.

| Product bits | Smaller set | Extra-precision set | Full-width validation in the paper |
|---:|---:|---:|---|
| 2,048 | 925 | 984 | 3 supplied-answer controls |
| 4,096 | 1,871 | 1,931 | 3 supplied-answer controls |
| 8,192 | 3,777 | 3,837 | Counts only |

The prime sets use odd primes at most four times the factor width. Each prime r costs ceil(log₂((r−1)/2)) bits. The two sets require the product of the selected primes to reach 2^(h−1+s), with h the factor width and s equal to 0 or 64. The smaller set minimizes the output count for that specific menu and rule. This does not establish a universal minimum.

## Verification

- [Small-case results](small-checks.csv) cover all 7,995 balanced products in the six even lengths from 12 to 22 bits. There were 5,729 cases with at least one collision. An independent divisor count matched each of 22 class series at 4,194,304 indices, or 92,274,688 coefficient checks.
- [Large controls](controls.csv) use the larger prime sets. Known factors supplied the parity data in these tests. The six pairs have a deliberately chosen arithmetic structure. Their results give no general factoring benchmark.
- In the counts file, the last column lists the exact odd primes for each set. The rank bound concerns one fixed class on all inputs, including squares. It does not bound arbitrary semiprime algorithms.

The paper is open for mathematical review. No general polynomial-time algorithm, GNFS speedup or large challenge factorization is claimed.
