# Bounded centered-moment diagnostics

**Dom the Developer — December 8, 2026**

## Result and scope

The four predeclared tiny inputs **15, 35, 77, and 143** all meet the published centered-integral numerical error budget. This includes the prior N = 15 example and three additional unique inputs, with a largest bit length of eight. No user-chosen input, factor search, generated modulus, or large-input experiment is supplied.

Every completed partition has **exactly one panel whose energy range contains zero**, and that panel has width **less than 1/(100 sqrt(B))**. Nevertheless, the other panels, all with strictly positive certified energy lower bounds, carry **more than 96% of the total arclength mass**. Omitting them changes the sum estimator by **more than 100 allowed numerical-error units** in every fixture.

Thus a small zero-retaining set does not itself certify a small omitted contribution. A compressed integration certificate needs a quantitative error budget for the discarded region. This is a finite diagnostic, not an asymptotic lower bound.

## Fixed calculation

For r = sqrt(N), b = bitlength(N), B = 20N(b+2), and I = [r/sqrt(2),r], use the published functions E(x) = sin²(pi x) + sin²(pi N/x), w(x) = sqrt(1+(N/x²)²), and H(x) = x+N/x. The calculation directly encloses

\[
Y_B=\int_I(H-2r)we^{-BE}\,dx,\qquad S_0=2r+\sqrt{\pi B}Y_B.
\]

The exact parameter interval [0,1] has a complete dyadic partition. Interval endpoint maps and integrand ranges give outward panel contributions. Floating priority selects refinement order only. A fresh endpoint sum and exact rational coverage checks verify the completed calculation. Known factors enter only post-verification. Mass and width profiles describe the final partition and do not change refinement or stopping.

The predeclared caps are **20,000 panels and 30 online seconds per input**. All four inputs finish within both; no failures are omitted.

| N | Bits | B | Panels | Panel evaluations | Final Q-radius below |
|---:|---:|---:|---:|---:|---:|
| 15 | 4 | 1,800 | 327 | 653 | 0.047892 |
| 35 | 6 | 5,600 | 325 | 649 | 0.047302 |
| 77 | 7 | 13,860 | 1,296 | 2,591 | 0.047676 |
| 143 | 8 | 28,600 | 334 | 667 | 0.046943 |

The displayed radii are rounded upward from exact rational endpoints and are all below 1/16. The S0 interval has width at most 1/(64 sqrt(N)), giving midpoint numerical error at most 1/(128 sqrt(N)). Interval projection and quadratic evaluation are propagated, together with the published analytical Q allowance of 1/32. This is the general small-input budget, not a numerical realization of the 2048-bit corollary's 0.027 bound.

The known post-check witnesses are (3,5), (5,7), (7,11), and (11,13). For S = p+q, exact sign-aware rational squaring checks containment of Q = S² - 2S sqrt(N). These witnesses do not enter integration. The N = 15 numerical bounds, dyadic partition, and evaluation counts match the previously published record exactly.

## Omitted-contribution certificate

Let A be the union of final panels with strictly positive interval energy lower endpoint, and R the remaining panels. This is an interval-enclosure classification, not a factor-location output. Define Z_A and Y_A by restricting the normalizer and centered integrals to A, and similarly for R. With M = sqrt(pi B), the published theorem gives

\[
d_-:=1-\frac1{1000B}<MZ_B<1+\frac{501}{1000B}=:d_+.
\]

Recorded lower bounds L_A for MZ_A and C_A for MY_A, and an upper bound U_R for MZ_R, imply

\[
Z_A/Z_B>L_A/d_+,\qquad Z_R/Z_B<U_R/d_-.
\]

| N | Zero-retaining panels | Positive-region mass fraction exceeds | Zero-region mass fraction below | Omission / sum tolerance exceeds |
|---:|---:|---:|---:|---:|
| 15 | 1 | 0.971817 | 0.020241 | 122.412 |
| 35 | 1 | 0.968078 | 0.024135 | 123.047 |
| 77 | 1 | 0.990384 | 0.007622 | 500.673 |
| 143 | 1 | 0.967490 | 0.024801 | 123.622 |

The displayed comparisons are rounded outward from exact ratios. In every case R has width below 1/(100 sqrt(B)), A contains over 96% of mass, and R contains less than 2.5%. Positive-energy neighbouring panels can still carry substantial mass.

Keeping only R would replace S0 by S0_R = 2r + MY_R. Nonnegativity gives S0 - S0_R = MY_A >= C_A. For the sufficient tolerance epsilon_S = 1/(128r), and a rational root lower bound r_- <= r,

