# Certified Small Shapes: Proof Notes

**By Dom the Developer.**

**December 7, 2026.**

## 1. Scope of the finite audit

This study examines geometric representations of supplied small prime pairs. It does not discover unknown factors or supply an arithmetic point-selection algorithm.

The base collection contains every unordered pair of distinct primes from the 54 declared odd primes between 3 and 257, inclusive. It therefore contains

\[
\binom{54}{2}=1,431
\]

pairs. A second collection contains 32 supplied examples arranged into four groups with factor ratios near \(3/2\), \(2\), \(4\), and \(8\). Of these controls, 21 already occur in the base collection. The union consequently contains

\[
1,431+32-21=\boxed{1,442}
\]

distinct pairs.

The smallest product is \(15=5\cdot3\), and the largest is

\[
2,083,337=4093\cdot509.
\]

The collection spans 4 through 21 bits. It is not an exhaustive collection of semiprimes through 21 bits, nor of semiprimes below its largest product. The prime-bank cap excludes products having a factor larger than 257 except where they appear among the additional controls.

The declared small primes were checked by exact trial division through their integer square roots. The coordinate identities below were checked with integers and exact rational arithmetic on all 1,442 supplied pairs. These finite checks validate the displayed calculations; the accompanying algebra establishes the stated identities on their full mathematical domains.

## 2. Exact certificates

Let \(p\ge q>0\) and define

\[
N=pq,\qquad S=p+q,\qquad D=p-q.
\]

These identities hold for positive real factors. Primality is an additional property of the finite input collection, not an assumption needed for the geometric proofs.

### 2.1 The cone identity

Expansion gives

\[
S^2-D^2
=(p+q)^2-(p-q)^2
=4pq
=4N.
\]

Thus, with \(Z=2\sqrt N\), the triple \((D,Z,S)\) lies on the cone

\[
\boxed{S^2=D^2+Z^2}.
\]

When \(p,q\) are integers, the certificate \(S^2-D^2=4N\) uses only integers, even if \(Z\) is irrational.

### 2.2 The rational ellipse

Set

\[
u=\frac DS,\qquad w=\frac2S.
\]

Then

\[
u^2+Nw^2
=\frac{D^2+4N}{S^2}
=1.
\]

Therefore the supplied pair determines a point on

\[
\boxed{C_N:\ u^2+Nw^2=1,\qquad w>0}.
\]

For positive factors, \(-1<u<1\). Choosing \(p\ge q\) restricts the point to \(0\le u<1\).

The ellipse equation is defined using \(N\) alone. Computing the particular marker \((D/S,2/S)\) in this experiment uses the supplied \(p,q\). These are different operations.

### 2.3 The inverse of a supplied point

The supplied-point inverse is

\[
\boxed{p=\frac{1+u}{w},\qquad q=\frac{1-u}{w}}.
\]

Indeed,

\[
\frac{1+D/S}{2/S}=\frac{S+D}{2}=p,
\qquad
\frac{1-D/S}{2/S}=\frac{S-D}{2}=q.
\]

Conversely, suppose \(N>0\), \(w>0\), \(-1<u<1\), and \(u^2+Nw^2=1\). The two displayed inverse values are positive, and their product is

\[
\frac{(1+u)(1-u)}{w^2}
=\frac{1-u^2}{w^2}
=N.
\]

This proves exact reversibility of a supplied point. It does not identify which point corresponds to integer or prime factors.

### 2.4 The normalized circle

Define

\[
v=\sqrt N\,w=\frac{2\sqrt N}{S}.
\]

The ellipse identity becomes

\[
\boxed{u^2+v^2=1}.
\]

For exact finite checks, retain

\[
\boxed{v^2=\frac{4N}{S^2}}
\]

as a rational number. A floating-point value of \(v\) is suitable for rendering, but the rendered coordinates and pixel positions are not the exact certificate.

## 3. Ratio laws and their reference values

Let \(r=p/q>0\). Dividing the definitions by \(q\) gives

\[
\boxed{u=\frac{r-1}{r+1}},
\qquad
\boxed{v^2=\frac{4r}{(r+1)^2}}.
\]

For example,

\[
\frac{4N}{S^2}
=\frac{4pq}{(p+q)^2}
=\frac{4r}{(r+1)^2}.
\]

The normalized point is therefore governed by the factor ratio. The four target ratios have these exact reference values:

| Target ratio \(r_0\) | Reference \(u_0\) | Reference \(v_0^2\) |
|---:|---:|---:|
| \(3/2\) | \(1/5\) | \(24/25\) |
| \(2\) | \(1/3\) | \(8/9\) |
| \(4\) | \(3/5\) | \(16/25\) |
| \(8\) | \(7/9\) | \(32/81\) |

