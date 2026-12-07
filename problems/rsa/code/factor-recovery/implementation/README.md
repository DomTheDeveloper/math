# Factor recovery framework

**By Dom the Developer**

This Python program expresses the attached modular, dyadic-binomial, and terminal-product constructions using exact integer arithmetic. It accepts every integer `N >= 2`, including every 2048-bit integer, and returns either a verified integer factor pair or an explicit unresolved result. It does not guarantee efficient factorization of every 2048-bit input, prove cryptographic security, or claim global optimality.

## Run it

Python 3.10 or later is required. No third-party packages are needed. Run these commands from the directory containing `factor_recovery.py`:

```bash
python factor_recovery.py 437
python factor_recovery.py 0x1b5 --json
python factor_recovery.py --file N.txt --require-bits 2048 --json
python factor_recovery.py - --require-bits 2048 --json < N.txt
```

Provide exactly one positional input or `--file`. A file or standard input must contain one integer, not a list. Decimal, hexadecimal (`0x`), binary (`0b`), and octal (`0o`) forms are supported; whitespace and underscores are ignored. `--require-bits 2048` checks the integer's bit length. It does not assert anything about its factors.

A shorter exploratory run is:

```bash
python factor_recovery.py --file N.txt --max-terms 10000 --exact-limit 0 --json
```

This reduces the work budget and may leave the requested window incomplete. `--quiet` suppresses progress messages on standard error. `--json` leaves standard output suitable for a JSON parser.

## What the program computes

Let

\[
b=\operatorname{bitlength}(N),\qquad B=\lfloor\sqrt N\rfloor.
\]

The solver handles even inputs and perfect squares directly, then evaluates the terminal window. If that finds no divisor, it checks affordable dyadic selectors and their odd corrections. Every returned split satisfies

\[
1<q\le p<N,\qquad pq=N.
\]

The names `p` and `q` denote ordered integer factors in program output. Their primality is not tested.

### Terminal window

For a width \(w\), the requested product is

\[
R=\prod_{j=\max(2,B-w)}^B j\pmod N.
\]

The default is \(w=b^2\). `--exponent c` chooses \(b^c\), and `--width w` overrides that formula. The default `--max-terms` is **4,194,305**, covering the complete quadratic window for every 2048-bit input. Values are visited downward from \(B\), with gcd checkpoints every 1,024 terms by default.

For a semiprime \(N=pq\) with primes \(q\le p\), completing the window gives the exact criterion

\[
\gcd(N,R)=q\quad\Longleftrightarrow\quad B\bmod q\le w.
\]

Otherwise its gcd is 1. This includes prime squares. Sufficient success promises include \(p-q\le2w\), \(q\le w+1\), and \(k^2q\le p\le k^2q+2kw\) for an integer \(k\ge1\). These are conditional guarantees, not assumptions inferred from the input's length.

For arbitrary composites a checkpoint gcd can equal \(N\). The program then checks individual terms in that batch to isolate a proper divisor. On early success, the reported residue and gcd describe only the scanned interval. A truncated scan cannot claim the full-window guarantee.

For fixed \(c\), a completed width-\(b^c\) window uses at most \(b^c+1\) modular multiplications and polynomial bit work. Its success is restricted to the stated families.

### Dyadic selectors

Define

\[
A(n)=\frac{n!}{(\lfloor n/2\rfloor!)^2}
=\begin{cases}
\binom n{n/2},&n\text{ even},\\
n\binom{n-1}{(n-1)/2},&n\text{ odd}.
\end{cases}
\]

For \(n_j=\lfloor B/2^j\rfloor>1\),

\[
B!=\prod_j A(n_j)^{2^j}.
\]

If \(N=pq\) is a semiprime, then

\[
q=\gcd\left(N,\prod_j A(n_j)\right).
\]

If additionally \(p<4q\), the first term alone suffices: \(\gcd(N,A(B))=q\). For a general composite, removing the exponents can change the gcd's prime-power multiplicities.

There are 1,023 nontrivial dyadic indices for a 2048-bit input, but the first binomial has an enormous index. The default **`--exact-limit 20000`** expands only selectors with \(n\le20,000\); larger terms remain symbolic. This is an index cap, not a bit-length cap. `--exact-limit 0` skips all binomial expansions while retaining cheap gcd checks for the odd multiplier \(n_j\).

The exact factor-containing identity is established. An efficient evaluator for its large binomial gcd is the unresolved step. A short expression does not make its evaluation cheap.

The [evaluation-limits proofs](../../../lean/projects/factor-recovery/EvaluationLimits.lean)
show that every later balanced dyadic selector is coprime to the input. They
also cover all bounded window batches and odd corrections under explicit size
and separation conditions. The default program therefore returns unresolved
on every 2048-bit prime pair satisfying the stated NIST conditions; increasing
tail coverage alone cannot supply the missing first-selector evaluation.

### Modular residue relations

`residue_pair(N, u, k, base)` computes

\[
v=Nu^{-1}\bmod \text{base}^k.
\]

`lift_pair(N, u, v, k, base)` produces all children of one valid pair at the next precision. Bases 2 and 5 are supported, requiring coprimality with \(N\). There are exactly \((\text{base}-1)\text{base}^{k-1}\) ordered pairs, with two or five children per pair. These are modular solutions, not recovered integer factors. The program describes the relation compactly and samples it; it never expands the full growing tree.

