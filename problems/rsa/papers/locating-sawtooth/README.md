# Locating the Sawtooth

**Coordinates, rotations, and the remaining selection problem**  
**Dom the Developer · December 6, 2026**

[Reading page](index.html) · [IEEE-style PDF](paper.pdf) · [LaTeX](paper.tex) · [Lean source](../../lean/projects/locating-sawtooth/LocatingSawtooth.lean) · [Formal scope and build](../../lean/projects/locating-sawtooth/README.md) · [Figure code](../../code/locating-sawtooth/make_figures.py) · [Exact data](../../artifacts/locating-sawtooth/exact-data.json)

The paper follows the same prime-product sawtooth at 0° and 90°, marks its exact product vertex, tooth peak, selected row start, and next row start, and proves the recovery implications of their coordinates.

## Exact feature equations

For \(N=pq\) with distinct primes \(p>q\), write \(r=\pi(p)\), \(s=\pi(q)\), \(B=(r-1)(r-2)/2\), and \(C=r(r-1)/2\). Let \(p_-\) and \(p_+\) denote the prime immediately before and after \(p\). The rotation is \((u,v)=(-y,x)\).

| Feature | Original point | Vertical guide at 0° | Fresh vertical guide at 90° |
| --- | --- | --- | --- |
| Exact product vertex \(V\) | \((B+s,pq)\) | \(x=B+s\) | \(u=-N\) |
| Tooth peak \(T\) | \((C,pp_-)\) | \(x=C\) | \(u=-pp_-\) |
| Left cavity / row start \(L\) | \((B+1,2p)\) | \(x=B+1\) | \(u=-2p\) |
| Right cavity / next row start \(R\) | \((C+1,2p_+)\) | \(x=C+1\) | \(u=-2p_+\) |

“Cavity” means the row-start feature. The earliest row starts need not be strict local minima. A fresh vertical projection after rotation differs from rotating an existing guide: \(x=c\) rotates to the horizontal guide \(v=c\).

## What is established

- Exact coordinate and rotation identities, including redundancy among the three row-boundary guides.
- A direct arithmetic reduction from the **selected** left-cavity coordinate to the factors:
  \[
  p=-u_L/2,\qquad q=N/p.
  \]
- Factor extraction from the correct peak height \(H=pp_-\) when \(q<p_-\):
  \[
  \gcd(N,H)=p.
  \]
  When \(q=p_-\), \(H=N\), so this gcd yields the whole input.
- The distinction between a discrete product sample and a fractional intersection of a drawn segment.
- The full eligible-row count for the example \(N=91\), and the \(N=115\) counterexample to selecting the first eligible tooth.

The 39-theorem Lean companion checks the algebraic and prime-product core under the hypotheses stated in its declarations. Its README and audit records identify the precise formal coverage. Analytic enumeration and complexity arguments in the paper must not be inferred merely from the existence of a compiled algebraic theorem.

## Examples and figures

For \(91=13\cdot7\), the four points are

\[
V=(14,91),\quad T=(15,143),\quad L=(11,26),\quad R=(16,34).
\]

![The map at zero and ninety degrees](figures/map.svg)

![Four feature guides in both orientations](figures/four-lines.svg)

There are nine eligible larger primes in the complete map for \(N=91\): \(13,17,19,23,29,31,37,41,43\). The overview displays a finite window containing the first four eligible rows.

For \(115=23\cdot5\), the row for \(13\) is already eligible but intersects at the fractional address \(14+6/13\). The true product sample lies in row \(23\) at address \(31\).

## What remains open

The known rotated vertex line is \(u=-N\). The selected row-start line is \(u=-2p\). The equations state what those coordinates mean; they do not provide an efficient general procedure for selecting the latter from \(N\).

A complete cost claim must include graph or index construction, setup, query time, verification, persistent storage, peak memory, and any exact prime-rank decoding. No fast general factor-recovery algorithm is established by this paper.

## Reproduction

- The published PDF was built from this directory with <code>tectonic paper.tex --keep-logs --keep-intermediates</code> (Tectonic 0.17.0). A complete TeX Live installation can instead use <code>latexmk -pdf paper.tex</code>; that alternative was not the engine used for this release.
- Run the linked Python figure script to regenerate the exact toy data and publication figures; it uses supplied factors for illustration.
- Follow the Lean project's README for the pinned toolchain, dependencies, build command, and axiom audit.

The included <code>IEEEtran.cls</code> retains its upstream license.

The [PDF build receipt](../../artifacts/locating-sawtooth/paper-build-receipt.json) records the tested compiler, output hashes, page count, and remaining diagnostics. The [compiler log](../../artifacts/locating-sawtooth/paper.log) accompanies it.

## Related records

The prime-row sequence is [OEIS A339116](https://oeis.org/A339116). The project uses \(I(6)=1\); OEIS lists the sequence with offset 2.

This coordinates-and-rotations note is distinct from the earlier [Locating the Sawtooth](../candidate-location/) paper on partial-stationarity lifts, source envelopes, and candidate budgets. Both are retained.

## Paths forward

1. Construct the correct coordinate \(u_L=-2p\) from \(N\) and prove the total cost in input bits.
2. Develop selected-peak evaluation and resolve its \(H=N\) case.
3. Require proposed selectors to distinguish every wrong eligible row in bounded examples while charging all construction and decoding costs.
