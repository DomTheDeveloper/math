# From Coordinates to Certificates

## Shared-Base Inputs, Controlled Flows, and Binary Multiplier Energies

**Dom the Developer · December 9, 2026**

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Reading page](index.html) · [Complete package](source.zip) · [Verification scope](verification.md) · [Publication record](verification.json)

This follow-up to [Exact Semiprime Coordinates](../semiprime-coordinates/) addresses the missing certificate-construction step. It gives an exact N-only construction for the explicitly structured family used in that paper's large examples, a controlled first-order flow for the resulting root readout, and a binary multiplication energy formed from N and a factor-width promise.

**Research status:** the restricted-family construction, ideal flow guarantees, and static binary constraints have written proofs. General polynomial-time certificate acquisition or preparation of a valid binary state remains unresolved. The 4096-bit recovery results concern the existing public structured fixtures.

![The restricted-family certificate construction, controlled root readout, and binary multiplication formation.](figures/construction-overview.png)

## The structure of the existing large inputs

The earlier large examples have the form

$$N=(aB+1)(bB+1),\qquad 0<a,b<B.$$

For those published fixtures, the public rule determines the base from N's bit length:

$$n=\operatorname{bitlength}(N),\qquad B=2^{n/2-32}.$$

The coefficients are odd and satisfy

$$3\cdot2^{30}\le b<a<2^{32}.$$

Their common base and bounded coefficients expose their sum and product in N. The earlier checks correctly established supplied-coordinate decoding. This note adds a necessary qualification: the same inputs also permit direct N-only retrieval under their public format promise. They cannot establish performance on general balanced semiprimes.

### Exact carry correction

Compute

$$T=(N-1)/B,\qquad R=T\bmod B,\qquad H=\lfloor T/B\rfloor.$$

Under the promise, T is an integer. The carry c is either zero or one and is determined by

$$c=\begin{cases}1,&H>BR,\\0,&H<BR.\end{cases}$$

Equality cannot occur on the stated family. The coefficient sum and product are

$$S=R+cB=a+b,\qquad P=H-c=ab.$$

To verify the carry rule, expand T = abB + a + b. If c = 0, then H = ab < B(a + b) = BR. If c = 1, then

$$H-BR=(B-a)(B-b)+1>0.$$

The remaining discriminant is

$$D=S^2-4P=(a-b)^2.$$

An exact integer square root gives the coefficients, followed by the factors:

$$a,b=\frac{S\pm\sqrt D}{2},\qquad p=aB+1,\quad q=bB+1.$$

The recovery function receives N alone. The format rule is public domain information; reference factors and their prime certificates are consulted only after that function returns.

Once the recovered factors are ordered as p > q, compute

$$J=\frac{(p-2)(p-3)}2+q-1.$$

The singleton interval [J,J] is the requested certificate. Its width is zero, so it meets the earlier width-at-most-isqrt(N) theorem. This completes the construction on the advertised family with polynomial bit cost.

### Exact large-fixture outcomes

The verifier reuses the same two public products at each of 128, 256, 512, 1024, 2048, and 4096 product bits. It generates no new large input population.

| Exact check | Result |
|---|---:|
| N-only restricted-family recoveries | 12 / 12 |
| Singleton coordinate certificates | 12 / 12 |
| Reference Proth prime certificates | 24 / 24 |
| Ordered toy coefficient pairs, bases 2 through 32 | 10,416 / 10,416 |
| Toy carry-zero cases | 4,960 |
| Toy carry-one cases | 5,456 |

The two 128-bit products require carry one. All ten larger cases require carry zero. Both actual 4096-bit products have 2048-bit prime factors, but their coefficient discriminants have only 55 and 57 bits; their coefficient differences have 28 and 29 bits. This small algebraic core explains the easy recovery.

The input file is copied unchanged from the prior publication. Its SHA-256 is

~~~text
19521c1c9f310877da687b510fa38ea8f9c8be9fc9f6219defda3fc5423db143
~~~

See the [public fixtures](data/public-proth-fixtures.json) and [complete structure checks](data/structure-checks.json).

