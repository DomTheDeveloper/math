"""Build the edited paper and full reading page from the preserved source.
Author: Dom the Developer. Requires pandoc; PDF compilation is a separate step.
"""
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
RSA = HERE.parents[1]
PAPER = RSA / "papers" / "factor-recovery"
SOURCE = RSA / "artifacts" / "factor-recovery" / "original" / "factorization-framework.md"

INTRO = r"""
## Publication record

This is the edited mathematical edition of the material recovered for the conversation titled **Prove Factor Recovery**. The complete saved framework, original programs, numerical records, and checksums accompany the edition. The available conversation summary supplies the request sequence; a complete message-by-message transcript was not recovered. This is a documented research publication, not a verbatim chat export.

The original framework is preserved byte for byte with its December 6, 2026 date. This edition adds the general-modulus observation, upper-half proof, explicit treatment of the RSA-2048 and optimality requests, exact figures, a fresh numerical replay, and a separately scoped Lean companion. The implementation extension adds an executable bounded solver, its exact 2048-bit window boundary, certified synthetic controls, and separately preserved timing and regression records. Section 13 supplies checked limitations of the bounded probes and distinguishes a valid modular quotient from an efficient evaluator. These additions do not establish a general polynomial-time factorization algorithm. Classical valuation and carry results are attributed to their sources [1, 2], and the factorial-gcd selector is explicitly attributed to the Pollard-Strassen literature [10]; no historical-priority claim is made.

**Abstract.** A product determines its prime factors, but an exact expression for those factors need not be inexpensive to evaluate. We develop the proposed modular-sequence construction from its low-digit lifts through factorial and binomial selectors. The raw congruence relation has an exact candidate count; a dyadic product of logarithmically many indexed expressions preserves the smaller prime; and, for factors satisfying \(p<4q\), the first expression alone suffices. Evaluation of a promised binomial-gcd function is polynomial-time equivalent to semiprime factoring. A short terminal product is polynomial-time on explicit families, with an exact success criterion and an infinite counterfamily against any fixed polynomial-width terminal window. Exhaustive checks on 15,658 semiprimes and five deliberately close-factor examples are reproduced. A bounded Python implementation accepts arbitrary 2048-bit integers, verifies returned splits, and completes a 4,194,305-term window on a certified synthetic semiprime without recovering a factor. Its arithmetic contracts, budgets, and unevaluated selectors are explicit. The missing operation is efficient, factor-independent evaluation or extraction.

"""

GENERAL = r"""
### Other moduli and the local information limit

For any integer \(M\ge2\) with \(\gcd(N,M)=1\), the number of ordered residue pairs satisfying \(uv\equiv N\pmod M\) is exactly \(\varphi(M)\). Both coordinates are units, and each unit \(u\) has exactly one partner \(v=Nu^{-1}\pmod M\). This proves the general count without assuming that \(M\) is prime.

Fix a base \(a\ge2\) coprime to \(N\), and let \(k\ge1\). For digits \(\alpha,\beta\in\{0,\ldots,a-1\}\), the next-digit condition for a lift \(u+\alpha a^k,v+\beta a^k\) is
\[
\alpha v+\beta u\equiv (N-uv)/a^k\pmod a.
\]
For each of the \(a\) choices of \(\alpha\), the unit \(u\) determines one \(\beta\), so each parent has exactly \(a\) children. The term \(\alpha\beta a^{2k}\) vanishes modulo \(a^{k+1}\). A compact modular description can be complete without selecting the integer factor pair. CRT combinations of residues of \(N\) still describe the same public input; extraction needs its own proof.

![Raw local candidate counts. Precision is measured in digits of the indicated base. These counts impose only the product congruence, before integer-range or primality restrictions. They are not a universal factoring lower bound.](figures/residue-counts.pdf){width=95%}

![The five lifts of one parent for \(N=77\). Every pair has product congruent to 77 modulo 25; only the highlighted pair has integer product 77.](figures/base-five-lifts.pdf){width=95%}

"""

UPPER = r"""
### The upper half also retains the smaller prime

The product
\[
U(B)=\prod_{j=\lfloor B/2\rfloor+1}^{B}j
\]
always satisfies \(\gcd(N,U(B))=q\) on the semiprime promise. Put \(t=\lfloor B/q\rfloor\ge1\). Then \(B<(t+1)q\le2tq\), so the multiple \(tq\) lies in \((B/2,B]\). No multiple of a distinct larger prime \(p\) lies at or below \(B\). For a square, \(B=q\), and the interval contains exactly one factor \(q\). Halving the explicit multipliers changes a constant factor; it does not change a square-root dependence on \(N\) into a polynomial in \(b\).

"""

