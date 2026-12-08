# Sampling and dynamics audit for the finite moment

This note proves bounds for specified samplers and gives one fixed, known-factor quadrature counterexample. It establishes no general factoring lower bound and no efficient evaluator of the continuous moments. The companion fixture evaluates only the 12-bit integer `2491 = 53 * 47` with the **exact integer inverse temperature `B = 697480`**, matching the accompanying interval partition experiment.

## 1. Definitions and promise

Assume \(N=pq\), with distinct odd primes \(p>q\ge3\) and \(p/q<2\). Define

\[
r=\sqrt N,\quad I_N=[\sqrt{N/2},\sqrt N],\quad D_N=(1-1/\sqrt2)r,
\]

\[
E_N(x)=\sin^2(\pi x)+\sin^2(\pi N/x),\quad
w_N(x)=\sqrt{1+(N/x^2)^2},\quad H_N(x)=x+N/x,
\]

\[
Z_\beta=\int_{I_N}w_N(x)e^{-\beta E_N(x)}\,dx,
\quad
\mu_\beta=\frac{\int_{I_N}H_N(x)w_N(x)e^{-\beta E_N(x)}\,dx}{Z_\beta}.
\]

The original inverse temperature is \(\beta_N=20N\log(4N)\). The finite-moment proof gives \(|\mu_\beta-(p+q)|\le1/8\) for every \(\beta\ge\beta_N\): its tail bound is proportional to \(\sqrt\beta e^{-\beta/(5N)}\), which decreases on this range. With \(b=\operatorname{bit\_length}(N)\), the integer alternative

\[
B_N=20N(b+2)
\]

satisfies \(\beta_N\le B_N<2\beta_N\) for \(N\ge15\). Indeed \(\log(4N)<(b+2)\log2<b+2\), and the reverse constant-factor comparison follows from \(b\le\log_2N+1\). Consequently all order bounds below apply to both choices. The fixed fixture uses \(N=2491\), \(b=12\), and \(B_N=697480\).

The sampling and normalizer bounds are derived below. Comparing the fixture with the true moment uses the stated finite-moment theorem; the fixture does not numerically evaluate either true integral.

## 2. Incorrect rounding cells have a gap

Let \(a,b\) be nearest integers to \(x,N/x\), and put

\[
u=x-a,\quad v=N/x-b,\quad \rho^2=u^2+v^2,\quad R^2=x^2+(N/x)^2.
\]

The elementary sine bound gives \(E_N(x)\ge4\rho^2\). Expanding the product and applying Cauchy–Schwarz gives

\[
|N-ab|\le R\rho+\rho^2/2.
\]

On \(I_N\), \(R^2\le5N/2\). If \(E_N(x)\le1/N\), then

\[
|N-ab|\le\sqrt{5/8}+\frac1{8N}<1.
\]

Thus \(ab=N\). Because \(a\ge2\) and \(a\le r+1/2<p\), the prime-product promise forces \((a,b)=(q,p)\). Let \(C\) denote this correct rounding cell, intersected with \(I_N\). Then

\[
x\notin C\implies E_N(x)>1/N,
\qquad x\in C\implies E_N(x)\ge4(x-q)^2.
\]

The argument permits arbitrary consistent tie handling; a point at the small-energy threshold cannot have a nearest-integer tie.

## 3. Matching normalizer bounds

Write \(L_N=\int_{I_N}w_N(x)\,dx\). Since \(\sqrt2\le w_N\le\sqrt5\),

\[
\alpha r\le L_N\le C_Lr,
\quad\alpha=\sqrt2-1,
\quad C_L=\sqrt5(1-1/\sqrt2).
\]

Let \(s\) be signed arclength along the hyperbola from \((q,p)\). Chord distance is no greater than arclength, so \(E_N(x(s))\le\pi^2s^2\). The true point is more than \(1/4\) in horizontal distance from the left endpoint because

\[
q-\sqrt{N/2}=\frac{q(2q-p)}{2(q+\sqrt{N/2})}>1/4,
\]

and more than \(1/2\) from the right endpoint because \(p-q\ge2\). Hence the arclength segment \(|s|\le1/(\pi\sqrt\beta)\) is available for \(\beta\ge2\). Integrating over it gives

\[
\boxed{Z_\beta\ge2/(\pi e\sqrt\beta).}
\]

For the upper bound, split the integral into \(C\) and its complement. Use the Gaussian bound on the first piece and the rounding gap on the second:

\[
Z_\beta\le\sqrt5\int_{\mathbb R}e^{-4\beta(x-q)^2}\,dx+L_Ne^{-\beta/N}
=\frac{\sqrt{5\pi}}{2\sqrt\beta}+L_Ne^{-\beta/N}.
\]

Thus

\[
\boxed{\frac{2}{\pi e\sqrt\beta}\le Z_\beta\le
\frac{\sqrt{5\pi}}{2\sqrt\beta}+L_Ne^{-\beta/N}.}
\]

