# Resolution and Conditioning of Normalized Fourier Filters

**Dom the Developer**  
December 6, 2026

This note proves resolution and norm bounds for a specified class of linear Fourier filters. It gives sharp one-frequency extremizers and exact finite checks of their algebra. The analytic results have **written mathematical proofs**; the program verifies rational witnesses, not a machine-formalized version of those proofs. No novelty or fast-factoring claim is made.

[Validation program](verify_filters.py) · [Recorded results](results.json) · [Total Gaussian bias](../enclosure/README.md) · [Parent research module](../)

## 1. The filter class

Let $\mu$ be a finite Borel measure supported on $[-T,T]$, with $T\ge0$, and define

$$
K(u)=\int e^{itu}\,d\mu(t),\qquad K(0)=\mu([-T,T])=1.
$$

The normalization is exact. Write $W=\|\mu\|_{\mathrm{TV}}$ for total variation; necessarily $W\ge1$. Throughout, $\delta>0$ and $0\le\varepsilon<1$. The prescribed response condition is $|K(\delta)|\le\varepsilon$.

We distinguish positive probability measures, real signed measures, and complex measures. A finite weighted sample formula is included as an atomic measure. The support radius $T$ measures the available frequencies; it is not a sample count.

## 2. A sharp bound for positive probability weights

For a positive probability measure,

$$
\boxed{
|K(\delta)|\le\varepsilon
\quad\Longrightarrow\quad
T\ge\frac{\arccos\varepsilon}{\delta}.
}
$$

**Proof.** If $T\delta<\arccos\varepsilon\le\pi/2$, then

$$
\Re K(\delta)
=\int\cos(t\delta)\,d\mu(t)
\ge\cos(T\delta)>\varepsilon,
$$

contradicting the prescribed modulus. Equality is attained when $T\delta=\arccos\varepsilon$ by $\mu=(\delta_{-T}+\delta_T)/2$, for which $K(u)=\cos(Tu)$. Here $\delta_x$ denotes a unit point mass at $x$.

The extremizer suppresses the specified frequency and has large responses elsewhere. It proves sharpness of this one-frequency statement without providing a complete isolation filter.

## 3. Signed and complex weights: exact norm tradeoffs

For either a real signed or a complex measure,

$$
\begin{aligned}
1-\varepsilon
&\le |K(0)-K(\delta)|\\
&\le\int|1-e^{it\delta}|\,d|\mu|(t)\\
&\le\delta\int|t|\,d|\mu|(t)
\le T\delta W.
\end{aligned}
$$

Consequently,

$$
\boxed{TW\ge\frac{1-\varepsilon}{\delta}.}
$$

There is a sharper exact answer. Put $\alpha=T\delta$, $c=\cos\alpha$, and $s=\sin\alpha$. In the regime $0<\alpha<\arccos\varepsilon$, the minimum possible total variations are

| Measure class | Exact minimum $W$ |
| --- | --- |
| Real signed | $\displaystyle \frac{1+c-2\varepsilon}{1-c}=\frac{2(1-\varepsilon)}{1-c}-1$ |
| Complex | $\displaystyle \frac{\sqrt{1-2\varepsilon c+\varepsilon^2}}{s}$ |

For $\alpha\ge\arccos\varepsilon$, both minima are $1$: a feasible positive measure is supported at $\pm\arccos(\varepsilon)/\delta$, inside the available interval. At $T=0$, no measure with mass one can satisfy the response condition.

### Real signed proof and extremizer

In the Jordan decomposition $\mu=\mu^+-\mu^-$, the positive and negative masses are $(W+1)/2$ and $(W-1)/2$. Since $c\le\cos(t\delta)\le1$,

$$
\Re K(\delta)\ge c\frac{W+1}{2}-\frac{W-1}{2}.
$$

Together with $\Re K(\delta)\le\varepsilon$, this gives the claimed lower bound. It is attained by

$$
\mu=
\frac{1-\varepsilon}{2(1-c)}(\delta_{-T}+\delta_T)
+\frac{\varepsilon-c}{1-c}\delta_0.
$$

The center weight is negative, the mass is one, and $K(\delta)=K(-\delta)=\varepsilon$.

### Complex proof and extremizer

Let $r=\sqrt{1-2\varepsilon c+\varepsilon^2}$. For every $|\theta|\le\alpha$,

$$
|(1-\varepsilon c)+(\varepsilon-c)e^{i\theta}|\le sr.
$$

The two real coefficients have opposite signs, so the maximum squared modulus occurs at $\cos\theta=c$; direct substitution gives $s^2r^2$. Integrating against $\mu$ yields

$$
|(1-\varepsilon c)+(\varepsilon-c)K(\delta)|\le Wsr.
$$

Because $\varepsilon-c<0$ and $\Re K(\delta)\le\varepsilon$, the real part on the left is at least $r^2$. Thus $W\ge r/s$. Equality is attained by

