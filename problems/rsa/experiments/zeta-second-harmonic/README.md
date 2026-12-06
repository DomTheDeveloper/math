# Second-Harmonic Bounds and the RSA Research Suite

**Dom the Developer**  
December 6, 2026

## Result and evidence status

This module incorporates the user-supplied abstract *An upper bound for the second harmonic of the zeros of the Riemann zeta function* as a conditional spectral research input. It supplies elementary finite-sample consequences, sharp synthetic examples, and a bounded numerical diagnostic. It does not supply a new factor of RSA-280, an exact sawtooth locator, or a faster general factoring algorithm.

The screenshot explicitly assumes RH and GRH for Dirichlet L-functions. A second search found an exact-title reference describing a 27-page December 2026 manuscript, but the original PDF, author, version, and publication identifier remain unavailable. The secondary note explicitly says that the manuscript was not copied into its repository. This is a provenance lead, not verification of the analytic theorem. The byline above belongs to this integration note, not the source manuscript. See the updated [source record](source.json).

The follow-up adds a comparison of four primary research papers, an exact audit of the December 2 KeyBreak parameter schedule, and derivations for the suite's actual coefficient observable. At 928 bits the published schedule fails its necessary guard for constructing descent levels. The transfer derivations identify the additional zero weights and coefficient accuracy needed; no factor of RSA-280 has been obtained.

The further compression study proves sharp bandwidth-versus-variation bounds for normalized positive, real signed, and complex linear filters. Exact rational constructions attain the signed bounds. A separate source audit identifies the missing evaluators in existing suite modules and corrects a first-harmonic summary: two full-size coarse readings certified no midpoint directions. The acceleration literature supplies rigorous related algorithms, but the inspected results do not close the individual-coefficient evaluation gap.

| Component | Evidence status |
| --- | --- |
| Claimed asymptotic constants 8/9 and 15/16 | Transcribed from the supplied abstract; conditional; full proof unavailable |
| Finite occupancy and dispersion implications below | Elementary written proofs from an explicit finite moment bound |
| Sharpness and aliasing examples | Exact synthetic constructions; separately checked by bounded enumeration |
| First 64 computed zeta zeros | Approximate numerical diagnostics, with a precision repeat |
| Semiprime-specific factor information | No new certified information supplied by this module |
| Published finite parameter schedule | Exact rational audit at eight fixed input sizes; analytic theorem not verified |
| Coefficient transfer | Written identities and error implications, with separate exact and numerical checks |
| Effective coefficient enclosure | Unconditional analytic error bounds; numerical use requires certified evaluation errors |
| Filter compression | Sharp written bounds for a stated linear-filter class; exact rational primal and dual examples |
| Existing evaluator audit | Pinned source review; no Lean replay or target computation |
| Lean formalization | Not performed; no kernel-checked claim is made |

[Research note (PDF)](paper.pdf) | [LaTeX](paper.tex) | [Source record](source.json) | [Diagnostic](diagnostic.py) | [Checks](verify.py) | [Numerical results](results.json) | [Verification receipt](verification.json)

## 1. The quantity being bounded

Reserve $N=pq$ for a semiprime. Write $Z(T)$ for the number of nontrivial zeta zeros, with multiplicity, whose ordinates satisfy $0<\gamma\le T$. The screenshot uses $N(T)$ for this count; it is unrelated to an RSA modulus.

Under the stated hypotheses, put

$$
\rho_j=\tfrac12+i\gamma_j,\qquad
u_j=\frac{\vartheta(\gamma_j)}{\pi},\qquad
w_j=\chi(\rho_j)^2=e^{-4i\vartheta(\gamma_j)}=e^{-4\pi i\nu_j}.
$$

Here $\chi$ is the factor in the functional equation of the ordinary Riemann zeta function, rather than a selected Dirichlet character modulo $N$. The Riemann-Siegel phase convention and its relation to the functional equation are standard [1]. The screenshot claims

$$
\left|\frac{1}{Z(T)}\sum_{0<\gamma_j\le T}w_j\right|
\le \frac89+o(1).
$$

