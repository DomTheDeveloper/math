# Selecting the Sawtooth: Certified Recovery and the GNFS Comparison

**Dom the Developer** · December 7, 2026

[Eight-page paper](paper.pdf) · [LaTeX](paper.tex) · [Reading page](index.html) · [Complete source](source.zip) · [Verification record](verification.md)

This follow-up strengthens the selected-area and rational-perimeter theorems, handles their exact endpoints, and includes the measurement evaluator in the complete bit complexity. It proves conditional applicability to distinct odd semiprimes of every bit length. It does not establish a fast evaluator from the public integer alone, a secure RSA-2048 factorization, or an unconditional improvement over the number field sieve.

## Setup and strongest area theorem

Let \(N=pq\) for distinct odd primes \(p>q\ge3\), and set

\[
n=\lfloor\log_2N\rfloor+1,\qquad b=\pi(q)-1,\qquad h=N-2p,\qquad E=bh.
\]

Here \(E\) is the selected rectangle or super-triangle area. The identity \(E/N\in(b-1,b)\) follows from \(1\le b\le(q-1)/2\).

**The area error budget doubles to \(\sqrt N\).** For any supplied rational \(M\) with \(|M-E|\le\sqrt N\), the rank is \(b=\lceil M/N\rceil\), and the rational center

\[
\widetilde q=\frac{2bN}{bN-M}
\]

satisfies the following strict bounds. Counts refer to the corresponding **open** interval.

| Factor-error radius | At most this many integers | At most this many odd integers |
| --- | ---: | ---: |
| \(n/2\) | \(n\) | \(\lceil n/2\rceil\) |
| \(r_n=\max\{2,n/5\}\) | \(\lceil2r_n\rceil\) | \(\lceil r_n\rceil\) |
| \(355\), when \(n=2048\) | \(710\) | \(355\) |

The [area audit](area_audit.md) proves the complete error transfer, the small-prime cases, and the rational constants used in the 2048-bit specialization. The normalized area \(\mu=E/N\) needs certified error at most \(2^{-1024}\) at 2048 bits. This describes 1024 binary fractional places of accuracy; it does not specify the total output length or the time to obtain it.

For \(0<\alpha\le1\), an input error of at most \(\alpha\sqrt N\) yields radius \(\alpha r_n\), or \(355\alpha\) at 2048 bits. Exact input, \(\alpha=0\), gives the exact algebraic identity and is treated separately.

The audit also gives a general rational-error enclosure and proves a restricted endpoint limitation for the particular rank-ceiling rule. No globally optimal precision threshold or factoring lower bound is asserted.

## Perimeter theorem and representation

Let \(c_N=\lceil\sqrt N\rceil\), and define the selected rational normalized perimeter

\[
R=h+\delta,\qquad \delta=\frac{b}{2c_N}.
\]

An elementary residue-class argument proves \(0<\delta\le1/6\). The [perimeter audit](reduction_audit.md) classifies equality exactly: \(N\in\{35,77,143,221,323,437\}\).

The known height lattice is \(\mathcal L_N=r+4\mathbb Z\), where \(r=(N-2)\bmod4\). The representation of an estimate determines its decoding guarantee:

| Supplied estimate | Guarantee |
| --- | --- |
| Rational \(\widehat R\), error at most \(23/12\) | Center by \(1/12\), then round to the nearest lattice point, choosing the smaller point on ties. The result is exactly \(h\). |
| Integer \(m\), error at most \(2\) | Center by \(1/2\). The nearest lattice point is uniquely \(h\); no tie occurs. |
| Rational \(\widehat R\), known error \(\varepsilon\ge0\) | The half-open interval \([\widehat R-\varepsilon-1/6,\widehat R+\varepsilon)\) contains \(h\) and at most \(\lceil\varepsilon/2+1/24\rceil\) lattice points. |

The rational \(23/12\) threshold is sharp for that particular centered rounding rule. It is not a maximal error allowance for every decoder: polynomially bounded error still leaves polynomially many candidates. The integer error-\(2\) protocol must not be applied to arbitrary rational outputs.

For \(q\ge2^{1023}\), an explicit prime-count bound improves the intrinsic excess to \(\delta<1/1024\). Rational error at most \(4095/2048\), centered by \(1/2048\), then gives strict distance below \(2\). This is a sufficient bound for the stated size promise, without a large-key experiment or a claim of optimality.

## Complete time complexity

