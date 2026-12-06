# An Integer Schedule for Coefficient Error Bounds

**Dom the Developer**  
December 6, 2026

This note proves an integer schedule for Gaussian smoothing, infinite-grid alias error, and discrete tail error, with an arbitrary requested accuracy parameter. The final coefficient enclosure remains **conditional on a certified evaluation radius for the complete finite weighted sum**. The [fixed parameter checks](verify_bounds.py) and [recorded results](bounds_results.json) use exact integer and rational arithmetic. They evaluate no integrand values, allocate no quadrature grid, and produce no coefficient enclosure.

The status is a written mathematical proof with finite exact parameter checks. No formal proof replay or bound on the cost of certified function evaluation is claimed.

[Total Gaussian bias](README.md) · [Quadrature and evaluation errors](quadrature.md) · [Coefficient identities](../transfer/README.md)

## 1. Observable and analytic constants

For $\Re z>1$, write

$$
\begin{aligned}
F(z)&=\frac{\zeta''(z)}{\zeta(z)}=\sum_{n\ge1}a(n)n^{-z},\\
a(n)&=\Lambda(n)\log n+\sum_{uv=n}\Lambda(u)\Lambda(v)\ge0.
\end{aligned}
$$

Absolute convergence gives $|F(\sigma+it)|\le F(\sigma)$ for real $\sigma>1$. We use

$$
F(2)<2,\qquad F(3/2)<17,\qquad F(5/2)<1.
$$

These constants have elementary analytic bounds, without numerical zeta evaluation. The function $f_\sigma(x)=(\log x)^2/x^\sigma$ first increases and then decreases. Its integral over $[1,\infty)$ is $2/(\sigma-1)^3$ and its maximum is $4/(\sigma^2e^2)$. Comparing rectangles with the integral on each monotone side, with at most one maximum-height correction across the peak, yields

$$
\zeta''(\sigma)=\sum_{n\ge1}f_\sigma(n)
\le \frac{2}{(\sigma-1)^3}+\frac{4}{\sigma^2e^2}.
$$

Using $e>2$, $\zeta(2)\ge5/4$, and $\zeta(\sigma)>1$, this gives

$$
\begin{aligned}
F(2)&<\frac{9/4}{5/4}=\frac95<2,\\
F(3/2)&<16+\frac49<17,\\
F(5/2)&<\frac{16}{27}+\frac4{25}=\frac{508}{675}<1.
\end{aligned}
$$

For integer $N\ge2$ and $\tau>0$, define

$$
g(t)=\frac{N^2}{\sqrt{2\pi}\tau}
 F(2+it)e^{it\log N}e^{-t^2/(2\tau^2)},
\qquad
G=\int_{-\infty}^{\infty}g(t)\,dt.
$$

For a positive step $h$ and a nonnegative integer $M$, put

$$
Q_\infty=h\sum_{j\in\mathbb Z}g(jh),
\qquad
Q_M=h\sum_{j=-M}^{M}g(jh).
$$

The finite sum truncates the infinite trapezoidal sum: both endpoints have full weight, and the omitted indices are $|j|>M$. This convention is used in the tail estimate.

## 2. Integer parameter corollary

Let $b\ge2$ and $r\ge0$ be integers, and let $2\le N<2^b$ be an integer. Set

$$
\begin{aligned}
\varepsilon&=2^{-r}, & s&=\left\lceil\sqrt{4b+2r+8}\right\rceil,\\
k&=\left\lceil\frac{5b+2r}{6}\right\rceil+3,
&\tau&=(N+1)s,\qquad h=\frac1k.
\end{aligned}
$$

The cutoff is

$$
M=\left\lceil\frac{\tau s}{h}\right\rceil.
$$

All factors inside this last ceiling are integers. Therefore

$$
\boxed{M=(N+1)s^2k,\qquad Mh=\tau s.}
$$

Then

$$
\boxed{
0\le G-a(N)\le\frac\varepsilon8,\qquad
|Q_\infty-Q_M|\le\frac\varepsilon8,\qquad
|G-Q_\infty|\le\frac\varepsilon8.
}
$$