The leading constant is a bound on an aggregate Fourier coefficient. It is not an 8/9 factor-recovery success rate, an 11.11 percent improvement in factor prediction, or an error bar for a prime's position. As $T$ grows, the displayed right side tends to $8/9$, not to zero.

No explicit remainder or effective threshold appears in the screenshot. A finite computation cannot replace $8/9+o(1)$ by $8/9$. Below, $c$ always means a separately justified finite bound satisfying $0\le c\le1$.

## 2. A sharp finite occupancy theorem

Let $\nu_1,\ldots,\nu_m$ be real numbers, $m>0$, and assume

$$
\left|S_2\right|\le cm,\qquad S_2=\sum_{j=1}^m e^{-4\pi i\nu_j}.
$$

For a fixed real $a$, let $k$ of the points lie on the half-spacing lattice $a+\tfrac12\mathbb Z$. All of these $k$ points have the same second-harmonic phase $z=e^{-4\pi ia}$. The remaining $m-k$ unit vectors have sum of absolute value at most $m-k$. The reverse triangle inequality therefore gives

$$
|S_2|\ge k-(m-k)=2k-m.
$$

Combining this with the assumed upper bound proves

$$
\boxed{\frac{k}{m}\le\frac{1+c}{2}.}
$$

If the source theorem is valid and supplies $c(T)=8/9+\varepsilon(T)$, its stated lattice consequence follows:

$$
\frac{k}{m}\le\frac{17}{18}+\frac{\varepsilon(T)}2.
$$

**Sharpness.** With a=0, take 17 points with second-harmonic phase $+1$ and one with phase $-1$. Their sum is 16, so its normalized absolute value is exactly $8/9$, while 17/18 of the points occupy the selected half-lattice. The unfolded points can all be distinct: use different points of $a+\tfrac12\mathbb Z$ for the first group and one point of $a+\tfrac14+\tfrac12\mathbb Z$ for the second. Consequently, the constant 17/18 cannot be improved from this single moment inequality alone. These are synthetic real configurations, not claimed configurations of actual zeta zeros.

## 3. Neighborhoods and average dispersion

The same argument controls a thin neighborhood of a half-lattice. Suppose $k$ points lie within distance $\delta$ of $a+\tfrac12\mathbb Z$, where $0\le\delta<1/4$. Project onto $z=e^{-4\pi ia}$. Each nearby point contributes at least $\cos(4\pi\delta)$, and every remaining point contributes at least $-1$. Thus

$$
cm\ge \operatorname{Re}(\overline z S_2)
\ge k\cos(4\pi\delta)-(m-k),
$$

which proves

$$
\boxed{\frac{k}{m}\le
\min\left(1,\frac{1+c}{1+\cos(4\pi\delta)}\right).}
$$

This bound is nontrivial only when $\cos(4\pi\delta)>c$. At $\delta=0$ it reduces to the exact occupancy theorem. A finite numerical evaluation of this formula inherits the quality of the supplied $c$ and its arithmetic; it is not itself an interval certificate.

There are also useful dispersion identities. For every unit complex number $z$,

$$
\frac1m\sum_j|w_j-z|^2
=2-\frac2m\operatorname{Re}(\overline z S_2)
\ge2(1-c).
$$

Moreover,

$$
\sum_{j,k}|w_j-w_k|^2
=2m^2-2|S_2|^2
\ge2(1-c^2)m^2.
$$

If a finite bound with $c=8/9$ were supplied, these right sides would be $2/9$ and $34m^2/81$, respectively. For the source's asymptotic statement the remainder must be retained. These results describe average spread of unit phases, not individual locations.

## 4. Why cancellation does not select a tooth

A completely cancelled second harmonic still allows a rigid pattern. Take equal multiplicities at

$$
\nu=0,\;\tfrac14,\;\tfrac12,\;\tfrac34.
$$

Then

$$
\frac1m\sum_j e^{-4\pi i\nu_j}=0,
\qquad
\frac1m\sum_j e^{-8\pi i\nu_j}=1.
$$

