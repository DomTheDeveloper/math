# Recent Preprints and a Finite Parameter Audit

**Dom the Developer**  
December 6, 2026

This review separates published mathematical claims from the finite arithmetic reproduced here. Four related papers clarify the available analytic and algorithmic ingredients. None of the sources reviewed supplies a verified RSA-280 factorization. Our concrete new check concerns a necessary parameter guard in KeyBreak's December 2 schedule: the prescribed values fail that guard at every audited bit length, including 928 bits. This restricts the applicability of that particular schedule without refuting its asymptotic theorem.

[Exact audit program](parameter_gate.py) · [Recorded arithmetic](parameter_gate.json) · [Coefficient-transfer analysis](../transfer/README.md)

## 1. Four related papers

| Paper and version | Mathematical object or claimed bound | Evidence and qualification |
| --- | --- | --- |
| Durkan, Hughes, and Pearce-Crump, arXiv:2601.18025v1, January 25, 2026 | Uniform asymptotics for a first-harmonic zero sum | Theorem 5 has three parameter regimes and transition errors; its statement does not assume RH |
| Cogentic, November 25, 2026 | Unconditional expected time $L_N[1/3,105]$, workspace $L_N[1/3,40]$ | Preprint claim; the official README promises a companion Lean release |
| Sulmone, Hexagon 2611.01427v1, November 30, 2026 | Conditional expected time $L_N[1/3,1.9431417]$ | RH, Dirichlet GRH, corrected KeyBreak estimates, and supporting analytic inputs; complete proof and cost transfer not replayed here |
| KeyBreak, Part III, December 2, 2026 | Conditional expected coefficient $1.943136523798923759$ | Dirichlet GRH, including RH; the published finite schedule is audited below |

### First-harmonic information