$$
\mu=
\left(\frac12+\frac{i(c-\varepsilon)}{2s}\right)\delta_T
+
\left(\frac12-\frac{i(c-\varepsilon)}{2s}\right)\delta_{-T}.
$$

Its atom norms sum to $r/s$, and its prescribed moment is $\varepsilon$. For fixed $\varepsilon<1$ as $\alpha\to0$, the sharp costs are

$$
W_{\mathbb R,\min}\sim\frac{4(1-\varepsilon)}{\alpha^2},
\qquad
W_{\mathbb C,\min}\sim\frac{1-\varepsilon}{\alpha}.
$$

### Requiring both signs of the frequency

The complex extremizer has

$$
K(-\delta)=2c-\varepsilon,
$$

so its one-sided success does not establish two-sided suppression. Suppose a complex measure must satisfy both $|K(\delta)|\le\varepsilon$ and $|K(-\delta)|\le\varepsilon$. First take its even symmetrization, and then its real part:

$$
\mu_{\mathrm e}(A)=\frac{\mu(A)+\mu(-A)}2,
\qquad
\nu(A)=\Re\mu_{\mathrm e}(A).
$$

Both have mass one, $\nu$ is real and even, and

$$
\|\nu\|_{\mathrm{TV}}\le\|\mu_{\mathrm e}\|_{\mathrm{TV}}\le W.
$$

Evenness cancels the sine integral, so taking the real part of the measure now gives

$$
K_\nu(\delta)
=\Re K_{\mu_{\mathrm e}}(\delta)
=\Re\frac{K_\mu(\delta)+K_\mu(-\delta)}2,
\qquad |K_\nu(\delta)|\le\varepsilon.
$$

The real signed lower bound applies to $\nu$, hence to the original norm $W$. It is sharp because the real three-atom construction suppresses both signs. These are symmetric frequency constraints; the logarithmic gaps to $N-1$ and $N+1$ are not exactly symmetric.

## 4. Variance and the Gaussian family

For any positive probability measure with finite variance $V$, bounded support is unnecessary for the stronger statement

$$
\boxed{|K(\delta)|\le\varepsilon
\quad\Longrightarrow\quad
\delta\sqrt V\ge\arccos\varepsilon.}
$$

**Proof.** For $X$ with law $\mu$, center it and write

$$
H(u)=\mathbb E e^{iu(X-\mathbb EX)}.
$$

Its modulus equals $|K(u)|$. Since $\mathbb E(X-\mathbb EX)=0$,

$$
H'(u)=i\,\mathbb E\!\left[
(X-\mathbb EX)\bigl(e^{iu(X-\mathbb EX)}-H(u)\bigr)
\right].
$$

Cauchy--Schwarz gives

$$
|H'(u)|\le\sqrt V\sqrt{1-|H(u)|^2}.
$$

Integrating the corresponding modulus inequality up to its first passage through $\varepsilon$ proves the assertion. For $\varepsilon=0$, take a limit through positive levels. A symmetric two-point distribution attains equality. When the support is $[-T,T]$, $V\le T^2$, so this also implies Section 2.

For a Gaussian with variance $\tau^2$, the exact response is

$$
|K(\delta)|=e^{-\tau^2\delta^2/2}.
$$

For $0<\varepsilon<1$, its suppression condition is equivalent to

$$
\tau\ge\frac{\sqrt{2\log(1/\varepsilon)}}{\delta}.
$$

A finite-variance Gaussian never gives an exact zero. Its logarithmic accuracy factor is a property of this family, not a consequence of the general one-frequency support theorem.

## 5. Norm cost and numerical error

For the linear functional $\mathcal L_\mu(f)=\int f\,d\mu$, the exact worst-case absolute-error amplification is

$$
\boxed{
\sup_{\|e\|_\infty\le\eta}|\mathcal L_\mu(e)|=\eta W.
}
$$

The upper bound is the total-variation inequality. For equality, write $d\mu=h\,d|\mu|$ with $|h|=1$ almost everywhere and choose $e=\eta\overline h$. This gives the supremum for bounded measurable perturbations. Continuous perturbations approximate the same supremum for a finite regular measure on the compact interval. The finite examples below attain it exactly.

To guarantee output error at most $E$ against every perturbation bounded by $\eta$, one needs $\eta W\le E$. In this model, the additional precision attributable to the norm is approximately $\log_2 W$ bits, or its ceiling for an integer bit budget. This is a conditioning statement: a large numerical value of $W$ does not imply a runtime lower bound proportional to $W$. External scaling factors must also be included when applying the norm to a larger observable.

The worst-case error model allows arbitrary error phases. It does not describe every statistical or structured-noise model. Tang, Garg, and Kempf study preparation sensitivity for a particular minimum-energy superoscillation construction [1]. White and colleagues use known frequency-comb support to remove noise outside the occupied frequencies [2]. Such prior structure is compatible with the operator-norm identity; it restricts the allowed perturbations.