The second harmonic vanishes while the fourth is fully aligned. Nor can the second harmonic confine an individual point: for every real $a$,

$$
e^{-4\pi ia}+e^{-4\pi i(a+1/4)}=0.
$$

Any chosen phase can be included in an exactly cancelling pair. Also, replacing any $\nu_j$ by $\nu_j+r_j/2$, with integer $r_j$, leaves its second-harmonic contribution unchanged. The statistic loses absolute position information.

These synthetic phase examples establish a precise limitation of an inference from the moment inequality alone. They do not establish a general impossibility theorem for spectral approaches to factoring; additional arithmetic structure could change the available information.

## 5. Twists and short intervals

The abstract separately claims a bound $15/16+o(1)$ for the normalized twisted sum

$$
S_{2,x}(T)=\sum_{0<\gamma_j\le T}
\exp\!\left(i\gamma_j\log x-4i\vartheta(\gamma_j)\right),
$$

uniformly when $x$ lies in a fixed compact subset of $(0,\infty)$. A finite bound $|S_{2,x}|\le cm$ yields the same unit-phase occupancy lemma. For $c=15/16$, the corresponding constant is 31/32. This concerns alignment of the twisted phases, not automatically the original half-spacing lattice.

A family $x=N\to\infty$ is not contained in one fixed compact subset. For one fixed $N$, the singleton $\{N\}$ is compact, but unspecified constants and thresholds may depend on it. That observation provides no input-uniform computational complexity guarantee. Even choices that keep $x$ in a fixed compact set still require a proved connection to the factors and an effective remainder.

The screenshot also mentions a short-interval version for $(T,T+H]$ with $H\ge T^{1/2+\delta}$. Its exact formulation, range of parameters, and remainder cannot be reconstructed from the abstract. This module does not use it as a finite exclusion rule.

## 6. Connection to the existing suite

The [existing spectral-cancellation note](../../papers/spectral-cancellation/paper.md) studies finite modular collision and prefix sums. The [ordinary-zeta experiment](../../code/signed-midpoints/first-harmonic/ordinary_zeta.py) instead evaluates a smoothed coefficient of $\zeta''/\zeta$ on the small inputs 35 and 143. Those objects are different from the source's second harmonic $\chi(\rho)^2$.

For example, an exact Dirichlet-series calculation in $\operatorname{Re}s>1$ gives, for distinct primes $p,q$,

$$
[N^{-s}]\,\frac{\zeta''(s)}{\zeta(s)}
=(\log(pq))^2-(\log p)^2-(\log q)^2
=2\log p\log q.
$$

The equality follows by multiplying the absolutely convergent series for $\zeta''$ and $1/\zeta$: at $pq$ the divisor terms have Mobius coefficients $1,-1,-1,1$, and the last logarithm is zero. The notation denotes the Dirichlet coefficient at $N=pq$. It explains why an accurately extracted coefficient would contain factor information. It does not make extraction inexpensive. At the existing program defaults, tau is 12N, the maximum height is 96N, and the mesh step is 0.20, giving approximately 480N positive-grid samples. Even its sample count is exponential in the bit length of N; the inner zeta evaluations add further work.

A usable connection from the new bound to either existing approach must prove how the specific observable and its errors transfer. Merely calling all of these expressions harmonic does not establish that connection. The present module records diagnostics separately and does not register its coefficient as an exact solver answer or a certified candidate exclusion.

A constructive factor-recovery result would need four ingredients:

1. An explicitly defined observable depending on $N$, computable without the unknown factors or equivalent advice.
2. A theorem connecting that observable to a factor, a sufficiently narrow interval, or a decisive comparison.
3. A uniform finite error bound, including truncation and numerical errors.
4. A total resource bound including zero generation, precision, setup, and decoding.

An estimate of the integer $p+q$ with certified absolute error below $1/2$ illustrates the required precision: it would identify that integer by rounding, and its defining quadratic would then determine the factors. The screenshot gives no such estimator or accuracy guarantee. This is a missing constructive connection, not a proved lower bound on factoring complexity.