For either specified temperature, \(Z_\beta=\Theta(\beta^{-1/2})\), with constants independent of the promised input. The small remainder times \(\sqrt\beta\) is bounded by \(r\sqrt\beta e^{-\beta/N}\). This decreases as \(\beta\) increases beyond \(\beta_N\); its value at \(\beta_N\) decreases with \(N\ge15\).

## 4. Exact acceptance formulas for two restricted samplers

**Uniform arclength proposal.** Propose density \(w_N/L_N\) on the entire interval and accept with probability \(e^{-\beta E_N}\). Its exact acceptance probability is \(P_{\rm arc}=Z_\beta/L_N\). Therefore

\[
\boxed{\frac{2}{\pi eC_Lr\sqrt\beta}\le P_{\rm arc}
\le\frac{\sqrt{5\pi}}{2\alpha r\sqrt\beta}+e^{-\beta/N}.}
\]

The number of proposals until the first acceptance is geometric with mean \(L_N/Z_\beta\), so

\[
\boxed{\mathbb E[T_{\rm arc}]=\Theta(r\sqrt\beta)
=\Theta(N\sqrt{\log(4N)}).}
\]

**Uniform horizontal proposal.** Propose uniformly in \(x\) on \(I_N\), and accept with probability \(w_N(x)e^{-\beta E_N(x)}/\sqrt5\). This probability is at most one. Its exact acceptance probability is \(P_x=Z_\beta/(\sqrt5D_N)\), giving

\[
\frac{2}{\pi e\sqrt5D_N\sqrt\beta}\le P_x
\le\frac{\sqrt\pi}{2D_N\sqrt\beta}+e^{-\beta/N}.
\]

It has the same order of proposal count and avoids an exact uniform-arclength proposal generator. These statements grant ideal exact continuous proposals and acceptance decisions; numerical implementation adds separate error obligations.

The conclusions concern these two algorithms. They do not prove that every sampler, quadrature method, arithmetic method, or factoring algorithm requires that work. Their proposal count is exponential in the input bit length; no large-input experiment is needed to obtain that restricted conclusion.

## 5. Nearly all target mass occupies a narrow interval

For \(a>0\), define \(J_a=\{x\in I_N:|x-q|\le a/\sqrt\beta\}\). The Gaussian tail bound

\[
\int_{|u|>a}e^{-4u^2}\,du\le e^{-4a^2}/(4a)
\]

and the normalizer lower bound yield

\[
\boxed{\Pr(X\notin J_a)\le
\frac{\pi e\sqrt5}{8a}e^{-4a^2}
+\frac{\pi e r\sqrt\beta}{2}e^{-\beta/N}.}
\]

At \(a=2\), the first term is approximately \(1.343067\times10^{-7}\). For \(\beta\ge\beta_N\) and \(N\ge15\), the second term is less than \(3\times10^{-33}\). To see the latter, its maximum occurs at \(\beta_N\), and the resulting expression decreases with \(N\); at 15 use \(\log60<5\) and \(\pi e/2<5\) to bound it by \(750/60^{20}<3\times10^{-33}\). Thus more than \(1-2\times10^{-7}\) of the target mass lies within horizontal width

\[
\boxed{4/\sqrt\beta=\Theta(1/\sqrt{N\log N}).}
\]

The entire domain has width \(\Theta(\sqrt N)\). Uniform random proposals hit the small interval with probability of order \(1/(N\sqrt{\log N})\). A uniform grid whose guarantee relies solely on spacing smaller than this feature width needs order \(N\sqrt{\log N}\) panels to satisfy that spacing criterion.

That statement is restricted to a spacing criterion. Arithmetic-aware placement can include every integer with order \(\sqrt N\) nodes, including the unknown true integer. Peak width therefore does not prove a universal node-count lower bound. Nor does it prove that adaptive methods must fail: an adaptive method needs valid global exclusion or integration-error bounds for regions it does not refine.

## 6. Fixed counterexample at the same exact integer temperature

Take the known pair \(p=53,q=47\), hence \(N=2491\), \(S=100\), and \(B=697480\). For each \(m\in\{4,8,16,32,64\}\), apply composite trapezoid rules to numerator and denominator on \(I_N\), and take their ratio \(\mu_m\).

All five nested grids contain

\[
x_*=\sqrt{N/2}+\tfrac14(\sqrt N-\sqrt{N/2})
\approx38.94621126599972248.
\]

The fixture evaluates the 65 finest-grid nodes once. It checks the following rational inequalities with outward interval arithmetic at 60 decimal digits:

