# Triangles and the midpoint target

By Dom the Developer.

## Deliverables

`figures/triangle_targets.pdf` and `.png` contain the reviewed four-panel figure. Each panel is also supplied as its own vector PDF and PNG, so a paper can retain large labels:

1. `guide_triangles`: the three chords from V to L, T, and R for N = 91 = 13 × 7, with their right-angle projections and exact squared lengths.
2. `right_counterexample`: for N = 21 = 7 × 3, the right-guide triangle has horizontal leg 2 and vertical leg 1. Its hypotenuse is sqrt(5), whose integer part is 2 rather than 1.
3. `false_crossing`: for N = 115 = 23 × 5, the candidate row m = 13 crosses the level at W = (188/13, 115). The true vertex is V = (31, 115). The candidate peak/reset boundary is x = 15.5. The wrong candidate retains the nearly integer hypotenuse pattern and yields the wrong sign if W is substituted for V.
4. `anchor_identity`: a symbolic, conditional two-distance identity for adjacent candidate guides. The target address X is explicitly marked unknown.

The figures use supplied toy factors. They do not demonstrate an N-only evaluator. The mathematical lengths use the numerical coordinate metric; the displayed axes can have different scales.

## Exact checks

The prime-row ordering gives, for N = 91:

- L = (11, 26), V = (14, 91), T = (15, 143), R = (16, 34).
- H_L² = 4234, H_T² = 2705, H_R² = 3253.
- H_T = 52.00961449578337… and H_R = 57.03507692639679….

For N = 21, V = (5, 21), R = (7, 22), and H_R² = 5.

For the candidate m = 13 at N = 115:

- T_m = (15, 143), R_m = (16, 34), and C = 15.
- The candidate crossing is W = (14 + 6/13, 115) = (188/13, 115).
- Its left-cavity hypotenuse satisfies H(L_m,W)² = 1340674/169 and H(L_m,W) = 89.06729056461024996….
- Rounding gives 89, so the decoder returns (115 − 89)/2 = 13, which does not divide 115.
- The true target has D_T² = 1040 and D_R² = 6786.
- Subtracting the known vertical-square difference gives K(V) = 31, whereas K(W) = −27/13.

Here K(x) = 2x − 31. In the general adjacent-guide diagram,

    K = (D_T² − D_R²) − [(N − alpha)² − (N − beta)²]
      = 2X − 2C − 1.

This is a reconstruction identity conditional on distances to the true unknown target, not an algorithm for obtaining those distances.

## Reproduction

Run `python make_triangle_targets.py` with Matplotlib installed. The figures were generated with Python 3.12, Matplotlib 3.10.8, and NumPy 2.3.5. The script uses exact rational arithmetic for the counterexample coordinates and distance differences. `exact_examples.json` records the inputs, exact radicands, rational statistics, and high-precision decimal lengths.

All five original PDFs have one page, the sole author metadata Dom the Developer, and vector graphics without embedded raster images. The combined figure and all four individual PNG previews were visually reviewed.

## Added actual-middle-tooth counterexample

The separate `figures/actual_middle.pdf` and `.png` address the precise middle-tooth proposal. They retain all original figures and the N = 115 counterexample.

For the supplied odd distinct-prime semiprime N = 51 = 17 × 3, the possible larger-factor prime domain sqrt(51) < m <= 51/3 contains exactly 11, 13, and 17. All three candidate rows also cross y = 51: their peaks are 77, 143, and 221. Therefore m = 13 is the unique middle candidate even after filtering for a row crossing.

In that candidate row, L_m = (11, 26), T_m = (15, 143), and R_m = (16, 34). The interpolated crossing is W = (12 + 6/13, 51) = (162/13, 51), whereas the true vertex is V = (17, 51). The within-tooth center is x = 13 and the peak/reset boundary is x = 15.5.

- K_TR(x) = 2x − 31 gives K_TR(V) = 3 and K_TR(W) = −79/13.
- K_LT(x) = 8(x − 13) gives K_LT(V) = 32 and K_LT(W) = −56/13.
- H(L_m,W)^2 = 105986/169 and H(L_m,W) = 25.042685452533963675….
- Rounding the candidate hypotenuse gives 25; the decoder returns (51 − 25)/2 = 13, which does not divide 51.

Run `python make_actual_middle.py` to regenerate only this new figure and its independent exact fixture, `actual_middle.json`. It does not overwrite any of the five original figure pairs or `exact_examples.json`.
