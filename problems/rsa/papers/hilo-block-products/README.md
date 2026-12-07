# Selecting the Sawtooth: Block Products and the Fourth-Root Bound

**Dom the Developer · December 6, 2026**

[Reading page](index.html) · [Paper PDF](paper.pdf) · [LaTeX source](paper.tex) · [Sources and attribution](REFERENCES.md) · [Fixed experiments](experiment/) · [Lean companion](lean/) · [Polynomial-time research supplement](polynomial-targets.md)

This companion connects the sawtooth row-selection question to an exact divisor threshold and the classical Pollard–Strassen block-product method. It proves the fourth-root bound with construction costs included, improves the product length by constant factors, and identifies sharp cutoff constants for two restricted interval families. The fourth-root method is established work; this publication makes no new factoring-exponent or state-of-the-art claim.

## The result and its scope

Assume throughout that $N=pq$ for **distinct primes** $p>q$, and set $S=\lfloor\sqrt N\rfloor$ and $n=\lfloor\log_2N\rfloor+1$. The unknown factors label the proof and expected test outputs; they are not inputs to the product evaluators.

The prefix predicate is

$$
D_N(B)=\sum_{d=2}^{B}\left(\left\lfloor\frac Nd\right\rfloor-\left\lfloor\frac{N-1}{d}\right\rfloor\right)=\mathbf1[q\le B],\qquad 0\le B\le S.
$$

It can be evaluated through $\gcd(N,B!)$. A product tree and a monic remainder tree evaluate the factorial in $\sqrt B\,\operatorname{poly}(n)$ bit operations when fast polynomial multiplication is used. At $B=S$, the **gcd value** returns $q$ with total cost $\widetilde O(N^{1/4})$. The Boolean endpoint $D_N(S)=1$ is already known on the semiprime promise and does not reveal a factor by itself.

The exact tail is part of the proof and implementation: extending a partial final block past $S$ can accidentally include the larger prime. Monic divisors make the remainder tree valid over a composite modulus, including repeated evaluation points and noninvertible differences between points.

## Improvements within the method

| Product or predicate | Factors evaluated | Principal balanced block parameter |
| --- | --- | --- |
| Full factorial | $S$ | $\sqrt S\sim N^{1/4}$ |
| Upper-half product | $\lceil S/2\rceil$ | $N^{1/4}/\sqrt2$ asymptotically |
| Odd terms above $S/3$, for odd $N$ | $S/3+O(1)$ | $N^{1/4}/\sqrt3$ asymptotically |
| Shorter-side threshold at $B\ge1$ | $\min(B-1,S-B)$ | Square root of that length |

The upper-half and odd-suffix products each contain a multiple of $q$ and no multiple of $p$, so their gcd with $N$ is exactly $q$. Even semiprimes are handled by $\gcd(N,2)$. Removing even terms is a classical refinement; these elementary interval arguments do not establish novelty or a wall-clock speedup.

For the shorter-side predicate, a suffix can contain a multiple of a prime that lies below the threshold. The correct suffix rule is

$$
g=\gcd\!\left(N,\prod_{d=B+1}^{S}d\right),\qquad D_N(B)=\mathbf1[g\le B]\quad(B\ge1).
$$

The tempting replacement $D_N(B)=\mathbf1[g=1]$ fails at $N=39$, $B=4$, since $\gcd(39,5\cdot6)=3$ while $D_{39}(4)=1$.

The paper also proves that the cutoff fractions **$1/2$ and $1/3$ are sharp within the respective fixed fractional suffix families**. For any larger fixed cutoff, infinitely many promised semiprimes yield gcd 1. This uses an unconditional prime-interval theorem of Dusart. It is a coverage result for those two families, not a lower bound on general factoring or on adaptive filters.

## Sawteeth and binary words

The discrete prime-pair enumeration has a unique inverse. Additional crossings appear only after connecting adjacent points with line segments. A complete binary-search transcript on $[A,A+2^k-1]$ is exactly the binary expansion of the target row offset $r-A$. Its midpoint jumps have prescribed magnitudes but unknown signs. These identities describe the answer and do not compute its bits from $N$.

![Forward sawtooth map and inverse relation](figures/sawtooth-maps.png)

![Binary transcripts and midpoint sequences](figures/binary-paths.png)

## Verification record

