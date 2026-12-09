# Collision Geometry of Semiprimes

**Dom the Developer · December 8, 2026**

[Read the paper](paper.pdf) · [TeX source](paper.tex) · [Interactive collision demo](collision-demo.html) · [Source archive](source.zip) · [Project page](index.html)

This research note turns a horizontal ray through an indexed prime-pair sawtooth into precise collision questions. It establishes distance-to-factors identities, certified accuracy conditions, an exact factor-selective wave function, and specific obstructions to locating its zero by local relaxation.

**Research status:** the written mathematical results and finite checks are complete. A general efficient N-only evaluator remains unresolved. This package reports no unknown 2048-bit factor recovery, no polynomial-time general factoring algorithm, and no improvement over the GNFS benchmark. No Lean kernel compilation is claimed.

**Follow-up:** [Certifying the Moment](../moment-evaluation/) develops the finite integral estimator, records six complete-domain interval calculations on small known inputs, and proves explicit evaluation costs. [Paper](../moment-evaluation/paper.pdf) · [Evidence and scope](../moment-evaluation/verification.md).

**Coordinate and physics follow-up:** [Exact Semiprime Coordinates](../semiprime-coordinates/) makes the N-only indices explicit, supplies a replacement coordinate decoder, and develops prescribed-time trajectories and optical contrast bounds. Its 300-pair coordinate audit is separate from the 325-pair collision census here.

## What is proved

For a promised semiprime $N=pq$, with distinct primes $p>q$, every unordered prime pair gives one vertex. A horizontal line can cross an earlier connecting segment or vertical post before reaching its unique correct vertex. An exact vertex window detects equality; a full vertical line or a post detects a different condition.

![Three collision surfaces for N=65, with first contact at different horizontal positions.](figures/collision-surfaces.png)

### A sufficient geometric distance

Let $F=(p,q)$, $A_N=(\sqrt N,\sqrt N)$, and $D=\|F-A_N\|_2$. Writing $S=p+q$ gives

$$
D^2=S^2-2\sqrt N S,
\qquad S=\sqrt N+\sqrt{N+D^2}.
$$

The factors follow from $(S\pm\sqrt{S^2-4N})/2$. A polynomial-time N-only estimate of $D$, with additive error polynomial in input bit length, would suffice for polynomial-time recovery. The paper proves this conditional implication; it does not construct the required estimator.

For $Q=D^2$, the sharper error bound is

$$
|\widehat S-S|\le\frac{|\widehat Q-Q|}{2\sqrt N}.
$$

A certified squared-distance interval of width $\sqrt N\operatorname{poly}(b)$, where $b$ is bit length, therefore gives polynomially many possible sums. For odd factors, an exact interval of width less than $4\sqrt N$ for $Q$ isolates at most one even sum.

![The distance from the square-root reference point to the factor point on pq=65.](figures/factor-distance.png)

### Exact wave geometry, with false wells

The compact N-only function

$$
E_N(x)=\sin^2(\pi x)+\sin^2(\pi N/x),\qquad 2\le x\le\sqrt N,
$$

has its unique zero at the smaller factor. For distinct odd primes, set

$$
L=\lceil\sqrt N+1/2\rceil,\qquad U=(N-1)/2.
$$

Reciprocal-coordinate cells prove at least $\max\{0,U-L-2\}=N/2-O(\sqrt N)$ distinct positive local minima. This is an obstruction for this particular landscape and local descent; it is not a lower bound for every factoring algorithm.

There is also a false well inside $(2,2N/(N-2))$, with minimum energy at most $4\pi^2/(N-1)^2$. Thus arbitrarily small numerical energy does not, by itself, certify the true factor.

![The unique true zero and a positive false minimum in the N=65 wave landscape.](figures/wave-landscape.png)

## Reproducible finite evidence

| Audit | Exact outcome |
|---|---:|
| Prime-pair vertices through larger prime 101 | 325 distinct products |
| Targets with an earlier strict interior crossing | 268 |
| Earlier strict interior crossings in total | 3,153 |
| Odd prime pairs checked against the wave-cell formulas | 300 / 300 |
| Largest toy product | 9,797, or 14 bits |
| Rows checked against the record-height formula | 25 / 25 |
| Record heights | 57 |

All inputs were constructed from known small primes. The wave counts certify lower bounds on local minima, not exact total minima. These computations measure finite geometry and do not benchmark unknown-factor recovery.

Run the standard-library checks from this directory:

```bash
python code/verify.py
python code/verify_extension.py
```

Build the manuscript with `tectonic paper.tex`. A separately configured TeX installation can also use `latexmk -pdf paper.tex`. Figure regeneration requires NumPy and Matplotlib and uses `python figures.py`.

The complete parsed outputs match the two packaged result objects. See [verification scope](verification.md) and [verification records and hashes](verification.json).

## Files

| Material | Files |
|---|---|
| Manuscript | [PDF](paper.pdf), [TeX](paper.tex) |
| Illustration | [Interactive collision demo](collision-demo.html), [figure-generation script](figures.py) |
| Original geometry audit | [Python](code/verify.py), [JSON result](results/toy-checks.json) |
| Extended exact audit | [Python](code/verify_extension.py), [JSON result](results/extension-checks.json) |
| Extended written proofs | [Proof note](proofs/extension.md) |
| Verification | [Scope](verification.md), [JSON records](verification.json) |
| Reproduction package | [Source archive](source.zip) |

The cost model tracks build time, setup time, online evaluation, verification, index storage, and peak storage. No runtime or memory benchmark is invented for an unimplemented general solver. The interactive demo's arithmetic was checked across its target and surface choices; its final browser rendering was not visually inspected in this environment.

## Paths forward

1. Construct an N-only squared-distance estimator with a certified interval of width $\sqrt N\operatorname{poly}(b)$, including preprocessing costs.
2. Prove a fast exact factor-coordinate comparison or prefix equality evaluator, with decoding costs included.
3. Give a global wave-search procedure that escapes or excludes the proved false wells, with explicit work and precision bounds.

[RSA catalog](../index.html) · [Mathematics catalog](../../../index.html) · [domthedeveloper.com](https://domthedeveloper.com)
