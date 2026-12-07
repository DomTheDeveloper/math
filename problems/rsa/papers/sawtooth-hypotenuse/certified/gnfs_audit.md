# Selecting the Sawtooth: Complexity and RSA Scope Audit

**Dom the Developer** · December 7, 2026

## Finding

The selected-measurement results establish conditional reconstruction statements. Their algebra applies to distinct odd semiprimes of any bit length, including the two-prime 2048-bit moduli considered below. They do **not** establish a fast evaluator of the required measurement from the public integer alone. Consequently, they do not yet establish a fast 2048-bit factorization algorithm, a cryptographic break, or an improvement over the number field sieve.

This distinction is a positive description of what has been proved, not a proof that a suitable evaluator is impossible. The unresolved evaluator is a precisely stated mathematical task. The complexity of that task must remain in the total cost.

## 1. The established classical benchmarks

For fixed constants \(0<\alpha<1\) and \(c>0\), use

\[
L_N[\alpha,c]
=\exp\!\left((c+o(1))(\ln N)^\alpha(\ln\ln N)^{1-\alpha}\right).
\]

Here \(N\to\infty\), logarithms are natural, and the \(o(1)\) term tends to zero. This notation describes asymptotic growth; it does not specify a finite-input runtime or all hidden costs.

The original general number field sieve analysis gives the heuristic expression

\[
L_N[1/3,c_G],\qquad c_G=(64/9)^{1/3}\approx1.923.
\]

Buhler, Lenstra, and Pomerance explicitly condition this analysis on heuristic assumptions. This is the conventional GNFS benchmark, not a proved lower bound on factoring. [S1]

Coppersmith's many-polynomial modification gives the smaller heuristic constant

\[
c_M=\left(\frac{92+26\sqrt{13}}{27}\right)^{1/3}
\approx1.901883.
\]

His original paper explicitly identifies the running-time estimates as heuristic, and its final optimization yields this constant. Accordingly, a paper must not describe \(1.923\) as the unique best theoretical NFS constant. The standard GNFS and many-polynomial benchmarks should be named separately. [S2]

### A current check: preprocessing changes the comparison

The November 5, 2026 working paper *Fan Factories* reports, under NFS heuristics and its RAM model, a preprocessing cost with constant \(c_G\), followed by per-input cost \(L_N[1/3,1.7929]\) at that budget. It distinguishes leading asymptotic estimates from runtime predictions. This resource-specific comparison retains the initial cost. The working paper is a recent primary reference, not an exhaustive survey or a certified 2048-bit performance result. [S3]

| Benchmark | Stated asymptotic cost | Qualification |
|---|---|---|
| Standard GNFS | \(L_N[1/3,c_G]\), \(c_G\approx1.923\) | Heuristic general NFS analysis |
| Coppersmith many-polynomial NFS | \(L_N[1/3,c_M]\), \(c_M\approx1.901883\) | Heuristic improved theoretical constant |
| One budget choice in *Fan Factories* | Initial \(L_N[1/3,c_G]\), then per input \(L_N[1/3,1.7929]\) | Working-paper analysis; preprocessing and model matter |
| Present selected-measurement approach | \(T_{\mathrm{measurement}}(N)+\operatorname{poly}(n)\) | Evaluator cost is unresolved |

The first three rows summarize the cited models. The last is the actual conclusion of the conditional reconstruction results. Comparing only the final polynomial term in that row with complete NFS costs would omit the central unresolved work.

## 2. Express the cost in input bits

Let

\[
n=\lfloor\log_2N\rfloor+1.
\]

Then \((n-1)\ln2\le\ln N<n\ln2\), so \(\ln N=n\ln2+O(1)\). Consequently,

\[
L_N[1/3,c]
=\exp\!\left((c+o(1))(n\ln2)^{1/3}
 [\ln(n\ln2)]^{2/3}\right)
\]

and equivalently

\[
L_N[1/3,c]
=\exp\!\left((c(\ln2)^{1/3}+o(1))
 n^{1/3}(\ln n)^{2/3}\right).
\]

The factor \((\ln2)^{1/3}\) matters when changing the variable from the integer's magnitude to its bit length. Dropping that factor while retaining the same stated leading constant would be incorrect.

This growth is subexponential in \(n\), and it exceeds every fixed polynomial in \(n\). Conversely, the comparison scale \(N^\varepsilon\), for a fixed positive \(\varepsilon\), is exponential in \(n\); even a very small fixed positive exponent does not asymptotically beat an \(L_N[1/3,c]\) benchmark. Merely giving an \(O(N^\varepsilon)\) upper bound does not show an improvement: that loose upper bound alone does not determine an algorithm's actual growth rate.

These assertions follow directly by taking logarithms. For example,

\[
\frac{k\ln n}{(n\ln2)^{1/3}[\ln(n\ln2)]^{2/3}}
\longrightarrow0
\]

for every fixed \(k>0\), whereas

\[
\frac{\varepsilon\ln N}{(\ln N)^{1/3}(\ln\ln N)^{2/3}}
=\varepsilon\left(\frac{\ln N}{\ln\ln N}\right)^{2/3}
\longrightarrow\infty.
\]

