# Cross-review of the centered-integral cost certificate

Dom the Developer — December 8, 2026

**Result:** No blocking mathematical issue found in Sections 1–3 of the
centered-integral cost certificate. This is a written mathematical review,
not proof-assistant verification or a performance experiment.

## Reviewed statements

The restricted independent-box model uses nonnegative panel upper sums. On
the fixed subinterval from sqrt(N/2) to 3sqrt(N)/4, its centered amplitude is
at least 1/12. A panel of width at least one gives both independent
sine-squared ranges their full interval [0,1], so any such panel intersecting
that subinterval contributes at least 1/12 to the upper sum. It cannot occur
in a certificate below 1/sqrt(B). The required count exceeding sqrt(N)/25
therefore follows. The restriction to this particular upper-sum model is
essential and is stated explicitly. It is not a lower bound for all
integrators or for integer factorization.

The bounded complex neighborhood is valid for the original analytic
centered integrand. The disk avoids the pole and the square-root branch
zeros. The stated component estimates give the uniform magnitude bound 60.
The panel count m + 128 ceil(sqrt(B)) L, normalized Taylor coefficient bound,
roots-of-unity aliasing identity, combined error 4 M 2^(-J), and four
epsilon/4 allocations are consistent.

The cover condition charges construction and verification. It requires an
explicit quantitative omitted-mass certificate; positive energy alone does
not suffice. Endpoint representation length and boundary-sliver errors are
included. Thus it does not grant free exact-real endpoints, a free cover,
or an integral oracle.

## Scope shared with the new accuracy theorems

This cost specification concerns the original analytic integrand with
arclength weight w. It can be combined with Theorem A's improved accuracy
bound because Theorem A leaves that integrand unchanged.

The Jacobian-weighted expression in Theorems B and C is a different
integrand. Its factor |E'|/sqrt(E) has absolute-value changes at stationary
energy levels and requires careful treatment near the zero. The bounded
complex-disk Taylor argument cannot be transferred to it without an
additional branch partition and regularity/error proof. Constructing and
verifying that partition would itself have to be charged to the cost.

No implementation or inexpensive global cover is supplied by these
conditional statements. The cross-review does not independently recheck the
older integer-window count cited in Section 4 of the cost certificate.

## Evidence

The review checks the displayed mathematical inequalities and error
allocations. It introduces zero test moduli, zero numerical integrals, and
zero factor-recovery attempts.
