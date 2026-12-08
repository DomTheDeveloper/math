# A finite global moment for a certified squared-distance estimate

**Dom the Developer**  
**December 8, 2026**

## Scope and computational status

This note proves a finite-parameter, N-only formula whose value approximates the factor sum closely enough to determine it exactly. It applies under the promise that $N=pq$, where $p>q\ge3$ are distinct odd primes and $p/q<2$. The formula supplies a mathematically certified global measurement; **no efficient certified evaluator for its integrals has been obtained**. A closed expression for an integral is not an evaluation-time bound. No unknown large factors were recovered in establishing this result.

The balance promise is an assumption about the input family. It is not inferred from the value of $N$ by this note. The result is not asserted for arbitrary unbalanced semiprimes or for prime squares.

## Definitions

Let

$$
I_N=[\sqrt{N/2},\sqrt N],\qquad
E_N(x)=\sin^2(\pi x)+\sin^2\!\left(\frac{\pi N}{x}\right),
$$

$$
w_N(x)=\sqrt{1+\left(\frac{N}{x^2}\right)^2},
\qquad h_N(x)=x+\frac Nx,
\qquad \beta_N=20N\ln(4N).
$$

Here $w_N(x)\,dx$ is arclength along the hyperbola $(x,N/x)$. Define

$$
Z_N=\int_{I_N}w_N(x)e^{-\beta_NE_N(x)}\,dx>0,
$$

$$
\mu_N=
\frac{\displaystyle\int_{I_N}h_N(x)w_N(x)e^{-\beta_NE_N(x)}\,dx}
{\displaystyle\int_{I_N}w_N(x)e^{-\beta_NE_N(x)}\,dx}.
$$

The interval, parameter, integrands, and weights use only $N$.

## Theorem: a certified finite moment

Under the stated promise, with $S=p+q$,

$$
\boxed{|\mu_N-S|\le\frac18.}
$$

If a numerical evaluator additionally supplies a certified estimate $\widetilde\mu_N$ with

$$
|\widetilde\mu_N-\mu_N|\le\frac18,
$$

then rounding $\widetilde\mu_N$ to the nearest integer returns $S$ exactly. In particular, a certified rational interval of width at most $1/4$ containing $\mu_N$ suffices when its midpoint is used. The remaining problem is to produce that certified interval efficiently.

## Proof

### 1. The true factor has uniform clearance from the endpoints

Since $p/q<2$ and $p,q$ are integers, $2q-p\ge1$. Hence

$$
q-\sqrt{N/2}
=\frac{q(2q-p)}{2(q+\sqrt{N/2})}
>\frac14.
$$

Distinct odd primes satisfy $p\ge q+2$. Therefore

$$
N\ge q(q+2)>(q+1/2)^2,
\qquad \sqrt N-q>\frac12.
$$

Thus the true point $(q,p)$ is interior to the hyperbola arc. The zero of $E_N$ in $I_N$ is unique: zero energy requires both coordinates $x,N/x$ to be integers, and the only permitted smaller divisor in this interval is $q$.

### 2. A lattice-rounding energy certificate

For $x\in I_N$, choose nearest integers $a$ to $x$ and $b$ to $N/x$, and put

$$
\rho^2=(a-x)^2+(b-N/x)^2,
\qquad R^2=x^2+(N/x)^2.
$$

For $|t|\le1/2$, $|\sin(\pi t)|\ge2|t|$. Consequently

$$
E_N(x)\ge4\rho^2.
$$

Cauchy--Schwarz and $|uv|\le(u^2+v^2)/2$ give

$$
|ab-N|\le R\rho+\frac{\rho^2}{2}.
$$

Suppose $E_N(x)\le4/(R^2+1)$. Write $u=1/(R^2+1)$. Then $\rho^2\le u$ and

$$
|ab-N|
\le\sqrt{1-u}+\frac u2<1.
$$

The strict inequality follows from the strict concavity of the square root, since $u>0$. Because $ab-N$ is an integer, $ab=N$.

Throughout $I_N$, one has $R^2\le5N/2$: write $t=x^2\in[N/2,N]$ and maximize $t+N^2/t$. Hence

$$
ab\ne N
\quad\Longrightarrow\quad
E_N(x)>\frac4{R^2+1}
\ge\frac8{5N+2}>\frac1N.
$$

When $ab=N$, necessarily $(a,b)=(q,p)$. Indeed $a\ge2$, while $a\le\sqrt N+1/2<p$; the last inequality follows from $p-q\ge2$. These bounds exclude every other positive divisor of $N$.

### 3. A uniform energy gap outside a fixed neighborhood

Let

$$
U=\{x\in I_N:|x-q|<1/16\}.
$$

If $x\notin U$ and its rounded product is incorrect, the previous step gives $E_N(x)>1/N$. If its rounded product is correct, $a=q$, and therefore

$$
E_N(x)\ge4|x-q|^2\ge\frac1{64}.
$$

As $N\ge15$, both cases imply

$$
\boxed{x\notin U\quad\Longrightarrow\quad E_N(x)\ge\frac1{5N}.}
$$

### 4. Upper arc length and lower normalization bounds

The total arclength obeys

$$
L_N=\int_{I_N}w_N(x)\,dx
\le\int_{I_N}\left(1+\frac N{x^2}\right)dx
=\sqrt{N/2}\le\sqrt N.
$$

Use signed arclength $s$ measured from $(q,p)$. The Euclidean chord from that point has length at most $|s|$. Both coordinates of $(q,p)$ are integers, so

