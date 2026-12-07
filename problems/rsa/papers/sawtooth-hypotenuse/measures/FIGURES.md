# Figure guide: base, height, angles, and reflected shapes

**Dom the Developer** · December 6, 2026

All figures use the single supplied toy pair \(p=13,q=7,N=91\). The script does not infer the factors from \(N\), implement an arbitrary-input solver, or measure a factorization runtime. Exact coordinates and rational values are recorded in [illustrative_measures.json](illustrative_measures.json).

## Notation and metric

This extension uses \(b\) for the horizontal base and \(h\) for the vertical height:

\[
b=\pi(q)-1=3,\qquad h=N-2p=65,\qquad H^2=b^2+h^2=4234.
\]

The original hypotenuse note used a different letter convention. Numerical lengths here use the Euclidean coordinate metric \(dx^2+dy^2\). Shape schematics deliberately scale the base and height independently so the constructions remain visible; no angle should be measured from those schematics. The separate unit-circle plot uses equal axis scales and therefore preserves the angle.

## Files and constructions

| Figure stem | Content |
| --- | --- |
| `shape_atlas` | Four panels comparing the original right triangle, its enclosing rectangle, the reflected super triangle, and a square with side \(b\). |
| `right_triangle` | The selected triangle with base \(3\), height \(65\), area \(195/2\), and perimeter \(68+\sqrt{4234}\). |
| `rectangle` | The two congruent halves are related by a half-turn about the midpoint \(M=(b/2,h/2)\) of their shared diagonal. Area \(bh=195\), perimeter \(2(b+h)=136\). |
| `super_triangle` | Line reflection across the altitude produces an isosceles triangle with full base \(2b=6\), height \(65\), area \(195\), and perimeter \(6+2\sqrt{4234}\). |
| `super_square` | A square with side \(b=3\), perimeter \(4b=12\), and area \(b^2=9\). The caption distinguishes a different convention in which the square side is \(2b\). |
| `angle_geometry` | Equal-scale unit-circle normalization, exact sine/cosine/tangent ratios, the complementary angle, and the super-triangle apex angle. |
| `whole_tooth` | The actual ascending piecewise linear row versus its endpoint triangle; a second panel compares the peak/reset triangle with the actual closed sawtooth polygon. |

Each stem has a vector `.pdf` and a high-resolution `.png` preview in [figures/](figures/). All PDFs have the sole author metadata **Dom the Developer**.

### The two reflection operations are different

For the equivalent right triangle with vertices \((0,0),(b,0),(0,h)\), the map
\[
(x,y)\longmapsto(b-x,h-y)
\]
is the half-turn about \(M=(b/2,h/2)\) that completes the rectangle. Reflection across the vertical line \(x=0\) instead produces the second half of the super triangle, whose apex is \((0,h)\) and whose base endpoints are \((-b,0),(b,0)\). The midpoint of that full base is on the reflection line.

### Angles

The base angle is \(\theta=\arctan(h/b)\), its complement is \(\varphi=\arctan(b/h)\), and the super-triangle apex angle is \(\gamma=2\varphi\). The displayed exact values include
\[
\sin\theta=\frac{65}{\sqrt{4234}},\quad
\cos\theta=\frac3{\sqrt{4234}},\quad
\tan\theta=\frac{65}{3},\quad
\tan\gamma=\frac{195}{2108}.
\]
Decimal angle labels are ordinary numerical illustrations, not certified arbitrary-precision measurements. The equal-scale figure does not make a claim about deriving these hidden selected quantities from \(N\) alone.

### The whole tooth is not a straight triangle

The supplied ascending row is
\[
(11,26),(12,39),(13,65),(14,91),(15,143).
\]
Its width is \(w=4\), and its rise above its left height is \(g=117\). The area of the straight endpoint triangle is \(wg/2=234\), while exact trapezoidal integration of the actual ascending row above \(y=26\) gives \(351/2\). The enclosing rectangle has area \(wg=468\).

The next reset point is \(R=(16,34)\). The straight triangle \(LTR\) has area \(553/2\). The closed polygon following the actual samples, then \(R\), then returning to \(L\), has area \(218\). Both differences are \(117/2\) in this fixture. These values are computed and checked with exact rational arithmetic in the source. The shaded gap is specific to this row; the figure does not assert that every prime-row polyline lies on the same side of its endpoint chord.

## Reproduction

Run:

```sh
python make_measure_figures.py
```

The script uses Matplotlib, NumPy, and the Python standard library. It writes seven vector figures, seven previews, and the single-fixture JSON beside the source. The seven previews were visually checked for labels, clipping, scale statements, reflection conventions, and exact numerical consistency.

## Paths forward

The diagrams specify the measurements to evaluate. A future evaluator must distinguish a measurement on the selected tooth from the same construction on a candidate tooth and include the cost of obtaining the base, height, prime indices, and any certified angular precision.