\[
|S_0-S_{0,R}|/\varepsilon_S\ge128r_-C_A>100.
\]

`profile_exact_checks.py` passes **48 exact comparisons**, covering the input list, parameters, complete accounting, budgets, retained width, mass fractions, and omission error. `replay_profiles.py` repeats the calculations in a temporary directory; every non-timing/non-RSS field reproduces exactly, and saved evidence is preserved.

## Cancellation-free arithmetic ablation

A separate fixed-input program substitutes the identity

\[
H(x)-2r=(r-x)^2/x
\]

at the same monotone panel endpoints. It also evaluates the downstream quadratic as

\[
t_0=\sqrt{\pi B}Y_B,\quad t=\min\{(c-2)r,\max\{0,t_0\}\},\quad
c=3/\sqrt2,\qquad Q_*=t(2r+t).
\]

These identities avoid subtracting nearly equal large terms and define the same exact estimator. Precision, caps, fixed inputs, and stopping requirements are unchanged. The principal diagnostic record remains frozen.

All four ablation calculations pass. **Every dyadic partition, panel count, and panel-evaluation count is unchanged.** The new S0 and Q enclosures are nested inside the original enclosures, but each Q-radius reduction is positive and **less than 10^-40**. This is a rounding-level improvement at 50 decimal digits, with no observed reduction in integration work on these tiny examples.

`compare_profile_forms.py` passes **47 checks**, including exact enclosure comparisons, unchanged partitions and counts, known-value post-checks, a fresh ablation replay, and saved-evidence preservation. No runtime-speedup inference is drawn from the separate observed timings.

## Resource accounting

The main record contains these observed phase times, rounded for display.

| N | Setup, ms | Online integration, ms | Verification, ms | Process RSS high-water mark, KiB |
|---:|---:|---:|---:|---:|
| 15 | 0.192 | 155.209 | 7.326 | 14,604 |
| 35 | 0.135 | 222.422 | 6.278 | 14,604 |
| 77 | 0.089 | 623.710 | 27.196 | 16,908 |
| 143 | 0.166 | 155.292 | 6.381 | 16,908 |

- **T_build:** interpreted Python, with no compilation. Interpreter startup and standard-library imports were not measured. The mpmath import alone was measured separately at 35.968 ms.
- **T_setup:** domain roots, integer parameter, interval prefactor and budget.
- **T_online:** all adaptive panel evaluations and queue updates, including diagnostic mass-enclosure storage.
- **T_verify:** fresh sums, exact coverage and budget checks, profiles, and algebraic post-checks. Separate fresh-process replay is outside these times.
- **S_index:** zero precomputed factor-location index bytes. Known post-check witnesses are ordinary fixture data, not integration accelerators.
- **S_peak:** process-wide RSS high-water mark, including Python and libraries. Later inputs can inherit an earlier maximum; these are not isolated per-fixture peak measurements.

Output serialization is excluded. The ablation's full costs are saved in its own record. These observations establish no asymptotic runtime or cryptographic-size performance. Nonmonotone counts are retained as observed.

## Trust and reproduction

Both calculations use **mpmath.iv 1.3.0 at 50 decimal digits**, an experimental interval backend. The backend and written uniform theorem remain trusted inputs. Exact endpoint and known-value checks do not formally verify them. No proof-assistant verification or efficient general evaluator is claimed.

Run `python replay_profiles.py` for the main diagnostic replay and `python compare_profile_forms.py` for the ablation replay and comparison. Both accept no arguments and preserve saved evidence. They require Python 3.12 and mpmath 1.3.0. Directly running either integration script instead writes a fresh timing record beside the script. The exact-check replay excludes only the input-record hash from its comparison because the input contains fresh measured times; the rational conclusions themselves reproduce exactly.

The starting single-input source came from the existing normalization publication. Its source SHA-256 is `ce09fe1150725ec0db57b9ccbcdfcc6586f81df3647d9c99a728b6b0ed3554d5`; its saved-result SHA-256 is `05517afa79592e24fde50dc358acd50e8e3652f4b46bfc9e6c045acfb51d4e9e`. The original public files were not modified.

## Paths forward

A useful general certificate must jointly bound its construction cost, total omitted contribution, and retained integration work. Cancellation-free identities improve the numerical formulation but do not themselves control global integration cost. These bounded experiments supply reproducible evidence and a falsifiable shortcut failure; they do not supply a 2048-bit computation.