Consequently, **if an external certified evaluator supplies** $\widetilde Q_M$ **with**

$$
\boxed{|\widetilde Q_M-Q_M|\le\frac\varepsilon8,}
$$

then

$$
\boxed{|\widetilde Q_M-a(N)|\le\frac\varepsilon2.}
$$

The evaluation premise applies to the complete finite weighted sum, including its function values, phases, weights, and arithmetic. A separate radius of $\varepsilon/8$ at each node does not establish that premise. Since $a(N)$ is real, the conclusion also gives

$$
a(N)\in
\left[\Re\widetilde Q_M-\frac\varepsilon2,
      \Re\widetilde Q_M+\frac\varepsilon2\right].
$$

For even $b$, the choice $r=b/2$ recovers $s=\lceil\sqrt{5b+8}\rceil$ and $k=b+3$. The stricter choice $r=b$ gives $s=\lceil\sqrt{6b+8}\rceil$, $k=\lceil7b/6\rceil+3$, and a conditional coefficient-error bound of $2^{-b-1}$.

## 3. Smoothing and discrete-tail budgets

The Gaussian identity and nonnegative coefficients give the total-bias bound

$$
0\le G-a(N)
\le N^2F(2)\exp\!\left[-\frac{\tau^2}{2}
                         \log^2(1+1/N)\right].
$$

Using $\log(1+1/N)\ge1/(N+1)$ and $F(2)<2$,

$$
G-a(N)
\le2N^2\exp\!\left[-\frac{\tau^2}{2(N+1)^2}\right]
=2N^2e^{-s^2/2}.
$$

For the discrete tail, monotonicity of the Gaussian gives

$$
\begin{aligned}
|Q_\infty-Q_M|
&\le\frac{2hN^2F(2)}{\sqrt{2\pi}\tau}
       \sum_{j>M}e^{-(jh)^2/(2\tau^2)}\\
&\le N^2F(2)\sqrt{\frac2\pi}
       \int_{Mh/\tau}^{\infty}e^{-u^2/2}\,du.
\end{aligned}
$$

For $x>0$, replacing $1$ with $u/x$ proves the Mills estimate

$$
\int_x^\infty e^{-u^2/2}\,du
\le\frac1x\int_x^\infty u e^{-u^2/2}\,du
=\frac{e^{-x^2/2}}x.
$$

Here $Mh/\tau=s\ge1$ and $\sqrt{2/\pi}<1$. Hence

$$
|Q_\infty-Q_M|
\le2N^2\frac{\sqrt{2/\pi}}s e^{-s^2/2}
\le2N^2e^{-s^2/2}.
$$

Finally, $s^2\ge4b+2r+8$, $N<2^b$, and $e>2$ give the common budget

$$
2N^2e^{-s^2/2}
\le2\,2^{2b}\,2^{-(4b+2r+8)/2}
=2^{-r-3}=\frac\varepsilon8.
$$

The proof holds for every integer $b\ge2$ and $r\ge0$; it does not require $b$ to be even.

## 4. Analytic-strip alias budget

The function $g$ is analytic on a neighborhood of $|\Im t|\le1/2$, because $2+it$ stays in $\Re z>1$ there. On the two boundary lines,

$$
\int_{-\infty}^{\infty}|g(t\pm i/2)|\,dt
\le e^{1/(8\tau^2)}N^2N^{\mp1/2}F(2\mp1/2).
$$

With the Fourier-transform convention

$$
\widehat g(\xi)=\int_{-\infty}^{\infty}g(t)e^{-i\xi t}\,dt,
$$

Poisson summation gives $Q_\infty-G=\sum_{m\ne0}\widehat g(2\pi m/h)$. It applies because the Gaussian and absolutely convergent differentiated Dirichlet series make $g$ a Schwartz function on the real line. For $m>0$, shift the Fourier contour down by $i/2$; for $m<0$, shift it up by $i/2$. The vertical segments vanish by Gaussian decay. Each shift contributes $e^{-\pi|m|/h}$, and summing the geometric series proves