## A controlled root-readout flow

After S and P have been extracted from N, the scalar D is known without supplying a factor. For distinct coefficients, write D = d² with positive integer d.

Consider the dimensionless first-order model

$$\frac{dz}{d\tau}=D-z^2+\xi(\tau),\qquad 0\le z(0)\le\epsilon.$$

Assume a bounded disturbance and endpoint readout:

$$|\xi(\tau)|\le\eta<D,\qquad |\widehat z(1)-z(1)|\le\rho,$$

where the nonnegative error budgets satisfy

$$\epsilon+\eta+\rho\le\frac14.$$

Then nearest-integer rounding of the measured endpoint returns d exactly.

For zero disturbance and zero initial state, the solution is

$$z_*(\tau)=d\tanh(d\tau).$$

At unit time,

$$0<d-z_*(1)=\frac{2d}{e^{2d}+1}\le\frac2{e^2+1}<\frac14.$$

The perturbed state remains nonnegative. Comparing it with the nominal trajectory gives an additional error of at most epsilon + eta at unit time; adding the readout error still keeps the total strictly below one half.

This proves a root-readout guarantee for the specified first-order model. Choosing one second as the time unit refers to this stage. Input processing, coefficient programming, resetting, measurement, and verification retain their own costs. Range, maximum response rate, bandwidth, noise, and readout resolution must also be charged in an apparatus proposal. No apparatus was built or timed, and digital integer square-root extraction is already polynomial.

The unknown d is used to state and prove the solution; it is not a coefficient supplied to the flow. The input-dependent coefficient is D, extracted from N by the preceding digit identities.

### Normalizing the state range

A second realization uses parameters computed from D alone:

$$L=\operatorname{bitlength}(D),\quad s=\lceil L/2\rceil,\quad
U=2^s,\quad K=s+4,\quad R=D/U^2.$$

The ideal flow

$$w'=K(R-w^2),\qquad w(0)=0$$

satisfies |Uw(1) − d| < 1/8. Its state and total path stay below one, its speed stays below K, and its acceleration magnitude stays below 2K². Thus normalizing the range avoids the unnormalized model's large coordinate excursion and initial rate.

For a perturbed realization, the guarantee persists when the nonnegative initial state is at most epsilon/U, additive forcing is bounded by eta/U, and endpoint readout error is at most rho/U, with epsilon + eta + rho ≤ 1/4. Scale the measured endpoint by U before rounding. A programming error in R contributes forcing K times that error and must fit the same budget.

The tradeoff is accurate parameter programming and readout: resolving the scaled root requires tolerances on the order of 1/U, with the corresponding model-specific perturbation budgets. Their binary descriptions have O(log D) fractional bits. This is a precision specification, not a claim of free physical acquisition or a universal impossibility bound. The one-unit-time statement still concerns the root-readout stage of the structured-family method.

## What a supplied low-energy point would certify

For the continuous potential

$$V_N(x)=\sin^2(\pi x)+\sin^2(\pi N/x),$$

suppose x > 0, y = N/x, x,y ≥ 2, and

$$\frac{\sqrt N}{2}\le x\le2\sqrt N.$$

If a supplied certified bound satisfies

$$V_N(x)\le E\le\frac1{2N},$$

then the nearest integers a,b to x,y obey ab = N. The proof bounds their product error by

$$|N-ab|\le\frac12\sqrt{x^2+y^2}\sqrt E+\frac E8
\le\sqrt{\frac{17}{32}}+\frac1{16N}<1.$$

Because N and ab are integers, equality follows. Readout must certify the same nearest integers: for example, each uncertainty interval must lie strictly inside a single nearest-integer rounding bin. A small floating energy estimate without a certified bound and readout containment does not meet these hypotheses.

This is a certificate for a supplied point. It gives no acquisition or convergence procedure for finding such a point.

## A binary formation from N and the factor width

Under the promise that both factors have m bits, m = ceil(bitlength(N)/2) follows from N alone. The second formation allocates two binary factor registers, partial products, accumulator registers, and carries. It pins the low and high factor bits to one, so valid inputs are odd m-bit integers. The output register is pinned to the bits of N.