The finite control groups have ratios near these targets; they are not exact constant-ratio prime families. In particular, the earliest examples can have appreciable ratio discrepancies.

### 3.1 Exact deviation from a target ratio

For any positive \(r,r_0\),

\[
\begin{aligned}
u-u_0
&=\frac{r-1}{r+1}-\frac{r_0-1}{r_0+1}\\
&=\boxed{\frac{2(r-r_0)}{(1+r)(1+r_0)}}.
\end{aligned}
\]

Thus

\[
|u-u_0|
=\frac{2|r-r_0|}{(1+r)(1+r_0)}.
\]

This identity exactly explains the normalized displacement in each supplied control example. Clustering around a reference point is expected when examples are deliberately chosen near the corresponding ratio.

Ratio dependence does not imply that the marker lacks arithmetic information. It describes how its position varies. The experiment does not obtain the ratio independently from \(N\).

## 4. Continuous scaling and the arithmetic subset

### 4.1 Rescaling the outline

For \(N>0\), the full ellipse

\[
u^2+Nw^2=1
\]

has horizontal semiaxis \(1\) and vertical semiaxis \(N^{-1/2}\). The transformation

\[
(u,w)\longmapsto(u,\sqrt N\,w)
\]

maps it to the unit circle. Consequently, identical normalized outlines across different products are an exact feature of the coordinate construction.

This does not by itself show that the arithmetic marker is in the same location for different products. Its location follows the ratio laws above.

### 4.2 Rescaling a factor pair

For any real \(c>0\), replace \((p,q)\) by \((cp,cq)\). Then

\[
N\longmapsto c^2N,\qquad
S\longmapsto cS,\qquad
D\longmapsto cD.
\]

It follows that

\[
u\longmapsto u,\qquad
w\longmapsto w/c,\qquad
v^2\longmapsto v^2.
\]

The corresponding cone triple scales uniformly:

\[
(D,2\sqrt N,S)\longmapsto c(D,2\sqrt N,S).
\]

These are exact continuous scaling symmetries.

### 4.3 Why the arithmetic subset needs separate treatment

An arbitrary real scaling does not generally preserve integer coordinates. If \(p,q\) are primes and \(c>1\) is an integer, the scaled values \(cp,cq\) are composite. Thus this symmetry is not a construction of exact constant-ratio prime families at increasing sizes.

Likewise, changing from the ellipse to a circle changes the image of the arithmetic subset. For distinct prime factors, \(N\) is not a square. A nonzero rational \(w\) then gives an irrational \(v=\sqrt Nw\). Ordinary integer-grid points on the displayed circle are not the transformed set of integer factor pairs.

The continuous outline and the arithmetic subset must therefore be distinguished. A common outline does not make the selected arithmetic point available from \(N\).

## 5. The prime cap induces an apparent size pattern

In the base collection, \(p\le257\), so

\[
r=\frac pq=\frac{p^2}{N}
\le\boxed{\frac{257^2}{N}}.
\]

Because \(r\mapsto(r-1)/(r+1)\) is increasing for \(r>0\), the normalized coordinate obeys

\[
\boxed{
u\le
\frac{257^2-N}{257^2+N}
}.
\]

For completeness, the monotonicity follows from

\[
\frac{d}{dr}\frac{r-1}{r+1}
=\frac{2}{(r+1)^2}>0.
\]

As products approach the upper end of this capped collection, their factors are forced closer together. Their normalized markers therefore approach the balanced end of the arc. This is a consequence of the sampling restriction and the coordinate law.

The separately declared ratio controls help distinguish this cap effect from the continuous scaling behavior. They do not remove the finite scope of the study, and they do not constitute random or representative samples of large semiprimes.

## 6. What the audit establishes

**Proved:** the ellipse, cone, circle, and supplied-point inverse identities; the ratio laws and exact deviation formula; the continuous scaling laws; and the prime-cap bias bound.

**Verified finitely:** primality of the declared small labels and the coordinate certificates on 1,442 distinct supplied pairs spanning 4–21 bits.

**Illustrated numerically:** rendered curves and marker locations. Floating-point drawing coordinates are distinct from the exact certificates.

**Not established:** discovery of the arithmetic marker from \(N\) alone, a general factoring method, a large-input scaling result, or a cryptographic recovery result. No new Lean kernel verification is claimed.

## Paths forward

Use the exact ratio and cap laws when interpreting further small-example plots. Preserve separate records for outline construction, supplied-marker certification, and any numerical rendering. Any stronger claim about selecting an unknown arithmetic point would require its own method, proof, and full computational cost analysis.
