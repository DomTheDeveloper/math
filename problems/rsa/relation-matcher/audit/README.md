# Independent graph audit

Run on little-endian Linux with a C++17 compiler and zlib.

```sh
g++ -O3 -std=c++17 graph_audit.cpp -lz -o audit
./audit /path/to/Edges.gz > summary.txt
```

The input consists of gzip-compressed little-endian triples of unsigned 32-bit integers (polynomial count, cumulative nullity, number of endpoint pairs) followed by that many pairs of unsigned 32-bit labels. Label 1 is the distinguished missing endpoint. The audit treats a loop as a single edge with two incidences, and repeated endpoint pairs as separate edges. It checks the reported nullity at every batch boundary.

A union-find scan builds a spanning forest in arrival order. Each nonforest edge closes one fundamental cycle. The forest path is already present when the closing edge arrives. To measure the delay until each forest edge first belongs to any cycle, the audit visits these paths in order and skips links that were covered earlier. This scan is exact because the fundamental cycles form a basis at every prefix and a coordinate is zero throughout a vector space if it vanishes on a basis. An independent iterative bridge scan must agree on the final status of every edge. Leaf peeling measures 2-core size separately because a 2-core can still have bridges.

- `multiplicities.csv` groups distinct unordered endpoint pairs by multiplicity.
- `support.csv` partitions edges by label type and the number of distinct endpoints previously unseen, then by immediate closure, later support or bridge status at the end. Peeled rows are a subset of bridges.
- `delays.csv` describes the 139,907 supported forest edges. Delay counts edge arrivals after insertion through first coverage, inclusive of the closing edge.
- `losses.csv` recalculates the dimension after deleting rows. Every criterion is defined on the original full trace. The first-coverage rules are retrospective oracle tests. They do not implement a streaming eviction policy.

Rank here means the dimension of the even-degree subspace of the endpoint graph. It says nothing about the subsequent independence of vectors in a different matrix. The minimum set of rows preserving full dimension by deletion contains exactly the nonbridges. Every nonbridge lies on a cycle, so setting its coordinate to zero eliminates at least one dimension. Every bridge has zero coefficient in every cycle. Counting fewer retained rows does not measure elapsed-time savings.
