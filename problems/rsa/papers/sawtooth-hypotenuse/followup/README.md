# Selecting the Sawtooth: Triangles and the Middle-Tooth Test

**Dom the Developer** · December 6, 2026

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Reading page](index.html) · [Complete source](source.zip) · [Exact verification](verification.json)

This follow-up extends [An Almost-Integer Hypotenuse](../) to the other guides and to every sample on a tooth. It proves a sharp rounding theorem, derives an exact higher/lower distance target, and tests the literal middle-tooth proposal. The geometry gives exact recovery targets. A fast evaluator that obtains the required true-vertex distances from the input integer alone remains unresolved.

The original four-page hypotenuse paper and the [five-page calculus companion](../../sawtooth-calculus/) remain separate publications. The follow-up includes written proofs, exact checks on fixed supplied prime pairs, and reproducible figures. It makes no new formal-proof or large-input runtime claim.

## Coordinate convention

For distinct primes \(p>q\), let \(N=pq\), \(r=\pi(p)\), \(s=\pi(q)\), and

\[
B_r=\frac{(r-1)(r-2)}2,\qquad C_r=B_r+r-1.
\]

The row samples are \(W_j=(B_r+j,pP_j)\), where \(P_j\) is the \(j\)-th prime and \(1\le j<r\). The selected vertex and guides are

\[
V=(B_r+s,N),\quad L=(B_r+1,2p),\quad
T=(C_r,pp_-),\quad R=(C_r+1,2p_+).
\]

Lengths use the numerical coordinate metric \(dx^2+dy^2\). The figures use different display scales on the axes. A hypotenuse is a straight chord with specified endpoints; distance to an entire vertical line is instead a horizontal distance.

## 1. Every nonzero chord on the selected tooth works

For another row sample associated with a prime \(t\ne q\), set

\[
a=|\pi(t)-\pi(q)|,\qquad b=p|t-q|,\qquad H=\sqrt{a^2+b^2}.
\]

The sharp uniform result is

\[
0<H-b\le\sqrt{26}-5<0.1.
\]

Equality occurs only on row \(5\), between the samples for smaller primes \(2\) and \(3\). Consequently,

\[
\operatorname{round}H=b,\qquad \gcd(N,\operatorname{round}H)=p.
\]

A certified absolute error at most \(1/4\) in the raw hypotenuse still suffices. This covers the left triangle, the top triangle when nondegenerate, and every other distinct sample on the row. Adjacent samples satisfy the particularly simple identity \(H^2=(pg)^2+1\), where \(g\) is their prime gap. A zero-length chord gives \(\gcd(N,0)=N\) and is excluded from the nontrivial recovery statement.

The right guide belongs to the next row, so the same theorem does not apply. For \(N=21\), \(V=(5,21)\) and \(R=(7,22)\), giving \(H_R=\sqrt5\), whose rounded value \(2\) differs from its vertical leg \(1\).

![The three guide triangles for N=91](figures/guide_triangles.png)

## 2. Interpolated crossings share the pattern

Let \(m\) be any candidate row prime, let \(A=(B_m+j,mt)\) be any sample anchor on that row, and let \(W=(w,N)\) be its ascending interpolated crossing of integer height \(N\). Convexity of the norm on each segment gives

\[
0\le |W-A|-|N-mt|\le\sqrt{26}-5.
\]

Therefore

\[
\operatorname{round}|W-A|=|N-mt|,
\qquad
\gcd(N,\operatorname{round}|W-A|)=\gcd(N,mt).
\]

This identity also holds on incorrect candidate rows. Its gcd can reveal a factor if either chosen anchor prime already divides \(N\), but it does not determine which anchor to choose or provide a higher/lower direction. At the left anchor, \(t=2\), the usual inversion returns the candidate prime \(m\), including when \(m\) is not a factor.

This is a proof about the particular near-integer fingerprint, not an impossibility theorem for every geometric or arithmetic approach.

There is also an exact membership test. For an eligible candidate prime row, the squared left hypotenuse is an integer if and only if its crossing address is an integer, which holds if and only if the row prime divides \(N\). Indeed, its vertical leg is an integer and its horizontal leg is rational; a rational number whose square is an integer is itself an integer. Integer crossing addresses are sample endpoints. This recognizes a product vertex, but supplies no direction toward a different row.

## 3. A precise middle-tooth target

Write the true vertex as \(V=(x_*,N)\). For known anchors \(A=(a,\alpha)\), \(B=(b,\beta)\), with \(b>a\), let \(d_A,d_B\) be their distances to that true vertex. The corrected squared-distance difference is

\[
K_{AB}=d_A^2-d_B^2-\big[(N-\alpha)^2-(N-\beta)^2\big]
=2(b-a)\left(x_*-\frac{a+b}{2}\right).
\]

For the top and next-row guides of a candidate tooth,

\[
T_m=(C,mm_-),\qquad R_m=(C+1,2m_+),
\]

this becomes

\[
K_{TR}=2x_*-2C-1.
\]

