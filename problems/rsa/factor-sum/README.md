# From Repeated Addition to the Factor Sum

**Dom the Developer** · December 6, 2026

[Read online](https://domthedeveloper.com/math/problems/rsa/factor-sum/) ·
[PDF](paper.pdf) · [LaTeX](paper.tex) · [Original text](paper.md) ·
[Lean proofs and scope](lean/) · [Numerical verification](verification.json)

Companion: [Prefix Counts and the Factor Sum](counting-followup.html) ·
[Companion source](counting-followup.md) · [Reproducible checks](counting-check/)

For a product of two distinct primes, this note connects repeated addition,
the factor sum and gap, Euler's totient, and the count of non-coprime integers.
It proves the exact identities and the restriction on nonnegative mixtures of
the two primes, with a worked example at 77.

## Preserved text

The owner requested publication of the preceding explanation as it stood.
The body in paper.md preserves its wording, equations, examples, and order.
Only the title, public byline, date, typographic apostrophe normalization, and
the conversion of the chat citation to a persistent NIST DLMF link were added.
The PDF and LaTeX are typeset from that Markdown source.

## Mathematical scope

- The assumption is N = p*q for distinct primes p > q.
- The sum-gap and totient identities are exact.
- The counting definition uses N alone.
- Direct enumeration costs N gcd tests; the text does not prove a lower
  bound for every possible counting algorithm.
- The note presents elementary deductions and established totient facts,
  without a claim of a new fast factoring algorithm or historical priority.
- The equal-prime case is a separate perfect-square case.

## Reproduce

Run `python3 verify.py` to reproduce the bounded arithmetic audit.
Run `python3 build_paper.py` to rebuild the LaTeX and PDF, and
`python3 build_page.py` to rebuild both reading pages. See the separate
Lean README for kernel replay instructions and the exact formal scope.

The numerical audit covers all 300 unordered pairs of distinct primes below
100, including the prime 2. These small examples verify implementation and
edge-case handling; they are not cryptographic-scale performance evidence.

## Follow-up

The separate companion proves an exact prefix-count identity and a scoped
classification of when the residue sum is uniquely determined. In particular,
for N congruent to 23 modulo 24, the count through floor(N/24) gives the factor
sum exactly. The known classification of self-inverse units is attributed to
Chebolu; no historical priority is claimed. Direct counting still has
exponential cost in the input's bit length.

Run `python3 counting-check/verify.py` to reproduce 2,760 prefix identities,
2,645 conditional recovery checks, and 27,397 finite checks of the singleton
classification. These companion results have written proofs and numerical
verification; the Lean certificate covers the original article's stated scope.

## Source

NIST Digital Library of Mathematical Functions, Section 27.2(i), definition of
Euler's totient: <https://dlmf.nist.gov/27.2#i>.
