# Follow-up: necessary scales and a smaller sufficient penalty

**Dom the Developer — follow-up investigation, December 6, 2026**

These are paper-level derivations after publication of the expanded
*Locating the Sawtooth: Universal Selectors from N*. They have no Lean
formalization or claimed novelty over all prior literature. They concern
specific representations, not lower bounds for integer factorization.

Let N >= 2 be an integer, n its bit length, and d*(N) its least divisor
at least 2. Write

E_N(t) = sin²(pi t) + sin²(pi N/t),
J_(N,beta)(B) = integral from 3/2 to B+1/2 of exp(-beta E_N(t)) dt,
F_(N,lambda)(t) = t + lambda E_N(t).

The published energy, recovery theorem, and integral gap are at:
https://domthedeveloper.com/math/problems/rsa/papers/universal-selectors/

## 1. An explicit near miss for every odd N >= 7

Set b=(N-1)/2 and t0=N/b=2N/(N-1). Then b is an integer,
t0>2, and

E_N(t0) = sin²(2 pi/(N-1)) <= 4 pi²/(N-1)².

This is not a divisor zero: t0 lies strictly between 2 and 3. It is a
point with small positive energy even though the integer prefix [2,2]
contains no divisor of odd N. No factorization is used to define t0.

For |h| <= 1/N², put t=t0+h. For all N>=7 this whole interval lies
inside [3/2,5/2]. Moreover,

|t-2| <= 2/(N-1)+1/N² <= 3/N,
|N/t-b| = b|h|/|t0+h| < 1/(4N),

because t0-1/N²>2 and b<N/2. Using |sin x|<=|x| gives

E_N(t) <= (9+1/16) pi²/N² < 10 pi²/N².

The elementary first inequality reduces to N²-4N+1>=0, which holds
for N>=7. The containment follows from
2/(N-1)+1/N² <= 1/3+1/49 < 1/2.

## 2. The original no-divisor gap requires beta = Omega(N² log N)

**Proposition.** For every odd N>=7 and beta>=0,

J_(N,beta)(2) >= (2/N²) exp(-10 pi² beta/N²).

**Proof.** Integrate the lower bound for the nonnegative kernel over
[t0-1/N²,t0+1/N²], which has length 2/N² and lies in the prefix domain.

Consequently, if the original no-divisor guarantee
J_(N,beta)(2)<=N^(-7) is retained, then necessarily

beta >= [N²/(10 pi²)] [5 ln N + ln 2].

Thus replacing beta=4N²n by a polynomial in n cannot preserve this
specific no-divisor bound for all odd inputs. The sufficient published
scale and this necessary scale agree up to constants in N and log N.

**Limits of the statement.** It does not imply that evaluating an
exponential with a large beta takes beta operations: beta itself has
only O(n) bits. It does not rule out a compressed evaluator, a changed
threshold/kernel, analytic background subtraction, or an arithmetic
shortcut. In particular, parity already answers this one prefix; the
example is a constraint on the uniform integral formula, not a hard
factoring instance or a general query lower bound.

## 3. Necessary size of a linear penalty for least-divisor decoding

Let M_(N,lambda)=min_(2<=t<=N) F_(N,lambda)(t), with lambda>=0.
For an odd N>=7 and fixed eta>=0, suppose

M_(N,lambda) >= d*(N)-eta.

Since M_(N,lambda)<=F_(N,lambda)(t0), the preceding exact near miss
implies, whenever the numerator is positive,

lambda >= [(d*(N)-eta-t0)(N-1)²]/(4 pi²).

For prime N, d*(N)=N, so any fixed-accuracy all-input construction of
this specific form needs lambda=Omega(N³) along the prime inputs.
For odd inputs satisfying d*(N)>=c sqrt(N), with fixed c>0, the
same argument gives lambda=Omega(N^(5/2)).

These are necessary parameter scales, not algorithmic running-time
lower bounds. If primes are handled separately, the prime-family
statement no longer forces a cubic penalty on the remaining branch.

## 4. A useful positive result: charge a known upper bound on d*

**Proposition.** Suppose 2<=d*(N)<=U<=N and choose
lambda=N² U. Then

d*(N)-1/(16 lambda) <= M_(N,lambda) <= d*(N).

Every global minimizer t* satisfies

d*(N)-1/(4 lambda) <= t* <= d*(N).

In particular, certified absolute error at most 1/4 in the minimum
value still decodes d*(N) by rounding.

**Proof.** A global minimizer exists on the compact interval. Since
F(d*)=d*<=U and t*>0,

E_N(t*) <= (U-t*)/lambda < U/lambda = 1/N².

Let a,b be nearest integers to t*,N/t*, and let
r=|t*-a|, s=|N/t*-b|. We have 2<=a<=N and N/t*<=N.
If ab!=N, integrality and the product identity give

1 <= |N-ab| <= (N/t*)r + a s <= N(r+s).

Hence r²+s²>=1/(2N²), while sin²(pi x)>=4 dist(x,Z)²
would force E_N(t*)>=2/N², a contradiction. Thus a is a divisor.
Writing delta=t*-a yields

M >= a + delta + 4 lambda delta²
  = a - 1/(16 lambda) + 4 lambda(delta+1/(8 lambda))²
  >= d* - 1/(16 lambda).

Because lambda>=8 and M<=d*, a>=d*+1 is impossible, so a=d*.
The inequality delta+4 lambda delta²<=0 gives the minimizer bound.
The case N=2 is also immediate from its singleton domain. Finally,
1/4+1/(16 lambda)<1/2 proves rounding.

**Composite-input consequence.** If N is known composite, the elementary
bound d*(N)<=sqrt(N) permits U=ceil(sqrt(N)), computable from N alone.
The sufficient penalty drops from N³ to N² ceil(sqrt(N))=Theta(N^(5/2)).
Primality handling, if used, must be charged as a separate stage.

This is a parameter improvement and a new valid conditional selector;
it is not a polynomial-time optimizer. The lower bound in Section 3
shows that the order N^(5/2) cannot be reduced merely by choosing a
smaller linear penalty on families with least divisor comparable to
sqrt(N), while retaining the same energy and value-decoding guarantee.

## 5. The remaining runtime obligation

All these formulas have succinct descriptions and O(n)-bit parameters.
Neither that fact nor a large numerical value of a parameter settles
algorithmic complexity. A polynomial-time result requires a uniform
global evaluator whose total work, error propagation, setup, and
certificate construction are polynomial in n. The existing fixed mesh
is exponential; these propositions neither turn it polynomial nor
prove every other evaluator must be exponential.
