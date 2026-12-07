## 12. A bounded implementation for 2048-bit inputs

The [executable companion](../../code/factor-recovery/implementation/) implements the constructions with Python integers and an explicit work budget. It accepts any integer \(N\ge2\), including every 2048-bit integer, without assuming that the input is a semiprime. The default window width is \(w=b^2\), the multiplication budget is \(M=4,194,305\), and the largest expanded dyadic index is \(K=20,000\). Exact integer square roots, gcds, binomial coefficients, and modular inverses use the standard library [7, 8]. The recorded run used Python 3.12.16; the source requires Python 3.10 or later.

The top-level procedure handles even inputs and perfect squares, then evaluates the terminal window. If the window yields no proper divisor, it evaluates the affordable dyadic terms and their odd corrections. Every successful result is checked against
\[
1<q\le p<N,\qquad pq=N.
\]
These are verified integer factors. Their primality is not inferred from multiplication or the input's length. The status \(\texttt{UNRESOLVED}\) reports the outcome of the specified bounded evaluations. Only the directly recognized inputs 2 and 3 receive the status \(\texttt{PRIME}\).

### The scanned product and its budget

Define the requested lower endpoint and number of terms by
\[
L=\max(2,B-w),\qquad H=\max(0,B-L+1).
\]
The program visits the integers downward from \(B\). After \(t\) multiplications, where \(0\le t\le\min(H,M)\), its exact mathematical product is
\[
P_t=\prod_{i=0}^{t-1}(B-i),\qquad P_0=1.
\]
The accumulator satisfies
\[
R_0=1,\qquad R_{t+1}=R_t(B-t)\bmod N,
\qquad R_t=P_t\bmod N.
\]
The last equality follows by induction using compatibility of multiplication with reduction modulo \(N\). Consequently, every checkpoint gcd is exactly \(\gcd(N,P_t)\). The implementation never substitutes a nearby integer or a residue taken modulo an unrelated modulus.

Gcd checkpoints occur every 1,024 terms and at the final allowed term. A proper gcd can end the scan early. The report then records the actual interval \([B-t+1,B]\), not the unvisited requested interval. Its completeness flag means \(t=H\). Without a divisor, a complete scan reports \(\texttt{WINDOW\_EXHAUSTED}\); an incomplete scan reports \(\texttt{BUDGET\_EXHAUSTED}\). A zero budget evaluates the empty product and records no scanned endpoints. For a full 2048-bit quadratic window, \(H=2048^2+1=4,194,305=M\).

An arbitrary composite can produce a checkpoint gcd equal to \(N\). The program then checks the individual terms of the newly added batch. This refinement always contains a proper divisor: let the preceding checkpoint be \(s\), with \(\gcd(N,P_s)=1\), and suppose \(\gcd(N,P_t)=N\). Any prime divisor \(r\) of \(N\) divides the intervening batch product but not \(P_s\), so it divides some batch term \(j\). All scanned terms satisfy \(2\le j\le B<N\). Therefore
\[
1<r\le\gcd(N,j)\le j<N.
\]
At most one batch of additional individual gcds is needed before stopping. This argument establishes a proper integer split without assuming two prime factors. In the semiprime cases analyzed earlier, the window gcd is already confined to \(\{1,q\}\).

### Affordable selectors and compressed residue relations

The implementation expands \(A(n_j)\) only when \(n_j\le K\). For each larger odd index, the gcd of its explicit multiplier \(n_j\) with \(N\) can still be checked cheaply; the binomial part remains unevaluated. The reported product gcd includes only fully evaluated \(A(n_j)\) terms. A completeness flag and a count of skipped terms prevent this partial product from being identified with the full dyadic selector.

For a 2048-bit input, \(B\) has 1,024 bits, so the sequence with \(n_j>1\) has exactly 1,023 indices. Logarithmically many indices do not make the first binomial affordable. The cap \(K\) bounds an integer index, not its bit length. Setting it to zero disables all binomial expansions while retaining the explicit odd-multiplier checks.

