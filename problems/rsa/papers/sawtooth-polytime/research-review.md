# Research review and scope

**Locating the Sawtooth: The Polynomial-Time Question**  
**Dom the Developer — December 6, 2026**

## Outcome

The eight-page IEEE-style follow-up and four complete proof notes record
the investigation performed after the expanded calculus paper was published.
They establish the stated parameter, representation, geometry, reduction,
and quotient-block results. They do not establish a uniform polynomial-time
classical evaluator for the decisive prefix predicate.

## Mathematical review

- **Kernel parameters: PASS.** An independent review checked the explicit
  near miss, the necessary beta inequality, the fixed-accuracy penalty
  restrictions, and the sufficient lambda = N²U theorem, including constants
  and domains.
- **Geometry and algebra: PASS.** The complex projection proof and its
  one-variable quaternion/octonion extension were checked. The manuscript
  transcription of the phase-length argument, divisor strip, quotient
  grouping, parabola promises, and discrete suffix predicate was reviewed.
  Clarifications to endpoint domains and to the approximated parabola area
  were applied before the source was frozen.
- **Spectral analysis: PASS within its stated representation models.**
  The root review checked the coefficient identity, interior evaluation,
  poles, conditioning, positive aliases, finite Fourier filter, and
  approximation-degree arguments. An independent spot check of Propositions
  5–8 passed. Its requested explicit assumption, **even N >= 4**, was
  applied to the Fourier cumulative bound in both the complete note and
  manuscript. These are not lower bounds for arbitrary factoring algorithms.
- **Certificates and reductions: PASS.** The Boolean prefix and full
  factorial-gcd reductions, polynomial verification of witnesses, and
  polynomial-width factor-sum promise were reviewed. No reverse
  polynomial-time reduction is asserted for the full prefix divisor count.
- **Bit accounting:** The exact quotient-block prefix costs
  O(min(B,sqrt(N)) n²) with schoolbook arithmetic. Independent binary
  searches and repeated factor extraction cost O(sqrt(N) n³).
  These are proved upper bounds for the specified alternative evaluator,
  not measurements or a new best factoring result.

All these reviews were performed within this research session. They are
not external journal peer review. The new results have paper-level proofs;
no additional Lean formalization is claimed. The original coordinate
paper's separate 39-theorem Lean artifact remains distinct.

## Build and visual review

Build command:

```text
tectonic -X compile paper.tex --keep-logs
```

- Final build: **8 pages**, 136,324 bytes.
- No overfull boxes, undefined references or citations, or unresolved
  question-mark references were found. Three harmless underfull paragraph
  warnings remain in the included build log.
- Static source checks found no duplicate labels, missing citations,
  unbalanced environments, or remaining draft markers.
- All eight final pages were visually inspected. Equations, equation
  numbers, tables, columns, references, and the quaternion/octonion
  subsection are readable. No clipping, missing glyphs, overlap, or broken
  page continuations were found. The final references leave unequal column
  heights, which requires no correction.

Frozen source SHA-256:

```text
a10051f4fffe91b9bffd5bb01aaa6d7637ce3c10a38fb87ce1416732c78992b1
```

Final PDF SHA-256:

```text
34dda18a21a88bdb05a1ef19a1b14cb8dede666114ec26c9b76098ee09928344
```

## Published edition and execution record

The preceding ten-page calculus edition is live at
<https://domthedeveloper.com/math/problems/rsa/papers/universal-selectors/>.
PR 382 was merged at commit
`204ffc6cb19b7a2e5ddc5e88c2135d5d31c59ed7`. The Pages deployment succeeded,
and all 17 checked public URLs matched the reviewed files. These newest
follow-up results are supplied separately from that already published edition.

The published numerical record concerns **4087 = 61 × 67**, with 12
certified prefix queries, 957,135 callback evaluations, and approximately
3.823 seconds including validation in the recorded environment. No new
factoring benchmark was run for this follow-up. No cryptographic-size
factor recovery was performed, and no numerical caps were increased.

The adaptive numerical experiment, the prescribed high-order quadrature
cost proof, and the new exact quotient-block analysis are three separate
items. Their evidence and complexity claims must not be substituted for
one another.

## Integrity and reproducibility

The bundle includes the final PDF, TeX source, IEEEtran class, build log,
overview, this review, and all four complete proof notes. MANIFEST.json
records each other bundled file's byte count and SHA-256. The manifest
excludes itself; the ZIP excludes itself. All archive entries and hashes
were verified after creation. Rebuilding a PDF may change its binary hash
because PDF metadata can vary, even when its mathematical content agrees.
