# Base, Height, and Reflected Shapes

**Selecting the Sawtooth** · **Dom the Developer** · December 6, 2026

[Six-page paper](paper.pdf) · [LaTeX](paper.tex) · [Reading page](index.html) · [Complete source](source.zip) · [Verification scope](verification.md)

This companion classifies the base, height, areas, perimeters, and angles of the selected sawtooth triangle. The formulas remain valid at 2048 bits, and their conditional arithmetic uses polynomially many bits. A fast general evaluator of the selected measurements from \(N\) is not established.

## Coordinates and notation

Let \(N=pq\), where \(p>q\ge3\) are distinct odd primes. The earlier legs \((a,b)\) are relabeled \((b,h)\): **\(b\) is horizontal** and **\(h\) is vertical**.
\[
b=\pi(q)-1,\qquad h=N-2p=p(q-2),\qquad H=\sqrt{b^2+h^2}.
\]
The target's absolute ordinate is \(N\); its local height above the left baseline is \(h\). The preceding sharp theorem gives \(0<H-h\le\sqrt{26}-5<0.1\).

[Original hypotenuse paper](../) · [Middle-Tooth Test](../followup/) · [Calculus companion](../../sawtooth-calculus/)

## Reflected shapes

![Four constructions from the selected base and height](figures/shape_atlas.png)

| Shape | Dimensions | Perimeter | Area |
| --- | --- | --- | --- |
| Right triangle | Base \(b\), height \(h\), hypotenuse \(H\) | \(b+h+H\) | \(bh/2\) |
| Rectangle | \(b\) by \(h\) | \(2(b+h)\) | \(bh\) |
| Super triangle | Base \(2b\), height \(h\), equal sides \(H\) | \(2b+2H\) | \(bh\) |
| Super square | Side \(b\) | \(4b\) | \(b^2\) |

Reflection across the altitude produces the super triangle. A half-turn about the hypotenuse midpoint completes the rectangle.

Here \(4b\) is the square's perimeter. A square of side \(2b\) has perimeter \(8b\) and area \(4b^2\); a square of side \(4b\) has perimeter \(16b\) and area \(16b^2\). These are reversible encodings of \(b\). The identity \(q=P_{b+1}\) invokes prime-rank inversion; no polynomial-time bound in \(\log N\) for that operation is assumed.

If the intended letter was the earlier vertical \(b\), substitute \(h\). Then \(2h,4h,h^2\) recover \(h\), and \(p=(N-h)/2\).

## New recovery targets

Because \(0<b<q<p\), one has \(\gcd(N,b)=1\). Since \(h=p(q-2)\) and \(q\) is odd,
\[
\boxed{\gcd(N,2A_\triangle)=\gcd(N,A_{\rm rect})
=\gcd(N,A_{\rm super})=\gcd(N,bh)=p.}
\]
Absolute triangle-area error strictly below \(1/4\) suffices after doubling and rounding. Rectangle or super-triangle area error strictly below \(1/2\) suffices directly.

The perimeters satisfy
\[
\boxed{h=P_\triangle-\frac12P_{\rm super}.}
\]
Quarter-unit error in each supplied perimeter gives height error at most \(3/8\), allowing exact rounding. A single selected triangle or super-triangle perimeter also suffices at the proved conservative accuracy \(1/(32N)\); see the [full perturbation proofs](geometry_results.md).

For the supplied example \(N=91=13\cdot7\), \(b=3,h=65,H^2=4234\). The triangle has area \(195/2\), the rectangle and super triangle have area \(195\), and \(\gcd(91,195)=13\). The square has area \(9\) and perimeter \(12\).

A rectangle grounded at \(y=0\), with height \(N\), has area \(Nb\), whose gcd with \(N\) is \(N\). The local-height theorem does not apply to it.

## Angles

![Angles and exact rational ratios](figures/angle_geometry.png)

\[
\theta=\arctan(h/b),\quad\phi=\arctan(b/h),\quad
\gamma=2\phi=\pi-2\theta.
\]
\[
\sin\theta=h/H,\qquad\cos\theta=b/H,\qquad\tan\theta=h/b.
\]

For an exact fraction \(A/B\) in lowest terms:

