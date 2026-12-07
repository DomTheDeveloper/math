# Final publication audit: universal selectors companion

## Verdict

**The reviewed content is ready for publication after the repository filename adaptation below.** I found no substantive contradiction in the all-N scope, runtime qualifications, Lean status, or reported experiment numbers. The manuscript is a five-page IEEE-style preprint with the sole byline **Dom the Developer**.

This was a read-only release audit of the manuscript, synthesis, README, experiment receipts, PDF metadata, and relevant reproduction details. I did not rerun experiments, research additional theorems, publish anything, or modify the source bundle. The only file created by this task is this audit.

## Required repository adaptation

The current bundle and its README use different manuscript filenames from the intended repository convention:

| Current bundle file | Intended repository file |
|---|---|
| universal-selectors.tex | paper.tex |
| universal-selectors.pdf | paper.pdf |

Before publishing:

1. Place the existing manuscript and PDF at the intended canonical names.
2. Update the README's reading list, currently naming universal-selectors.pdf / universal-selectors.tex, to paper.pdf / paper.tex.
3. Update the documented build command from **tectonic universal-selectors.tex** to **tectonic paper.tex**.
4. Update the manifest's two manuscript path entries and regenerate hashes for any edited files, including the README. If the PDF is rebuilt, refresh its receipt hash as well.
5. Ensure the repository landing page or catalog links point to the canonical filenames. Those repository pages were outside the supplied files and are not covered by this audit.

The manuscript's figure paths are relative to figures/ and need no change if that directory remains beside paper.tex. No hard-coded reference to the old manuscript filename was found in build_report.py. The existing TeX and PDF content hashes remain valid if their bytes are merely copied or renamed.

## Domain and theorem scope: pass

The TeX and synthesis consistently distinguish the original prime-row sawtooth, whose vertices encode products of two distinct primes, from the new universal divisor constructions.

The new target is defined for every integer N ≥ 2. It returns the least prime divisor for a composite and N itself for a prime. The manuscripts handle 1 as the empty factorization, reduce negative inputs to their sign and absolute value, and exclude zero from this finite-factorization specification. The minimum theorem explicitly includes the singleton N = 2 case. The triangular map includes the cell [N,N+1], which is required to cover prime inputs.

The original rotated left-guide formula is restricted to N = pq with distinct primes p > q. Additional costs for prime ranks and neighboring primes are acknowledged. The new map's rotated peaks share u = −1, so its text correctly places the selection information in the other coordinate.

The previous weighted-mean construction is not presented as universal: the N = 16 counterexample is retained. The nonreal zeros of the holomorphic energy are also identified as cancellation zeros rather than divisor witnesses.

## Runtime and formalization claims: pass

The abstract and main text expressly deny an established fast general classical evaluator. They distinguish:

- O(n) prefix queries from the cost of each integral query;
- O(n) accuracy bits from total computation;
- the paper-level O(N n^(3/2)) quadrature sample bound from the actual Arb implementation;
- a sufficient exponential upper bound from any lower bound on other methods;
- N-specific preprocessing and O(Nn)-bit storage from later lookup time;
- Boolean divisor-existence thresholds from the potentially stronger tasks of evaluating the full integral or full prefix divisor count.

The minimum-value task is stated as equivalent to least-divisor computation through the proved rounding bound; this does not assert a fast global optimizer. The text also preserves the distinction between classical and quantum computation and limits the claimed polynomial-time families to their stated promises.

The README, TeX front matter, conclusion, and synthesis all say that the companion's analytic results have paper-level proofs and have not been added to the earlier Lean formalization. The existing count of 39 compiled proofs is attributed to the original artifact. No new Lean-checked theorem or runtime theorem is claimed.

The preprint footnote explicitly disclaims IEEE publication or acceptance. “Independent mathematical review” is not presented as journal peer review.

## Experiment receipts: pass

The numerical statements agree with the raw JSON and the separate retry receipt:

| Recorded result | Verified receipt value |
|---|---|
| Ordinary SciPy queries | 11 |
| Wrong ordinary-quadrature decisions | 5: (45,3), (91,7), (97,97), (115,5), (128,2) |
| Returned value and estimated error in those failures | Both zero in all five cases |
| Certified fixed queries | 11 correct; all finite and within the recorded sufficient radius |
| Certified consecutive inputs | All 63 integers N = 2,…,64 complete |
| Consecutive-input callback total | 280,770 |
| Consecutive-input recorded time | 1.0551902409970353 seconds |
| Decoder-only divisibility-oracle checks | 511 inputs through N = 512; explicitly separate from integration |

The growth examples also match:

| N | Least divisor | Queries | Callbacks | Recorded seconds |
|---:|---:|---:|---:|---:|
| 91 | 7 | 6 | 11,169 | 0.04116882599919336 |
| 323 | 17 | 8 | 52,086 | 0.2010524549987167 |
| 1147 | 31 | 10 | 222,601 | 0.8635213380002824 |
| 3599, successful retry | 59 | 12 | 856,845 | 3.3369639509983244 |

The original N = 3599 run is preserved as incomplete, with no accepted decision. Its first query, B = 1800, used 50,003 callbacks under the requested 50,000 evaluation-limit parameter and returned a wide enclosure. The successful retry used the requested 250,000 per-query limit. Combined recorded cost is 906,848 callbacks and 3.5283963569963817 seconds, matching the synthesis's rounded values.

The original summary JSON intentionally still records the first inconclusive attempt. It is not inconsistent with the paper: the successful retry is separately identified and stored, and the documentation tells readers which receipt supports the successful row.

The certified helper passes only N, the prefix endpoint, and explicit numerical parameters into the kernel. The validation factor enumeration occurs after each completed search; fixed-query truth is checked after the integral call. The small-input cap is present. README and manuscript correctly state that the actual experiment uses adaptive Arb integration, not the newly proved high-order construction.

Timing values remain observations from one environment; no scaling law is inferred. The README warns that regeneration overwrites timing receipts.

## Attribution, metadata, and integrity: pass

The manuscript author command, running header, PDF author metadata, README byline, synthesis byline, experiment byline fields, build receipt, and manifest all use **Dom the Developer**. Within the reviewed material, there is no private owner attribution, owner email address, or personal home-directory path. Named researchers in bibliographic citations are source authors, not additional manuscript bylines.

The PDF metadata reports five pages, the intended title, and Dom the Developer as author. Its December 7 UTC creation timestamp corresponds to December 6 in America/Los_Angeles and does not conflict with the manuscript date.

All 29 manifest entries currently match their recorded byte sizes and SHA-256 hashes. The manuscript and PDF hashes also match the build receipt:

- TeX: 45e80839fa578073a1b5b07d4500b5d90869db743bafb41e2f249dc057a136ab
- PDF: a33dbed9de12ce0bc58d69348e0de46dd707456f4c13316f63cfbeefe226e5dd

The README documents Tectonic; the PDF's xdvipdfmx producer metadata is consistent with that build path. The earlier review receipts support the stated mathematical and layout review. I did not repeat those proofs or rendering checks.

## Release decision

No mathematical or experimental correction is required by this final audit. Complete the canonical filename, README, manifest, and repository-link adaptation, preserve both the original inconclusive receipt and the successful retry, and publish the companion with its existing runtime and Lean qualifications.
