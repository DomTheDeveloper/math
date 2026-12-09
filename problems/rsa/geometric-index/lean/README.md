# Formalization scope and status

**Dom the Developer · 9 December 2026**

This release contains mathematical proofs in [paper.pdf](../paper.pdf) and
bounded computational checks documented in [verification.md](../verification.md).
**No new Lean kernel verification is claimed.**

## Environment check

The publication work checked for `lean` and `lake` on the executable search
path and searched the available workspace and runtime locations for Lean/Lake
executables and compiled Mathlib artifacts. Existing Lean source projects were
present, but no usable compiler or compiled Mathlib installation was found.
No toolchain was installed for this release. An uncompiled proof source is not
included or presented as a checked theorem.

## Exact abstract theorem to formalize

Let \(A\) be a finite index set, \(v:A\to\mathbb N\) assign a natural-number
location, and \(w:A\to\mathbb Z\) assign an integer weight. Define

\[
F_A(n)=\sum_{a\in A}\mathbf 1_{v(a)\le n}\,w(a).
\]

The first formalization target is the additive successor identity, valid for
every \(n\ge0\):

\[
\boxed{F_A(n+1)=F_A(n)+
\sum_{a\in A}\mathbf 1_{v(a)=n+1}\,w(a).}
\]

The successor formulation avoids a natural-subtraction boundary issue at
\(N=0\). Its mathematical proof is the pointwise identity

\[
\mathbf 1_{v\le n+1}=\mathbf 1_{v\le n}+\mathbf 1_{v=n+1},
\]

followed by multiplication by the weight and summation over the finite set.
Equivalently, for positive \(N\), the difference of weighted prefixes selects
the weights whose locations equal \(N\).

## Prime-product instantiation

For a fixed positive cutoff \(N\), choose a finite set of rank pairs containing
all \((r,s)\) with \(1\le s<r\) and \(P_sP_r\le N\). A sufficient rank bound is
\(r\le\pi(\lfloor N/2\rfloor)\). Instantiate

\[
v(r,s)=P_sP_r,\qquad w(r,s)=\binom{r-1}{2}+s.
\]

The remaining formal obligations are:

1. Prove the finite rank bound includes every relevant prime pair.
2. Prove the weighted prefix agrees with the paper's \(W\) at both cutoffs.
3. Use unique prime factorization and \(s<r\) to show that the selected shell
   has exactly one pair for a product of two distinct primes, and none for an
   integer outside that domain.
4. Identify the pair's weight with its one-based triangular sawtooth index.

The paper supplies these mathematical arguments. A future Lean development
must actually instantiate and kernel-check them before claiming formal
verification of the full prime-product theorem.

## Further possible targets

The complete-column identity and the supplied equal-rank block sum are finite
binomial-sum theorems. The prime-number-theorem asymptotic and the failure of
smooth finite differencing require additional analytic formalization. None of
these targets is implied to be machine-checked by the finite Python tests.