REFS = r"""
```{=latex}
\begingroup\small
```

## References

1. K. Soundararajan, *Bertrand's Postulate*, Stanford lecture notes. <https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf>. Used for Bertrand's theorem and prime-power factorial valuations. Equation (1) in the proof includes the necessary factor 2 before the second floor term; the preceding displayed proposition omits that factor.
2. A. Granville, *Arithmetic Properties of Binomial Coefficients*, introduction. <https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/node2.html>. Used for the classical Kummer carry interpretation.
3. R. L. Rivest, A. Shamir, and L. Adleman, “A Method for Obtaining Digital Signatures and Public-Key Cryptosystems,” *Communications of the ACM*, 21(2), 120–126, 1978. <https://people.csail.mit.edu/rivest/pubs/RSA78.pdf>.
4. A. Menezes, P. van Oorschot, and S. Vanstone, *Handbook of Applied Cryptography*, Chapter 3, CRC Press, 1996. <https://cacr.uwaterloo.ca/hac/about/chap3.pdf>. Definitions of polynomial reductions, factoring, and RSA inversion.
5. P. W. Shor, “Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer,” *SIAM Journal on Computing*, 26(5), 1484–1509, 1997. <https://arxiv.org/abs/quant-ph/9508027>. DOI: <https://doi.org/10.1137/S0097539795293172>.
6. M. Agrawal, N. Kayal, and N. Saxena, “PRIMES is in P,” *Annals of Mathematics*, 160(2), 781–793, 2004. <https://annals.math.princeton.edu/2004/160-2/p12>.
7. Python Software Foundation, *Python 3.10 Library Reference: Mathematical Functions*. <https://docs.python.org/3.10/library/math.html>. Definitions of exact integer square roots, gcds, and binomial coefficients used by the implementation.
8. Python Software Foundation, *Python 3.10 Library Reference: Built-in Functions*. <https://docs.python.org/3.10/library/functions.html#pow>. Modular exponentiation and inverses under the stated coprimality condition.
9. National Institute of Standards and Technology, *Digital Signature Standard (DSS)*, FIPS 186-5, 2023, Appendix A.1.1. <https://doi.org/10.6028/NIST.FIPS.186-5>.
10. E. Costa and D. Harvey, "Faster deterministic integer factorization," *Mathematics of Computation*, 83, 339-345, 2014. <https://arxiv.org/abs/1201.2116>. DOI: <https://doi.org/10.1090/S0025-5718-2013-02707-X>.
11. D. Harvey and M. Hittmeir, "A log-log speedup for exponent one-fifth deterministic integer factorisation," preprint arXiv:2105.11105, 2021; published in *Mathematics of Computation*, 2022. <https://arxiv.org/abs/2105.11105>. DOI: <https://doi.org/10.1090/mcom/3708>.
12. C. Umans and S. Wang, "A Number-Theoretic Conjecture Implying Faster Algorithms for Polynomial Factorization and Integer Factorization," *ISAAC 2026*, LIPIcs 399, 59:1-59:17, 2026. <https://doi.org/10.4230/LIPIcs.ISAAC.2026.59>.

The application proofs, restrictions, and experiments are supplied in this edition and its preserved record. References support the stated classical background; they do not validate a new general factoring or security claim.

```{=latex}
\endgroup
```
"""

def main():
    body = "## Outcome and scope" + SOURCE.read_text().split("## Outcome and scope", 1)[1]
    body = body.split("## References", 1)[0]
    body = body.replace(r"For odd \(N\), define", r"For odd \(N\) and \(k\ge1\), define")
    body = body.replace(r"When \(5\nmid N\), the corresponding", r"For \(k\ge1\) and \(5\nmid N\), the corresponding")
    body = body.replace("## 3. An exact expression", GENERAL + "## 3. An exact expression")
    body = body.replace("## 4. The sequence", UPPER + "## 4. The sequence")
    body = body.replace(r"A uniform polynomial-time evaluator of \(D\) gives",
        r"The input promise is that \(N\) is a semiprime and \(m\) lies in the displayed range. Both inputs are binary encoded. On this promise, a uniform polynomial-time evaluator of \(D\) gives")
    body = body.replace("### Infinite counterfamily",
        "![Equal-width terminal products with different outcomes. The failure misses both neighboring multiples of 409; the success includes 818. Both intervals contain 401 integers.](figures/terminal-windows.pdf){width=98%}\n\n### Infinite counterfamily")
    body = body.replace("## 10. Paths forward", (HERE / "additions.md").read_text()
        + "\n" + (HERE / "implementation.md").read_text()
        + "\n" + (HERE / "evaluation-limits.md").read_text() + "\n## 14. Paths forward")
    body = body.replace("The accompanying Lean 4.19.0 project contains **36 proved theorems and 3 definitions**",
        "The original Lean 4.19.0 arithmetic module contains **36 proved theorems and 3 definitions**")
    body = INTRO + body + REFS
    body = re.sub(r"\{\\rm\s+([^{}]+)\}", lambda match: r"{\mathrm{" + match.group(1) + "}}", body)
    body = "\n".join(line[1:] if line.startswith("##") else line for line in body.splitlines())
    metadata = "---\ntitle: Factor Recovery\nsubtitle: Modular Sequences, Exact Selectors, and the Cost of Evaluation\nauthor: Dom the Developer\ndate: December 6, 2026\n---\n\n"
    source = PAPER / "paper.md"
    source.write_text(metadata + body + "\n")
    for fmt, target, template in [("latex", "paper.tex", "paper-template.tex"), ("html5", "index.html", "web-template.html")]:
        content = metadata + body
        if fmt == "html5":
            content = content.replace("figures/residue-counts.pdf", "figures/residue-counts.svg").replace("figures/base-five-lifts.pdf", "figures/base-five-lifts.svg").replace("figures/terminal-windows.pdf", "figures/terminal-windows.svg").replace("figures/2048-selector-budget.pdf", "figures/2048-selector-budget.svg")
        subprocess.run(["pandoc", "--from=markdown+tex_math_single_backslash", "--to="+fmt, "--standalone", "--template="+str(HERE/template), "--mathml" if fmt=="html5" else "--wrap=none", "--output", str(PAPER/target)], input=content, text=True, check=True, cwd=PAPER)
    print("Wrote paper.md, paper.tex, and the complete index.html.")

if __name__ == "__main__":
    main()
