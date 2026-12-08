# Certifying the Moment: Numerical Evidence and Evaluation Costs

**Dom the Developer — December 8, 2026**

## Result

A bounded implementation now encloses the finite hyperbola moment using only
the input integer and the stated semiprime promise. It succeeds on six fixed,
previously known-factor examples, from 4 to 13 bits. Each resulting interval
for the sum contains exactly one integer, which agrees with its withheld
verification witness. The corresponding squared-distance intervals also pass
exact rational containment checks.

The computation is an interval numerical audit, conditional on the correctness
of the experimental `mpmath.iv` backend. It is not a formally verified proof
implementation. No large-modulus recovery experiment was performed.

The main new analytical conclusions are that the denominator has a useful
factor-independent lower bound, that ordinary grid agreement can be misleading
even in exact arithmetic, and that several explicit evaluation strategies still
have costs exponential in the bit length. None of the restricted-method bounds
is a general lower bound for factorization or for all possible moment evaluators.

## 1. Mathematical object and assumptions

Throughout the factor-sensitive conclusions, assume

$$
N=pq,\qquad p>q\ge3\text{ distinct odd primes},\qquad p/q<2.
$$

Write $r=\sqrt N$, $S=p+q$, and

$$
Q=(p-r)^2+(q-r)^2=S(S-2r).
$$

The balance promise is an assumption. It is not inferred from the bit length of
$N$. Equal bit lengths of the two factors are one sufficient way to ensure it.

Set $b=\operatorname{bitlength}(N)$ and use the exact integer parameter

$$
B=20N(b+2).
$$

On $I=[r/\sqrt2,r]$, define

$$
E(x)=\sin^2(\pi x)+\sin^2(\pi N/x),\quad
w(x)=\sqrt{1+(N/x^2)^2},\quad H(x)=x+N/x,
$$

$$
Z=\int_I w(x)e^{-BE(x)}\,dx,\qquad
\mu=\frac{\int_I H(x)w(x)e^{-BE(x)}\,dx}{Z}.
$$

The finite concentration theorem from the preceding note states

$$
|\mu-S|\le1/8.
$$

That theorem was originally proved at $\beta_0=20N\ln(4N)$. Its proof remains
valid at every larger inverse temperature, since the tail bound is proportional
to $\sqrt\beta e^{-\beta/(5N)}$, which is decreasing for
$\beta>5N/2$. Since $\ln(4N)<b+2$, the exact integer $B$ qualifies.
It avoids a numerical logarithm in constructing the input parameter.

The denominator bound needed below is

$$
Z\ge z_0:=\frac{2}{\pi e\sqrt B}.
$$

For a short proof, use signed arclength $s$ from the integer factor point.
Chord distance is at most arclength, so $E\le\pi^2s^2$. The point lies more
than $1/4$ horizontally from either relevant endpoint, so the arclength
segment $|s|\le1/(\pi\sqrt B)$ is available. On it the density is at least
$e^{-1}$, and integrating gives the claimed lower bound. The formula used
by the evaluator contains no factor position.

## 2. The implemented interval calculation

[toy_interval_moment.py](code/toy_interval_moment.py) accepts only six predetermined small fixtures. Its
integration function receives $N$, computes $B$, and covers the entire
domain with a dyadic partition of an auxiliary parameter $t\in[0,1]$.
Factor witnesses appear only in post-verification.

On each panel, interval arithmetic encloses the range of the complete density
$w e^{-BE}$. Multiplying that range by the panel width encloses its mass.
For the numerator, the implementation centers at $2r$ and uses

$$
\mu=2r+\frac{\int_I(H-2r)w e^{-BE}\,dx}{Z}.
$$

Centering reduces unnecessary interval uncertainty. Since $H'\le0$ on the
domain, its values at the panel endpoints give a tighter range than a direct
interval substitution into $x+N/x$. Also $H-2r\ge0$, allowing a justified
nonnegative clamp.

The algorithm refines the panel with the largest estimated contribution to
uncertainty. Floating-point numbers are used only for this queue priority;
they never enter a certificate. Directed lower and upper endpoint sums are
maintained separately. The resulting denominator enclosure is intersected with
the analytic lower bound $z_0$. The resulting moment enclosure is intersected
with its known range $[2r,3r/\sqrt2]$.

The stopping test is a certified moment-interval width at most $1/8$. The
finite theorem then produces a sum enclosure of width at most $3/8$:

