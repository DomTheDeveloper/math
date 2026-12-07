# Audit: universal selection by a smooth global minimum

**Dom the Developer — December 6, 2026**

**Verdict: the proposed construction is correct.** Completing the square
strengthens its value bound from \(1/(2N)\) to \(1/(16N^3)\).
This is a fixed-accuracy global-optimization characterization of the least
divisor. Its global-optimization running time remains unproved.

## Theorem

For an integer \(N\ge2\), let
\[
d_*(N)=\min\{d\in\mathbb Z:2\le d\le N,\ d\mid N\}.
\]
Define, using only \(N\),
\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t),
\qquad
F_N(t)=t+N^3E_N(t),\qquad 2\le t\le N,
\]
and
\[
M_N=\min_{2\le t\le N}F_N(t).
\]
The function is continuous on a nonempty compact interval, so the minimum
exists. Then
\[
\boxed{d_*(N)-\frac1{16N^3}\le M_N\le d_*(N).}
\]
Every global minimizer \(t_*\) also satisfies
\[
\boxed{d_*(N)-\frac1{4N^3}\le t_*\le d_*(N).}
\]
In particular,
\[
d_*(N)=\left\lfloor M_N+\frac12\right\rfloor.
\]

## Proof

Write \(d=d_*(N)\) and let \(t_*\) attain the minimum. Since both \(d\)
and \(N/d\) are integers, \(E_N(d)=0\). Therefore
\[
F_N(t_*)=M_N\le F_N(d)=d\le N,
\]
and, as \(t_*\ge2\),
\[
E_N(t_*)\le\frac{N-t_*}{N^3}<\frac1{N^2}.
\]

Choose nearest integers \(a\) to \(t_*\) and \(b\) to \(N/t_*\), and set
\[
r=|t_*-a|,\qquad s=|N/t_*-b|.
\]
Here \(a\in\{2,\ldots,N\}\), \(r,s\le1/2\), and \(N/t_*\le N/2\).
If \(ab\ne N\), then
\[
1\le|N-ab|
\le\frac{N}{t_*}r+as
\le N(r+s).
\]
Thus \(r^2+s^2\ge1/(2N^2)\). Because
\(\sin(\pi u)\ge2u\) on \(0\le u\le1/2\), periodicity gives
\[
E_N(t_*)\ge4(r^2+s^2)\ge2/N^2,
\]
contradicting the preceding upper bound. Hence \(ab=N\), so \(a\) is a
divisor and \(a\ge d\).

Put \(\delta=t_*-a\). The first sine term alone supplies
\(E_N(t_*)\ge4\delta^2\). Therefore
\[
\begin{aligned}
M_N
&\ge a+\delta+4N^3\delta^2\\
&=a-\frac1{16N^3}
 +4N^3\left(\delta+\frac1{8N^3}\right)^2\\
&\ge d-\frac1{16N^3}.
\end{aligned}
\]
This proves the value bound.

If \(a>d\), integrality implies \(a\ge d+1\), so the same inequality would
give \(M_N\ge d+1-1/(16N^3)>d\), a contradiction. Thus \(a=d\).
Combining \(M_N\le d\) with the first line above gives
\[
\delta+4N^3\delta^2\le0,
\]
which is equivalent to \(-1/(4N^3)\le\delta\le0\). This proves the
minimizer-location bound.

The argument includes \(N=2\). In that case the interval is a singleton and
\(M_2=F_2(2)=2\).

## Fixed absolute accuracy is sufficient

Suppose a certified approximation satisfies
\[
|\widehat M_N-M_N|\le\frac14.
\]
Then
\[
|\widehat M_N-d_*(N)|
\le\frac14+\frac1{16N^3}
\le\frac{33}{128}<\frac12.
\]
Thus nearest-integer rounding of \(\widehat M_N\) returns the least divisor
for every \(N\ge2\).

Conversely, knowing \(d_*(N)\) immediately provides a better-than-\(1/4\)
approximation to \(M_N\): simply return \(d_*(N)\). Therefore, for this
explicit function family, computing the least divisor and approximating the
global minimum value to absolute error \(1/4\) reduce to each other with
elementary arithmetic and rounding. Repeated removal of the least divisor
gives full prime factorization in at most O(log N) such calls.

This is an equivalence of the computational tasks. It does not establish a
fast algorithm for the global-minimum task.

## Local minimization does not certify the global answer

The derivative is
\[
F_N'(t)=1+\pi N^3\left[
\sin(2\pi t)-\frac{N}{t^2}\sin(2\pi N/t)
\right].
\]
At every integer divisor \(d\), the sine terms vanish, so \(F_N'(d)=1\).
An interior divisor is therefore not itself a stationary point of the tilted
objective; the global minimum can lie slightly to its left, as the theorem
quantifies.

There is a particularly simple false local solution. For every odd \(N\ge3\),
\[
F_N(2)=N^3+2,\qquad F_N'(2)=1.
\]
Continuity of the derivative makes \(t=2\) a strict constrained local minimum:
the function initially increases to its right. Nevertheless,
\[
F_N(N)=N<N^3+2,
\]
so this local minimum is not global. Consequently a local descent method,
or a report of a stationary or boundary minimum, cannot replace the required
global certificate.

## Scope

The objective works for primes, prime powers, and arbitrary composites.
For a prime, the least divisor is \(N\); for a composite, it is a prime
proper divisor. Its coefficients and domain use only \(N\), and its formula
has a short description.

The unresolved obligation is to obtain the certified global minimum value
within \(1/4\) in time polynomial in the bit length of \(N\). Nonconvexity
and the displayed false local minimum explain why an ordinary local solver
does not establish that obligation; they are not a proof that every possible
global method must be slow.

This is a paper-level audit. No Lean source, published artifact, or existing
theorem count was modified.
