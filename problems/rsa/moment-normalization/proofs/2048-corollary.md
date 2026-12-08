# A 2048-bit accuracy corollary for the hyperbola moment

**Dom the Developer — December 8, 2026**

**Status:** A mathematical specialization of the published uniform theorem.
The resulting accuracy statements are proved for the stated input family.
Efficient numerical evaluation and 2048-bit factor recovery are not established.
No 2048-bit modulus was constructed, tested, integrated, or factored in this audit.

## 1. Assumptions and automatic balance

Let \(N=pq\) have bit length **2048**, where \(p>q\) are distinct primes of
bit length **1024 each**. Then

\[
2^{1023}\le q<p<2^{1024}=2\cdot2^{1023}\le2q.
\]

In particular, \(p<2q\). Both primes exceed two and are odd. Thus all the
hypotheses of the published uniform normalizer and first-moment theorems hold.

The two bit-length assumptions have different roles. Equal 1024-bit prime
lengths imply the balance inequality. The separate 2048-bit condition on the
product sets \(b=2048\). The prime bit-length bounds alone give only
\(2^{2046}\le N<2^{2048}\), so the latter condition is stated explicitly.
Nor does a 2048-bit
product alone guarantee equal prime lengths or balance. This corollary concerns
the explicit balanced two-prime family, rather than every object described
informally as an RSA-2048 modulus.

## 2. Exact normalizer specialization

Use the definitions in *Universal Normalization of Hyperbola Moments*:

\[
r=\sqrt N,\quad c=3/\sqrt2,\quad I=[r/\sqrt2,r],
\]

\[
E(x)=\sin^2(\pi x)+\sin^2(\pi N/x),\quad
w(x)=\sqrt{1+(N/x^2)^2},\quad H(x)=x+N/x.
\]

For this family, the prescribed parameter specializes exactly to

\[
\boxed{B=20N(2048+2)=41000N.}
\]

Let \(Z_B=\int_Iw(x)e^{-BE(x)}\,dx\). Substitution into the uniform
normalizer theorem gives

\[
\boxed{
1-\frac1{41000000N}
<\sqrt{41000\pi N}\,Z_B
<1+\frac{501}{41000000N}.
}
\]

Consequently,

\[
\frac{1-1/(41000000N)}{\sqrt{41000\pi N}}
<Z_B<
\frac{1+501/(41000000N)}{\sqrt{41000\pi N}}.
\]

This is a finite uniform enclosure; the constants do not depend on the
unknown prime values.

## 3. Exact integral-defined distance error

Define

\[
Y_B=\int_I(H(x)-2r)w(x)e^{-BE(x)}\,dx,
\qquad S_0=2r+\sqrt{41000\pi N}\,Y_B.
\]

Let \(\Pi_N(t)=\min\{cr,\max\{2r,t\}\}\), and set

\[
S_*=\Pi_N(S_0),\qquad Q_*=S_*(S_*-2r),
\qquad Q=(p-r)^2+(q-r)^2.
\]

The uniform theorem implies

\[
\boxed{|S_0-(p+q)|<\frac1{8\sqrt{41000N}}}
\]

and

\[
\boxed{
|Q_*-Q|<\frac{3/\sqrt2-1}{4\sqrt{41000}}
<\frac{277}{200000}=0.001385.
}
\]

For completeness, the final decimal bound follows from exact rational
inequalities rather than an ordinary floating-point evaluation. Put

\[
u=\frac{212133}{100000},\qquad v=\frac{5062}{25}.
\]

Both are positive, and \(u^2>9/2\), \(v^2<41000\). Hence
\(c<u\) and \(\sqrt{41000}>v\). Therefore

\[
\frac{c-1}{4\sqrt{41000}}
<\frac{u-1}{4v}
=\frac{112133}{80992000}
<\frac{277}{200000}.
\]

The last comparison has positive exact margin

\[
\frac{277}{200000}-\frac{112133}{80992000}
=\frac{1023}{2024800000}>0.
\]

The corollary holds for every product satisfying Section 1. It is an accuracy
statement about an exact expression. A bit-length substitution does not
evaluate the global integral or produce a numerical value of \(Q_*\).

## 4. Conditional guarantee for a computed output

Here is a precise implication an implementation could satisfy. Suppose it
produces \(\widehat S_0\) with a certified bound

\[
|\widehat S_0-S_0|\le\frac1{128r}.
\]

This hypothesis includes all errors used to obtain \(S_0\): integration,
the domain endpoints, roots, prefactor, and multiply/add arithmetic. Separately
suppose the reported distance \(\widehat Q\) satisfies

\[
\left|\widehat Q-
g_r\bigl(\Pi_N(\widehat S_0)\bigr)\right|\le\frac1{128},
\qquad g_r(t)=t(t-2r).
\]

The exact projection and the exact quadratic in this second reference value
use the true \(r\). Numerical projection, root use and quadratic rounding
must therefore be included in the separate final-stage certificate.

Projection is nonexpansive. On \([2r,cr]\), \(|g'_r(t)|\le2(c-1)r\).
The numerical sum error consequently contributes at most \((c-1)/64\)
to the distance. Triangle inequality yields

\[
|\widehat Q-Q|
<\frac{277}{200000}+\frac{c-1}{64}+\frac1{128}.
\]

Since \((17/8)^2>9/2\), we have \(c<17/8\) and \(c-1<9/8\). Thus

\[
\boxed{
|\widehat Q-Q|
<\frac{277}{200000}+\frac9{512}+\frac1{128}
=\frac{42841}{1600000}
<\frac{27}{1000}=0.027<\frac1{32}.
}
\]

The strict margin for the \(0.027\) comparison is
\(359/1600000\). This proves the implication. It does not establish that an
efficient implementation meets its two hypotheses on a 2048-bit input.

## 5. Audit evidence and remaining computation

`bit2048_constants_check.py` performs thirteen fixed exact integer/rational
checks covering the parameter substitution and all displayed numerical
majorants and margins. It accepts no arguments and creates the deterministic
record `bit2048_constants_results.json`. It constructs no large modulus and
performs no numerical integral, primality test, or factor search. The symbolic
bit-length argument and the previously proved analytic theorem remain written
mathematical inputs to the certificate. No proof-assistant verification is claimed.

Three statements must remain distinct:

| Statement | Status |
|---|---|
| Accuracy of the exact expression for every input in the stated 2048-bit family | Proved by the uniform theorem and exact specialization |
| Accuracy of a numerical output when the two certificates in Section 4 are supplied | Proved conditional implication |
| An efficient general evaluator supplying those certificates, or a successful 2048-bit factor-recovery experiment | Not established by this work |

The arithmetic needed to state the constants is small. The unresolved work is
the global cost of computing and certifying \(Y_B\). The earlier bounds on
required scalar precision do not bound that integration cost.

## Paths forward

The next proof obligation is a global evaluation-cost bound for the remaining
centered integral, including the construction and verification of any omitted-
region certificates. Any numerical evidence must report its actual input
sizes, full error budget and total resource costs. The present specialization
adds no large-input experiment or runtime claim.
