# Reproducing the exact evidence

**From Coordinates to Certificates**

**Shared-Base Inputs, Controlled Flows, and Binary Multiplier Energies**

**Dom the Developer · December 9, 2026**

Run from the publication directory with Python 3.10 or later. Both exact verifiers require only the standard library.

~~~sh
python3 code/verify_structure.py --check
python3 code/verify_binary_formation.py --check
~~~

Each script accepts only --write and --check, with checking as the default. Neither exposes an arbitrary-modulus, search-budget, annealing, or unknown-target interface. Explicit requirements keep the checks active under Python optimization.

## Restricted-family recovery

The [public fixture file](../data/public-proth-fixtures.json) contains the same two constructed products at each of 128, 256, 512, 1024, 2048, and 4096 bits as the earlier coordinate publication. Its SHA-256 is

~~~text
19521c1c9f310877da687b510fa38ea8f9c8be9fc9f6219defda3fc5423db143
~~~

The function recover_published_format receives N alone. It derives B = 2^(bit_length(N)/2 − 32) from the public format and applies

$$T=(N-1)/B,\quad R=T\bmod B,\quad H=\lfloor T/B\rfloor.$$

The carry is one exactly when H > BR. Thus S = R + cB and P = H − c give the coefficient sum and product. One exact integer square root of D = S² − 4P reconstructs the coefficients and the factors. The function checks the advertised coefficient bounds, factor lengths, and product, then returns J and the singleton interval [J,J].

No reference factor, coefficient, or prime certificate is supplied to or accessed by that function. Only after it returns does the caller read the stored references, verify both Proth witnesses, compare factors, and check the product and coordinate inverse. Reconstruction counts are separate from these later checks.

The [structure report](../data/structure-checks.json) records 12 successful recoveries and singleton certificates and 24 prime checks. Both 4096-bit cases have 2048-bit factors. Their discriminants have 55 and 57 bits, and their coefficient differences have 28 and 29 bits.

The generic toy identity checks every ordered pair 0 < a,b < B for B = 2 through 32: 10,416 pairs, including 496 equal-coefficient cases. Carry-zero and carry-one counts are 4,960 and 5,456. Primality is not claimed for every toy product.

~~~sh
python3 code/verify_structure.py --write
python3 code/verify_structure.py --check
~~~

Regeneration writes the result file and leaves the source fixtures unchanged. It creates no new large fixture population. The recovery succeeds under the shared-base promise because N exposes the small coefficients' sum and product; it does not measure general balanced-semiprime retrieval difficulty.

## Binary multiplication formation

The logical energy is constructed from N and a prescribed register width m. Four input pins enforce odd m-bit factors; output pins set the product register to N. The fixed examples are (35,3), (143,4), (899,5), and (3599,6). Literal construction is capped at six factor bits.

For each toy input, the verifier enumerates all factor-register bitstrings, computes the internal state by forward multiplication, and checks the AND, full-adder, input-pin, and output-pin energies.

| Check in the [binary report](../data/binary-formation-checks.json) | Count |
|---|---:|
| AND truth-table rows | 8 |
| Full-adder truth-table rows | 32 |
| Toy formations | 4 |
| Canonical input assignments | 5,440 |
| Zero states | 8 |
| Single-variable flips from zero states | 932 |
| Terminal-carry zero checks | 30,912 |

The zeros comprise both factor orders for each input and give singleton J certificates. Wrong-input examples and energy histograms are retained.

All internal bitstrings are not exhaustively enumerated. Zero-state completeness relies on local truth tables, unique zero-energy gate outputs for fixed inputs, and the feed-forward order. Single-variable flips test immediate neighbors, not global convergence.

The literal architecture has 5m² + 2m variables and 3m² + 2m + 4 local penalty functions before expansion. At m = 2048 the counts are 20,975,616 and 12,587,012. This is a count-only calculation; no large circuit is built or simulated.

~~~sh
python3 code/verify_binary_formation.py --write
python3 code/verify_binary_formation.py --check
~~~

The ideal static threshold h < 1 certifies an actual binary assignment, or a diagonal energy eigenstate with that energy. A low ensemble or quantum mean energy is not the same certificate. Coefficient-error bounds are confined to the stated classical diagonal energy model. No annealing, physical dynamics, global optimization, or unknown large-factor search is performed.

## Flows, figures, and manuscript

The Riccati-flow result is a written theorem, not an apparatus test. Its parameters come from D extracted from N. The unknown reference root must not be supplied as a controller parameter. Plots may use the analytic solution for illustration; they do not establish numerical certification or measured runtime.

The normalized flow also has parameters computed from D alone. It limits state range and response rate while requiring accurate coefficient programming and readout. Those accuracy requirements retain their physical costs.

The continuous-potential theorem certifies a supplied low-energy point under balance and readout conditions. Neither verifier acquires such a point.

~~~sh
python3 figures.py
tectonic paper.tex
~~~

Figure generation uses the plotting packages imported by figures.py. Tectonic, or a complete compatible LaTeX installation, builds the manuscript. The [verification notes](../verification.md) distinguish proofs, exact checks, and floating visualizations. Final rendering, links, and artifact hashes belong in [verification.json](../verification.json).

## Scope and next steps

This package reports no new timing benchmark, physical measurement, general RSA retrieval result, or Lean kernel check. General certificate acquisition or efficient preparation of a valid binary state remains unresolved. A physical claim must also account for setup, coefficient programming, range, response rate, bandwidth, noise, readout, reset, and verification.