## 7. Reproducible bounded checks

The Python diagnostic computes the first 64 zeta zeros at 40 and 70 decimal digits, then measures the normalized second harmonic and twists at $x=1/2,1,2$. Computation uses mpmath's documented zero and phase functions [2]. Repetition at higher precision measures numerical stability; it does not provide interval enclosures, certify completeness of a zero list, verify RH/GRH, or prove the source's asymptotic bound.

The synthetic verifier checks the sharp 8/9 and 15/16 examples, quarter-lattice aliasing, and a bounded exhaustive family of eighth-lattice phase multisets. The occupancy comparisons in that enumeration use integer arithmetic and squared magnitudes, rather than floating point approximations. These are regression checks for the finite lemma and implementations; the general conclusion is established by the proof in Section 2.

Run from this directory:

```bash
python3 -m pip install -r requirements.txt
python3 verify.py
python3 diagnostic.py
```

The document exports can be rebuilt with `python3 build.py`, using Pandoc and a working pdfLaTeX installation. The saved JSON reports record the exact command parameters, versions, measured values, precision comparisons, and timing scope. Numerical values are descriptive observations, never a finite-height pass/fail test against the source's unspecified $o(1)$. No RSA factor-recovery trial is represented by these phase checks.

### Recorded observations

| Statistic on the first 64 computed zeros | Normalized modulus at 70 decimal digits |
| --- | ---: |
| Second harmonic, x = 1 | 0.0940862080846576790 |
| Fixed twist, x = 1/2 | 0.1012846614071554251 |
| Fixed twist, x = 2 | 0.0516352396194283144 |

The largest absolute coefficient difference between 40- and 70-digit runs was approximately 1.103e-39; the maximum ordinate difference was approximately 4.597e-38. These values measure precision repeatability, not a certified error radius. The exact verifier checked 43,757 eighth-lattice compositions, 262,542 rational-bound hypotheses, 1,680 rational antipodal identities, both sharpness constructions, and 43 invalid inputs. All applicable finite occupancy conclusions and implementation checks passed.

## 8. Cost accounting

Use the project's ledger $(T_{\mathrm{build}},T_{\mathrm{setup}},T_{\mathrm{online}},T_{\mathrm{verify}},S_{\mathrm{index}},S_{\mathrm{peak}})$. For this module, generating the zero list is the build cost; evaluating phase data is setup; summing a selected fixed twist is online work. The repeat at higher precision and exact synthetic checks belong to verification. This implementation uses no persistent lookup index and regenerates zeros on every run. Saved zero values are experimental output, not a reused index. Temporary zero and phase lists are included in process peak memory, whose measurement scope is stated.

The recorded run used Python 3.12.16 and mpmath 1.3.0. Times are wall-clock seconds in the execution environment and are descriptive single-run measurements.

| Ledger entry | Measured value and scope |
| --- | --- |
| Build | 2.582533 s to generate 64 zeros at 40 digits |
| Setup | 0.005410 s for phase values |
| Online | 0.002692 s for all three fixed-twist sums |
| Verification | 3.015374 s for the complete 70-digit rerun plus comparison |
| First answer | 2.590927 s, including build, setup, and all three sums |
| Persistent lookup index | 0 bytes; no saved index is read |
| Peak memory | 17,506,304 bytes of whole-process RSS, including interpreter |
| Separate finite checks | 0.250974 s; not included in the precision-repeat cost |

Sharing the first run's zeros and phases among the three fixed twists amortizes build plus setup to about 0.862648 s per twist, before online work. The complete two-precision diagnostic took 5.606607 s. These are costs of small spectral diagnostics, not RSA factoring times.

A single direct phase sum over $m$ stored terms requires $O(m)$ high-precision operations. Evaluating $r$ fixed twists directly takes $O(rm)$ such operations, plus the cost of logarithms and exponentials. These operation counts are not unit-cost bit-complexity bounds. Precision, zero generation, and any increased height are charged separately. Reusing a zero list can amortize its build cost, but the first answer must include that cost. The supplied theorem provides no algorithmic bound relating the required zero count or precision to $\log N$.