$$
\mu\in[L,U]\quad\Longrightarrow\quad
S\in[L-1/8,U+1/8].
$$

Intersecting this with the known sum range and applying interval arithmetic to
$S(S-2r)$ gives the recorded $Q$ enclosure. These intervals are computed
before inspecting the known factors.

There is also a uniform precision statement for exact endpoint propagation.
On the allowed sum range,

$$
0\le \frac{d}{dS}\bigl[S(S-2r)\bigr]
\le 2(3/\sqrt2-1)r.
$$

Consequently a moment interval of width at most $1/8$ yields a squared-distance
interval of width at most

$$
\frac34(3/\sqrt2-1)\sqrt N<0.841\sqrt N.
$$

Its midpoint has error less than $0.421\sqrt N$. Numerical endpoint propagation
must additionally include its arithmetic rounding, as the implementation does.
Every recorded interval, including that rounding, has width less than
$0.85\sqrt N$, verified by exact rational squaring. This completes the
precision chain for these calculations; it supplies no polynomial-time bound
for obtaining the input moment interval.

### Measured results

The displayed endpoints below are rounded outward. Exact binary endpoint
ratios, the corresponding $Q$ intervals, and all cost observations are in
[toy_interval_results.json](data/toy_interval_results.json).

| N | Bits | Certified moment interval | Interval evaluations | Final panels | Known sum, checked afterward |
|---:|---:|---:|---:|---:|---:|
| 15 | 4 | [7.9459, 8.0688] | 55 | 28 | 8 |
| 35 | 6 | [11.9513, 12.0687] | 51 | 26 | 12 |
| 143 | 8 | [23.9635, 24.0647] | 53 | 27 | 24 |
| 2491 | 12 | [99.9498, 100.0696] | 137 | 69 | 100 |
| 5183 | 13 | [143.9861, 144.0942] | 157 | 79 | 144 |
| 5353 | 13 | [153.9377, 154.0628] | 1367 | 684 | 154 |

These are bounds on the continuous moments, rather than decimals obtained from
an unverified quadrature rule. A targeted independent implementation review
found no enclosure defect in the domain coverage, directed accumulation,
denominator floor, monotonicity bounds, or $Q$ transformation, subject to
the stated mathematical and arithmetic assumptions.

The complete partition is checked with exact rational endpoints. For each
known sum $S$, the $Q$ check reduces comparisons with
$S^2-2S\sqrt N$ to rational squared inequalities, with signs checked before
squaring. The recorded enclosures reproduced exactly across repeated runs.

`mpmath.iv` supplies interval arithmetic but its official documentation calls
the support experimental. This audit trusts that implementation for elementary
arithmetic, square roots, sine, exponential, and pi. Neither a floating-point
run nor a code review constitutes proof-assistant verification. See
https://mpmath.org/doc/current/contexts.html#arbitrary-precision-interval-arithmetic-iv.

## 3. A precise false-convergence counterexample

For the fixed known example

$$
N=2491=47\cdot53,\qquad B=697480,
$$

consider normalized composite trapezoid rules with 4, 8, 16, 32, and 64 panels.
All these grids contain the node

$$
x_* = \sqrt{N/2}+\frac14(\sqrt N-\sqrt{N/2}),
\qquad H(x_*)=102.90621967315\ldots.
$$

A fixed 65-node interval audit establishes

$$
0.04398<E(x_*)<0.044,
\qquad E(x_j)-E(x_*)>0.0342\quad(j\ne*).
$$

The exact mathematical normalized ratios $\mu_m$ consequently satisfy

$$
|\mu_m-H(x_*)|<10^{-10000}
\quad(m=4,8,16,32,64).
$$

Yet the concentration theorem gives $\mu\in[99.875,100.125]$, so every
one of these apparently converged ratios has error greater than $2.7812$.
This statement is established by relative-weight bounds. It does not involve
computing ten thousand digits of a ratio, and it does not depend on underflow.

The denominator immediately reveals the failure:

$$
Z_m<10^{-13000},\qquad
Z\ge\frac{2}{\pi e\sqrt{697480}}>0.00028.
$$

Thus a normalized ratio can look stable while its numerator and denominator
have both missed essentially all the relevant mass. The companion fixture
passes 90 interval and structural checks at 60 decimal digits. Full deductions
are in [sampling_derivation.md](proofs/sampling_derivation.md).

![False convergence and the complete interval audit](figures/false-convergence.png)

## 4. Evaluation costs: what has and has not improved