The modular interface separately supplies the compact relation \(v=Nu^{-1}\bmod r^k\) and the next-digit lifts for bases 2 and 5, subject to \(r\nmid N\). It describes the relation and a small sample rather than enumerating all candidates. These functions faithfully express the modular construction; they do not provide the missing rule selecting the actual bounded integer factors.

![Selector evaluation coverage for the certified 2048-bit semiprime control described below. The full chain contains 1,023 nontrivial indices: 1,010 binomial terms remain symbolic and 13 are evaluated under the index cap of 20,000. The detail panel shows the transition at the cap. This is evaluation coverage, not a factoring success rate.](figures/2048-selector-budget.pdf){width=98%}

### An exact gap boundary at 2048 bits

Write \(G_w(N)=\gcd(N,\prod_{j=\max(2,B-w)}^B j)\) for the complete terminal-window gcd.

The window theorem gives a sharp numerical boundary on the balanced prime domain. Suppose \(q<p\) are 1024-bit primes and \(N=pq\) has 2048 bits. With \(w=2048^2\), the complete quadratic window satisfies
\[
\boxed{G_w(N)=q\quad\Longleftrightarrow\quad p-q\le8,388,610.}
\]
Since both primes are odd, the complementary condition is \(p-q\ge8,388,612\), under which \(G_w(N)=1\).

For the proof, equal factor lengths imply \(q\le B<2q\), so the only possible multiple of \(q\) in the window is \(q\) itself. Hence
\[
G_w(N)=q
\iff B\le q+w
\iff pq<(q+w+1)^2.
\]
Writing \(\Delta=p-q\) gives
\[
\Delta<2w+2+\frac{(w+1)^2}{q}.
\]
Here \(q\ge2^{1023}\) and \(w=2^{22}\), so the last fraction lies strictly between zero and one. Since \(\Delta\) is an integer, the inequality is equivalent to \(\Delta\le2w+2=8,388,610\). More generally the same integer cutoff holds whenever \(q\le B<2q\) and \((w+1)^2<q\). This classifies the terminal product; it does not classify the success of every stage of the program or of every factoring algorithm.

### Two distinct 2048-bit controls

The successful arithmetic control uses
\[
q_0=3\cdot2^{1022}+1,\qquad p_0=q_0+2,
\qquad N_0=q_0p_0.
\]
This product has 2048 bits. Because \(N_0=q_0^2+2q_0=(q_0+1)^2-1\), its integer square root is exactly \(q_0\). A width-zero window therefore contains one term and returns the exact split. This tests large-integer arithmetic and the extraction contract. It is not a prime-pair control: \(p_0=3(2^{1022}+1)\) is composite. A separate 2048-bit prime-square control tests the initial square-root branch.

The unsuccessful semiprime control has
\[
q_1=787423\cdot2^{1004}+1,\qquad
p_1=789223\cdot2^{1004}+1,
\qquad N_1=q_1p_1.
\]
Both factors are certified primes with 1,024 bits, and their product has 2,048 bits. For each \(r=k2^{1004}+1\), the verifier checks that \(k\) is odd, \(k<2^{1004}\), and
\[
3^{(r-1)/2}\equiv-1\pmod r.
\]
For completeness, this Proth certificate has an elementary proof. If a prime \(s\) divides \(r\), the order of 3 modulo \(s\) divides \(k2^{1004}\), but not \(k2^{1003}\). Since \(k\) is odd, the order is divisible by \(2^{1004}\). Thus \(s\equiv1\pmod{2^{1004}}\) and \(s\ge2^{1004}+1>\sqrt r\). A composite integer has a prime divisor at most its square root, which is a contradiction.