## 3. The conditional result that can be stated rigorously

**Conditional complexity proposition.** Let \(\mathcal D\) be the promised family of distinct odd semiprimes under consideration. Suppose a single uniform algorithm \(A\), on input \(N\in\mathcal D\), computes a certified approximation to the specified selected measurement at the accuracy required by a proved reconstruction theorem. Suppose the approximation has an ordinary polynomial-size binary encoding. If its full bit cost is \(T_A(N)\), and the reconstruction theorem uses bit cost \(P(n)\), then their composition has bit cost

\[
T_{\mathrm{total}}(N)\le T_A(N)+P(n)+O(n),
\]

up to the conventional composition overhead. If both \(T_A(N)\) and \(P(n)\) are polynomial in \(n\), this yields a uniform polynomial-time algorithm on the promised family.

**Proof.** Run \(A\), retain its certified approximation, and apply the proved reconstruction map. The certification hypothesis supplies that map's input promise. The stated bit-cost bounds include writing and reading the approximation; the remaining \(O(n)\) term covers ordinary handling of the original input. Polynomial-size encodings prevent the representation alone from hiding a superpolynomial cost. The sum of two polynomial bounds is polynomial. \(\square\)

The preceding paper, *Sharper Measurements and the Selection Test*, provides a conservative \(O(n^3)\) bound for its coarse-area postprocessing when the supplied estimate has \(O(n)\)-bit encoding. Thus its specific accounting is

\[
T_{\mathrm{total}}(N)
=T_{\mathrm{selected\ area}}(N,\sqrt N/2)+O(n^3).
\]

Any sharpened accuracy theorem should replace the error argument with its proved guarantee; it does not remove the first term.

**Conditional asymptotic consequence.** If such an evaluator has a proved bound \(T_A(N)\le Cn^d\) for fixed constants \(C,d\), the preceding result gives \(O(n^{\max(d,3)})\) under the stated encoding assumptions. The limit in Section 2 shows that this upper-bound expression grows more slowly than \(L_N[1/3,c]\) for every fixed \(c>0\), including the named GNFS and many-polynomial benchmark constants.

The premise is unproved. The reconstruction theorem therefore establishes this implication; it does not establish its antecedent or the resulting unconditional speedup. Moreover, comparison with a heuristic complexity expression is not a proof of a lower bound on the actual runtime of GNFS or of all factoring algorithms.

For a randomized evaluator, a complete theorem must also specify its success probability, the correctness of its accuracy certificate, and whether the time bound is worst-case, expected, or high-probability. Those distinctions cannot be replaced by the word “fast.”

## 4. What “works for 2048-bit RSA” can mean

FIPS 186-5 specifies RSA signature moduli of at least 2048 bits with two prime factors of equal bit length, each half the modulus length. Therefore a 2048-bit modulus in that two-prime class has 1024-bit prime factors. Its additional prime-generation conditions do not supply the selected sawtooth measurement. [S4]

If the factors are distinct odd primes, every universal algebraic theorem proved for \(N=pq\), \(p>q\ge3\), applies to this subclass. Restricting a universally quantified theorem to a subclass is a proof of applicability. It introduces no running-time improvement and does not provide missing input data.

For example, the preceding paper's theorem establishes a small reconstruction interval at 2048 bits **after** the certified area estimate is supplied. This is a conditional finite-size correctness statement. It is not a blind 2048-bit factorization, a measured runtime, or evidence that the estimate is cheaply computable from \(N\).

The qualification “two-prime” is necessary. PKCS #1, as published in RFC 8017, also permits moduli with more than two distinct odd prime factors. A theorem whose promise is exactly \(N=pq\) does not automatically cover those multiprime moduli. [S5]

| Claim | Supported by the present results? |
|---|---|
| The proved algebra remains valid for the stated two-prime 2048-bit subclass | Yes, subject to the same measurement and encoding promises |
| A supplied accurate measurement permits the proved reconstruction | Yes, conditional on the theorem's hypotheses |
| That measurement is obtainable rapidly from \(N\) alone | Not established |
| A complete algorithm has been timed successfully on an unknown-factor 2048-bit modulus | Not established |
| The complete method beats the named NFS complexity models | Not established without an evaluator bound |
| A deployed RSA system has been compromised | Not established |

Calling an input “secure” does not create a mathematical oracle or an additional identity. Security concerns the full system and its threat model. FIPS itself cautions that conformance to the standard does not by itself ensure the security of a particular implementation or overall system. [S4]

## 5. Fixed size, uniformity, and finite performance

Asymptotic complexity is a property of an algorithm on an unbounded family of inputs. The set of exactly 2048-bit integers is finite. On a fixed finite domain, a sufficiently large table could assign an answer to every input; regarding its online lookup as constant time would say nothing useful about the table's construction, size, or feasibility.

A valid complexity claim therefore needs a uniform procedure: one finite algorithm whose input is \(N\), with a bound that holds as the bit length varies. A valid claim about 2048-bit practical performance additionally needs finite constants, operation counts or actual timings, memory requirements, and a comparable resource model. An asymptotic improvement does not by itself locate the crossover point at which one implementation becomes faster.