$$
|G-Q_\infty|
\le
\frac{e^{1/(8\tau^2)}N^2
       \bigl(17N^{-1/2}+N^{1/2}\bigr)}
     {e^{\pi/h}-1}.
$$

Since $N\ge2$ and $\tau\ge1$, the inequality $e^{1/8}<2$ gives

$$
e^{1/(8\tau^2)}N^2(17N^{-1/2}+N^{1/2})
\le2N^{5/2}(1+17/N)
\le19N^{5/2}<19\,2^{5b/2}.
$$

For example, $e<3<2^8$ proves $e^{1/8}<2$. Also $e>2$, $\pi>3$, and $h=1/k$ imply

$$
e^{\pi/h}-1>2^{3k}-1\ge2^{3k-1}.
$$

The integer definition of $k$ gives precisely the exponent needed:

$$
3k-1\ge\frac{5b}{2}+r+8.
$$

Consequently,

$$
\boxed{
|G-Q_\infty|
\le\frac{19\,2^{5b/2}}{2^{3k}-1}
\le\frac{19}{256}\,2^{-r}
<\frac\varepsilon8.
}
$$

The exact checks retain the slightly sharper denominator $2^{3k}-1$.

## 5. Adding the errors and counting the grid

The triangle inequality yields

$$
|\widetilde Q_M-a(N)|
\le|G-a(N)|+|G-Q_\infty|+|Q_\infty-Q_M|
   +|Q_M-\widetilde Q_M|
\le\frac\varepsilon2.
$$

The last term is the external certified-evaluation premise. The first three are the analytic estimates proved above.

Let $d=b+r\ge2$. Then $4b+2r+8\le8d$, so

$$
s\le\sqrt{8d}+1\le(\sqrt8+1)\sqrt d<4\sqrt d,
\qquad s^2\le16d.
$$

Also

$$
k\le\frac{5b+2r}{6}+4
\le\frac{5d}{6}+2d<3d.
$$

Together with $N+1\le3N/2$, these imply the explicit estimate

$$
\boxed{M=(N+1)s^2k\le72N(b+r)^2.}
$$

Thus the $2M+1$ node count is $O(N(b+r)^2)$. For $r=b/2$ or $r=b$, this is $O(Nb^2)$. This counts nodes only; it does not bound the cost of certified evaluations. When $N$ is near $2^b$, the schedule has exponentially many nodes in $b$. Computing its parameters and checking the envelopes requires far less work than evaluating that grid.

## 6. Fixed exact checks and their scope

The program fixes

$$
\begin{aligned}
b&\in\{2,4,8,16,32,64,128,512,1024,2048,8192\},\\
N&=2^b-1,\qquad r\in\{b/2,b\}.
\end{aligned}
$$

These are 22 synthetic parameter cases. It uses `isqrt` for $s$ and integer division for $k$, verifies both ceilings and the cutoff identities, and compares rational envelopes with the budgets. In particular,

$$
2N^2e^{-s^2/2}
\le\frac{2N^2}{2^{\lfloor s^2/2\rfloor}},
$$

and, for the fixed even $b$ cases,

$$
\frac{19\,2^{5b/2}}{2^{3k}-1}
$$

is also an exact rational number. No floating-point exponential, logarithm, square root, or value of $F$ is used. The JSON keeps $N$, $\tau$, and $M=2^b s^2k$ symbolic and records the bit lengths of the grid cutoff and node count. Large rational results are represented by exact comparison outcomes, numerator/denominator bit lengths, and exact dyadic upper bounds for their budget ratios.

These cases validate finite arithmetic. The written inequalities establish the full-domain statement; the finite cases do not replace that proof or supply the missing evaluator.

From the repository root, run:

```sh
python3 problems/rsa/experiments/zeta-second-harmonic/enclosure/verify_bounds.py
```

The optional `--output` argument changes only the JSON destination. Reported time and memory concern the fixed parameter checks and the Python process. They do not measure integral evaluation or the symbolic quadrature grid.