## 6. What follows for adjacent logarithmic frequencies

Set $\delta_N=\log(1+1/N)$ for an integer $N\ge2$. Since $\delta_N\le1/N$, a positive normalized filter satisfying the adjacent-frequency requirement obeys

$$
T\ge\frac{\arccos\varepsilon}{\delta_N}
\ge N\arccos\varepsilon.
$$

A signed or complex filter obeys

$$
TW\ge\frac{1-\varepsilon}{\delta_N}
\ge N(1-\varepsilon).
$$

These statements concern a filter required to suppress that frequency. They do not assert that the actual coefficient $a(N+1)$ is nonzero. A uniform filter for all potentially occupied neighboring frequencies must meet the corresponding demands; known arithmetic sparsity may remove some demands.

Suppressing one frequency does not bound the full unwanted coefficient sum. That needs control of the remaining filter response and coefficient weights, together with all evaluation errors. Signed kernels also lose the positive-bias interpretation of the Gaussian observable. The [Gaussian enclosure note](../enclosure/README.md) proves a separate bound on its complete ideal bias.

These theorems neither count samples nor establish the cost of high-frequency evaluation. Adaptive, nonlinear, and number-theoretic methods can use information outside this fixed linear-filter model. No general factoring lower bound follows.

## 7. Exact finite validation

The program uses Python's standard-library Fraction arithmetic, with

$$
t=2^{-j},\qquad
c=\frac{1-t^2}{1+t^2},\qquad
s=\frac{2t}{1+t^2},\qquad
\varepsilon=0.
$$

The fixed values are $j=1,2,4,8,16,32,64,128,512,1024,4096,8192$. Here $j$ parameterizes a rational point on the unit circle; it is **not an RSA bit length or a target size**. The corresponding angle $\alpha=2\arctan t$ is recorded symbolically and never evaluated numerically.

For these cases the sharp norms are rational:

$$
W_{\mathbb C}=\frac1s=\frac{2^{2j}+1}{2^{j+1}},
\qquad
W_{\mathbb R}=\frac1{t^2}=2^{2j}.
$$

The exact dual witnesses at $\varepsilon=0$ are

$$
q_{\mathbb R}(\theta)=\frac{1+c-2\cos\theta}{1-c},
\qquad
q_{\mathbb C}(\theta)=\frac{1-ce^{i\theta}}s.
$$

Both have modulus at most one on $[-\alpha,\alpha]$, by the inequalities used above. Their integrals against their extremizing measures equal the respective norms. The program verifies their support values and objectives, the unit-circle identity, normalized masses, forward and backward moments, atom-norm squares, and matching primal/dual values. It checks perturbations of norm one and $1/8$ that attain full norm amplification. It also checks the positive two-point covariance identity and the positive zero-response boundary with phases $\pm i$.

The continuous feasibility inequalities and variance theorem remain written proofs. Finite support checks alone would not prove inequalities over an entire arc.

| Recorded check | Result |
| --- | --- |
| Fixed rational cases | 12, with 41 exact checks per case |
| Positive zero-response boundary | 5 exact checks |
| Total | All 497 exact checks passed |
| Mathematical floating-point evaluations | None |
| Largest recorded numerator or denominator | 16,385 bits |
| Validation wall time | 0.037322 seconds |
| Whole-process peak resident memory | 11,927,552 bytes |

The timing and memory are observations from CPython 3.12.16, not complexity guarantees. Validation time includes constructing and checking the rational witnesses and result rows after argument parsing. It excludes interpreter startup, imports, JSON serialization, and output writing. Peak resident memory is sampled after validation and before serialization and includes the interpreter. Construction, setup, evaluation, and verification are not separately timed. No persistent index is used.

Large outputs are symbolic: for example, $j=8192$ has $W_{\mathbb R}=2^{16384}$ and $W_{\mathbb C}=(2^{16384}+1)/2^{8193}$. Their norm-only precision overheads are respectively 16,384 bits and a value strictly between 8,191 and 8,192 bits. The latter's ceiling is 8,192. Those are properties of this synthetic filter example.

From the repository root, reproduce the fixed exact checks with

~~~bash
python3 problems/rsa/experiments/zeta-second-harmonic/compression/verify_filters.py
~~~

The optional output-path argument changes only where the JSON is written. There is no target, modulus, factor-recovery, or general filter-design input.

## References

[1] Eugene Tang, Lovneesh Garg, and Achim Kempf, [Scaling Properties of Superoscillations and the Extension to Periodic Signals](https://arxiv.org/abs/1512.00109), arXiv:1512.00109 (2015). Sensitivity results for a specified minimum-energy construction.

[2] Derek D. White et al., [Reconstructing Superoscillations Buried Deeply in Noise](https://arxiv.org/abs/2410.05399), arXiv:2410.05399v2 (2024). Frequency-comb reconstruction using known spectral support. These references provide context; the filter-class bounds above have their own written derivations.