$$
E_N(x(s))
\le\pi^2\|(x(s),N/x(s))-(q,p)\|^2
\le\pi^2s^2.
$$

The endpoint clearances in step 1 guarantee at least $1/4$ of arclength in each direction. Since $\beta_N>2$, the interval $|s|\le1/(\pi\sqrt{\beta_N})$ is available. On that interval, $\beta_NE_N\le1$. It follows that

$$
\boxed{Z_N\ge\frac2{\pi e\sqrt{\beta_N}}.}
$$

### 5. The mass outside the true neighborhood is small

Consider the probability measure with density $w_N(x)e^{-\beta_NE_N(x)}/Z_N$ on $I_N$. Steps 3 and 4 give

$$
\Pr(x\notin U)
\le\frac{\pi e\sqrt{N\beta_N}}2
e^{-\beta_N/(5N)}.
$$

Substituting $\beta_N=20N\ln(4N)$ yields

$$
\Pr(x\notin U)
\le\frac{\pi e\sqrt{20}\sqrt{\ln(4N)}}{512N^3}
\le\frac1{16\sqrt N}.
$$

The last inequality is conservative. For $N\ge15$, use $\ln(4N)\le N$ and $\pi e\sqrt{20}<40$; then $40\le32N^2$ proves it immediately.

### 6. Convert concentration into a sum estimate

On $I_N$, $N/x^2\in[1,2]$, so

$$
|h_N'(x)|=\left|1-\frac N{x^2}\right|\le1.
$$

Consequently $|h_N(x)-S|\le1/16$ inside $U$. The range of $h_N$ on $I_N$ is

$$
\left[2\sqrt N,\frac3{\sqrt2}\sqrt N\right],
$$

of width $(3/\sqrt2-2)\sqrt N<\sqrt N$. Since $S=h_N(q)$ lies in this range,

$$
|\mu_N-S|
\le\frac1{16}+\sqrt N\Pr(x\notin U)
\le\frac1{16}+\frac1{16}
=\frac18.
$$

This proves the theorem. Combining the mathematical error with an additional certified numerical error of at most $1/8$ gives $|\widetilde\mu_N-S|\le1/4$, so nearest-integer rounding is unambiguous and exact.

## A direct N-only squared-distance estimate

Define

$$
\widehat Q_{\mathrm{moment}}(N)=\mu_N^2-2\sqrt N\,\mu_N.
$$

Both $\mu_N$ and $S$ lie in $[2\sqrt N,(3/\sqrt2)\sqrt N]$. Hence the finite moment theorem gives

$$
\boxed{
|\widehat Q_{\mathrm{moment}}-Q|
=|\mu_N-S|\,|\mu_N+S-2\sqrt N|
\le \frac{3/\sqrt2-1}{4}\sqrt N
<0.281\sqrt N.
}
$$

This is a finite formula with the desired analytic accuracy. Its fast evaluation remains unresolved. If a numerical estimate of $\mu_N$ has an additional certified error at most $1/8$, the induced sum error is at most $1/4$. Before numerical square-root rounding, evaluating the same quadratic at that estimate has error at most

$$
\frac{3/\sqrt2-1}{2}\sqrt N+\frac1{16}.
$$

Any numerical square-root error must also be propagated.

## An explicit squared-distance enclosure

After the certified moment evaluation, write $s=\operatorname{nint}(\widetilde\mu_N)=S$ and compute

$$
k=\operatorname{isqrt}(16N).
$$

Then $k/4\le\sqrt N<(k+1)/4$, and the squared distance

$$
Q=S^2-2S\sqrt N
$$

belongs to the explicit rational interval

$$
\boxed{
Q\in
\left[
\max\left\{0,s^2-\frac{s(k+1)}2\right\},
s^2-\frac{sk}2
\right].
}
$$

Its width is at most $s/2$. Under the balance promise,

$$
s\le\frac3{\sqrt2}\sqrt N,
$$

so the certified width is at most $(3/(2\sqrt2))\sqrt N<4\sqrt N$. This meets the previously stated sufficient squared-distance interval width. It does not make the moment evaluation efficient: the sum has already been isolated by that evaluation.

## What this does and does not establish

The construction replaces an unspecified asymptotic concentration limit with an explicit finite parameter: the stated value of $\beta_N$ suffices, with a uniform proof. It also improves the sufficient concentration scale from the wider hyperbola domain to $O(N\log N)$ under the balance promise.

The numerical evaluator must certify the errors of both integrals and their quotient. A numerical result without a validated error bound does not satisfy the theorem's premise. Positivity of the denominator alone is insufficient; the explicit lower bound above must be incorporated into error propagation.

No polynomial-in-bit-length integration algorithm is established here. Nor is the magnitude of $\beta_N$ a computational lower bound: its defining expression is compact, and its integer part needs only $O(\log N)$ bits. The unresolved obligation is an actual bound on the work needed to evaluate the concentrated global moment to the certified accuracy. The construction must not be counted as a measured 2048-bit recovery, a polynomial-time factorization algorithm, or a lower bound ruling out a faster global evaluator.

## Paths forward

1. Supply a certified evaluator for $\mu_N$ with absolute error at most $1/8$, and account for setup, all function evaluations, arithmetic precision, integration error, and memory.
2. Determine whether global cancellation, analytic integration, or another exact representation can evaluate this moment without resolving every narrow feature of the wave landscape.
3. Establish a uniform complexity bound in the input bit length. Until that is done, the finite moment is a certified mathematical characterization with an unresolved efficient evaluation step.
