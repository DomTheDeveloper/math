# Pending research manuscripts

**Author: Dom the Developer**  
**Edition: December 19, 2026**

Four preprints selected from the integer-factorization research archive for further scholarly review. Each directory contains a complete LaTeX manuscript and its compiled PDF. These are pending manuscripts, not journal acceptances or claims of completed peer review.

| Manuscript | PDF | LaTeX | Principal contribution |
| --- | --- | --- | --- |
| Binary Multiplication with Missing Digits Is NP-Complete | [Read](binary-restoration/paper.pdf) | [Source](binary-restoration/paper.tex) | A solution-preserving binary restoration reduction, including a completely printed odd multiplier. |
| Parity Classes and Vertex Deletion in Integer Hulls Above a Hyperbola | [Read](parity-hyperbola-hulls/paper.pdf) | [Source](parity-hyperbola-hulls/paper.tex) | Prescribed-parity vertex counts, a balanced-region lower bound, and deletion identities. |
| Correlation Faces in Prime Multiplication Polytopes | [Read](prime-product-polytopes/paper.pdf) | [Source](prime-product-polytopes/paper.tex) | Lower bounds for exact real linear formulations of global prime-product hulls. |
| Restricted Product Observations and Baselines for Factor-Prefix Prediction | [Read](restricted-product-observations/paper.pdf) | [Source](restricted-product-observations/paper.tex) | An explicit information bound for restricted product observations, with archived prediction baselines. |

## Proof and evidence status

The manuscripts distinguish written proofs, imported results, formalized components, and finite experimental evidence. The binary-restoration paper has a written complexity proof with substantial typed Lean components; its full serialized-language complexity bridge remains a formalization target. The parity-hull paper presents written proofs. The product-polytope paper's asymptotic results are written proofs; its linked Lean files cover finite components. The restricted-observation paper's analytic theorem is a written proof, supplemented by finite certificates and a separately described archived experiment.

These results concern different mathematical models. Their statements should be read with the assumptions and computational interpretations given in each paper.

## Build

Install [Tectonic](https://tectonic-typesetting.github.io/) and run the following from the repository root:

```sh
sh pending/build.sh
```

Each paper can also be compiled independently by running `tectonic paper.tex` in its directory. Required local typesetting assets are included. Tectonic may download TeX packages during its first build.

## Provenance

The repository manuscripts were prepared from revision [`b0e6dd0a3f024d1cb62040f901aed722db0ac03c`](https://github.com/DomTheDeveloper/math/commit/b0e6dd0a3f024d1cb62040f901aed722db0ac03c). The parity manuscript was reconstructed from the author's original *Ray_graph.pdf*; its directory documents that source separately. Editorial changes set a consistent author credit and pending-preprint status, preserve the stated proof limits, and make the papers self-contained.

See the individual directory READMEs and `manifest.json` for source paths and release metadata. `SHA256SUMS` records the published file bytes. A fresh TeX build may change PDF timestamps or engine-dependent metadata, so its PDF hash need not match the released PDF.
