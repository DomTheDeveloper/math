# Verification record

**Publication:** An Almost-Integer Hypotenuse

**Series/byline:** Selecting the Sawtooth — Dom the Developer

## Mathematical checks

- The coordinate difference eliminates the row offset and gives a = pi(q) − 1, b = N − 2p.
- Rationalization and the elementary odd-prime count prove 0 < H − b < 1/8 for q >= 3.
- The cases q = 3, 5, 7 and q >= 11 establish the sharp maximum sqrt(26) − 5, uniquely at N = 15.
- Quarter-unit hypotenuse error leaves a strict rounding margin. The equivalence theorem concerns approximate H, using explicitly represented outputs of O(log N) bits.
- The q = 2 case is treated separately as a degenerate triangle.
- The squared-length proposition includes a certified square-root allowance: an additional error of at most 1/16 leaves total distance from b below 7/16.
- The fixed-q derivative statements refer to a continuous extension of each supplied-factor family; they do not provide branch selection.

The manuscript received an independent internal mathematical review. No efficient N-only evaluator is asserted, and the numerical examples are not performance measurements.

## Data and document checks

- Data contain 276 supplied pairs of distinct odd primes at most 97.
- The figure displays the excess via the stable expression a squared divided by H + b.
- Final PDF contains exactly four pages, with author metadata set to Dom the Developer.
- All four final rendered pages were visually reviewed. Text, equations, captions, and figures fit without clipping or overlap.
- The two print figures are vector graphics; the paper contains no raster images.
- The TeX build reports no overfull/underfull boxes or unresolved-reference warnings.
- Internal asset links in the publication page resolve. The calculus-companion link is intentionally relative to the sibling sawtooth-calculus publication.

## Rebuild environment

The supplied PDF was built with Tectonic. The local cached build used physical-font search paths for Latin Modern and Computer Modern extra sizes. A complete TeX installation can use the ordinary commands in the README.

NumPy 2.3.5 and Matplotlib 3.10.8 were used for the figures. Rebuilding on another font/package installation can change pagination.