```python
from factor_recovery import solve, lift_pair, terminal_window

result = solve(437)
assert result["verified"] and result["p"] * result["q"] == 437

children = lift_pair(77, 1, 2, 1, base=5)
miss = terminal_window(657263, 400)
assert miss["complete"] and miss["product_gcd"] == 1
```

## Results, budgets, and costs

The top-level status is `FACTORED`, `UNRESOLVED`, or `PRIME`. `PRIME` is used only for the directly recognized inputs 2 and 3. An unresolved result is neither a primality certificate nor evidence of security.

JSON includes the input, bit length, square-root bound, factors, multiplication verification, method, plan, optional window and dyadic reports, residue summaries, and costs. Important window fields are actual `low`/`high`, requested endpoints, `terms`, `required_terms`, and `complete`. Window status is `FACTOR_FOUND`, `WINDOW_EXHAUSTED`, or `BUDGET_EXHAUSTED`. Dyadic `product_gcd` covers only fully evaluated selectors; inspect `complete` and `skipped` before interpreting it.

Integers larger than \(2^{53}-1\) are decimal strings in JSON, preserving precision for consumers. Python API results retain native integers.

Exit codes are **0** for a verified split or the recognized small primes, **1** for unresolved, **2** for invalid input or arguments, and **130** for interruption.

Cost fields record `T_build_seconds`, `T_setup_seconds`, `T_online_seconds`, `T_verify_seconds`, `T_total_seconds`, `S_index_bytes`, `S_peak_bytes`, and the actual window multiplication count. There is no precomputed index: build time and index size are zero. Peak memory is unmeasured and reported as `null`. Timers cover `solve()`, excluding input reading, post-solve residue summaries, JSON formatting, and final output; enabled progress callbacks run inside the timed solver. No amortized speedup is claimed.

## Verification and reproducible examples

Run the regression suite and examples with:

```bash
python -m unittest -v test_factor_recovery.py
python run_examples.py --output examples.json
python run_examples.py --full --output full_examples.json
python factor_recovery.py --file example_2048.txt --require-bits 2048
python factor_recovery.py --file example_close_2048.txt --require-bits 2048 --width 0
```

All **20 tests passed**, including checks on **1,124 semiprimes through 4,096**,
prime squares, saturated gcds, budget truncation, residue lifts, and exact input
parsing. The recorded full example run produced:

| Input | Setting | Result | Window multiplications |
| --- | --- | --- | ---: |
| 437 = 19 x 23 | Defaults | Verified split | 19 |
| 657263 = 409 x 1607 | Binomial expansion disabled | Unresolved | 401 |
| 657263 = 409 x 1607 | Defaults | Verified split through exact dyadic selectors | 401 |
| Constructed 2048-bit close integer factors | Width 0 | Verified split; primality not claimed | 1 |
| Constructed 2048-bit prime square | Defaults | Verified equal factors | 0 |
| Constructed 2048-bit semiprime | Full quadratic window | Unresolved; window gcd 1 | 4,194,305 |

The last run took **22.4059 seconds** in the recorded environment. It then
evaluated 13 small dyadic selectors and left 1,010 large selectors symbolic.
This is one timing observation, not a wall-clock promise or a success-rate
estimate. See the [recorded results](../../../artifacts/factor-recovery/implementation/recorded-run.json) and [original regression log](../../../artifacts/factor-recovery/implementation/recorded-tests.log). The [publication replay](../../../artifacts/factor-recovery/implementation/replay.json) separately records fresh timings and exact comparison with the preserved observations.

The semiprime fixture has independently certified factors
`q = (787423 << 1004) + 1` and `p = (789223 << 1004) + 1`.
For each number `r = k*2**1004 + 1`, the code checks that `k` is odd,
`k < 2**1004`, and `pow(3, (r-1)//2, r) == r-1` (Proth's criterion).
To see why this certifies primality, every prime divisor `s` of `r` must give
the order of 3 modulo `s` a factor `2**1004`; hence `s >= 2**1004+1 > sqrt(r)`.
A composite integer must have a prime divisor at most its square root, so `r`
is prime. The fixture's known factors are used only for verification: the
solver receives their product alone. Success on constructed examples does not
establish success on arbitrary semiprimes.

Python's official documentation describes the exact integer operations used:
[integer square roots and binomial coefficients](https://docs.python.org/3.10/library/math.html)
and [modular exponentiation and inverses](https://docs.python.org/3.10/library/functions.html#pow).

## Paths forward

The main open obligation is a proved efficient evaluator for the large binomial gcd. Other candidates need coverage proofs for their selected intervals or a polynomial-work rule selecting actual integer factors from the compact residue relation. Evaluate each proposal with explicit assumptions, verified splits, counterexamples, and complete computational costs.

## Publication replay

From this directory, run `python verify_publication.py` to check the preserved source hashes, both prime certificates, all 20 tests, and every deterministic field of the six recorded examples. The original full run took 22.4059 seconds; the publication replay took 22.5931 seconds. These are separate observations of unchanged code.
