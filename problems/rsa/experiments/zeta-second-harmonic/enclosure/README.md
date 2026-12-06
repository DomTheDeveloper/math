# Effective Bounds for the Total Gaussian Smoothing Bias

**Dom the Developer**  
December 6, 2026

This note gives explicit upper bounds for the complete smoothing bias in an ordinary-zeta coefficient observable. The bounds include all unwanted Dirichlet coefficients, not only the adjacent frequency. The arguments use absolutely convergent series in the half-plane $\Re s>1$; they require neither RH nor a simplicity assumption about zeta zeros.

The status is **written mathematical proof**. No novelty or fast-factoring claim is made. Bounding the bias of an ideal integral does not provide an inexpensive method for evaluating that integral. Finite-height truncation, quadrature, and numerical evaluation errors are separate questions.

[Parent research module](../) · [Coefficient identities and conditioning](../transfer/README.md)

## 1. Coefficient support and a universal majorant

For $\Re s>1$, define

$$
F(s)=\frac{\zeta''(s)}{\zeta(s)}
=\sum_{n\ge1}a(n)n^{-s}.
$$

The two absolutely convergent Dirichlet-series identities

$$
a(n)=\sum_{d\mid n}\mu(d)\log^2(n/d)
$$

and

$$
a(n)=\Lambda(n)\log n+
\sum_{uv=n}\Lambda(u)\Lambda(v)
$$

follow by multiplying the series for $\zeta''$ and $1/\zeta$, and by differentiating $\zeta'/\zeta$, respectively. Here $\mu$ is the Mobius function and $\Lambda$ the von Mangoldt function. The second identity proves $a(n)\ge0$.

It also gives an exact classification. For primes $p\ne q$ and positive integers $k,\alpha,\beta$,

$$
\boxed{
\begin{aligned}
a(1)&=0,\\
a(p^k)&=(2k-1)(\log p)^2,\\
a(p^\alpha q^\beta)&=2\log p\log q,\\
a(n)&=0\quad\text{if }n\text{ has at least three distinct prime divisors}.
\end{aligned}
}
$$

**Proof.** At a prime power, the first term is $k(\log p)^2$, while the convolution contains $k-1$ nonzero ordered decompositions. At a number with exactly two distinct prime divisors, the only nonzero convolution terms place one complete prime power on each side, in the two possible orders. Three distinct prime divisors cannot be distributed between two prime powers. This proves every case, including arbitrary exponents.

A useful bound needs no factorization of $n$. From $F(s)\zeta(s)=\zeta''(s)$, coefficient comparison gives

$$
\log^2 n=\sum_{d\mid n}a(d).
$$

Every summand is nonnegative, so

$$
\boxed{0\le a(n)\le\log^2 n\quad(n\ge1).}
$$

In particular, the series defining $F(\sigma)$ converges for every real $\sigma>1$.

## 2. The ideal observable and a universal total-bias bound

Let $N\ge2$ be an integer, $\sigma>1$ real, and $\tau>0$. Define

$$
G_{\tau,\sigma}(N)=
\frac{N^\sigma}{\sqrt{2\pi}\tau}
\int_{-\infty}^{\infty}
F(\sigma+it)e^{it\log N}e^{-t^2/(2\tau^2)}\,dt.
$$

Absolute convergence and the Gaussian Fourier transform imply

$$
G_{\tau,\sigma}(N)=
\sum_{n\ge1}a(n)\left(\frac Nn\right)^\sigma
\exp\!\left(-\frac{\tau^2}{2}\log^2\frac nN\right).
$$

Interchange is justified because the integral of the absolute series is at most $\sqrt{2\pi}\tau F(\sigma)$. Thus the total smoothing bias is the nonnegative real quantity

$$
B_{\tau,\sigma}(N)=G_{\tau,\sigma}(N)-a(N)
=\sum_{n\ne N}a(n)\left(\frac Nn\right)^\sigma
 e^{-\tau^2\log^2(n/N)/2}.
