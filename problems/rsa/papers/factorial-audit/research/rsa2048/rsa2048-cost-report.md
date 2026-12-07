# Structural cost audit on 100 disposable RSA-2048 fixtures

By Dom the Developer.

## Outcome and scope

**PASS: 3,104 exact integer assertions, zero failures.** All 100 fixtures have a 2048-bit product, two distinct 1024-bit odd factors, the stated public prime bounds and separation, and exponent 65537 coprime to both factor-minus-one values. Every fixture includes its generating factors as public checking witnesses. No unknown factor was recovered, no selector product was expanded, and no Fermat search was run.

The new upper endpoint derived from the public minimum separation is valid for every fixture and removes a positive number of terms. Its relative effect is extremely small at these parameters. Both interval constructions still have an exponentially large dense-batch size proxy; these tests do not establish a factoring record or a new general exponent.

## Generation evidence

The fixtures were generated using `cryptography` 50.0.0 with OpenSSL 4.0.1 9 Jun 2026, calling `rsa.generate_private_key(public_exponent=65537, key_size=2048)`. The generator used its standard secure random source with no caller-supplied seed. There were 100 candidate key pairs, 100 accepted fixtures, and 0 key-pair rejections by our checking harness. These counts and recorded retry events do not include the library's internal prime candidate screening.

The library's generation procedure supplies primality evidence. This audit does not supply formal primality certificates, assert a validated FIPS module, or assess complete FIPS key-generation compliance. Numerical checks alone do not establish those claims. Public disclosure of the witness factors makes these disposable fixtures unsuitable for use as keys.

Generation took 4.521979 seconds, and numerical filtering took 0.009142 seconds in this run. The separate structural verification took 0.056982 seconds. These are generation/audit timings only and must not be described as factoring runtimes.

## Public interval construction

Let \(k=1024\), \(A=\lceil\sqrt{2^{2047}}\rceil\), \(P=2^{1024}-1\), and \(B=\lfloor\sqrt N\rfloor\). The numerical family satisfies \(A\le q<p\le P\) and \(\Delta=p-q>G=2^{924}\). Define

\[L=\max(A,\lceil N/P\rceil),\qquad g=G+2,\qquad U=\left\lfloor\frac{\lfloor\sqrt{g^2+4N}\rfloor-g}{2}\right\rfloor.\]

The strict gap bound and evenness of the odd-prime gap imply \(\Delta\ge g\). Since \(q(q+g)\le q(q+\Delta)=N\), the positive quadratic root gives \(q\le U\). The old lower-bound argument gives \(L\le q\). Thus \(L\le q\le U<B<p\). The construction function takes only \(N,k\); it receives no witness factors.

The old and gap-aware odd counts are exactly

\[H_B=\left\lfloor\frac{B+1}{2}\right\rfloor-\left\lfloor\frac L2\right\rfloor,\qquad H_U=\left\lfloor\frac{U+1}{2}\right\rfloor-\left\lfloor\frac L2\right\rfloor.\]

Only these counts and endpoint inequalities are evaluated. Neither product is constructed. A hypothetical dense-batch evaluator has leading size proportional to the square root of its term count, up to the usual arithmetic and logarithmic factors; that model is not an implemented runtime here.

## Structural scales

| Approximate model | Minimum | Median | Maximum |
| --- | ---: | ---: | ---: |
| log2(sqrt(old H)) | 508.992203 | 509.829184 | 510.047352 |
| log2(sqrt(gap-aware H)) | 508.992203 | 509.829184 | 510.047352 |
| log2(1 + (B-L)/N^(1/4)) | 507.203540 | 508.787882 | 509.219968 |
| log2(D/N^(3/4)) | 508.673330 | 510.541669 | 511.522369 |
| log2(Fermat increments from witnesses) | 997.325843 | 1014.266594 | 1017.375730 |

The fraction of old odd terms removed by the gap-aware upper bound ranges from `2.954961818448912078564866311765259752991627571327427122966971E-30` to `1.275894051742186254051440866257234630798673461257856279671598E-29`, with median `3.998549549783608143052638356179535072263839980164775105828261E-30`. These fractions were computed directly from the exact difference `H_B-H_U` using Decimal arithmetic. Computing `1-float(H_U/H_B)` would lose this improvement to rounding; the floating logarithms can also print identically despite the exact positive difference.

## Exact defect inequalities

Write \(D=P^2-N\). The identity

\[D-P\Delta=(P-p)(P+q)\ge0\]

proves \(D\ge P\Delta\). Since \(\Delta>2^{924}\) and \(P<2^{1024}\),

\[D>P2^{924}>P^2/2^{100}\ge N/2^{100}.\]

Together with \(N\ge2^{2047}>2^{2000}\), this gives the coefficient-one inequality

\[D^{20}>N^{20}/2^{2000}>N^{19}.\]

The verifier checks these statements as exact integer comparisons. In particular, this defect exceeds \(N^{19/20}\) on the stated family. A proposed small-defect argument requiring \(D\le N^{3/4}\) cannot be applied to this particular defect. This does not rule out other coordinates, lattices, or factoring methods.

The separation-aware defect is \(E=P(P-g)-N=D-Pg\). Because \(\Delta\ge g\) and \(D\ge P\Delta\), \(E\ge0\). This nonnegativity is also checked exactly for every fixture.

## Terminal-window and Fermat certificates

For \(w=2048^2\), all fixtures satisfy \(q<B-w\le B<2q\) and \(B<p\). The terminal interval therefore contains no multiple of either prime; its product would have gcd 1 with \(N\). This conclusion is certified from endpoints, without expanding the product. The stronger bound \(B-q>2^{922}\) is checked as well.

With the explicit witnesses, let \(S=(p+q)/2\). Consecutive Fermat search would need exactly \(T=S-\lceil\sqrt N\rceil\) increments, or \(T+1\) candidate tests including its initial value. The verifier checks the identity \(4(S^2-N)=\Delta^2\), computes this count directly, and checks \(T\ge2^{821}\). It executes zero Fermat iterations. These counts apply to that specified search, not to every factoring algorithm or to RSA security strength.

## Reproduction

Run `python3 verify_cost_shapes.py` without arguments beside the retained fixture JSON. The verifier checks the exact fixture-file SHA-256 before loading the fixed data. Re-running verification requires only the Python standard library; generating new random fixtures is a separate action and cannot reproduce the original random draws. The generator refuses to overwrite the recorded witnesses.

Fixture SHA-256: `cb13fe8a72cc19a0c30a99313f720baa5a0fa0c1f31664fb12685fdb81d5e3ec`.

Verifier SHA-256: `f81dddfcbb0f72215a26dd6a8e730c1a140a9477d3dc9542a48d3931ccb3f358`.
