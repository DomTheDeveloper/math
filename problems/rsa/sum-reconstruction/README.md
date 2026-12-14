# Which products split quickly?

Dom the Developer · 13 December 2026

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Verification](checks.txt) · [Reproduction package](source.zip)

The wider continued-fraction rule recovered 589 of 793 small balanced pairs. It missed all 12 unstructured large controls. The general polynomial-time problem remains open.

Use Python 3.12 with the standard library. Run from this directory with assertions enabled.

    python3 check.py

This replays the test set, recomputes the exact integer bounds, and rewrites results.csv. The original console counts are in checks.txt. The inputs in fixtures are synthetic, carried over from the previous factoring study. The solver imports no fixtures and accepts integers only. The test harness uses the factors for verification and for the retrospective smooth-part diagnostic. The ordinary large controls are products of probable primes.

## Functions in semiprimes.py

    from semiprimes import quick_split, split_semiprime, factor
    assert quick_split(114707) is None
    assert split_semiprime(114707) == (251,457)
    assert factor(360) == [2,2,2,3,3,5]

- quick_split(n) runs the bounded arithmetic shortcut and returns a proper divisor or None. With parity=False it omits the extra mod-4 test. The function uses four primorial lengths, two signs and two centers. Different choices may coincide.
- split_semiprime(n) assumes the product of two primes and uses a complete fallback on a miss. It returns two factors and does not check their primality.
- factor(n) gives the full prime factorization for any positive integer. Its second stage checks every necessary divisor block. In particular, to certify a large prime it must exhaust all blocks. The empty product represents one.
- The two complete entry points use at most 4,096 entries per block by default. Passing max_block=None removes the memory cap. In an uncapped run the block length is about the fourth root of the input. The memory and time needed for arbitrary large inputs can be astronomical. Only the bounded stage ran on the large fixtures.

## Evidence

The solver and the independent sieve agree for 1 through 65,536. All 12,093 distinct odd semiprime cases in that interval also pass the dedicated semiprime entry point. The 793 equal-ratio-band cases form a subset. Additional tests check the product tree against direct polynomial evaluation, including over rings with zero divisors. check.py uses exact integer operations to upper-bound the finite Euler product in the companion note.

The columns base_G_bits and minimum_G_bits in results.csv describe the old cutoff. The minimum bit count is the bit length of the smallest sufficient integer. The code checks the full inequality. The column smooth_part_bits includes every prime up to one million with multiplicity in (p−1)(q−1). It gives a retrospective ceiling on the old score over all allowed moduli. threshold_bits is the bit length of 2R. quick_hit refers to the broader solver, which uses no smooth-part data.

This is a mathematical research reference. The all-input stage has superpolynomial worst-case cost in bit length. There is no general fast classical factorization claim.