## Follow-up research and mathematical transfer

[Preprint comparison and parameter audit](literature/README.md) reviews the primary papers and their finite applicability. [Coefficient transfer derivations](transfer/README.md) gives proofs of the positivity, residue, conditioning, and Gaussian-response identities.

The [total smoothing-bias proof](enclosure/README.md), [finite quadrature theorem](enclosure/quadrature.md), and [explicit integer parameter schedule](enclosure/integer_schedule.md) give a complete analytic error budget. Numerical use requires certified evaluation errors. Both inverse-square-root and inverse-linear coefficient tolerances have direct grids of $\Theta(N(\log N)^2)$ nodes. A sufficient coefficient accuracy for every distinct-prime semiprime is now proved: error below $1/N$, followed by projection into the physical coefficient interval, gives factor-sum error below $1/4$. A fast evaluator remains unresolved.

The [filter-compression theorem](compression/README.md) gives sharp one-frequency bounds and exact signed extremizers, with a separate worst-case error-amplification identity. The [acceleration literature review](literature/acceleration.md) distinguishes reusable zeta evaluation, smoothed prime counting, and model-specific superresolution. The [suite audit](audit/README.md) identifies which existing interfaces still assume the costly measurement. All eight follow-up notes are included in the HTML and PDF exports.

[Exact filter certificates](compression/verify_filters.py) · [Recorded filter checks](compression/results.json)

[Exact parameter-budget checks](enclosure/verify_bounds.py) · [Recorded budget checks](enclosure/bounds_results.json)

[Exact parameter audit](literature/parameter_gate.py) · [Audit results](literature/parameter_gate.json) · [Transfer checks](transfer/transfer_checks.py) · [Transfer results](transfer/results.json)

<!-- FOLLOWUP_NOTES -->

## Paths forward

**Source verification.** Obtain the full PDF, author identity, version, and citation. Check the proposed analytic proof and its precise hypotheses before using it as a trusted theorem.

**Effective form.** Establish an explicit remainder $E(T,x)$ and threshold on the parameter domain actually needed. A formal statement should expose these assumptions instead of hiding them in an evaluator.

**Constructive connection.** The enclosure theorem now bounds the analytic errors of the direct coefficient observable. Certified node evaluations and an improvement to its exponential sample count remain necessary. Any use of the new harmonic theorem must improve this actual weighted computation with an effective error guarantee.

**Filter compression.** A signed filter proposal must control the complete off-target sum, construction cost, evaluation error, and cancellation. The sharp one-frequency norm bound is a design constraint, not a lower bound for general algorithms. Its additional precision cost grows as the logarithm of the variation, so large variation alone does not settle runtime.

**Bounded validation.** Freeze parameters before comparison, charge all precomputation and precision, and test the proposed observable on independently generated small cases. Report exact recovery separately from descriptive correlation. Scale only when the correctness and resource bounds justify doing so.

**Complexity target.** A polynomial-time claim requires polynomial total cost in the input bit length, with the needed error guarantee. A claimed improvement over a general factoring baseline needs the full asymptotic and measured comparison; a constant decrease in one Fourier bound is insufficient on its own. No such speedup is established here.

## References and provenance

[1] NIST Digital Library of Mathematical Functions, [Section 25.10: Zeros](https://dlmf.nist.gov/25.10) and [Section 25.18: Methods of Computation](https://dlmf.nist.gov/25.18). These support standard definitions and computational background, not the new 8/9 claim.

[2] mpmath documentation, [Zeta functions, L-series and polylogarithms](https://mpmath.org/doc/current/functions/zeta.html). Numerical implementation reference.

[3] User-supplied screenshot titled *An upper bound for the second harmonic of the zeros of the Riemann zeta function*, received December 6, 2026. Author, publication date, version, and full-source URL not verified. [Machine-readable provenance](source.json) records the screenshot SHA-256, claimed constants, assumptions, and unresolved source fields. The source image remains the user-supplied attachment; its private attachment identifiers are not published.
