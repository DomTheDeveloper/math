# Matching relations in a synthetic 332-bit graph

This package analyzes the archived, eight-worker journal behind [the 332-bit benchmark](https://domthedeveloper.com/math/problems/rsa/siqs-332/). It reads recorded edges and parity coordinates. It contains no integer factorization engine. No new solve time was measured. The nine-worker 356.833465 s run was a separate trial without a complete edge journal.

## Run the analysis

Use little-endian Linux, Bash, g++ with C++17, zlib development headers, Python 3.10+ and NumPy. Tested with g++ 14.2.0, Python 3.12 and NumPy 2.3.5. The optional gradient boosting control used scikit-learn 1.8.0. Keep assertions enabled. From the extracted directory run the following.

```sh
python3 summary.py
bash run.sh
```

For the optional tree comparison run `bash run.sh --trees` with scikit-learn installed. The script builds in a fresh temporary directory, prints its location and leaves the original measurements intact. Source checks precede the run. The deterministic graph results must agree exactly. Timing varies by host and load.

## What is matched

Every accepted row is an edge. Label 1 fills a missing endpoint, so a fully smooth row is a loop. Parity at every other vertex implies even parity at 1 by the handshaking identity. The matcher processes arrivals in order. A row connecting different components is stored in a forest. A row joining already connected vertices closes a cycle with its unique forest path. The cycle is independent of all earlier ones because its closing edge is new. The forest has no nonempty even subgraph, so these cycles span. With m edges, v seen vertices and c components, the dimension is m minus v plus c.

The fast matcher stores tags and parent links together. All hash hits compare full labels. A collision cannot merge different vertices. Capacity uses the input length, with at most two vertices per edge. The prefetch variant fetches addresses up to 24 entries ahead within a batch. It makes each decision from the current prefix only. The timed functions locate closing IDs and count matches per batch. Explicit witness reconstruction and proof checking run separately. The final forest can reconstruct the unique path as it stood at any earlier closure because later tree edges only join distinct components.

All 76,129 emitted witnesses have distinct closing edges. The parity checker verifies each endpoint an even number of times. For the full parity map, let C be the number of cycles and R the number of occupied base/sign rows after XOR. Rank is at most R, so the nullity is at least max(0,C−R). This gives a sufficient condition for dependencies. It makes no claim about the usefulness of the resulting arithmetic square roots. At checkpoint 7,095, C = 75,643 and R = 75,537. The first checkpoint with at least 96 guaranteed dependencies came 0.581437 s before the first stored checkpoint at the original target, 7,100. It excludes the cost of making this decision and any time to obtain and test the dependencies.

## Chronological prediction test

Zero-based IDs 0–699,999 supply training cases. A positive is a pending forest edge first used in a cycle within 100,000 more arrivals. The next 100,000 arrivals mature the training outcomes. Evaluation uses pending rows in [800000,1390000), with another 100,000 arrivals available for follow-up. There are 687,346 training cases and 544,149 evaluation cases, including 9,018 evaluation positives. All closures, including loops, are excluded as candidate admissions. Results are retrospective on one stream. This is a chronological holdout, with no claim of independent product replication.

Before each insertion a component receives the sum W of 2²¹ divided by each distinct vertex label. The special vertex 1 saturates the score. The two component scores multiply. In the exponential version each score is 1 − exp(−kW). Training used the most hits among the top 10% over k = 2ʲ for j from −10 to 6. The smaller of two tied best values was 1/32. This is an empirical ranking feature. The cheaper rational version W/(32+W) approximates its shape without an exponential. It can be thresholded by cross multiplication.

- An offline top-decile ranking compares models at a common budget using the evaluation score distribution. Its recall is a diagnostic. The separate fixed-threshold and live-order simulations require no future score distribution.
- The capacity simulation starts empty at 800,000. It expires rows after 100,000 steps, retires a row at first use, and continues admitting competitors during follow-up. Each miss retains an exact fallback. A 10,000-row priority queue admits by score and evicts the lowest score, oldest first for ties. FIFO evicts the oldest. This is a count of first-use requests within the window. It excludes later and repeated accesses.
- The lower-cost routing test instead fixes each training threshold at its 95th percentile, then uses FIFO among admitted rows. Its 17 timings include score evaluation and queue updates on precomputed component masses and request events. They exclude component maintenance, actual payloads, fallback reads and I/O. The measured rational overhead divided by the 5,420 avoided misses is an optimistic break-even estimate, not a measured solver benefit. The priority queue's 75.57% hit result has no attributed solve-time saving.

## Files

- `matcher.cpp` implements the baseline, packed, and packed plus prefetch scans and emits exact cycle IDs. `replay.cpp` adds gzip parsing, allocation, validation and release with a warm file cache. Both use a shuffled order per round after a warm-up, including all working-table allocations. No speed ratio compares against the original SIQS combiner.
- `tests.py` checks 24 fresh multigraphs with loops, parallel edges and arbitrary labels against a graph-traversal oracle. `audit/` cross-checks bridge and support counts using an independent implementation. `parity.cpp` verifies the cancellation certificates and computes the per-prefix nullity bound.
- `weights.cpp`, `cache.py` and `weighted.py` generate and evaluate features. In the CSV tables recent_degree means endpoint degree in the entire observed prefix. `online.cpp` simulates the bounded priority cache. `policy.cpp` times the fixed-threshold alternatives. `forecast.py` estimates progress from prefixes, with same-input forecasts separated from other trials.
- `results/` contains all tables, raw wall times and compressed witnesses. All binary words are unsigned 32-bit little-endian except the floating-point masses computed on replay. `data/Edges.gz` contains blocks of work count, cumulative cycles, edge count, then pairs. Each record of `results/Witnesses.gz` is length, closing ID, and the remaining edge IDs. Each record of `data/Parity.gz` is edge ID, length, then the odd coordinates. IDs start at zero. Only supported edges are needed for the projection. No selection information from this projection enters the matcher or predictor.
- `project.py` documents the one-time projection from the original 129,997,192-byte journal. Its SHA-256 was 534c7b2baa522db0a6b03e4e74ac753a65604a9b5e666a7a1549c8920cf28642. Rebuilding this projection requires the source journal, omitted here. All reported analyses use the included projection and edge data. The full solver and full journal are unnecessary for replay.

## Interpreting the result

Caching can reduce repeated access costs when the fallback is slow. It cannot skip the expensive work that already produced an edge. The practical next comparison is a paired run on independent synthetic products with identical worker affinity and logging, measuring time spent generating relations, handling payloads and verifying the final result. Report timeouts and the median complete time. Only such a comparison can demonstrate a faster complete solve.

## Repeat timings

A second run of the full test suite reproduced every count. Its raw timing files are under `results/repeat/`. Run `python3 summary.py results/repeat` to summarize them. Median wall times rose materially under different system conditions. Map-to-prefetch speed ratios were 11.63× and 11.35×. For the inexpensive fixed-threshold policy the routing-only break-even estimate moved from 0.163 to 0.664 microseconds per avoided miss. Both estimates omit maintenance of the component weights. To evaluate a real cache, measure that cost and the cost of actual reads on the intended hardware.
