# Sharper Measurements and the Selection Test

**Selecting the Sawtooth** · **Dom the Developer** · December 7, 2026

[Six-page paper](paper.pdf) · [LaTeX](paper.tex) · [Reading page](index.html) · [Complete source](source.zip) · [Verification scope](verification.md)

This continuation strengthens area and perimeter recovery guarantees, derives an exact cumulative-area parabola, and tests proposed selectors against residue identities and counterexamples. These results reduce the precision required of supplied measurements. They do not construct a fast general evaluator of a selected measurement from \(N\).

[Previous measurements paper](../measures/) · [Middle-Tooth Test](../followup/) · [Original hypotenuse paper](../)

## The area supplies its own base

For \(N=pq\), with distinct odd primes \(p>q\ge3\), define
\[
b=\pi(q)-1,\qquad h=N-2p,\qquad E=bh,\qquad\mu=E/N.
\]
The rectangle and super triangle both have area \(E\). Since \(1\le b\le(q-1)/2\),
\[
\boxed{\mu=b-\frac{2b}{q}\in(b-1,b),\qquad b=\lceil\mu\rceil.}
\]
The reduced denominator of \(\mu\) is exactly \(q\). Once the selected area is supplied, recovering the base requires no prime-rank inversion.

![Normalized area and an exact recovery interval](figures/area_precision.png)

## A coarse area estimate gives a short factor interval

Let \(n=\operatorname{bitlength}(N)\). A supplied estimate satisfying
\[
|M-E|\le\frac{\sqrt N}{2}
\]
gives
\[
b=\left\lceil\frac MN\right\rceil,\qquad
\widetilde p=\frac{bN-M}{2b},\qquad
\widetilde q=\frac N{\widetilde p},\qquad
\boxed{|\widetilde q-q|<n/2.}
\]
The smaller factor is therefore in an explicitly known interval containing at most \(n+1\) integers. The stronger guarantee \(|M-E|\le\lfloor\sqrt N\rfloor/2\) is convenient when a rational tolerance is wanted.

The [full area proof](area_structure.md) uses Rosser and Schoenfeld's classical explicit prime-count bound. Conditional postprocessing has a conservative schoolbook bound \(O(n^3)\), for an ordinarily encoded \(O(n)\)-bit supplied estimate:
\[
\boxed{T_{\rm total}=T_{\rm selected\ area}(N,\sqrt N/2)+O(n^3).}
\]
The first term remains unresolved. The displayed polynomial term is not a bound for the entire task.

Equivalently, normalized-area error at most \(1/(2\sqrt N)\) suffices after multiplication by \(N\). At 2048 input bits, error at most \(2^{-1025}\) meets this guarantee and leaves at most 2049 integers in the resulting interval. This is a conditional bound, not a large-key experiment.

### Direct recovery at a different tolerance

The area margins also prove
\[
|\widehat E-E|<2b
\quad\Longrightarrow\quad
b=\lceil\widehat E/N\rceil,\quad
p=\text{nearest odd integer to }\frac{bN-\widehat E}{2b}.
\]
Certified relative error at most \(2/N\) is sufficient. For \(N=91\), \(b=3,E=195\), so errors strictly below \(6\) satisfy this direct guarantee. The area lattice has spacing \(4b\), since \(E\equiv b(N-2)\pmod{4b}\).

## A rational perimeter with a complete equivalence

Set \(C_N=2\lceil\sqrt N\rceil\). Stretch the rectangle's height to \(C_Nh\), then normalize its half-perimeter:
\[
\boxed{R(N)=h+\frac b{C_N},\qquad 0<R(N)-h<\frac14.}
\]
A supplied estimate with error at most \(1/4\) rounds to \(h\), giving \(p=(N-h)/2\). Conversely, supplied factors compute \(h\), which already approximates \(R\) within \(1/4\). The reverse direction needs no prime count.

Constant-accuracy evaluation of this rational target is therefore polynomially equivalent to factoring the promised input, with ordinary finite encodings. The [perimeter note](perimeter_structure.md) proves both directions, plus an arithmetic enclosure from an ordinary selected rectangle perimeter. A fast evaluator of \(R(N)\) remains missing.

## Candidate areas and the unknown selected level

