# Revision 2: 2048-bit analytical specialization

> **Historical revision 2.** This note records the earlier bounds and numerical scope. [Revision 3](revision-3.md) supplies the current sharper theorems and the expanded fixed input list through N = 143; the earlier scientific records remain preserved.

**Dom the Developer — December 8, 2026**

This is a revision of **Universal Normalization of Hyperbola Moments** at its
existing canonical address. The title, sole public byline, original date, and
earlier scientific evidence are preserved.

## What is proved

If a 2048-bit integer is the product of two distinct 1024-bit odd primes, their
lengths imply the balance condition required by the uniform theorem. Its
parameter is then exactly $B=41000N$. The projected exact-integral distance
expression obeys

$$
|Q_*-Q|<\frac{277}{200000}=0.001385.
$$

A separately stated implication covers a numerical output: if the complete
calculation of $S_0$ has certified absolute error at most $1/(128\sqrt N)$ and
the final projection and quadratic arithmetic have certified error at most
$1/128$, then the output has total distance error below $27/1000=0.027$.
The latter allowance is relative to $g_r(\Pi_N(\widehat S_0))$, where
$g_r(s)=s(s-2r)$ uses the exact $r=\sqrt N$. It must include numerical projection,
root use, and quadratic rounding separately from the first certificate.

The paper gives the proof and exact integer comparisons. The
[independent corollary audit](proofs/2048-corollary.md) expands the argument;
[13 fixed exact checks](code/bit2048_constants_check.py) and their
[deterministic record](data/bit2048_constants_results.json) check constants
and substitutions. They construct no modulus, generate no primes, and perform
no integral evaluation or factor search.

The equal prime-length hypothesis is consistent with the two-prime RSA setting
specified in [FIPS 186-5 §5.1](https://doi.org/10.6028/NIST.FIPS.186-5). A public
integer's bit length alone does not establish that hypothesis. The revision
does not generalize this corollary to arbitrary unbalanced or multiprime inputs.

## What remains unestablished

The universal analytical proof applies at the stated size. No efficient
general algorithm has been established for obtaining the remaining centered
integral to the required accuracy. No 2048-bit integral, numerical distance,
factor recovery, or end-to-end resource record is reported.

The largest and only centered-integral numerical test remains **N = 15**. Its
327-panel result and all earlier experiment code, result records, proof
supplements, and audit records remain
byte-identical to the previous publication. The separate block and grid
certificates use larger small integers but are not integration trials.

## Publication changes

Revision 2 updates the manuscript, reading page, detailed note, verification
scope, package metadata, source snapshot, and concise catalog descriptions.
It adds the corollary audit and exact constant-check files. The curated
homepage and earlier projects remain unchanged.

The preceding published version is identified by repository commit
`a4c398689c939c2ffc3d64f67c7fcee9a0a38575`. Its paper SHA-256 is
`07b98b3b6d5f3f6420a7e927aa93bb9dbbfc2685520a55c7dced0361d3e50c0f`.
The [publication manifest](publication-manifest.json) identifies unchanged
evidence and revision artifacts; [verification scope](verification.md) separates
mathematical implications, finite checks, and numerical observations.

[Reading page](index.html) · [Revised paper](paper.pdf) · [Detailed note](README.md)
