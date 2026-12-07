# Audit of the torus curve and its nonnegative objective

**Owner byline:** Dom the Developer

**Scope:** Proof audit of the previously displayed formulas; fixed small examples and limitations. This section introduces no factor-location algorithm, no cryptographic test, and no claim of efficient general inversion.

## 1. The formulas being audited

For a positive integer \(N\), write \(r=\sqrt N\), and define

\[
h_N(t)=\frac{t-r}{t+r},\qquad
\Psi_N(t)=\left(\cos(2\pi t),\sin(2\pi t),
\cos(2\pi N/t),\sin(2\pi N/t),h_N(t)\right).
\]

The nonnegative objective already associated with this curve is

\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t).
\]

On \([2,\sqrt N]\), for a semiprime \(N=pq\), \(p\ge q\), its unique zero is \(q\). That zero characterization is exact. It does not imply that local minimization, the derivative sign, or explicit curve tracing finds the zero efficiently. The following statements audit those specific possibilities.

## 2. Exact interior false minima for the fixed example \(N=77\)

**Proposition 1.** On the interval \([2,\sqrt{77}]\), both \(t=7/2\) and \(t=11/2\) are strict local minima of \(E_{77}\), with value \(1\). The unique zero occurs instead at \(t=7\).

**Proof.** Differentiation gives

\[
E_N'(t)=\pi\sin(2\pi t)-\frac{\pi N}{t^2}\sin(2\pi N/t)
\]

and

\[
E_N''(t)=2\pi^2\cos(2\pi t)
+\frac{2\pi N}{t^3}\sin(2\pi N/t)
+\frac{2\pi^2N^2}{t^4}\cos(2\pi N/t).
\]

At \(t=7/2\), the two arguments before multiplication by \(\pi\) are \(7/2\) and \(22\). At \(t=11/2\), they are \(11/2\) and \(14\). Thus, at both points, the first squared sine is one and the second is zero. Both derivative sine terms vanish. The second derivatives are

\[
E_{77}''(7/2)
=2\pi^2\left[\left(\frac{44}{7}\right)^2-1\right]
=\frac{3774\pi^2}{49}>0,
\]

\[
E_{77}''(11/2)
=2\pi^2\left[\left(\frac{28}{11}\right)^2-1\right]
=\frac{1326\pi^2}{121}>0.
\]

Both points lie strictly between \(2\) and \(\sqrt{77}\). The second derivative test proves the strict local minima. Finally, \(E_{77}(7)=0\), and the previously established zero characterization makes it the unique zero in this interval. \(\square\)

This is an exact counterexample to any claim that all local minima of the displayed objective are factor solutions. It also rules out convexity of this objective on this interval. It does not rule out every possible global method or every alternative objective.

## 3. The derivative sign does not provide the desired ordering

