# Independent audit of the uniform normalizer theorem

**Review date:** December 8, 2026  
**Status:** PASS; no blocking mathematical issue found.

This review independently checked the proof in `normalizer_derivation.md`,
including its stronger single-integral squared-distance theorem. The source
files were not changed. The accompanying JSON identifies their SHA-256 hashes,
records an exact replay of all 19 constant checks, and records 21 supplemental
exact arithmetic checks. The supplemental examples are the six predeclared
small fixtures; they are diagnostics, not the proof of the uniform theorem.

## 1. Hypotheses, uniqueness, and endpoint clearance

The promise is necessary as stated: distinct odd primes, \(p>q\ge3\), and
\(p<2q\). Under this promise \(N\ge15\), \(b\ge4\), and \(B\ge1800\).
The only integer hyperbola point in the integration interval is \((q,p)\).

The claimed endpoint margins follow uniformly from integer inequalities.
For the left endpoint, \(2q-p\ge1\) gives
\[
(4q-1)^2-8N=8q(2q-p-1)+1\ge1.
\]
Thus \(q-\sqrt{N/2}>1/4\). For the right endpoint,
\[
4N-(2q+1)^2=4q(p-q-1)-1>0,
\]
so \(\sqrt N-q>1/2\). Horizontal clearance implies the required arclength
clearance, because the arclength speed is at least one.

There is one useful explanatory addition to the rounding-cell argument.
A nearby integer pair with product \(N\) need not itself lie exactly on the
integration arc, so uniqueness should not be inferred solely from the wording
“on the balanced arc.” Both rounded coordinates exceed one, excluding the
trivial pairs. Moreover,
\[
(p-1)^2-N=p(p-q-2)+1\ge1,
\]
which implies \(p-\sqrt N>1\). Since \(x\le\sqrt N\), its nearest integer
cannot be \(p\). This excludes the swapped pair and leaves \((q,p)\).
The missing sentence is a clarification of a valid implication, not a flaw in
the theorem.

## 2. Curvature, chord, and local energy

The curvature formula and bound \(\kappa\le1/\sqrt{2N}\) are correct.
The unit-tangent Lipschitz inequality, its inner-product consequence, and
double integration give the coefficient \(1/12\) in the chord bound.
Reversing the parameter orientation handles negative signed arclength.

The global inequality
\(t^2-t^4/3\le\sin^2t\le t^2\) is valid for all real \(t\), not merely a
small Taylor neighborhood. The given fourth-derivative argument proves the
needed cosine inequality. Combining it with the chord bound correctly gives
\[
\pi^2s^2-34s^4\le E(s)\le\pi^2s^2.
\]
On \(|s|\le1/4\), the positive quadratic coefficient
\(a=\pi^2-34/16>307/40\) is valid. The exponential comparison, full-line
quartic Gaussian integral, and normalized correction below \(1/(2\beta)\)
have the correct signs, powers of \(\beta\), and constants.

## 3. False wells and uniform tails

For nearest integers \(u,v\), the product-error estimate follows from
Cauchy–Schwarz and \(|ab|\le(a^2+b^2)/2\). If \(E\le1/N\), it is strictly
below one, forcing \(uv=N\). The preceding uniqueness clarification therefore
establishes the incorrect-cell gap \(E>1/N\).

In the correct cell outside the local arclength interval, the speed bound
\(w\le\sqrt5\) implies \(|x-q|\ge1/(4\sqrt5)\), giving \(E\ge1/20\).
The combined outer gap \(E\ge3/(4N)\) is valid for every \(N\ge15\).
The total arclength bound can be made explicit as
\[
\mathcal L\le\sqrt5(1-1/\sqrt2)\sqrt N<\sqrt N.
\]

The Gaussian omitted-tail bound and the entire outer-arc bound account for
both moving endpoints and all false wells. Specializing to \(B=20N(b+2)\)
correctly gives \(BG<1/1000\) and \(BT<1/1000\). Consequently the asymmetric
normalizer enclosure
\[
1-\frac1{1000B}<\sqrt{\pi B}Z_B<1+\frac{501}{1000B}
\]
is supported by the proof without a factor-dependent remainder constant.

## 4. Centered first moment and squared distance

The arclength derivative satisfies \(|dH/ds|\le1/\sqrt5\) on the complete
integration domain. The exact centered-error identity is correct. Its local
absolute first moment is below \(1/(9\sqrt B)\), and the outer contribution
plus normalizer bias is bounded by
\(251(c-2)\sqrt N/(500B)\). The rational comparison then yields
\[
|S_0-(p+q)|<1/(8\sqrt B).
\]

The true sum belongs to \([2\sqrt N,c\sqrt N]\). Projection onto this interval
is nonexpansive, and the quadratic has derivative at most
\(2(c-1)\sqrt N\) there. Thus
\[
|Q_*-Q|<\frac{c-1}{4\sqrt{20(b+2)}}<\frac1{32}
\]
follows as claimed. The independent weaker rounding-cell route is also
algebraically consistent, although the stronger theorem does not need it.

## 5. Certification boundary

The \(1/(128\sqrt N)\) numerical sum-error allowance correctly produces total
distance error below \((c+1)/64<1/16\) when projection and the quadratic are
exact. A real implementation must enclose errors throughout the exact
integral domain, centered integrand, square roots, prefactor, projection, and
quadratic. Merely increasing ordinary floating-point precision is not such a
certificate.

This audit supports the analytical theorem. It does not supply an efficient
global integral evaluator, a formal proof-assistant verification, a literature
priority determination, or any unknown-factor or large-modulus experiment.