$$

Set $\delta_{N,r}=\log(1+r/N)$ for positive integers $r$. Every integer $n\ne N$ has $|\log(n/N)|\ge\delta_{N,1}$: this is immediate above $N$, while below $N$ one uses $-\log(1-x)\ge\log(1+x)$. Therefore

$$
\boxed{
0\le B_{\tau,\sigma}(N)
\le\bigl(N^\sigma F(\sigma)-a(N)\bigr)e^{-\tau^2\delta_{N,1}^2/2}
\le N^\sigma F(\sigma)e^{-\tau^2\delta_{N,1}^2/2}.
}
$$

This is an effective bound on the entire infinite sum. It does not assume that the adjacent coefficients are nonzero.

## 3. Separating finitely many nearby coefficients

Fix an integer $K\ge0$, and let

$$
\mathcal N_{N,K}=\{n\ge1:0<|n-N|\le K\}.
$$

Every remaining unwanted integer satisfies $|n-N|\ge K+1$, hence its logarithmic gap is at least $\delta_{N,K+1}$. Applying the coefficient majorant to the nearby terms and the preceding global bound to the rest proves

$$
\boxed{
\begin{aligned}
B_{\tau,\sigma}(N)\le{}&
\sum_{n\in\mathcal N_{N,K}}
\log^2 n\left(\frac Nn\right)^\sigma
 e^{-\tau^2\log^2(n/N)/2}\\
&+N^\sigma F(\sigma)e^{-\tau^2\delta_{N,K+1}^2/2}.
\end{aligned}
}
$$

The far-term majorant may include coefficients already treated nearby; that overcounting preserves the upper bound. This formula is valid for all $N\ge2$, with nonexistent lower neighbors simply absent. For fixed $K$, its finite part contains at most $2K$ elementary expressions. Computing this error bound is distinct from computing the observable itself.

## 4. A fully explicit four-neighbor bound

Take $\sigma=2$ and $K=2$. We first obtain a rational constant for $F(2)$.

The function $f(x)=(\log x)^2/x^2$ increases up to $x=e$, decreases afterwards, and has maximum $e^{-2}$. Since $2<e<3$,

$$
f(2)+f(3)\le\int_2^3 f(x)\,dx+e^{-2},
\qquad
\sum_{n\ge4}f(n)\le\int_3^\infty f(x)\,dx.
$$

Together with $f(1)=0$ and $\int_1^\infty f(x)\,dx=2$, this gives

$$
\zeta''(2)\le2+e^{-2}<\frac94.
$$

Also $\zeta(2)\ge1+1/4=5/4$. Consequently,

$$
\boxed{F(2)<\frac95.}
$$

For $N\ge4$, each of the four neighbors satisfies $N/2\le n\le2N$. Its prefactor is therefore bounded by $4\log^2(2N)$, and its logarithmic gap is at least $\delta_{N,1}$. We obtain the completely explicit inequality

$$
\boxed{
B_{\tau,2}(N)\le
16\log^2(2N)e^{-\tau^2\delta_{N,1}^2/2}
+\frac95N^2e^{-\tau^2\delta_{N,3}^2/2}.
}
$$

Using the four individual terms from Section 3 is sharper; the displayed version is convenient for a simple closed-form guarantee.

## 5. Explicit sufficient scale for any requested error

For $N\ge4$ and $0<\varepsilon<1$, define

$$
\tau_*(N,\varepsilon)=
\max\left\{
\frac{\sqrt{2\log(32\log^2(2N)/\varepsilon)}}{\log(1+1/N)},
\frac{\sqrt{2\log((18/5)N^2/\varepsilon)}}{\log(1+3/N)}
\right\}.
$$

All radicands are positive under these hypotheses. Substitution shows that each term in the four-neighbor bound is at most $\varepsilon/2$ whenever $\tau\ge\tau_*$. Thus