The costs below use ordinary finite binary encodings and conservative schoolbook arithmetic. If \(M=a/d\), \(d>0\), has total numerator-denominator length \(B\), area postprocessing takes

\[
T_{\rm post}=O((n+B)^2+n^3),\qquad S_{\rm post}=O(n+B).
\]

Thus an evaluator with cost \(T_M(N)\) and output length \(B(N)\) would give

\[
T_{\rm total}(N)\le T_M(N)+O((n+B(N))^2+n^3).
\]

For a perimeter estimate with the stated linear encoding convention, the complete conditional bound is \(T_R(n)+O(n^2)\). The wider-error protocol costs \(O(L^2+Kn^2)\) after evaluation, where \(L\) is total input encoding length and \(K=\lceil\varepsilon/2+1/24\rceil\).

**Neither \(T_M\) nor \(T_R\) is bounded by this work.** In fact, the constant-accuracy perimeter approximation tasks and ordered factorization are polynomially interreducible on the promised semiprimes. The reverse reduction simply returns \(h\) from supplied factors; it computes neither a prime rank nor the scale. This identifies the missing computational task precisely.

## What the GNFS comparison establishes

The [complexity audit](gnfs_audit.md) gives primary sources, the input-size conversion, and the resource accounting.

| Comparison | Established benchmark or status |
| --- | --- |
| Standard GNFS | Heuristic \(L_N[1/3,(64/9)^{1/3}]\), constant approximately \(1.923\). |
| Coppersmith's many-polynomial variant | Smaller heuristic constant \(((92+26\sqrt{13})/27)^{1/3}\), approximately \(1.901883\). |
| *Fan Factories*, November 2026 working paper | At its stated \(L_N[1/3,1.923\ldots]\) preprocessing budget, reports a subsequent per-input constant approximately \(1.7929\), under its NFS heuristics and RAM model. This is a limited recent comparison, not an exhaustive survey. |
| Present selected-measurement approach | Polynomial conditional postprocessing; the evaluator cost remains unresolved. |

A uniform polynomial-time evaluator satisfying the measurement promise would yield a polynomial-time method on this family, with growth below every fixed positive \(L_N[1/3,c]\) benchmark. The evaluator premise has not been proved. NFS estimates are heuristic runtime models, not lower bounds. An asymptotic comparison also does not establish a finite 2048-bit crossover or justify hiding preprocessing and storage.

The 2048-bit statement concerns distinct odd **two-prime** moduli, including the equal-factor-bit-length class specified in [FIPS 186-5](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf). [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) additionally permits multiprime RSA; that wider class is not covered by these hypotheses. Algebraic applicability under a supplied accuracy promise is not a claim that deployed RSA has been broken.

## Figures, proofs, and reproducibility

![Certified area budget and error enclosure](figures/area_certificate.png)

![Perimeter error envelope and height-lattice tie](figures/perimeter_lattice.png)

The [figure guide](FIGURES.md), [figure source](make_certified_figures.py), and [illustration data](illustration_data.json) identify every supplied example and distinguish exact mathematical assertions from plotting coordinates.

The [fixed verifier](verify_certified.py) accepts no arguments. It checks 276 supplied odd-prime pairs through 97, with largest product 8633, using integer and rational arithmetic. It does not enumerate candidate intervals, search unknown inputs, generate cryptographic targets, or measure factoring performance. The [verification record](verification.md) explains each category and the distinction between proofs, finite checks, and symbolic constants.

From this directory:

```sh
python verify_certified.py
python make_certified_figures.py
tectonic --keep-logs paper.tex
```

The verifier uses only Python's standard library. Figure dependencies are pinned in [requirements.txt](requirements.txt). The [manifest](publication_manifest.json) hashes the release files; [source.zip](source.zip) contains those files and the manifest. Temporary build products and review images are excluded.

## Paths forward

A complete improvement theorem needs a uniform selected-measurement evaluator from \(N\), a proved accuracy guarantee for every promised input, finite output size, and an explicit bound on construction, arithmetic, precision, and space. A randomized proposal must also state its success probability and the meaning of its time bound. The comparison must include all resources in the same model. The present proofs neither supply that evaluator nor prove one impossible.

Previous papers remain available: [Sharper Measurements and the Selection Test](../forward/), [Base, Height, and Reflected Shapes](../measures/), [Triangles and the Middle-Tooth Test](../followup/), and the [original hypotenuse paper](../).