Let \(\rho\) linearly interpolate prime rank between consecutive primes. Then
\[
C_N(x)=(N-2x)[\rho(N/x)-1],\qquad \sqrt N<x<N/2,
\]
is continuous and strictly decreasing. Each prime-gap segment has
\[
C_N''(x)=\frac{2N^2}{\gamma x^3}>0.
\]
Derivative jumps prevent global convexity: at \(N=91,x=13\), the jump is \(-35/4\).

![Candidate-area monotonicity and a derivative jump](figures/candidate_curve.png)

Comparing the curve with its selected value \(C_N(p)=E\) would locate \(p\). The curve does not provide that unknown threshold. Exact interpolation also requires prime ranks and neighboring primes.

For an admissible prime-row crossing,
\[
\{\gamma E_m\}=\frac{N^2\bmod m}{m}.
\]
Under the stated crossing and semiprime hypotheses, integrality is exactly divisibility. It supplies membership rather than a lower/upper direction.

False candidate areas can approach integers arbitrarily closely. The proof uses Maynard's established bounded-prime-gap theorem with \(N=3p\) and a wrong row \(m=p-d\):
\[
E_m=m+\frac{9d}{2}+\frac{9d^2}{2m}.
\]
The last term tends to zero along bounded-gap pairs. This rules out a fixed positive near-integrality acceptance threshold for all such crossings. The family has the known factor \(3\); it is not a balanced-RSA lower bound.

## Integrals and a universal parabola

For the selected right triangle,
\[
M_{r,s}=\iint x^ry^s\,dx\,dy
=\frac{r!s!}{(r+s+2)!}b^{r+1}h^{s+1}.
\]
Clearing the indicated factorial denominator gives a gcd of \(p\) with \(N\). Reflection cancels odd horizontal moments and doubles even ones. Growing moment indices require their output-size costs to be counted.

The super triangle's cumulative area below height \(y\) is
\[
A(y)=2by-\frac bhy^2,\qquad 0\le y\le h.
\]
With \(u=y/h\),
\[
\boxed{A(uh)/E=2u-u^2.}
\]

![Universal normalized cumulative area and its derivatives](figures/normalized_parabola.png)

The normalized vertex \(u=1\) is known immediately. Returning to the original height requires \(h\). The [invariant note](invariant_analysis.md) proves the moment identities, normalized-area separation, centroids, and centered precision bounds.

## Further proved distinctions

The known congruence \(h\equiv N-2\pmod4\) improves recovery tolerances. A height error below \(2\) is sufficient. A hypotenuse error at most \(39/20\), centered by \(1/20\), is sufficient. Paired triangle perimeters with equal errors below \(4/3\) also suffice.

For a rectangle half-perimeter \(S\) and area \(E\), the centered combination \(S-E/N-1/2\) rounds to \(h\) on the known lattice whenever
\[
\epsilon_S+\epsilon_E/N\le3/2.
\]
These bounds include all numerical error, or use exact rational arithmetic.

A separate restricted theorem rules out every fixed finite bank of gcds of the form
\[
\gcd(N,b+f_j(N)h),\qquad f_j\in\mathbb Z[X],
\]
as a universal rule. Infinitely many same-bit-length prime pairs defeat each fixed bank simultaneously. The proof is elementary. It does not cover adaptive or growing banks, other measurements, or general factoring algorithms, and gives no failure certificate at a prescribed bit length.

## Evidence and reproduction

The general results are written proofs in the three linked notes. [verify_forward.py](verify_forward.py) and [verification.json](verification.json) use supplied small prime pairs and exact rational arithmetic. The [figure source](make_forward_figures.py), [illustration data](illustration_data.json), and [figure guide](FIGURES.md) reproduce the three graphics.

    python3 verify_forward.py
    python3 make_forward_figures.py
    tectonic paper.tex

See [verification.md](verification.md) for scope, [requirements.txt](requirements.txt) for dependencies, and [publication_manifest.json](publication_manifest.json) for release hashes. The [archive](source.zip) contains the paper, figures, source, proofs, and records. No new Lean formalization or large-key timing result is claimed.

## Paths forward

The missing result is a certified evaluator of \(E(N)\) within \(\sqrt N/2\), or \(R(N)\) within \(1/4\), with a complete total-cost bound. These results reduce the precision burden and identify exact failures of several shortcuts. They do not yet supply the selected measurement from \(N\).