It is an odd integer. A positive sign means \(p>m\); a negative sign means \(p\le m\). A direct divisibility test can handle equality first. Certified error strictly less than \(1\) in this corrected squared-distance quantity preserves its sign. The two-anchor identity also gives the exact address once the corrected quantity is supplied.

The wider pair \(L_m,T_m\) has horizontal separation \(d\). After the candidate fails divisibility, its true contrast has magnitude at least \(d(d+2)\). This improves the permitted absolute error in the contrast. It does not compute that contrast from \(N\).

## 4. The literal middle-tooth substitution can reverse the direction

For \(N=51=17\cdot3\), the eligible candidate primes in \(\sqrt{51}<m\le51/3\) are exactly \(\{11,13,17\}\). All three rows cross the target height, so \(13\) is the literal middle tooth.

Its interpolated crossing is \(W=(162/13,51)\), while the true target is \(V=(17,51)\). The two corrected comparisons are

| Comparison | At the true vertex | At the candidate crossing |
| --- | ---: | ---: |
| Candidate row center, \(K_{LT}\) | \(32\) | \(-56/13\) |
| Candidate row boundary, \(K_{TR}\) | \(3\) | \(-79/13\) |

Both substitutions point toward the wrong half. The candidate left hypotenuse is \(\sqrt{105986/169}\approx25.04268545\); rounding its length gives \(25\), and the original inversion returns \((51-25)/2=13\), which is not a factor.

![The exact middle-tooth example N=51](figures/actual_middle.png)

A second exact trace uses the closer factor pair \(143=13\cdot11\). A lower-median search first chooses \(29\) and correctly keeps earlier candidates. Its next lower median is \(17\), where the true center contrast is \(-35\), while the substituted crossing contrast is \(145/17>0\). That step discards the correct row.

## 5. Three anchors and the arithmetic bridge

The row samples for smaller primes \(3,5,7\) are equally spaced. For squared distances \(K_3,K_5,K_7\) from any target point to these anchors on row \(m>7\),

\[
K_3-2K_5+K_7=2+8m^2.
\]

This exactly reveals the scale of the supplied anchor row. It cancels the target location and thus cannot itself select the unknown row.

There is an exact arithmetic bridge to the desired higher/lower decision. For an integer threshold \(m\ge\sqrt N\),

\[
p>m\iff q\le\left\lfloor\frac{N-1}{m}\right\rfloor.
\]

The finite-integral threshold from the calculus companion evaluates the right-hand predicate in principle. It provides an expression with a proven accuracy gap. The prescribed mesh has cost exponential in the bit length; no fast certified replacement is established here. An overall function may take only \(N\) and generate its thresholds internally, but all query evaluation, coordinate construction, and certification costs must still be counted.

An elementary exact reference is \(G_N(b)=\gcd(N,b!)\). Because \(b<\sqrt N<p\), this equals \(q\) if \(q\le b\), and \(1\) otherwise. Thus \(G_N(b)>1\) gives the same higher/lower answer. The compact factorial notation does not make evaluation a constant-cost operation; it gives another explicit formulation of the prefix problem.

## Reproducibility and evidence

Run the bounded exact checks with standard-library Python:

```sh
python verify_triangles.py
```

The script accepts no arguments, uses fixed primes through \(97\), and uses \(101\) only as a next-prime sentinel. Each target is constructed from supplied factors. It uses exact integers and rational arithmetic, writes [verification.json](verification.json), and reports no benchmark timings.

| Exact check | Cases |
| --- | ---: |
| Same-row chord checks, counting both orientations | 4,600 |
| Correct-row left crossings | 276 |
| False-row left crossings | 2,910 |
| Interpolated diagonals to every sample anchor | 54,266 |
| Three-anchor combinations, including wrong anchor rows | 6,300 |

The [verification note](verification.md) separates written proofs from finite checks. The complete derivations are in [geometry_results.md](geometry_results.md) and [midpoint_results.md](midpoint_results.md). The fixtures support transcription checking and exact counterexamples; they do not establish an asymptotic runtime claim or replace the written general proofs.

To regenerate figures, install [requirements.txt](requirements.txt), then run:

```sh
python make_triangle_targets.py
python make_actual_middle.py
```

See [FIGURES.md](FIGURES.md) for panel descriptions, [exact_examples.json](exact_examples.json) and [actual_middle.json](actual_middle.json) for figure data, and [publication_manifest.json](publication_manifest.json) for source hashes. Compile `paper.tex` with a LaTeX engine supporting the listed packages; the publication was built with Tectonic.

## Paths forward

The concrete targets are now a selected-row hypotenuse to absolute error \(1/4\), a corrected boundary contrast to error strictly below \(1\), or the equivalent finite-prefix decision with its certified integral gap. The next result must supply one of these from \(N\), uniformly over the promised inputs, with a justified total bit cost. Candidate crossing geometry alone does not meet that requirement; a new evaluator or a provably faster certified threshold method would.