The parameters themselves have only polynomial bit length. In particular,
$B=20N(b+2)$ has $O(b)$ bits. A large numerical value of $B$ is not a
proof of computational difficulty. The cost question is how many regions or
terms must be accounted for, and how accurately their contributions can be
evaluated.

### Deterministic Taylor construction

[evaluator_derivation.md](proofs/evaluator_derivation.md) gives a factor-independent certified construction.
It first excludes the portions of the real interval farther than
$1/(2\lceil\sqrt N\rceil)$ from every integer, using a sine lower bound and
an explicit omitted-mass budget. It then integrates the retained neighborhoods
using complex-analytic Taylor remainder bounds.

The construction enumerates $O(\sqrt N)$ integer neighborhoods and proves a
bound of $130\lceil\sqrt B\rceil=O(\sqrt{Nb})$ Taylor panels with degree
$O(b)$. It also specifies stable coefficient extraction and explicit numerical
error budgets. Conditional on implementing validated scalar arithmetic with
polynomial bit cost, its total cost is
$O(\sqrt N\,\operatorname{poly}(b))$. The analytic panel and error bounds are
proved; that arithmetic implementation has not been built or benchmarked. This
construction is distinct from the adaptive interval method in the toy table.

The construction removes unnecessary integration over the gaps. It still
enumerates a square-root-sized family of candidate neighborhoods, so it does
not establish the desired polynomial-in-bit-length estimate.

### Uniform rejection sampling

Let $\mathcal L=\int_Iw\,dx=\Theta(\sqrt N)$. The sampling derivation proves

$$
\frac{2}{\pi e\sqrt B}\le Z\le
\frac{\sqrt{5\pi}}{2\sqrt B}+\mathcal L e^{-B/N}.
$$

Uniform-arclength proposals accepted with probability $e^{-BE}$ therefore
have acceptance probability $\Theta(1/(\sqrt N\sqrt B))$. Their expected
number of proposals per acceptance is

$$
\Theta(\sqrt N\sqrt B)=\Theta(N\sqrt b).
$$

Uniform horizontal proposals with acceptance probability $w e^{-BE}/\sqrt5$
have the same order. This result grants ideal exact continuous sampling and
acceptance decisions. It applies to these specified proposal mechanisms only.
Producing one accepted point also does not by itself certify a numerical mean.

### Fourier expansion

The modified Bessel identity gives

$$
e^{-B\sin^2(\pi t)}=\sum_{k\in\mathbb Z}a_ke^{2\pi i kt},
\qquad a_k=e^{-B/2}I_{|k|}(B/2),
$$

where all coefficients are nonnegative and sum to one. Therefore

$$
e^{-BE(x)}=\sum_{k,\ell}a_ka_\ell e^{2\pi i(kx+\ell N/x)}.
$$

For the omitted one-dimensional coefficient mass
$\delta_K=\sum_{|k|>K}a_k$, rectangular truncation gives

$$
\left|\frac{A_K}{Z_K}-\frac AZ\right|
\le\frac{12N\delta_K}{z_0-2\sqrt N\delta_K}.
$$

The choice $\delta_K\le z_0/(256N)$ makes this truncation error less than
$1/16$. With $D=\ln(256\pi eN\sqrt B)$, one sufficient cutoff is

$$
K=\left\lceil2\sqrt{(B/2)D}+D\right\rceil=O(\sqrt N\,b).
$$

Direct enumeration consequently retains $O(Nb^2)$ product modes, before
the cost of evaluating their weighted oscillatory integrals.

A separate restricted lower bound is useful. Since
$a_k\le a_0\le\sqrt\pi/(2\sqrt B)$, each original product coefficient is
at most $\pi/(4B)$. At the integer factor point every phase equals one.
Retaining $M$ original terms can therefore achieve uniform error at most
$1/2$ only if

$$
M\ge2B/\pi.
$$

This is a lower bound on that term-retention representation and uniform error
criterion. It is not a bound on compressed summation, direct kernel evaluation,
moment-only approximation, or arbitrary algorithms. [fourier_derivation.md](proofs/fourier_derivation.md)
also supplies explicit numerical error budgets and explains why an ordinary
unwindowed Mellin transform has no convergence strip here.

The source identities are NIST DLMF 10.35.1--2 and 10.32.1,3:
https://dlmf.nist.gov/10.35 and https://dlmf.nist.gov/10.32.
The error and term-count bounds are derived in the companion note.

