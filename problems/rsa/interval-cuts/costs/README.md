# Pricing a halving

Supplement to research note 07 by Dom the Developer, 16 December 2026

The original note, explorer and lab archive are unchanged. This directory adds an analysis of when it pays to stop asking threshold questions. All products in the experiments were generated for mathematical tests. The file names and timings correspond to the archived runs.

## Why 500?

Five hundred was a comparison budget chosen for study. It is close to a quarter of 2,048, the scale at which the interval-cover analysis becomes interesting. There is no general theorem selecting 500 as an optimum.

Fix a cover with C terminal cells. Let b be the time charged for one correct threshold answer and a the time to decide and decode one cell. Assume these times are constant, that only the binary answer is returned, that any cell could be correct, and that only one cell is tested at a time. With fixed setup S, the worst-case serial cost of k balanced cuts followed by local testing is

    R(k) = ceil(C / 2^k)
    T(k) = S + k b + a R(k)
    T(k+1) − T(k) = b − a floor(R(k) / 2).

The difference is nondecreasing. Stop at the first k where b is at least a times the number of cells the next cut would save. Exact ties can justify further cuts. This rule concerns worst-case budget. Expected cost requires a distribution and a testing order.

In fact, under this idealized model, no adaptive mixture of single-cell tests and threshold questions has lower worst-case cost. Let H(C) be the minimum of T(k) without setup. H is nondecreasing and H(1)=a because the final cell must be decoded. A threshold question can leave at least ceil(C/2) cells, and a negative single-cell test can leave C−1. Since H(C) is at most b+H(ceil(C/2)) and at most a+H(C−1), induction lower bounds either first move by H(C). The second inequality follows by using the minimizing k for C−1 and adding at most one cell. Balanced cuts followed by testing attain the bound.

This argument concerns the abstract decision model. The real comparator can expose a divisor by gcd or return a reusable block index. Its query costs need not be constant. For a fixed sequence of nonuniform costs, compare all prefix costs plus the expected or worst-case finish. A one-step stopping rule can miss a better later point. The measurements from different dimensions also include different arithmetic costs. Repeated-case medians are descriptive, not timing guarantees.

## Interpreting the measurements

- Tail_costs.csv compares recorded suffix durations on the same 48 input identifiers in separate runs. The suffix sums the individual factor-index cut timers after the hybrid stopping point. It omits controller updates. The local measurement omits the independent replay of the short-vector certificate. This is a comparison of recorded work, not a randomized paired speedup trial.
- Thresholds.csv uses the first row of the original 2,048-bit cover. The exact integer count determines all ceilings. This design has dimension 513. Its local price has not been measured.
- Local_*.csv covers known-answer local intervals on the 82 synthetic products, including 66 pairings of twelve primes and 16 independent products. Degrees 2, 4, 6 and 8 used all 82. Degrees 10 and 12 used the final 16 independent products. The common 16 supply the comparison panel for the calculator. All timings include matrix construction, LLL reduction and exact root checks. No time is charged for generating the correct comparison answers. The scoring routine supplies them using the known smaller prime. The test harness also checks the recovered value. This experiment does not recover a control from its product alone.
- Each lower-degree cover uses the sufficient bound on page 4 with the same 32 subbands and downward exponent rounding as page 6. The constant 0.31t on page 6 applies only to t≥512. For smaller degrees the script uses the exact constant rounded strictly downward to a multiple of 2^−20. With T=t(t+1)/2 its power 2T is 2^T times the square of the product of j! for j=1 through t, divided by (t+1)^(t+1). This supplies an integer-only comparison. The displayed number of questions is an upper budget to narrow to one cell, with no assumption about the prime ratio. The ceilings use the entire cover before clipping to the actual square root.
- The calculator prices every cell at the measured median of a containing interval, a hypothetical common price. Empty intervals and intervals in other bands can cost more or less. In the dimension-513 example the time ratio is an input assumption. No operational 2,048-bit question times have been obtained.

## A special case that fits comfortably inside an hour

Close_case.json is a deliberately easy 2,048-bit example generated separately. Its two 1,024-bit primes differ by exactly 2^512. The test takes the first square above N, checks whether the difference is square, and stops. Close_times.csv contains 101 repeat timings on the same product, excluding generation and primality checks. None of the 82 other products passed this specific one-square test.

For each claimed prime u the short certificate gives a base a with a^((u−1)/2) equal to −1 modulo u. Every prime divisor r of u is odd. The order of a modulo r divides u−1 but does not divide (u−1)/2. Consequently 2^512 divides r−1. Since u is smaller than 2^1024, this proves primality.

## Reproduction

Use a separate copy of the lab to regenerate tables. Running the following from the costs directory uses Python 3.12, python-flint 0.9.0 and gmpy2 2.3.2.

```sh
python3 -B close_case.py
python3 -B -c "from panel import run; run([2,4,6,8],None,True); run([10,12],{'C'+str(i) for i in range(67,83)},True)"
python3 -B balance.py
```

The standard-library verification command is `python3 -B verify_costs.py`. It checks the archived timing arithmetic and the intentionally easy example. It does not repeat the timed reductions. Run the original parent verifier separately to recheck the original note.