The [primary fixed harness](experiment/README.md) uses the 136 distinct pairs of the 17 primes at most 59, with maximum modulus **3127**. It checks **3,045 thresholds**, **6,090 interval products and gcds**, **16,728 individual block values**, **136 upper-half certificates**, and **408 Boolean endpoint cases**. Four composite-modulus stress fixtures check 24 values, including repeated points and nonunit point differences. Sixteen reference row transcripts check 64 bits. Two regressions preserve the suffix correction and the failure of an upper-third interval without the odd filter.

The [supplementary interval checks](experiment/verify_interval_refinements.py) verify the odd-suffix refinement on the same fixed prime corpus. Both scripts use actual polynomial product and monic remainder trees. Their word-size FLINT backend and instrumented toy timings are not arbitrary-precision scaling measurements.

The [Lean companion](lean/README.md) checks **16 elementary theorems with Lean 4.35.0**. It covers block-and-tail identities, conditional divisor thresholds, strict quotient comparison, threshold-mass recovery, interval preservation, and the corrected suffix rule under stated support assumptions. The receipt records a successful compiler exit and the standard axiom dependencies, without admitted proofs or nonstandard axioms.

The factorial-gcd identity, derivation of the support facts from primality, interval coverage and sharpness proofs, product-tree evaluator, and complexity bounds are **paper-level arguments**, outside this Lean companion's scope. Finite code checks and formal component proofs have different roles; neither replaces the full stated complexity argument.

## Reproduce

From this directory, in an environment with the stated dependencies:

```bash
python -m pip install -r experiment/requirements.txt
python experiment/verify_toy_identities.py
python experiment/verify_interval_refinements.py
python figures/plot_sawtooth.py
python figures/plot_blocks.py
```

The figure scripts also require NumPy and Matplotlib. The experiment scripts accept no target arguments and write their results beside the scripts. Timings change across runs.

For the formal companion, use Lean 4.35.0 and run `lean HiloBlockProducts.lean` from `lean/`. It needs no Mathlib download. For the paper, a normal LaTeX installation supports `latexmk -pdf paper.tex`; this publication was built with Tectonic 0.17.0 using `tectonic -C --keep-logs --keep-intermediates -o BUILD_DIRECTORY paper.tex`, with build intermediates outside the publication directory. The resulting PDF was rendered and visually reviewed.

## Comparison with published bounds

[Costa and Harvey](https://arxiv.org/abs/1201.2116) describe the classical block-factorial method, odd-term filtering, and stronger logarithmic refinements. [Harvey and Hittmeir](https://arxiv.org/abs/2105.11105) prove the already better deterministic bound

$$
O\!\left(N^{1/5}\log^{16/5}N/(\log\log N)^{3/5}\right).
$$

Those are prior results, not improvements established by this publication. At 2048 input bits, the principal $N^{1/4}$ parameter is about $2^{512}$ before polynomial factors. The interval refinements change constants; no cryptographic-scale recovery or runtime prediction is reported.

The earlier repository paper [Batched Public Evaluation and the Remaining Factoring Bottlenecks](../batched-evaluation/) already develops the factorial kernel. Its benchmark numbers are not reused here. See [REFERENCES.md](REFERENCES.md) for precise attribution and the prime-distribution input to the restricted sharpness proof.

The related [Exact Recovery, Explicit Costs](../factorial-audit/) audit, published during this companion's preparation, also records the general fourth-root bound and an upper-half interval. This note provides the HILO predicate, corrected suffix comparison, odd-suffix refinement and scoped sharpness arguments with its own computational and formal records.

## Paths forward

A smaller exponent needs an evaluator or search construction whose **total** cost beats the chosen benchmark, including polynomial construction, evaluation, gcd, verification, and memory. Merely shortening these fixed suffixes further cannot preserve their universal coverage. A proposed compressed product or transcript predictor must supply an exact extraction rule and a proved cost; the current results establish neither a polynomial-time selector nor an obstruction to one.

The [polynomial-time research supplement](polynomial-targets.md) develops two exact targets: extracting the first nonzero coefficient of a compact binomial circuit, and evaluating signed binomial residues along a logarithmic halving chain. It includes all-input proofs and a separate fixed verifier. The binomial identity is classical; the supplement does not claim a polynomial-time evaluator or a new factoring exponent.