## 5. Cost ledger for the implemented fixed fixtures

| Cost | Recorded scope |
|---|---|
| $T_{\rm build}$ | No compilation; interpreted Python source. Import time is recorded separately. |
| $T_{\rm setup}$ | Construction of $B$, interval endpoints, and the analytic denominator floor for each fixture. |
| $T_{\rm online}$ | Interval evaluations, refinement queue, and the stopping enclosure; 51 to 1367 interval evaluations across the six fixtures. |
| $T_{\rm verify}$ | Exact partition coverage, promise/witness consistency, and exact rational $Q$-containment checks. |
| $S_{\rm index}$ | Zero bytes; no precomputed factor table or index. The public whitelist is an experiment restriction. |
| $S_{\rm peak}$ | The largest active partition has 684 panels. The recorded process peak is 14364 KiB, including Python and imported libraries. |

The recorded online times are approximately 0.009--0.233 seconds in this
environment. These are observations on tiny fixtures, not benchmarks for
cryptographic input sizes. Full setup, online, verification, import and memory
observations remain in the JSON. The process high-water mark is for the whole
run, not a separately measured peak for each fixture.

## 6. Reproduction and files

Install the recorded arithmetic dependency, then replay the fixed experiments:

```bash
python -m pip install -r requirements.txt
python code/reproduce.py
```

The publication helper stages the unchanged scientific programs and frozen data
in a temporary directory. It replays all six complete-domain interval calculations,
checks every recorded enclosure and evaluation count, repeats the unique-integer
sum and exact rational squared-distance checks, and repeats the 90-check grid
counterexample. It compares deterministic sampling records while allowing machine
metadata and timings to vary. Published result files are never overwritten by this
helper. No target arguments are accepted.

The original programs remain available in `code/` with their original bytes. They
write beside their own source files and expect the original flat working layout;
use the staging helper above with this organized publication layout. Assertions
must remain enabled in the scientific programs.

To reproduce the figure, install NumPy and Matplotlib, then run `python figures.py`.
This second helper executes the unchanged [figure source](code/figures.py) in a
temporary directory and writes new images to `reproduced-figures/`; the published
figure is retained. Build the manuscript from this directory with
`tectonic paper.tex`, or use a separately configured LaTeX installation.

| Material | Files |
|---|---|
| Manuscript | [Eight-page PDF](paper.pdf), [LaTeX](paper.tex) |
| Scientific interval program | [Source](code/toy_interval_moment.py), [frozen records](data/toy_interval_results.json) |
| Independent fixed replay | [Original verifier](code/verify_replay.py), [safe publication helper](code/reproduce.py) |
| Grid counterexample | [Source](code/sampling_audit.py), [frozen records](data/sampling_results.json) |
| Concentration theorem | [Finite-moment proof](proofs/finite-moment-proof.md) |
| Evaluation proofs | [Fourier](proofs/fourier_derivation.md), [sampling](proofs/sampling_derivation.md), [Taylor construction](proofs/evaluator_derivation.md) |
| Figure | [PNG](figures/false-convergence.png), [PDF](figures/false-convergence.pdf), [frozen source](code/figures.py), [staging helper](figures.py) |
| Verification | [Scope](verification.md), [original replay receipt](verification.json), [PDF review](pdf-review.json), [publication provenance](publication-manifest.json) |
| Complete package | [Source archive](source.zip), [SHA-256 sums](SHA256SUMS) |

The [reading page](index.html) summarizes the results and their limits. The original
[collision-distance note](../collision-distance/) gives the geometric motivation.
This project preserves one canonical copy of each scientific artifact; the
publication manifest maps the organized paths to their frozen source hashes.

## Paths forward

The remaining research objective is a certified evaluator whose total cost is
polynomial in $b$, or another efficiently computed $N$-only enclosure for
$Q$ of width $\sqrt N\,\operatorname{poly}(b)$. Useful routes would need
an explicit way to aggregate or exclude many integer neighborhoods at once,
or to sum the oscillatory kernels collectively with a certified error budget.

Further experiments should preserve complete-domain error certificates and
count setup, online work, verification, index storage, and peak storage. The
fixed examples establish that the moment can be enclosed numerically without
feeding its factor location into the integrator. They do not establish a
polynomial-time algorithm, a general 2048-bit recovery result, or a universal
impossibility theorem.

[RSA catalog](../index.html) · [Mathematics catalog](../../../index.html)
