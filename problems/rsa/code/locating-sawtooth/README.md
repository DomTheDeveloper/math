# Reproduce the sawtooth figures

**Dom the Developer · December 6, 2026**

Run with Python 3, NumPy, and Matplotlib:

~~~bash
python3 make_figures.py
~~~

The script writes the two paired publication figures (PDF, SVG, PNG) to the [paper figure directory](../../papers/locating-sawtooth/figures/) and exact JSON/CSV data to the [artifact directory](../../artifacts/locating-sawtooth/).

It uses the supplied illustrative pair 13, 7 and exact rational arithmetic for the crossings. It also checks the 115 counterexample. It is a diagram generator with bounded examples, not an implementation of a general N-only selector.