**Proposition 2.** The sign of \(E_{77}'(t)\), by itself, does not determine whether \(t\) lies below or above the unique zero \(7\).

**Proof.** Exact trigonometric evaluations give

\[
E_{77}'(3)=\frac{77\pi\sqrt3}{18}>0,
\qquad
E_{77}'(4)=-\frac{77\pi}{16}<0,
\]

\[
E_{77}'(8)=\frac{77\pi\sqrt2}{128}>0.
\]

The arguments \(3\) and \(8\) lie on opposite sides of \(7\), but have the same positive derivative sign. Thus no fixed interpretation of that sign as a lower/higher answer works, even for this single input. The first two evaluations also show that the derivative changes sign among points on the same side of the desired zero. \(\square\)

The scope is deliberately narrow: a rule based solely on this derivative sign fails. No impossibility statement about other observables or classifiers follows.

## 4. A symmetry fact explains a stationary point unrelated to integrality

**Lemma 3.** If a differentiable function \(F\) on the positive reals satisfies \(F(t)=F(N/t)\), then \(F'(\sqrt N)=0\).

**Proof.** Differentiate to obtain

\[
F'(t)=-\frac{N}{t^2}F'(N/t).
\]

At \(t=\sqrt N\), this says \(F'(\sqrt N)=-F'(\sqrt N)\), so the derivative is zero. \(\square\)

The objective \(E_N\) has this symmetry. Therefore its balanced real point is stationary whether or not it is integral. In the fixed example,

\[
E_{77}(\sqrt{77})=2\sin^2(\pi\sqrt{77})>0.
\]

The strict positivity follows from the irrationality of \(\sqrt{77}\). Its approximate numerical value is \(0.8437865446\), used only for illustration.

In logarithmic coordinates \(t=\sqrt N e^u\), the exchange symmetry becomes evenness in \(u\). If an exchange-symmetric objective is strictly convex in these coordinates, its unique minimizer is the balanced real point. Symmetry alone proves stationarity; strict convexity is an additional hypothesis needed for the minimizer conclusion.

## 5. Conditioning of the existing height coordinate

On \(2\le t\le r\), with \(r=\sqrt N\ge2\),

\[
h_N'(t)=\frac{2r}{(t+r)^2},
\]

so

\[
\boxed{
\frac1{2r}\le h_N'(t)\le\frac{2r}{(r+2)^2}.
}
\]

The already displayed inverse is \(t(h)=r(1+h)/(1-h)\). On the corresponding height interval,

\[
\frac{(r+2)^2}{2r}\le \frac{dt}{dh}\le2r.
\]

Consequently, the mean value theorem bounds the amplification of a height perturbation by \(2r\) on this interval. For the fixed toy input \(N=77\), the upper amplification bound is \(2\sqrt{77}\approx17.55\).

This quantifies a property of the existing coordinate change. It supplies no method for producing the desired height. Moreover, absolute precision on the scale \(N^{-c}\), for a fixed constant \(c\), takes only \(O(\log N)\) bits. Such a precision requirement alone is neither a proof of exponential complexity nor a proof of an efficient selection algorithm.

## 6. A bounded curve can have a long path

**Proposition 4.** Let \(L_N\) be the Euclidean arc length of the already defined five-dimensional curve on \([2,\sqrt N]\), for \(N\ge4\). Then

\[
\boxed{
\pi N-2\pi\sqrt N
\le L_N
\le\pi N-4\pi+\frac{\sqrt N-2}{\sqrt N+2}.
}
\]

In particular, \(L_N=\Theta(N)\) as \(N\) grows, even though every coordinate stays in \([-1,1]\).

**Proof.** The derivative norms of the first and second circular coordinate pairs are \(2\pi\) and \(2\pi N/t^2\), respectively. Since the pairs and the height occupy orthogonal coordinates,

\[
\|\Psi_N'(t)\|
=\sqrt{(2\pi)^2+(2\pi N/t^2)^2+(h_N'(t))^2}.
\]

For positive terms, the square root of the sum of squares is at least any one term and at most their sum. Hence

\[
\frac{2\pi N}{t^2}
\le\|\Psi_N'(t)\|
\le2\pi+\frac{2\pi N}{t^2}+h_N'(t).
\]

Integrating from \(2\) to \(r=\sqrt N\) gives the lower bound

\[
2\pi N\left(\frac12-\frac1r\right)=\pi N-2\pi r.
\]

The upper integral is

\[
2\pi(r-2)+2\pi N\left(\frac12-\frac1r\right)
+h_N(r)-h_N(2)
=\pi N-4\pi+\frac{r-2}{r+2}.
\]

This proves both bounds. For \(N\ge16\), the lower bound is at least \(\pi N/2\), while the upper bound is less than \(\pi N\), establishing the stated order. \(\square\)

For the fixed example \(N=77\), these bounds are approximately

\[
186.7679\le L_{77}\le229.9651.
\]

The interpretation is limited but useful. Compactness of the picture does not imply a short curve or a small amount of work for a method that explicitly traces all of it. The arc-length bound is not a lower bound on every algorithm that might inspect the formula without tracing the curve.

## 7. Publication status

- **Proved:** the exact interior false minima, the failure of a derivative-sign ordering rule on \(N=77\), the exchange-symmetry lemma, the height-derivative bounds, and the arc-length inequalities.
- **Numerically illustrated:** decimal values at fixed points of \(N=77\); exact symbolic expressions establish the claims.
- **Unproved:** a generally fast global intersection or zero-selection procedure.
- **Not performed:** cryptographic-input recovery, key attacks, or a generic factor-location implementation.

These statements audit the proposed representation. They establish neither a fast general factoring algorithm nor a universal impossibility theorem for geometric approaches.
