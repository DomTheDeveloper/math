# Figure guide: selecting the sawtooth, forward targets

**Dom the Developer · December 7, 2026**

These three figures distinguish a mathematically useful selected measurement from an independently evaluable function of the input. Their inputs are the fixed, supplied toy fixtures listed below. The figure source has no arbitrary-input interface, timing benchmark, or large-key experiment. Exact rational illustration data are recorded in `illustration_data.json`; ordinary floating-point arrays are used only to draw the curves.

## Deliverables

| Stem | Panel A | Panel B |
|---|---|---|
| `area_precision` | The normalized selected area at eight supplied smaller primes, with its open rank band | A certified open area window for the supplied example (91=13\cdot7) |
| `candidate_curve` | A decreasing interpolated candidate curve, with the supplied selected point marked | The downward derivative jump at that point, which rules out global convexity |
| `normalized_parabola` | Three supplied super triangles have the same normalized cumulative-area parabola | The first and second derivatives in the normalized coordinate |

Each stem has a vector PDF and a 210 dpi PNG in `figures/`. Each PDF contains one page measuring 907.2 by 489.6 points (12.6 by 6.8 inches); each PNG measures 2646 by 1428 pixels. The palette follows the series: navy type, blue curves, orange reference bands, green supplied targets, and purple derivative or fixture marks. PDFs embed fonts and set the author to Dom the Developer.

## 1. Normalized area and the open error window

For distinct odd primes (p>q\ge3), use

\[
N=pq,\qquad b=\pi(q)-1,\qquad h=N-2p,\qquad E=bh.
\]

The normalized selected area is

\[
\mu=\frac EN=b-\frac{2b}{q}.
\]

The bounds (0<2b<q) give (b-1<\mu<b), hence \(\lceil\mu\rceil=b\). Since (q) is prime and (0<b<q), the reduced denominator is exactly (q). Panel A uses only the supplied values

\[
q=3,5,7,11,13,17,19,23.
\]

Their exact normalized values, reduced denominators, and successive gaps are in the JSON. Connecting the plotted points is a visual guide, not a definition between prime indices. The general sharp gap bound (13/15) is proved in `invariant_analysis.md`; a finite list alone does not establish it.

Panel B takes the supplied fixture (N=91,p=13,q=7,b=3,h=65,E=195). Its open guarantee is

\[
|\widehat E-195|<6
\quad\Longleftrightarrow\quad
189<\widehat E<201.
\]

Throughout that interval the supplied rank is retained by \(\lceil\widehat E/91\rceil=3\), and

\[
\widetilde p=\frac{273-\widehat E}{6}\in(12,14).
\]

The nearest odd integer is therefore 13. The marked supplied estimates are 190, 195, and 200, with induced values \(83/6,13,73/6\). The open circles are deliberate: the interval endpoints produce ties in nearest-odd rounding and are excluded. The actual area has been supplied; the illustration does not compute it independently from 91.

## 2. A monotone candidate curve with a nonconvex join

Define \(\rho\) as the continuous, piecewise-linear interpolant through the prime-rank points

\[
(2,1),(3,2),(5,3),(7,4),(11,5).
\]

The figure is restricted to

\[
C_{91}(x)=(91-2x)\bigl(\rho(91/x)-1\bigr),
\qquad \sqrt{91}<x<91/2.
\]

Its internal prime-ratio knots are

\[
(13,195),\quad(91/5,546/5),\quad(91/3,91/3).
\]

The first is the supplied selected point. The two endpoint circles show one-sided limits; neither endpoint belongs to the stated open domain. The JSON also lists the interpolation knot (x=91/11), with an explicit flag that it is outside the displayed domain.

When \(\rho(t)-1=\alpha t+\beta\) on a smooth piece,

\[
C_{91}(x)=\frac{\alpha91^2}{x}+91\beta-182\alpha-2\beta x,
\]

so

\[
C'_{91}(x)=-\frac{\alpha91^2}{x^2}-2\beta,
\qquad C''_{91}(x)=\frac{2\alpha91^2}{x^3}>0.
\]

Every open smooth piece is convex. The derivative limits at 13 are nevertheless

\[
C'_{91}(13^-)=-\frac{59}{4},\qquad
C'_{91}(13^+)=-\frac{47}{2},\qquad
\Delta C'=-\frac{35}{4}.
\]

The derivative jumps downward, which is incompatible with global convexity. The derivative at the join itself is undefined, so the graph uses two open circles. Monotonicity permits unique inversion of an independently supplied target value, but does not supply that target. The complete structural argument belongs to the accompanying area analysis.

## 3. The universal normalized cumulative-area parabola

A reflected super triangle has vertices \((-b,0),(b,0),(0,h)\). The cumulative physical area below height \(y\) is

\[
A(y)=2by-\frac bh y^2,\qquad0\le y\le h,
\]

and its total area is \(E=bh\). Setting \(u=y/h\) gives

\[
F(u)=\frac{A(uh)}E=2u-u^2,\qquad
F'(u)=2-2u,\qquad F''(u)=-2,
\qquad0\le u\le1.
\]

Panel A uses three supplied fixtures: \(N=15,(b,h)=(1,5)\); \(N=91,(b,h)=(3,65)\); and \(N=143,(b,h)=(4,117)\). Their markers coincide with the same curve. The JSON records exact cumulative-area values at \(u=0,1/4,1/2,3/4,1\).

Only the physical interval \([0,1]\) is plotted. The algebraic quadratic has a vertex at \((1,1)\); transforming that normalized height to physical height requires \(y=hu\), and therefore the selected scale \(h\). The physical derivatives retain that scale:

\[
A'(y)=\frac EhF'(y/h),\qquad
A''(y)=\frac E{h^2}F''(y/h).
\]

No extension of the quadratic past its physical interval is displayed as cumulative area. The broader invariance and moment results are in `invariant_analysis.md`.

## Reproduction and review

Run from the directory containing the source:

```sh
python make_forward_figures.py
```

The script requires Python, Matplotlib, and NumPy. It accepts no arguments and recreates exactly these three PDF/PNG pairs plus `illustration_data.json`. Exact fixture assertions run before the figures are written. The JSON flag `all_exact_illustration_assertions_passed` records that those assertions passed on generation; the general theorems remain proved claims in the analysis notes rather than conclusions from plotting.

Every final vector PDF was rasterized and visually reviewed. The review checked the panel titles, mathematical annotations, open endpoints, legends, derivative jump, physical-domain limits, x-axis labels, and footer text. Text is readable and no annotation or label is clipped or overlaps another label.

For a paper that supplies its own figure heading and caption, the common LaTeX crop `trim=0 54 0 60,clip` removes the standalone title, subtitle, and footer lines while preserving both panel titles and the axis labels. The first footer is positioned below the crop even when its formula contains an accent. Full uncropped figures remain suitable for separate viewing. Cropping is only a presentation choice; it does not change the plotted data.

The figures demonstrate exact identities and conditional accuracy guarantees on fixed supplied examples. They do not establish a fast selected-measurement evaluator from (N), a general factorization algorithm, or an empirical scaling claim.
