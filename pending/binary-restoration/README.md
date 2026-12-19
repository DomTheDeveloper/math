# Binary Multiplication with Missing Digits Is NP-Complete

**Author:** Dom the Developer  
**Status:** Preprint, pending review  
**Pending edition:** December 19, 2026

- [Manuscript PDF](paper.pdf)
- [Standalone LaTeX source](paper.tex)

## Source and scope

This edition is based on `problems/rsa/main/missing-digits/paper.tex` at
[`b0e6dd0a3f024d1cb62040f901aed722db0ac03c`](https://github.com/DomTheDeveloper/math/blob/b0e6dd0a3f024d1cb62040f901aed722db0ac03c/problems/rsa/main/missing-digits/paper.tex).
It preserves the written mathematical arguments and illustrated examples.
Editorial changes identify the preprint status, make the comparison with Chapman
et al. (FUN 2026, Lemma 12) explicit, complete that reference, and pin companion
links to the reviewed source revision.

The result concerns binary long-multiplication tableaux with independent erased
digits, including a fully printed instance-dependent odd multiplier. It is not a
complexity classification of ordinary integer factorization.

The companion Lean development contains typed witness equivalence, completion
counts, and printer/verifier work bounds. The separate serialized-language
NP-completeness propositions remain proof targets: the complete encoding and
`IsPolyTime` bridge are not claimed as machine checked. See the manuscript's
formalization section for the exact declarations and reproduction commands.

## Build

Run from this directory with Tectonic and its standard TeX bundle:

```sh
tectonic paper.tex
```

All diagrams are embedded TikZ source; no external images or bibliography files
are required. The PDF is a compiled version of the adjacent source. This pending
posting does not represent journal or conference acceptance.
