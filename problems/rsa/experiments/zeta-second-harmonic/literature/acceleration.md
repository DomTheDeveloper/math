# Analytic Acceleration: Proven Costs and Limits of Transfer

**Dom the Developer**
December 6, 2026

The primary sources inspected here contain rigorous acceleration results for prime counting, batches of zeta evaluations, and general factoring. They do not establish a faster, fully costed method for extracting an isolated coefficient of

$$
F(z)=\frac{\zeta''(z)}{\zeta(z)}=\sum_{n\ge1}a(n)n^{-z}\qquad(\Re z>1)
$$

at the precision required by this research module. This is a bounded conclusion about the inspected sources, not a claim that no relevant theorem exists elsewhere. The module's $O(N\log^2N)$ construction counts quadrature nodes; comparing it with a bit-complexity theorem also requires charging certified evaluation, preprocessing, storage, and arithmetic.

## 1. Lagarias–Odlyzko: sublinear analytic prime counting

J. C. Lagarias and A. M. Odlyzko, *Computing $\pi(x)$: An Analytic Method*, Journal of Algorithms **8** (1987), 173–191, provides a rigorous example of analytic inversion with a complete complexity analysis. See the [author-hosted manuscript](https://websites.umich.edu/lagarias/doc/compute.pdf), especially Section 3 and Algorithm $A(\beta)$; the parameter is renamed here to avoid confusion with input bit length.

For fixed $0\le\beta\le1/4$ and every fixed $\epsilon>0$, the algorithm computes the exact prime count in

$$
O\!\left(x^{(3-2\beta)/5+\epsilon}\right)
\quad\text{bit operations},\qquad
O(x^{\beta+\epsilon})\quad\text{space}.
$$

At $\beta=1/4$, these become $O(x^{1/2+\epsilon})$ time and $O(x^{1/4+\epsilon})$ space. The proof charges numerical integration and arithmetic corrections. It smooths a counting cutoff, then handles prime powers in the transition interval explicitly; Section 3, Lemma 2, bounds that correction work.

This is a theorem about an exact summatory count. Replacing its integrand with $F$ does not automatically preserve the correction cost or deliver an isolated coefficient. A transfer would require a separate proof for the new observable, its correction terms, and its accuracy. The asymptotic theorem supplies no practical runtime estimate for a particular large input.

## 2. Odlyzko–Schönhage: evaluation reuse after preprocessing

A. M. Odlyzko and A. Schönhage, *Fast Algorithms for Multiple Evaluations of the Riemann Zeta Function*, Transactions of the AMS **309** (1988), 797–809, proves an explicit preprocessing-versus-reuse theorem. The [publisher PDF](https://www.ams.org/tran/1988-309-02/S0002-9947-1988-0961614-2/S0002-9947-1988-0961614-2.pdf) is also available as a [published-paper copy](https://www.linux.ime.usp.br/~tmacedo/Stat/Fast%20Algorithms%20for%20Multiple%20Evaluations%20of%20the%20Riemann%20Zeta%20Function.pdf).

**Theorem 1.1** fixes positive constants $\delta,\sigma,c$. After $O(T^{1/2+\delta})$ arithmetic operations and $O(T^{1/2+\delta})$ bits of storage, each additional value

$$
\zeta(\sigma+it),\qquad T\le t\le T+T^{1/2},
$$

can be computed to error $T^{-c}$ in $O(T^\delta)$ operations on $O(\log T)$-bit numbers. The constants are effectively computable. The paper expressly notes that the method offers no advantage for one isolated evaluation; Section 5 discusses storage tradeoffs.

This can accelerate a batch of samples. It does not eliminate the number of samples required by a chosen quadrature. Nor is the stated theorem itself a certified error-and-cost theorem for the quotient $\zeta''/\zeta$ or for inverse coefficient extraction. Derivatives, division, all preprocessing intervals, and propagated errors remain part of that analysis.

## 3. A rigorous general benchmark

David Harvey and Markus Hittmeir, *A Log-Log Speedup for Exponent One-Fifth Deterministic Integer Factorisation*, [arXiv:2105.11105](https://arxiv.org/pdf/2105.11105), **Theorem 1.1**, proves a general deterministic factoring bound of

$$
O\!\left(\frac{N^{1/5}\log^{16/5}N}{(\log\log N)^{3/5}}\right)
$$

bit operations on a fixed multitape Turing machine with binary input. This established benchmark already grows more slowly than the module's sampling count. No assertion that it is the latest or practically fastest method is needed.

Obtaining factor information first and then using the coefficient identity is not an independent spectral shortcut. Likewise, an assumed high-accuracy coefficient oracle must have its own evaluation cost proved before an oracle reduction demonstrates an acceleration. No factoring implementation or input-specific schedule is supplied here.

## 4. Resolution and conditioning have model-specific meanings

Ferreira and Kempf's [*Superoscillations: Faster Than the Nyquist Rate*](https://sweet.ua.pt/pjf/PDF/Ferreira2006a.pdf), IEEE Transactions on Signal Processing **54** (2006), 3732–3740, **Theorem 2**, gives the unique minimum-energy bandlimited interpolant through prescribed points. Its energy is an inverse-Gram quadratic form. The reciprocal-smallest-eigenvalue bound is attained for the corresponding data eigenvector. The paper explicitly identifies this as an upper bound on required energy, not a universal lower bound for every prescribed vector. Its conditioning analysis therefore must not be converted into an unconditional computational impossibility claim.

Demanet and Nguyen's [*The Recoverability Limit for Superresolution via Sparsity*](https://math.mit.edu/icg/papers/scaling-superres.pdf), arXiv:1502.01385, **Theorems 1–2 and Corollary 3**, gives matching minimax error scaling

$$
E(k,\eta)\asymp_k\mathrm{SRF}^{2k-1}\eta
$$

for fixed sparsity $k$, sufficiently large superresolution factor, and deterministic noise of norm $\eta$ in its Fourier-grid model. The upper argument uses sparse minimization and does not prove a generally efficient reconstruction algorithm. It is not a lower bound for a special arithmetic coefficient.

Morgenshtern and Candès's [*Super-Resolution of Positive Sources: The Discrete Setup*](https://candes.su.domains/publications/downloads/SuperResPositive.pdf), arXiv:1504.00717, **Theorem 1**, proves positive-source reconstruction stability proportional to $C(r)\mathrm{SRF}^{2r}\|z\|_1$, under specified Rayleigh-regularity and bandwidth assumptions. Positivity of unknown sources differs from positivity of extraction weights. The Dirichlet measure has not been shown to meet this theorem's complete model.

## 5. Elementary filter bounds and their limits

For a normalized nonnegative measure $\mu$ supported in $[-T,T]$, let $K(\omega)=\int e^{it\omega}\,d\mu(t)$. The inequality $\cos u\ge1-u^2/2$ gives

$$
\Re K(\delta)\ge1-T^2\delta^2/2.
$$

Thus requiring $|K(\delta)|\le\eta<1$ forces $T|\delta|\ge\sqrt{2(1-\eta)}$. For signed or complex weights of total variation $A$, with $K(0)=1$, the triangle inequality instead gives

$$
|1-K(\delta)|\le AT|\delta|,
\qquad AT|\delta|\ge1-\eta.
$$

These are elementary norm inequalities, with no novelty claim. They constrain the stated linear-filter class, not every arithmetic algorithm. Adjacent logarithmic frequencies have separation of order $1/N$, but a requirement to suppress their response is not an actual-bias lower bound when their coefficients vanish.

Large $A$ also amplifies arbitrary bounded sample errors. It does not alone imply exponential bit complexity: the additional precision scales with $\log_2 A$. Structured noise can behave differently; [White and coauthors, arXiv:2410.05399v2](https://arxiv.org/html/2410.05399v2), use known frequency-comb support to remove noise outside that support. Their reconstruction model does not promise immunity to arbitrary errors at the retained frequencies.

The inspected results support careful accounting and possible changes of observable. They supply no proved transfer that turns the present second-harmonic information into faster certified extraction of the isolated coefficient.