The factors satisfy \(p_1<2q_1\) and have gap \(1800\cdot2^{1004}\). The preceding exact cutoff therefore proves that the full quadratic window misses. The direct calculation confirms a window gcd of 1. It then evaluates 13 affordable dyadic terms, leaves 1,010 large terms symbolic, and returns \(\texttt{UNRESOLVED}\). The balanced-selector theorem nevertheless guarantees that the unevaluated first term has gcd \(q_1\). This makes the gap between a correct expression and its available evaluator concrete.

Known factors appear only in input construction, prime certificates, and result verification. The solver receives \(N\) and its declared resource settings, never the generating factors. These deliberately constructed controls are not samples from a random-key distribution.

### Regression record, timings, and reproduction

The implementation's separate regression suite has **20 passing tests**. It checks the dyadic recovery identity and terminal criterion on **1,124 semiprimes through 4,096**, including prime squares, and tests residue lifts, odd corrections, gcd saturation, truncated budgets, exact parsing, and JSON integer preservation. These tests complement the larger identity audit of Section 9; the two counts refer to different suites.

| Case | Binomial setting | Result | Window terms |
|---|---|---|---:|
| \(437=19\cdot23\) | Default | Verified split | 19 |
| \(657263=409\cdot1607\) | Disabled | Unresolved | 401 |
| The same 20-bit input | Default | Verified split by a dyadic selector | 401 |
| \(N_0\), width zero | Default | Verified integer split | 1 |
| \(q_1^2\) | Default | Verified equal factors | 0 |
| \(N_1\), full window | Default | Unresolved | 4,194,305 |

The [recorded implementation run](../../artifacts/factor-recovery/implementation/recorded-run.json) preserves the original observation: the full \(N_1\) attempt took **22.4059 seconds**, comprising approximately 22.3978 seconds in the window routine and 0.00725 seconds in the dyadic routine. It used 4,097 checkpoint gcds. A [separate publication replay](../../artifacts/factor-recovery/implementation/replay.json) checks **335 deterministic fields across six cases**, with all comparisons passing, and repeats the 20-test suite. Its full semiprime attempt took **22.5931 seconds**. The source is unchanged. These are individual measurements on the recorded environments, not a wall-clock guarantee or a random-input success estimate. The two records preserve exact agreement without replacing one timing with the other.

The cost report separates setup, online evaluation, and verification. Persistent build time and index size are zero. Peak memory was not measured and is explicitly null. Timers cover the solver, including any enabled progress callbacks, but exclude input reading, post-solve residue summaries, JSON formatting, and final output. Certificate construction and checking in the example harness precede the solver call and are outside its timing. No preprocessing benefit is amortized away.

From the implementation directory, the full example and test runs are:

```text
python run_examples.py --full --output new-results.json
python -m unittest -v test_factor_recovery.py
```

The [implementation guide](../../code/factor-recovery/implementation/README.md) documents input files, strict bit-length checking, budgets, exit codes, and JSON fields. Large integers exceeding \(2^{53}-1\) are serialized as decimal strings; the Python API retains integers.

The [formal scope](../../lean/projects/factor-recovery/README.md) distinguishes the existing selector theorems from the implementation arithmetic contracts and points to their compiler receipts. The implementation module adds **18 theorems and one definition** to the original 36 theorems and three definitions, giving **54 theorems and four definitions** at the implementation release. It proves streamed modular-product and gcd identities, reversal invariance, prefix-budget and completion bounds, proper-divisor extraction, existence of a proper probe in a saturated batch, the near-square width-zero result, and the generic and 2048-bit gap cutoffs. Both modules compile under Lean 4.19.0 with warnings treated as errors; the declaration inventory identifies the separate axiom audits. Section 13 adds twelve evaluator-limitation theorems, bringing the current companion to 66 theorems and four definitions.

These are arithmetic contracts. They do not verify Python's interpreter, parser, library implementation, or complete execution trace, and no bit-time bound is claimed to have been formalized. The paper, exact regression tests, and Lean declarations make complementary claims; none supplies the unresolved efficient evaluator of the large binomial gcd.