| Supplied value | Recovery identity |
| --- | --- |
| \(\tan\theta=A/B\) | \(\gcd(N,A)=p\) |
| \(\tan\phi=A/B\) | \(\gcd(N,B)=p\) |
| \(\sin^2\theta=A/B\) | \(\gcd(N,A)=p\) |
| \(\cos^2\theta=A/B\) | \(\gcd(N,B-A)=p\) |
| \(\sin\gamma=A/B\) or \(\tan\gamma=A/B\) | \(\gcd(N,A)=p\) |
| \(\cos\gamma=A/B\) | \(\gcd(N,B+A)=p\) |

The [angle proof note](angle_results.md) proves these reductions and a sufficient precision theorem. The ratios encode the selected shape; the identities do not supply it from \(N\).

## Whole-tooth distinctions

![Whole-tooth chords, polyline, and reset](figures/whole_tooth.png)

Let \(w=\pi(p)-2\), \(g=p(p_--2)\), and \(\Delta=p_+-p\), with \(p_-,p_+\) the neighboring primes. The endpoint right triangle has area \(wg/2\). The actual rising-polyline area and the generally oblique reset triangle have
\[
A_{\rm rise}=\frac p2\sum_{j=1}^{\pi(p)-2}(P_j+P_{j+1}-4),\qquad
A_{LTR}=\frac12|(w+1)g-2w\Delta|.
\]
For row \(p=13\), these three areas are \(234,351/2,553/2\). The actual closed polygon has area \(218\). At \(N=39\), \(\gcd(39,351)=39\) while \(\gcd(39,553)=1\). The selected-area theorem cannot be transferred unchanged to these objects.

## What scales to 2048 bits?

For \(2^{2047}\le N<2^{2048}\),
\[
b<2^{1023},\quad h<2^{2048},\quad bh<2^{3071},
\quad b^2<2^{2046},\quad H^2<2^{4096}.
\]
The representation size and conditional arithmetic therefore remain manageable. The angle satisfies
\[
0<\phi,\cos\theta<2^{-1023.5},\qquad
0<1-\sin\theta<2^{-2048}.
\]
A conservative theorem uses error at most \(2^{-4100}\) both in a supplied complementary angle and in its tangent evaluation. This is a sufficient precision budget, not an optimal bound or a fast evaluator.

Input bounds and fixed shape ratios are directly available from \(N\). Candidate height \(N-2m\) is fast for a supplied \(m\). The true selected height, area, perimeter, and angle remain separate evaluation targets. Every such quantity is determined by the promised \(N\); writing an identity does not establish an efficient way to evaluate it.

Recovering the factors also differs from evaluating the full horizontal vertex coordinate. With \(r=\pi(p)\), that coordinate is \((r-1)(r-2)/2+\pi(q)\), which still calls for prime ranks.

## Evidence and reproduction

- [Geometry proofs](geometry_results.md) and [angle proofs](angle_results.md) contain the general written arguments.
- [Geometry verifier](verify_geometry.py) and [report](geometry_verification.json) cover 276 fixed supplied odd-prime pairs through \(97\), 23 distinct whole rows, and named controls.
- [Angle verifier](verify_angles.py) and [report](angle_verification.json) use the same 276 pairs, including 1,932 exact rational recovery checks.
- [Figure source](make_measure_figures.py), [figure documentation](FIGURES.md), and [illustration data](illustrative_measures.json) reproduce seven figures.
- The [manifest](publication_manifest.json) records release hashes. The [archive](source.zip) contains the paper, figures, code, reports, and proof notes.

From this directory:

    python3 verify_geometry.py
    python3 verify_angles.py
    python3 make_measure_figures.py
    tectonic paper.tex

The exact verifiers use Python's standard library; figures use [Matplotlib](requirements.txt). The two verifiers share their input pairs, so their counts are not distinct experiments. Decimal labels are illustrations. No new Lean proof, arbitrary-input solver, or large-key timing result accompanies this release.

## Paths forward

The selected area \(bh\), paired perimeters, and sufficiently precise angle are concrete targets with explicit recovery guarantees. A general speed result must obtain a selected measurement from \(N\), certify its geometric meaning, and count the complete cost of selection, prime ranks, neighboring-prime navigation, precision, and verification. That evaluator remains unresolved.