[Generalisations of the Landau–Gonek Theorem and Applications to Mean Values of Zeta](https://arxiv.org/html/2601.18025v1), by Benjamin Durkan, Christopher Hughes, and Andrew Pearce-Crump, studies

$$
S(X,T)=\sum_{T<\gamma\le2T}\chi(\rho)X^\rho.
$$

Theorem 5 is uniform for $X\ge1$ and $T>1$. Its three regimes meet at $X=T/(2\pi)$ and $X=T/\pi$; the displayed transition errors can match the main terms there. The formulas involve arithmetic sums weighted by the von Mangoldt function. This supplies useful analytic structure, but it concerns a different observable from the screenshot's $\chi(\rho)^2$ sum and the residue weights of $\zeta''/\zeta$. No inexpensive coefficient evaluator follows merely by identifying all three as harmonic expressions.

### Unconditional versus conditional factoring claims

The [official Cogentic README](https://github.com/google-research/google-research/blob/master/cogentic_research_papers/integer_factorization/README.md) and [paper](https://github.com/google-research/google-research/blob/master/cogentic_research_papers/integer_factorization/paper.pdf) claim a uniform, zero-error classical algorithm with effectively computable constants and certified complete factorizations. The README describes a complete Mathlib-only Lean formalization but places its release in a future companion submission. The inspected directory contained the README and PDF; an official released full formalization was not located. This review therefore does not claim to have replayed its proof. An asymptotic coefficient of 105 does not supply a measured runtime at 928 bits.

The [Sulmone preprint and provenance](https://hexagonmath.org/2611.01427v1) distinguish AI-reviewed paper arguments, Lean-checked finite ledgers, and conditional analytic formalization. Supporting inputs include the claimed Cureton–Thorner Dedekind-zeta zero-free strip and an RH-based smooth-number theorem. Formal ledgers do not verify the whole analytic chain. This review has not replayed the complete proof or cost transfer. No human referee review or cryptographic-size timing comparison is reported.

The [KeyBreak Part III PDF](https://github.com/ai4crypt/factoring/blob/main/factoring_multilevel_1.9431.pdf), titled *Provable Integer Factorization via Multilevel Descent III*, claims proper-divisor recovery in Theorem 1.1; Appendix H.2 extends the leading coefficient to complete factorization. It inherits the November 29 Part II sampler, descent estimates, and square certificate. Its number-field probes cite effective Chebotarev and Stark's odd-degree argument. These dependencies must be checked on their own terms. The abbreviated 1.9431365 rounds downward: use the exact endpoint or 1.9431366 for a shortened upper bound.

## 2. Exact audit of the published schedule

Appendix A.1–A.2, printed page 18, specifies the following decimal rationals exactly:

$$
\begin{aligned}
A&=0.8505916474054201826709022,\\
\delta&=1.0145263710679177180882196,\\
\kappa&=0.6035533905932737622004222,\\
R&=10^{24},\qquad m=2^{72}.
\end{aligned}
$$

The powers were checked visually in the PDF; plain text extraction can lose their superscripts. The mesh size is fixed before the asymptotic limit. It is not a measured operation count.

For input bit length $n$, put $m_b=\operatorname{bitlength}(n)$. The paper chooses the least odd $d\ge3$ satisfying $d^3m_b\ge\delta^3n$, then defines

$$
\begin{aligned}
t&=dm_b,& k_0&=\lceil\kappa d\rceil,\\
e_A&=\lceil At/\delta\rceil,&e_R&=\lceil Rt/\delta\rceil,\\
e_0&=\left\lfloor\frac{n-5}{2k_0}\right\rfloor-1.
\end{aligned}
$$

Before constructing the descent levels, the finite program checks

$$
\boxed{e_0>e_R\ge e_A\ge1.}
$$

The [primary RSA-280 challenge document](https://mysterytwister.org/media/challenges/pdf/mtc3-rsa-11-en.pdf), printed page 3, supplies the 280-digit integer. Its exact integer bit length is 928; that bit length is an arithmetic deduction, not a quoted statement from the document. Our standard-library Python audit uses `Fraction` throughout, checks each rounding inequality and the minimal odd degree, and reproduces independently reviewed values:

| Quantity | Exact value |
| --- | ---: |
| $n$ | 928 |
| $m_b,d,t,k_0$ | 10, 5, 50, 4 |
| $e_A$ | 42 |
| $e_0$ | 114 |
| $e_R$ | 49,284,081,149,481,266,337,878,756 |
| Required $e_0>e_R$ | False |

The same guard fails at all eight fixed audit lengths: 128, 256, 512, 928, 1024, 2048, 4096, and 8192. Every rounding check passes. The audit accepts no target modulus and performs no factor search. Large integers in its JSON are decimal strings to prevent rounding by consumers using binary64 numbers.

The conclusion is specific: this parameter witness cannot proceed to construct its descent levels under its stated guard at those sizes. Appendix A.5, page 21, provides for a deterministic backup and small-input trial division; pages 11 and 38 discuss interleaving trial division to ensure termination. A finite fallback is compatible with an asymptotic claim. This audit neither invalidates that claim nor excludes another schedule, and it gives no runtime estimate for either.

To reproduce the arithmetic, run `python3 parameter_gate.py` from the `literature/` subdirectory of this research module. The [JSON report](parameter_gate.json) pins the source PDF by Git blob SHA-1 and SHA-256. A later directory check also confirmed that PDF blob at [repository commit 989ffd0](https://github.com/ai4crypt/factoring/tree/989ffd080926a99a8202f0a30639a2e9068b67d1); its bytes are unchanged.

## 3. Provenance and what remains missing

The original second-harmonic screenshot remains a separate source. A [pinned external note](https://github.com/eliottcassidy2000/math/blob/c3f3ea98f89291a3e2d3d3970cb346ac2a78ad0e/05-knowledge/results/zeta_second_harmonic_tournament_moment_20261206/README.md) cites an exact-title, 27-page December 2026 manuscript, but the original PDF is absent from that repository. The reference is pinned to commit `c3f3ea98f89291a3e2d3d3970cb346ac2a78ad0e` and README blob `9ada3f6f42543e3d2a6a16667e1f17389df7e1b1`, matching the [source record](../source.json). This is a secondary provenance lead. The manuscript's author, primary publication date, venue, version, and full proof remain unverified. The first-harmonic paper is relevant background; it does not establish the screenshot's claimed $8/9$ bound. This note's byline does not attribute that manuscript to Dom the Developer.

The nearby factoring coefficients remain on the $L[1/3,c]$ scale, above the conventional heuristic GNFS coefficient $(64/9)^{1/3}\approx1.9230$. Smaller constants within these claimed guarantees do not establish polynomial time or a finite practical speedup. The [transfer note](../transfer/README.md) identifies the actual additional weights, precision, and resolution obligations for the suite's coefficient approach.

## Paths forward

Obtain and inspect the complete second-harmonic source. Replay available formal proofs at their actual theorem boundaries, preserving unproved premises. Derive an effective bound for the weighted observable used by a proposed recovery method, then establish finite parameters and total evaluation cost. Any new parameter schedule needs its own justification. Numerical correlation, exact ledger arithmetic, analytic proof, and recovered factors should remain separately reported outcomes.
