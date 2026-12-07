# Negative, imaginary, and geometric extensions: an audit

**Dom the Developer — December 6, 2026**

Assume \(N\) is an integer at least 2. Write
\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t),\qquad t\ne0.
\]
The following are exact identities and domain checks. They establish no
novelty or impossibility claim, and they do not provide a faster certified
selector.

## 1. Negative arguments duplicate the real divisor structure

Oddness of sine gives
\[
\boxed{E_N(-t)=E_N(t).}
\]
The real zeros are the positive and negative nonzero integer divisors of \(N\).
Reflection therefore adds a signed copy of the same divisor locations.

The sign also matters for the tilted objective
\[
F_N(t)=t+N^3E_N(t).
\]
If its domain is extended to \([-N,-2]\), then
\[
F_N(t)\ge t\ge-N,\qquad F_N(-N)=-N.
\]
Thus the negative branch has the already-known global minimum \(-N\).
Using \(|t|\) instead of \(t\) restores symmetry, but then the two signs of the
least divisor produce the same selected value.

## 2. Pure imaginary arguments do not create divisor zeros

For real \(y\ne0\), \(\sin(iu)=i\sinh u\) gives
\[
\boxed{
E_N(iy)=-\sinh^2(\pi y)-\sinh^2(\pi N/y)<0.
}
\]
Consequently there are no zeros on the imaginary axis. The real-domain
nonnegativity used in the integral and optimization proofs no longer holds.
In particular, \(e^{-\beta E_N(iy)}\) grows rather than suppressing large
negative energy.

## 3. The holomorphic extension actually has spurious nonreal zeros

The analytic expression
\[
E_N(z)=\sin^2(\pi z)+\sin^2(\pi N/z)
\]
is holomorphic on \(\mathbb C\setminus\{0\}\). Over \(\mathbb C\), two squares
can cancel without either being zero. This occurs for this particular
expression, not merely as an abstract possibility.

Take
\[
z=x+i\sqrt{N-x^2},\qquad 0\le x\le1/4.
\]
Then \(|z|^2=N\), hence \(N/z=\overline z\), and
\[
E_N(z)
=1-\cos(2\pi x)\cosh\!\left(2\pi\sqrt{N-x^2}\right).
\]
At \(x=0\) this is negative; at \(x=1/4\) it equals 1. Continuity therefore
supplies a zero with \(0<x<1/4\) and positive imaginary part. Neither
\(\sin(\pi z)\) nor \(\sin(\pi N/z)\) vanishes there.

Thus every \(N\ge2\) has a nonreal cancellation zero in this arc, unrelated
to an integer divisor. A general complex zero-finding routine would need an
additional certificate to distinguish such zeros from factor witnesses.

## 4. Squared absolute values restore the correct zero set

Instead define
\[
G_N(z)=|\sin(\pi z)|^2+|\sin(\pi N/z)|^2.
\]
This is nonnegative and satisfies
\[
\boxed{
G_N(z)=0
\iff z\in\mathbb Z\setminus\{0\}\text{ and }N/z\in\mathbb Z.
}
\]
Indeed, for \(z=x+iy\),
\[
|\sin(\pi z)|^2=\sin^2(\pi x)+\sinh^2(\pi y).
\]
A zero of \(G_N\) first forces \(y=0\) and \(x\in\mathbb Z\); its second
summand then forces \(N/x\in\mathbb Z\). Conversely, any such real divisor
makes both summands vanish.

The price is that \(G_N\) is a real-valued, nonholomorphic function of two
real coordinates. Ordinary holomorphic-zero arguments cannot be transferred
to it unchanged. It changes the optimization landscape while retaining the
same real divisor witnesses; a fast global selection rule still requires
its own proof.

## 5. Logarithms and the 45-degree view preserve the integer restriction

For positive \(x,y\), the logarithmic coordinates \(u=\ln x\), \(v=\ln y\)
turn \(xy=N\) into the line
\[
u+v=\ln N.
\]
However, the admissible coordinates must still satisfy
\[
e^u,e^v\in\mathbb Z_{\ge2}.
\]
The integer grid has become the nonuniform set
\(\{(\ln a,\ln b):a,b\in\mathbb Z_{\ge2}\}\). Straightening the continuous
curve does not by itself select an admissible point.

An orthonormal clockwise 45-degree rotation uses
\[
u=(x+y)/\sqrt2,\qquad v=(y-x)/\sqrt2,
\qquad u^2-v^2=2N.
\]
After scaling, and reversing the sign of the second coordinate, the sum and difference coordinates
\[
S=x+y,\qquad D=x-y
\]
satisfy
\[
\boxed{S^2-D^2=4N,\qquad
x=(S+D)/2,\quad y=(S-D)/2.}
\]
For an ordered nontrivial factor pair, \(S,D\) must be integers of the same
parity, \(D\ge0\), and \(S-D\ge4\). The original distinct-prime map additionally
requires \(D>0\) and both reconstructed factors prime.

These transformations can be useful representations. What has not been
established is a certified polynomial-time method that uses them to choose
the required integer point or the least divisor. The fixed-accuracy global
optimization and prefix-integral reductions identify the remaining
computational task; signs, complex coordinates, or rotations alone do not
resolve its cost.

No Lean source, public artifact, or existing theorem count was modified.
