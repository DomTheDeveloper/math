# Collision geometry: additional exact results

**Author:** Dom the Developer  
**Date:** December 8, 2026  
**Status:** proved identities and specific obstructions, with bounded toy verification. No general fast factor-recovery algorithm or unknown 2048-bit factor recovery is claimed.

Throughout, \(N=pq\), where \(p>q\ge3\) are distinct odd primes. These are elementary derivations for this note; priority over the literature is not claimed.

## 1. Linearly many false minima of the wave landscape

Consider
\[
E_N(x)=\sin^2(\pi x)+\sin^2(\pi N/x),\qquad 2\le x\le\sqrt N.
\]
Its unique zero is \(q\), because both \(x\) and \(N/x\) must be integers.

### Theorem 1: reciprocal-cell lower bound

Define \(L=\lceil\sqrt N+1/2\rceil\) and \(U=(N-1)/2\). The number of distinct positive strict local minima is at least
\[
\boxed{U-L-\mathbf1_{\{L\le2q\le U\}}-\mathbf1_{\{L\le2p\le U\}}.}
\]
In particular, the entirely \(N\)-specified lower bound
\[
\boxed{\max\{0,U-L-2\}=N/2-O(\sqrt N)}
\]
is valid. This particular function therefore has \(\Omega(N)\) false local minima. This is not a lower bound on every zero-finding or factoring algorithm.

**Proof.** The coordinate \(y=N/x\) maps the original domain diffeomorphically to \([\sqrt N,N/2]\), and \(E_N(N/y)=E_N(y)\). For each integer \(m\in[L,U]\), the cell
\[
J_m=[m-1/2,m+1/2]
\]
lies in that reciprocal domain. Its endpoints have energy at least \(1\), because the sine of the half-integer coordinate has square \(1\). At the center,
\[
E_N(m)=\sin^2(\pi N/m)\le1.
\]
Equality occurs precisely when \(2N/m\) is an odd integer. Among divisors of \(2pq\), the possibilities in this range are only \(2q\) and \(2p\). The sole zero in the reciprocal domain is \(p\). Moreover \(p\in[L,U]\): \(q\le p-2\) implies \(pq<(p-1/2)^2\), and \(q\ge3\) implies \(p\le U\).

Exclude the cell centered at \(p\), and exclude either exceptional center \(2q,2p\) when present. Each remaining cell has center energy below \(1\), endpoint energies at least \(1\), and no zero. It contains a positive interior minimum. The interiors are disjoint; nonconstant real analyticity makes these minima strict. The inverse coordinate change preserves them. Subtracting the exclusions from \(U-L+1\) gives the result. \(\square\)