For binary variables, an AND gate uses the nonnegative penalty

$$ab-2az-2bz+3z,$$

which vanishes exactly when z = ab. A full adder uses

$$\left(a+b+c-t-2u\right)^2,$$

which vanishes exactly when its sum and carry outputs are correct. Pin penalties enforce the prescribed input and output bits.

Their sum h is a nonnegative integer on binary configurations. It satisfies

$$h=0\quad\Longleftrightarrow\quad
\text{valid odd m-bit factors of N with consistent gate values}.$$

Under the distinct-prime semiprime promise, the zero states give the two factor orders. Every invalid binary configuration has h at least one. Reading a valid state therefore yields the factors and a singleton coordinate certificate.

The literal architecture has

$$M(m)=5m^2+2m\quad\text{variables},\qquad
P(m)=3m^2+2m+4\quad\text{local penalty functions}.$$

At m = 2048, corresponding to two 2048-bit factor registers, these formulas give **20,975,616 variables** and **12,587,012 local penalty functions**. These are logical construction counts before expanding the local penalties into monomials. The verifier does not build or simulate that large circuit.

The unit gap concerns the static binary energy. It supplies no annealing-path gap, mixing-time, global convergence, or state-preparation bound. A polynomial description of the formation does not yet give a polynomial procedure for reaching one of its zero states.

The ideal-energy acceptance threshold h < 1 applies to an actual binary assignment, or to a diagonal energy eigenstate with that energy. A small ensemble or quantum mean energy does not by itself identify a valid configuration. The manuscript's coefficient-error bounds concern classical diagonal energy perturbations; they do not establish coherent dynamics or preparation guarantees.

### Exact toy formation checks

The fixed audit uses (N,m) = (35,3), (143,4), (899,5), and (3599,6).

| Static check | Result |
|---|---:|
| Toy formations | 4 |
| Canonical input assignments | 5,440 |
| Zero states, including both factor orders | 8 |
| Single-variable flips from zero states | 932 |
| Terminal-carry zero checks | 30,912 |

Every input bitstring is enumerated for these toy widths. Its internal gate values are computed forward. Completeness of the zero-state characterization uses the unique zero-energy output of each local gate and the feed-forward order; the verifier does not enumerate every internal bitstring. Single-flip checks establish the tested local penalties and do not demonstrate global dynamics.

See [binary-formation-checks.json](data/binary-formation-checks.json).

## Reproduce the package

Run from this directory:

~~~sh
python3 code/verify_structure.py --check
python3 code/verify_binary_formation.py --check
python3 figures.py
tectonic paper.tex
~~~

The exact verifiers use the Python standard library. Their only command-line modes are fixed-cohort --write and --check. Figure generation uses the plotting dependencies listed by figures.py. [Code instructions](code/README.md) explain regeneration and the evidence boundaries.

| Evidence category | Content |
|---|---|
| Written proof | Shared-base carry correction and recovery; controlled root readout; supplied low-energy certificate; static binary characterization and size formulas |
| Exact finite evidence | Existing public structured products and bounded toy arithmetic and gate checks |
| Floating visualization | Illustrative plotted trajectories or curves, separate from the proof and exact records |
| Unresolved | General certificate acquisition and efficient preparation of a valid binary state |

No new runtime benchmark, physical measurement, large circuit simulation, general RSA retrieval result, or Lean kernel check is reported. The final PDF, rendering, links, and artifact hashes are documented separately in [verification.json](verification.json).

## Paths forward

1. Derive a certified narrow coordinate interval for a broader family without relying on the shared-base digit structure.
2. Specify a preparation or evolution rule for the binary formation and prove its success, precision, and total cost from a justified initialization.
3. Turn the controlled flow into an apparatus proposal that accounts for coefficient programming, dynamic range, bandwidth, reset, readout, and verification.
4. Keep structured-family recovery, static constraints, and general retrieval evidence distinct as the work expands.