| Quantity | Checked bound |
|---|---|
| Inverse temperature | \(B=697480\) exactly |
| \(E_N(x_*)\) | \(2199/50000<E_N(x_*)<11/250\) |
| Every other finest-grid node \(x_j\) | \(E_N(x_j)-E_N(x_*)>171/5000\) |
| \(H_N(x_*)\) | \(10290621/100000<H_N(x_*)<10290623/100000\) |
| Analytic lower bound on \(Z_B\) | \(2/(\pi e\sqrt B)>28/100000\) |

The common best node is interior on every grid. Trapezoid endpoint coefficients are at most one, and \(\sqrt2\le w_N\le\sqrt5\). The sum of other node weights, relative to the common best node, is consequently bounded by

\[
64\sqrt{5/2}\exp[-697480(171/5000)].
\]

The range of \(H_N\) is less than \(r\). Multiplying by \(r\) gives

\[
\boxed{|\mu_m-H_N(x_*)|<10^{-10000}
\quad(m=4,8,16,32,64).}
\]

All five normalized approximations therefore agree within \(2\times10^{-10000}\). Yet the finite-moment theorem gives \(\mu_B\in[99.875,100.125]\), so

\[
\boxed{\mu_m-\mu_B>2.7812.}
\]

This defect exists in the exact mathematical ratios of the finite sums. It does not depend on ordinary floating-point underflow. The interval audit bounds relative weights instead of computing those tiny sums.

The denominator provides an immediate diagnostic: on all five grids,

\[
Z_m\le\sqrt5D_N\exp[-697480(2199/50000)]<10^{-13000},
\]

whereas

\[
\boxed{Z_B\ge2/(\pi e\sqrt B)>0.00028.}
\]

The analytic lower bound is approximately \(0.0002804269584747970\). A claimed integration certificate for the discrete denominator estimates would contradict it. Agreement of normalized ratios is insufficient evidence of convergence.

### Arithmetic and reproducibility qualification

`sampling_audit.py` uses `mpmath.iv`, which supplies outward interval arithmetic. This is a numerical interval audit with large rational safety margins; the arithmetic backend and transcendental implementations are **not formally verified**. The symbolic deductions are conditional on the reported interval inequalities. The script records Python and mpmath versions, precision, every check name, evaluation counts, elapsed wall and CPU time, and interval displays in `sampling_results.json`.

Run the fixed fixture with:

```bash
python /workspace/scratch/adccd543d819/moment-evaluation-audit/sampling_audit.py
```

It accepts no target arguments. It performs 65 node energy evaluations, 130 node sine evaluations, and two additional trigonometric evaluations for the dynamics check. It performs no factor search, true integral evaluation, or numerical evaluation of the discrete moment ratios. Its timing is one diagnostic measurement, not a performance benchmark.

## 7. The proposed dynamics has false attractors

Differentiation gives

\[
E_N'(x)=\pi\sin(2\pi x)-\frac{\pi N}{x^2}\sin(2\pi N/x).
\]

Thus \(x=r\) is always stationary, regardless of integer intersection. Its curvature is

\[
E_N''(r)=4\pi^2\cos(2\pi r)+\frac{2\pi}{r}\sin(2\pi r).
\]

For the same fixed \(N=2491\), the interval fixture checks

\[
0.1559<E_N(r)<0.1560,\qquad33<E_N''(r)<34.
\]

The endpoint is therefore a strict local minimum of the smooth potential on the positive real axis, with positive energy. Gradient descent \(\dot x=-E_N'(x)\), started sufficiently close on the left, is attracted to this false endpoint minimum. Starting exactly at \(r\) never moves. This rules out a general collision guarantee from that deterministic dynamics.

At the true point,

\[
E_N''(q)=2\pi^2[1+(p/q)^2],\qquad
\frac{d^2E_N}{ds^2}(q)=2\pi^2.
\]

The arclength curvature is independent of the factor ratio, but inverse temperature \(\beta\) still sets the narrow concentration scale \(1/\sqrt\beta\).

Multiplying the potential by \(N\) makes the incorrect-cell gap of order one while increasing true-well curvature by \(N\). Preserving the target distribution changes the inverse temperature to \(\beta/N\), leaving their product unchanged. Linear potential scaling changes only the time parameter in deterministic gradient descent and preserves its stationary points. This normalization alone supplies neither a new sampling guarantee nor a global collision certificate.

## 8. Requirements for an improved evaluator

The analytic normalizer bound detects missed mass but does not locate the missing peak. A certified adaptive scheme needs computable bounds on unvisited denominator mass and its numerator contribution, plus arithmetic precision sufficient for ratios and cancellation. A more efficient proposal needs a proved overlap with the target distribution that avoids the uniform-proposal penalty. Apparent grid convergence, local gradient descent, and energy scaling do not discharge those obligations.

The results here are limited and testable: the two uniform rejection samplers have the specified expected cost; the narrow-core bound holds under the promise; the fixed nested grids falsely agree; and the fixed gradient flow has a false attracting stationary point. No universal computational-hardness claim follows.
