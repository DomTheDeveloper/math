# A geometric identity for the sawtooth inverse

**Dom the Developer**

9 December 2026

## Result

There is an exact identity that takes only the integer N and returns its
original prime-pair sawtooth index:

\[
\boxed{I(N)=W(N)-W(N-1).}
\]

Here W is a cumulative, weighted count of prime-coordinate lattice points
under a hyperbola. Whole columns can be summed symbolically, without drawing
or tracing every sawtooth. For the seven-bit example,

\[
W(118)=1061,\qquad W(119)=1080,\qquad I(119)=19.
\]

This is an exact mathematical identity with a proof and bounded verification.
Its displayed evaluation still contains a growing sum and exact prime-counting
operations. A fast evaluator for unrestricted large N has not been established.
No novelty claim relative to all prior number-theoretic work is made here.

## 1. Preserve the original sawtooth coordinates

Write P_j for the j-th prime, beginning with P_1 = 2. The sawtooth lists pairs
P_s < P_r by increasing larger-prime rank r, then increasing smaller-prime
rank s. The first product, 6, has index 1.

This is the ordering in [OEIS A339116](https://oeis.org/A339116), with our
one-based index convention replacing OEIS's offset 2. It contains products of
two distinct primes, so a prime, a prime square, or an integer with more than
two prime factors does not have a point in this graph.

The label of the pair is

\[
w(r,s)=\binom{r-1}{2}+s,\qquad 1\le s<r.
\]

Proof: all earlier rows contain 1+2+...+(r-2) samples. Add the position s in the
current row. This label is the x coordinate i in the original sawtooth plot.

Equivalently, the rank coordinates obey the exact parabolic identity

\[
8i+1=(2r-3)^2+8s.
\]

That coordinate identity alone does not supply r or s from N.

## 2. Move a hyperbola by one integer

Use an auxiliary plane with numerical prime coordinates

\[
(u,v)=(P_s,P_r),\qquad s<r.
\]

Keep the original sawtooth label w(r,s) attached to each point. The product
cutoff X includes all points satisfying uv <= X. Define

\[
W(X)=\sum_{\substack{1\le s<r\\P_sP_r\le X}}
\left[\binom{r-1}{2}+s\right],\qquad X\ge0.
\]

This is a discrete weighted count, not ordinary continuous area.

### Theorem

For every positive integer N, W(N)-W(N-1) equals the original sawtooth index
when N is a product of two distinct primes, and equals zero otherwise.

### Proof

All points already inside uv <= N-1 cancel in the subtraction. A point remains
exactly when

\[
N-1<P_sP_r\le N.
\]

The product is an integer, so this condition is equivalent to P_sP_r = N.
Unique prime factorization gives exactly one ordered pair s < r when N has
two distinct prime factors. Its weight is its sawtooth index. If N is outside
that domain, no permitted point enters, so the difference is zero. This also
handles prime squares correctly because the diagonal s = r is excluded.

Thus the identity uses N alone; no factor pair is supplied as an input.

## 3. Sum complete columns algebraically

For a fixed smaller-prime rank s, put

\[
R_s(X)=\pi\!\left(\left\lfloor\frac{X}{P_s}\right\rfloor\right),
\]

where pi(x) counts the primes not exceeding x. The permitted larger-prime
ranks are s+1 through R_s(X). Their complete contribution is

\[
\begin{aligned}
\sum_{r=s+1}^{R_s(X)}\left[\binom{r-1}{2}+s\right]
&=\binom{R_s(X)}{3}-\binom{s}{3}
  +s\bigl(R_s(X)-s\bigr).
\end{aligned}
\]

The binomial identity follows by summing consecutive triangular numbers.
The constant term s appears R_s(X)-s times.

Consequently,

\[
\boxed{
W(X)=\sum_{s=1}^{\pi(\lfloor\sqrt X\rfloor)}
\left[
\binom{R_s(X)}{3}-\binom{s}{3}
+s\bigl(R_s(X)-s\bigr)
\right].
}
\]

Binomial coefficients with nonnegative top argument smaller than 3 are zero.
The sum is empty when its upper bound is zero. If X is the square of P_s, then
R_s(X)=s for that last column, whose contribution is zero; no diagonal point
is accidentally included.

This transformation is a real reduction in the explicit enumeration: a whole
column of cells becomes one expression. It does not yet eliminate the sum
over smaller-prime columns.

## 4. Compute N = 119 directly

Only smaller primes 2, 3, 5, and 7 lie below sqrt(119). The exact terms are:

| Smaller prime | Rank s | R_s(118) | Weight at 118 | R_s(119) | Weight at 119 |
|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 17 | 696 | 17 | 696 |
| 3 | 2 | 12 | 240 | 12 | 240 |
| 5 | 3 | 9 | 101 | 9 | 101 |
| 7 | 4 | 6 | 24 | 7 | 43 |
| Total | | | 1061 | | 1080 |

Therefore

\[
I(119)=1080-1061=19.
\]

The changed column has s=4. Its new last row has r=7. Thus P_s=7, P_r=17,
and the original index formula checks the result:

\[
\binom{7-1}{2}+4=15+4=19.
\]

The accompanying figure shows the auxiliary prime-coordinate plane, the
cumulative count, and these column totals.

## 5. Translate the identity into a mirror equation

Return to the original sawtooth plane, whose horizontal coordinate x is the
index and whose vertical coordinate y is the product. Use equal physical
units on the two axes for the following optical calculation.

The required 45-degree mirror patch lies on

\[
\boxed{x+y=N+I(N)=N+W(N)-W(N-1).}
\]

The incoming ray is y=N. Substituting it into the line gives x=I(N), so their
intersection is exactly (I(N),N). The line has unit normal
n=(1,1)/sqrt(2). Reflecting the incoming vector v=(1,0) gives

\[
v-2(v\cdot n)n=(0,-1),
\]

so the ray travels vertically down to (I(N),0).

For N=119 the line is x+y=138. It meets y=119 at (19,119), then reflects the
ray down to index 19. With unequal display scales a and b, express the mirror
in physical coordinates as a*x+b*y=a*I(N)+b*N.

This gives an exact equation for where the mirror belongs. Computing its
placement constant still requires evaluating the boundary difference. The
reflection equation does not make that computation free. It also does not
turn all the earlier blue sawtooth crossings into transparent surfaces unless
the optical arrangement explicitly treats the blue graph as a reference.

## 6. An unweighted boundary count isolates one monotone jump

Another useful geometric identity is

\[
\delta_N(d)=\left\lfloor\frac Nd\right\rfloor
-\left\lfloor\frac{N-1}{d}\right\rfloor
=\begin{cases}1,&d\mid N,\\0,&d\nmid N.\end{cases}
\]

This counts integer points in the vertical column d between the hyperbolas
uv=N-1 and uv=N. For N=pq with distinct primes p<q, and
1<=t<=floor(sqrt(N)), define

\[
C_N(t)=\sum_{d=2}^{t}\delta_N(d).
\]

Only the divisor p occurs in this interval, hence

\[
C_N(t)=\begin{cases}0,&t<p,\\1,&t\ge p.\end{cases}
\]

If C_N(t) admitted a sufficiently fast exact evaluator, bisection could locate
p. Direct summation does not supply that evaluator; it tests the possible
columns one by one. Prime ranking still needs to be accounted for when the
desired output is the sawtooth index.

For 119, the terms d=2,...,10 are

    0, 0, 0, 0, 0, 1, 0, 0, 0.

The nonzero column is d=7. This is the same point isolated by the weighted
prime-coordinate identity.

### Why ordinary area loses the needed information

The continuous area between these hyperbolas over 1<=u<=t is

\[
\int_1^t\left(\frac Nu-\frac{N-1}{u}\right)du
=\int_1^t\frac{du}{u}=\log t.
\]

It is independent of N. The integer-point count, however, depends on exactly
which columns contain divisors. Replacing the discrete count by this smooth
area removes the factor-specific alignment. This is a limitation of that
particular smoothing operation, not an impossibility theorem for every
geometric approach.

## 7. Cost of the current expression

The collapsed W formula has pi(floor(sqrt(N))) terms, and each term requires
an exact prime count. The [prime number theorem, NIST DLMF 27.2](https://dlmf.nist.gov/27.2)
gives pi(x) asymptotic to x/log(x). Thus the number of explicit terms is on the
scale of 2*sqrt(N)/log(N), exponential in the bit length of N. For b-bit inputs,
this scale is Theta(2^(b/2)/b).

Exact prime-counting and prime-unranking calls also have a computational cost;
the [primecount documentation](https://github.com/kimwalisch/primecount)
describes counting and sieving work in its nth-prime implementation. The
formula cannot treat these as free operations on unrestricted arguments.

Although only one column changes for a squarefree semiprime, discovering
which column changes is itself the missing selection task. The cancellations
in the final answer do not imply that all unchanged columns can be skipped
efficiently before the changed column is known.

The magnitude of W is not an output-size obstruction: there are at most X
eligible products and each label is less than X^2, so W(X)<X^3 for X>=1.
It therefore uses O(log X) bits. The unresolved issue is computational access
to the exact weighted count or its boundary difference.

## 8. Verification and a separate practical bounded solution

The supplied geometric demonstrator checked the collapsed formula for every
integer cutoff X from 0 through 4095 against an independently enumerated
cumulative sum of original sawtooth labels. All 4096 weighted counts and all
4095 positive-integer differences matched. The range contains 1106 products
of two distinct primes. There were zero mismatches, including all prime and
prime-square inputs. These finite checks supplement the proof; they are not
a proof of large-input speed.

The accompanying bounded inverse-table implementation separately checked all
1,048,576 inputs from 0 through 1,048,575. It had zero mismatches and contained
219,587 valid products. Its recorded 20-bit inverse array uses exactly 4 MiB,
plus 173,560 bytes for a retained prime array. Median table construction was
58.125246 ms, and the checked query method averaged 0.24128707 microseconds
per input in the median batch after setup. Full methodology and timing samples
are in the separate benchmark JSON and earlier bounded-index note.

Those measured fast queries use a precomputed table of 2^20 entries. They do
not measure a fast large-N implementation of W. The table's storage and setup
grow exponentially when its supported input bit width is increased.

## 9. Reproduce

The inverse-table program needs Python's standard library only. The geometric
plotting and verification script additionally uses NumPy and Matplotlib.
Run the following from the extracted bundle directory:

```bash
python3 code/geometric_identity_demo.py
python3 code/bounded_sawtooth_index.py --bits 20 --query 119 118 218 219 221 121
```

The first command regenerates the bounded verification JSON and the PNG/SVG
figure beside the script in `code/`. It intentionally accepts only the fixed
toy range through 4095. See [code/README.md](code/README.md) for the later
publication audit, packaging commands, and complete current layout.

## Paths forward

**Proved:** the global index label, the exact N-only weighted-boundary identity,
the closed sum for each column, the mirror equation, and the single-jump
unweighted divisor-count identity.

**Verified and measured:** all 4096 geometric cutoff identities in the fixed
toy range; all 20-bit bounded inverse entries; and the separately recorded
preprocessing/query timings.

**Open:** evaluate W(N)-W(N-1) exactly without traversing exponentially many
columns or using an exponentially large table. A proposed speedup must count
setup, storage, precision, prime counting, and the cost of identifying which
terms can be skipped. No universal fast RSA-size recovery claim is established.