The original-coordinate cells are
\[
\left[\frac{N}{m+1/2},\frac{N}{m-1/2}\right].
\]
Exact integer arithmetic can use \(L=(\operatorname{isqrt}(4N)+3)//2\) and \(U=(N-1)//2\).

### Direct-coordinate bound

Put \(M=\lfloor\sqrt N-1/2\rfloor\). The same proof at integer centers \(m=3,\ldots,M\), now directly in the original coordinate, gives
\[
\#\{\text{positive strict local minima}\}\ge M-3-\mathbf1_{\{2q\le M\}}.
\]
Here \(q\le M\), because \(p\ge q+2\) gives \(pq>(q+1/2)^2\); the only possible half-integer exception is \(2q\). If \(p<4q\), this becomes \(M-3\). The direct and reciprocal counts must not be added, since their original-coordinate intervals can overlap.

## 2. An explicit narrow false well with very small energy

### Theorem 2

There is a positive strict local minimum in
\[
\boxed{\left(2,\frac{2N}{N-2}\right)}
\]
whose energy is at most
\[
\boxed{\frac{4\pi^2}{(N-1)^2}.}
\]

**Proof.** This is the final reciprocal cell, centered at \(U\). At each original-coordinate endpoint, \(N/x\) is a half-integer, so the energy is at least \(1\). At the interior point
\[
x_0=\frac{2N}{N-1}=2+\frac2{N-1},
\]
the reciprocal coordinate is an integer and
\[
E_N(x_0)=\sin^2\left(\frac{2\pi}{N-1}\right)\le\frac{4\pi^2}{(N-1)^2}<1.
\]
The open cell is contained in \((2,3)\) for \(N>6\), so it has no zero. The interior-minimum argument applies. \(\square\)

The cell width is exactly \(4/(N-2)\). Thus false wells can become narrow, of order \(N^{-1}\), and have energy at most of order \(N^{-2}\). A fixed numerical zero tolerance cannot certify recovery uniformly as \(N\) grows. This is not a digital precision lower bound: precision proportional to the input bit length can distinguish scales of this form.

### Corollary: trapping under monotone energy descent

A continuous trajectory starting at the center of a guaranteed false cell has initial energy below \(1\). If energy is nonincreasing, it cannot cross either endpoint, where energy is at least \(1\). The cell contains no true zero. In particular, for a differentiable solution of
\[
\dot x=-a_N(t,x)E_N'(x),\qquad a_N(t,x)\ge0,
\]
one has
\[
\frac{dE_N}{dt}=-a_N(t,x)(E_N'(x))^2\le0.
\]
Changing this nonnegative speed multiplier preserves the trapping mechanism. The corollary concerns continuous energy-descent dynamics; it does not exclude nonlocal methods, jumps, or other functions.

## 3. A sharper squared-distance accuracy target

Let
\[
Q=D^2=(p-\sqrt N)^2+(q-\sqrt N)^2,\qquad S=p+q.
\]
Then \(S=\sqrt N+\sqrt{N+Q}\). For any nonnegative estimate \(\widehat Q\), the corresponding exact real estimate satisfies
\[
\boxed{|\widehat S-S|=\frac{|\widehat Q-Q|}{\sqrt{N+\widehat Q}+\sqrt{N+Q}}\le\frac{|\widehat Q-Q|}{2\sqrt N}.}
\]
Squared-distance error at most \(2\sqrt N B(b)\), where \(B\) is polynomial in bit length \(b\), therefore gives a polynomial-width interval for the integer sum. Candidates can be checked through the discriminant \(s^2-4N\).

Equivalently, a certified interval \(0\le A\le Q\le B\) induces a sum interval of width at most \((B-A)/(2\sqrt N)\). If \(B-A<4\sqrt N\), that exact interval contains at most one even integer, isolating \(S\). Fixed-margin outward rounding leaves a constant number of even candidates, each checkable exactly; one need not rely on an unproved numerical rounding boundary.

For well-separated balanced factors, \(Q\) is of order \(N\), so the corresponding relative accuracy remains on the order of \(N^{-1/2}\), up to polynomial factors. This is a more useful accuracy specification, not a new evaluator: no \(N\)-only procedure meeting it has been obtained.

## 4. Exact record-vertex classification

Let \(P_r\) be the \(r\)-th prime. For row \(r\ge3\), the vertex \(P_rP_s\), \(s<r\), is a record height if and only if
\[
\boxed{P_rP_s>P_{r-1}P_{r-2}.}
\]
The earlier-row maximum is \(P_{r-1}P_{r-2}\), and earlier entries of the current row are smaller. Hence the number of records in row \(r\) is
\[
\boxed{R_r=(r-1)-\pi\left(\frac{P_{r-1}P_{r-2}}{P_r}\right).}
\]
The initial row contributes one record. This classifies when ordinary first polyline contact occurs at the true vertex; it does not compute an unknown factor row from \(N\).

## 5. Fixed-time velocity is a reparameterization

For displacement \(d(N)\) and prescribed arrival time \(T>0\), a constant-velocity trajectory must use \(v(N)=d(N)/T\). At \(T=1\), the two numerical values coincide once units are fixed. Constant acceleration from rest similarly requires \(a(N)=2d(N)/T^2\).

For time-varying velocity, the endpoint condition is \(\int_0^T v_N(t)\,dt=d(N)\). Fast pointwise velocity evaluation alone does not establish a fast endpoint or integration algorithm. A proposed fixed-time solver needs a construction and readout argument covering those costs. These are equivalences for the stated trajectory models, not impossibility results for physics-based computation.

## 6. Bounded exact verification

The accompanying standard-library script checks all 300 odd distinct prime pairs with \(p\le101\). The maximum product is 9797, of 14 bits. Exact divisibility conditions agree with both cell-count formulas in every case; there is no floating-point minimization or unknown-factor recovery.

| N | p, q | Direct-cell lower bound | Reciprocal-cell lower bound |
|---:|---:|---:|---:|
| 15 | 5, 3 | 0 | 1 |
| 21 | 7, 3 | 1 | 3 |
| 35 | 7, 5 | 2 | 8 |
| 65 | 13, 5 | 4 | 21 |
| 77 | 11, 7 | 5 | 26 |
| 143 | 13, 11 | 8 | 56 |
| 221 | 17, 13 | 11 | 92 |
| 323 | 19, 17 | 14 | 140 |
| 899 | 31, 29 | 26 | 416 |
| 9797 | 101, 97 | 95 | 4796 |

The record formula also agrees on all 25 nonempty rows through prime 101: 57 records among 325 vertices. The reciprocal lower bounds sum to 303838 across the 300 odd cases. These are certified lower bounds on counts of wells, not exact total minima or runtime measurements.

## Paths forward

1. Seek an \(N\)-only certified interval for \(Q=D^2\) of width \(\sqrt N\operatorname{poly}(b)\), including all construction costs.
2. A wave solver needs a mechanism that escapes or excludes the proved false wells. A unique zero, local relaxation, or positive rescaling of gradient speed does not establish uniform convergence.
3. Preserve exact factor-selective hit-order predicates while seeking a fast evaluator. Record-height classification describes ordinary first contact but does not provide a general inverse-row algorithm.
