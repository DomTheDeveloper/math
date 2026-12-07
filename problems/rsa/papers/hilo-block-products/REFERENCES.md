# Sources and attribution

Article: **Selecting the Sawtooth: Block Products and the Fourth-Root Bound**

Author: **Dom the Developer**

Article date: **December 6, 2026**

The block-factorial method is classical Pollard–Strassen work, presented here as an expository connection to the sawtooth threshold question. Neither a new general factoring algorithm nor a state-of-the-art improvement is claimed.

## Primary external sources

1. **Edgar Costa and David Harvey, “Faster deterministic integer factorization” (2012).** [arXiv:1201.2116](https://arxiv.org/abs/1201.2116); [full text](https://arxiv.org/pdf/1201.2116). Section 1 credits the Pollard–Strassen block-factorial construction and distinguishes later logarithmic improvements. The present article gives elementary proofs of its required identities; it does not claim Costa and Harvey’s improved logarithmic bound for its reference implementation.

2. **David Harvey and Markus Hittmeir, “A log-log speedup for exponent one-fifth deterministic integer factorisation” (2021).** [arXiv:2105.11105](https://arxiv.org/abs/2105.11105); [full text](https://arxiv.org/pdf/2105.11105); [journal DOI](https://doi.org/10.1090/mcom/3708). Theorem 1.1 establishes the deterministic bound `O(N^(1/5) log^(16/5)(N) / (log log N)^(3/5))`. It already beats the fourth-root exponent. The present article neither implements nor reproves that algorithm.

3. **David Harvey and Markus Hittmeir, “Deterministic methods for finding elements of large multiplicative order” (2026).** *Research in Number Theory* **12**, article 123, published December 1, 2026. [Publisher page](https://link.springer.com/article/10.1007/s40993-026-00824-0); [DOI](https://doi.org/10.1007/s40993-026-00824-0). Sections 1.1–1.2 distinguish heuristic general number field sieve complexity from deterministic factoring bounds and explain the role of large-order construction. This is a current primary status reference, not evidence of a new or polynomial-time sawtooth algorithm.

4. **Pierre Dusart, “Estimates of Some Functions Over Primes without R.H.” (2010).** [arXiv:1002.0442](https://arxiv.org/abs/1002.0442); [PDF](https://arxiv.org/pdf/1002.0442). Proposition 6.8, printed page 8, supplies a prime between `x` and `x*(1+1/(25 log^2 x))` for sufficiently large `x`. The restricted suffix-sharpness proof uses only its consequence that a fixed relative interval `(a*q,b*q)` contains a prime for all sufficiently large `q` whenever `0<a<b`. The resulting counterfamilies and their floor-endpoint argument are proved in this article.

## Earlier work in this repository

5. **Dom the Developer, “Batched Public Evaluation and the Remaining Factoring Bottlenecks” (December 1, 2026).** [Earlier TeX article](../batched-evaluation/paper.tex). It already presents factorial block products, composite-modulus polynomial arithmetic, and attribution of the one-fourth and one-fifth bounds. The present article adds the explicit sawtooth connection, transcript encoding, Boolean-versus-gcd distinction, and interval refinements. It does not transfer the earlier article’s measured timings or success rates.

## Scope and two important distinctions

The related [Exact Recovery, Explicit Costs](../factorial-audit/) audit by Dom the Developer (December 6, 2026) reached the repository during preparation of this companion. It also records the general fourth-root evaluation and an upper-half product. Its results and separate experiment records remain intact; this companion's threshold, odd-suffix, and sharpness arguments use the evidence supplied here.

All factor-selection theorems assume `N = p*q` for distinct primes `p > q`. Fast asymptotic complexity additionally requires the stated fast multiplication backend. Finite reference-code checks establish their reported cases, not runtime scaling or cryptographic-size recovery. The 2048-bit `2^512` principal scale is symbolic, not a measured run.

The shorter-side suffix branch retains the gcd value: with `S = isqrt(N)` and `g = gcd(N, product(B+1,...,S))`, the correct bit is `g <= B`, not the negation of `g > 1`. The counterexample `N=39, B=4, S=6` separates these rules.

The upper-half product always contains a multiple of the smaller prime and excludes the larger prime. Its approximately `1/sqrt(2)` reduction in block size is a constant refinement within the classical construction, with no claim of novelty, a smaller exponent, or a guaranteed elapsed-time improvement.

The odd-only suffix above `floor(S/3)` reduces the retained count to `S/3+O(1)` for odd semiprimes. Odd-term filtering is explicitly described in Costa and Harvey's introduction. Combining it with the coverage argument still changes only a constant. Cutoff sharpness is restricted to the specified fixed fractional suffix families and does not imply a lower bound for general factorization.
