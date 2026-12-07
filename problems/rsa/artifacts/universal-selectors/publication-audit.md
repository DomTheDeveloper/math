# Publication audit: expanded calculus and cost edition

**Author:** Dom the Developer  
**Manuscript date:** December 6, 2026  
**Scope:** ten-page IEEE-style research preprint and associated public records

## Outcome

The revised manuscript compiles successfully. Its mathematical additions passed a separate read-only review. The two requested wording clarifications were integrated before the final build. The publication keeps the original byline, canonical repository paths, and distinction between paper proofs, experiments, and the earlier Lean artifact.

This edition adds the analytic first and second derivatives, a strict positive-energy local minimum, a resolved shaded local integral, the actual 4087 certificate trace, a matching sample count for the prescribed mesh, an explicit conservative bit-cost realization, and a qualified comparison with established factoring bounds.

## Mathematical and measurement checks

- The cumulative integral obeys C'(x) = w(x); the padded prefix obeys J'(x) = w(x + 1/2).
- The N = 45 local minimum at t = 5/2 has positive energy and therefore is not a divisor.
- The sample lower bound concerns the literal prescribed mesh only. The adaptive Arb executable has no proved successful-runtime bound for all inputs.
- The theoretical Clenshaw-Curtis realization has first-answer upper bound O(N n^(11/2)), contained in O(N n^6). Recomputing each binary-search query independently adds a factor O(n).
- The 4087 receipt reports 12 queries, 957135 callbacks, factors 61 and 67, and 3.822864918 seconds including validation. Its final certified bracket is false at 60 and true at 61.
- The original four experiment receipts remain unchanged. The fresh original 4087 receipt is preserved, and the fixed replay script writes a separate replay file.
- Gaussian counts at 2048 bits describe the prescribed construction. No 2048-bit factor recovery or elapsed-time estimate is claimed.
- GNFS and MNFS estimates remain heuristic; deterministic bounds, preprocessing tradeoffs, and quantum computation retain their separate scopes.

Full mathematical details are in revision-math-audit.md and calculus-and-cost.md. These are paper-level reviews, not external journal peer review or new Lean formalization.

## Document and code checks

The ten-page PDF was rendered and visually reviewed. The five figure groups include both sawtooth orientations, energy and analytic derivative curves, a local quadratic model, a shaded peak and cumulative integral, the certified search trace, and five measured costs. Local sampled plots are labeled as illustrations rather than interval certificates.

Compilation has no overfull boxes or undefined references. The remaining underfull paragraph warnings do not obstruct reading. Source and PDF hashes are recorded in paper-build-receipt.json. All numerical and figure scripts pass Python syntax compilation. The existing input cap N <= 4096 and callback cap 250000 per query are unchanged.

The bundle preserves the repository's papers/code/artifacts layout and includes a SHA-256 manifest. Its packaging script validates ZIP integrity and every archived hash. The public publication-manifest.json covers the final research ZIP and the publication files without self-referential hashing.

## Repository scope

The change updates only this companion's paper, code, records, and four additive catalog descriptions. The curated root index.html and other research collections are preserved by building from the existing remote base tree. Publication goes through a pull request, with the expected head checked before merge. Deployment and live-byte checks are performed after merge; this prepublication audit is not itself a deployment receipt.

The original five-page build and publication review are retained as paper-build-receipt-v1.json and publication-audit-v1.md. The current unsuffixed records describe this expanded edition.