Any preprocessing or indexed construction should have costs recorded separately. For the first answer, a simple accounting identity is

\[
T_{\mathrm{first}}
=T_{\mathrm{build}}+T_{\mathrm{setup}}+T_{\mathrm{online}}+T_{\mathrm{verify}}.
\]

Only if the same construction genuinely supports \(K\) independent inputs may one use an amortized expression such as

\[
\overline T
=T_{\mathrm{build}}/K
 +\overline T_{\mathrm{setup}}
 +\overline T_{\mathrm{online}}
 +\overline T_{\mathrm{verify}}.
\]

Storage for the index and peak working memory remain separate resources. Constructing a prime-rank table, evaluating a selected curve, resolving an implicit equation, or accessing an oracle is part of the computation when the proposed method depends on it. A fast final arithmetic operation cannot make those costs disappear.

## 6. Statements suitable for the paper

The following wording is supported:

> We prove conditional reconstruction theorems for selected geometric measurements. They apply to distinct odd semiprimes of arbitrary bit length, including the stated two-prime 2048-bit subclass. Their polynomial postprocessing bounds retain the cost of evaluating the selected measurement. A uniform polynomial-time evaluator at the required certified accuracy would imply a polynomial-time method on the promised input family, but no such evaluator is established here. We therefore make no claim of a 2048-bit security break or an unconditional improvement over NFS benchmarks.

The following wording is unsupported:

- “The geometric identity proves polynomial-time factoring.”
- “Only a short interval remains, so the complete method takes polynomial time.”
- “The method beats GNFS because the reconstruction stage is fast.”
- “The theorem scales algebraically to 2048 bits, so secure RSA-2048 is broken.”
- “The standard \(1.923\) constant is the best possible factoring complexity.”
- “A published manuscript is a peer-reviewed validation or a benchmark result.”

The missing step is an evaluator theorem with a complete cost model. A better measurement specification and a complete evaluator are different achievements; the present work establishes the former.

## Primary references and verification notes

**[S1]** J. P. Buhler, H. W. Lenstra Jr., and Carl Pomerance, “Factoring integers with the number field sieve,” in *The Development of the Number Field Sieve*, Lecture Notes in Mathematics 1554, pp. 50–94, 1993. DOI: [10.1007/BFb0091539](https://link.springer.com/chapter/10.1007/BFb0091539). The publisher abstract states the heuristic qualification and exact standard constant. The original publication year is 1993; a later publisher online date is not the original publication date.

**[S2]** Don Coppersmith, “Modifications to the Number Field Sieve,” *Journal of Cryptology* 6(3), pp. 169–180, 1993. DOI: [10.1007/BF00198464](https://link.springer.com/article/10.1007/BF00198464). [Publisher PDF](https://link.springer.com/content/pdf/10.1007/BF00198464.pdf). The introduction states the heuristic status; the optimization on printed p. 177 supplies the exact improved constant. No claim of practical superiority at a particular input size is inferred from that expression.

**[S3]** Krishnamurthy (Dj) Dvijotham, Nadia Heninger, Owen Jones, Pushmeet Kohli, Borislav Kozlovskii, Shrinu Kushagra, Chirag Pabbaraju, Robert Stanforth, Abhradeep Thakurta, Emmanuel Thomé, Nenad Tomasev, and Adam Zsolt Wagner, *Fan Factories: Multiple Number Fields in Factorization Factories and Batch NFS*, Google DeepMind working paper, November 5, 2026. [Primary PDF](https://storage.googleapis.com/deepmind-media/papers/Fan_Factories_Multiple_Number_Fields_in_Factorization_Factories_and_Batch_NFS.pdf). See pp. 1–3 for the benchmark constants, resource model, and distinction between leading asymptotic estimates and finite runtime predictions. Cited as a recent working-paper report, not as a complete current survey.

**[S4]** National Institute of Standards and Technology, *Digital Signature Standard (DSS)*, FIPS PUB 186-5, February 3, 2023. DOI: [10.6028/NIST.FIPS.186-5](https://doi.org/10.6028/NIST.FIPS.186-5). [Official PDF](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf). See §5.1 and Appendix A.1.1 for the two-prime modulus conditions; see the introductory qualifications concerning system and implementation security. This note uses the two-prime 2048-bit class, not a claim that every RSA specification permits only that class.

**[S5]** K. Moriarty, B. Kaliski, J. Jonsson, and A. Rusch, *PKCS #1: RSA Cryptography Specifications Version 2.2*, RFC 8017, November 2016. [Official RFC](https://www.rfc-editor.org/rfc/rfc8017.html). See §§3 and 3.1 for multiprime support and the public-modulus condition.

**Prior project source reviewed:** *Selecting the Sawtooth: Sharper Measurements and the Selection Test*, Dom the Developer, December 7, 2026, [previous paper source](../forward/paper.tex). Its coarse-area and rational-perimeter results are conditional measurement statements. This note does not supply a new selected-measurement evaluator, implement a factoring routine, or report any factorization experiment.