$$
\boxed{\tau\ge\tau_*(N,\varepsilon)\quad\Longrightarrow\quad
0\le G_{\tau,2}(N)-a(N)\le\varepsilon.}
$$

In particular, let $\varepsilon=N^{-1/2}$. The two expressions in the maximum have asymptotic forms

$$
\begin{aligned}
&(N+O(1))\sqrt{\log N+4\log\log(2N)+2\log32},\\
&\left(\frac N3+O(1)\right)
\sqrt{5\log N+2\log(18/5)}.
\end{aligned}
$$

The first eventually dominates. This explicit construction therefore supplies

$$
\boxed{\tau_*(N,N^{-1/2})=(1+o(1))N\sqrt{\log N}.}
$$

This is a sufficient scale, not an optimality assertion. It controls the complete ideal smoothing bias without requiring the arithmetic support near $N$ to be known. The scale still grows exponentially in the bit length of $N$. No statement here bounds the cost of evaluating the integral at that scale, or covers finite-height truncation, quadrature, and numerical evaluation errors. Those errors must be certified separately before an enclosure for the coefficient can be used.

## 6. Sufficient accuracy for every distinct-prime semiprime

Suppose $N=pq$ with distinct primes $p>q\ge2$, so $N\ge6$. Put

$$
L=\log N,\qquad D=\log(N/4)>0,\qquad
I=\left[2\log2\log(N/2),\frac{L^2}{2}\right].
$$

The true coefficient $a=2\log p\log q$ lies in $I$: indeed $d=\log(p/q)$ satisfies $0<d\le D$, and $a=(L^2-d^2)/2$. The upper endpoint is the $d=0$ endpoint of the real conditioning model; it does not replace the different prime-square coefficient from Section 1.

On $I$, define

$$
S(a)=2\sqrt N\cosh\!\left(\frac{\sqrt{L^2-2a}}2\right).
$$

At the true coefficient, $S(a)=p+q$. The increasing function $\sinh(d/2)/d$, with continuous value $1/2$ at $d=0$, gives

$$
\sup_{a\in I}|S'(a)|
=\sqrt N\frac{\sinh(D/2)}{D}
=\frac{N-4}{4\log(N/4)}
\le\frac N4.
$$

The last step uses $\log x\ge(x-1)/x$ at $x=N/4>1$. Therefore the mean-value theorem applies uniformly to any two coefficient values in $I$.

For any real estimate $\widehat a$, let $\widetilde a=\Pi_I(\widehat a)$ be its projection onto $I$. Since the true $a$ is in $I$, projection cannot increase the error: $|\widetilde a-a|\le|\widehat a-a|$. Consequently,

$$
\boxed{
|\widehat a-a|<\frac1N
\quad\Longrightarrow\quad
|S(\widetilde a)-(p+q)|
\le\frac N4|\widetilde a-a|<\frac14.
}
$$

This sufficient accuracy needs no fixed bound on $p/q$. The $N^{-1/2}$ threshold in the [conditioning note](../transfer/README.md) was a necessary condition for sum error below $1/2$, not a universal sufficient condition across all factor ratios. Both accuracy scales require only $O(\log N)$ precision bits; neither establishes an efficient coefficient evaluator.

An enclosure can be used directly. Intersect a certified coefficient enclosure with $I$ to obtain a nonempty $[a_-,a_+]\subseteq I$. Since $S$ decreases, its exact image is

$$
[S(a_+),S(a_-)],\qquad
S(a_-)-S(a_+)\le\frac N4(a_+-a_-).
$$

Numerical use requires certified domain and coefficient enclosures and outward-rounded endpoint evaluation; the final width must include the evaluation padding. The projection statement above is an exact real-arithmetic statement, not permission to ignore numerical projection error. These conclusions concern arithmetic sufficiency only and introduce no factor routine or fast evaluation claim.
