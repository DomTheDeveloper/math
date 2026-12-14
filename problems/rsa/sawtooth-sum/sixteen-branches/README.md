# Sixteen branches from N

Dom the Developer · 14 December 2026

[Interactive plots](https://domthedeveloper.com/math/problems/rsa/sawtooth-sum/sixteen-branches/) · [Proof](paper.pdf) · [Animation](animation.mp4) · [Offline version and checks](checks.zip)

Open index.html for the interactive plots. Direct mode sends the branches in from all four quadrants. Recoil preserves repeated turns. The vertical asymptote option makes the x coordinates approach the same lines at both infinite heights. The renderer compresses distances separately about each reference point. Only V is the actual product vertex.

The point evaluator assumes N is the product of two distinct primes. It takes no factors or guide positions. Each call returns four horizontal pairs in L, V, T, R order. Combine either side with either height for the four curves at each opening.

```python
from fractions import Fraction
from verify import point

f = point(91, Fraction(1, 16))
print(f.left, f.right)
print(f.below, f.above)
# Four points at the product vertex, index 1 in the tuples.
print([(x, y) for x in (f.left[1], f.right[1]) for y in (f.below, f.above)])
```

Pass mode="cubic" for the recoil variant or vertical=True for asymptotes at both infinite heights. Use integers or fractions for exact rational inputs. Evaluation time is polynomial in the combined lengths of N and the ordinary numerator and denominator. This does not prove polynomial time to recover the addresses from the length of N alone. Section 4 of the paper gives the exact stage threshold and a lower bound for this family.

Run `python verify.py` using Python 3.10 or later with assertions enabled. It recreates results.json and trace.csv using the standard library. The census includes every distinct-prime product through 65,535. The trace shows selected positions at N = 91. The independent truth data in the audit never enter point().

Run `python figure.py` to regenerate panels.tex. Compile paper.tex twice using XeLaTeX with panels.tex in the same directory. The reference values used to place the axes do not enter the branch functions. The PDF includes the full formulas and proofs.
