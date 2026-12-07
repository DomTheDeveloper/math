## 10. What follows for RSA-2048, and what remains unproved

The conversation asked for a proof of polynomial-time RSA-2048 recovery and for a classification of secure families. The recovered material establishes neither a classical polynomial-time solution of that challenge nor an unconditional security theorem. It does establish precisely which algebraic and computational assertions would be needed to support such claims.

### A family theorem needs a growing input parameter

A theorem about polynomial time concerns a uniform algorithm on an unbounded family of bit lengths. One fixed integer, or one finite 2,048-bit input domain, does not by itself provide that asymptotic result. The algorithm must specify its allowed inputs, its success guarantee, and one polynomial bound in \(b=\operatorname{bitlength}(N)\) that charges construction, evaluation, extraction, and verification. A table precomputed for every input of one fixed size must be charged for its construction and storage.

For same-length factors, \(p<2q<4q\), so the balanced-selector theorem applies. That theorem identifies a successful binomial expression. It does not give a polynomial-time evaluator for the expression's gcd from \(N\) alone. Substituting the unknown prime into a valuation formula would assume the desired answer. Likewise, an explicit coefficient with \(\Theta(\sqrt N)\) bits cannot be called a short computation merely because its index has \(O(b)\) bits.

### Families and the precise guarantee

| Family or condition | Established conclusion | Limit of the conclusion |
|---|---|---|
| \(N=q^2\), with \(q\) prime | An exact integer square root recovers the factor in polynomial bit time. | Outside the usual distinct-prime RSA promise. |
| \(N=2p\) | Division by 2 recovers both factors. | Outside the usual odd-prime RSA promise. |
| \(q\le b^c+1\), fixed \(c\) | The terminal product is guaranteed to return \(q\) in polynomial time. | The small-factor promise is essential. |
| \(p-q\le2b^c\), fixed \(c\) | The terminal product contains \(q\); recovery is polynomial. | The recorded larger examples deliberately satisfy this promise. |
| \(k^2q\le p\le k^2q+2kb^c\) for some \(k\ge1\) | The product contains \(kq\); the algorithm need not know \(k\). | This condition does not cover all semiprimes. |
| \(p<4q\) | The first dyadic correction has gcd \(q\). | Efficient evaluation is an additional obligation. |
| Arbitrary semiprimes | Exact factorial and dyadic recovery identities hold. | Direct evaluation remains exponential in bit length. |
| A family claimed secure against all efficient classical methods | No such security theorem is proved here. | Failure of the tested methods is not a hardness proof. |

RSA's original construction uses a product of secret primes and connects factor knowledge with the private exponent [3]. The general RSA inversion problem and integer factorization are distinct problems in the usual reduction terminology [4]. This paper concerns factor recovery only. Shor's polynomial-time factorization theorem uses a quantum computational model [5]; it does not supply the requested classical evaluator. Polynomial-time primality testing [6] can check whether a supplied candidate is prime, but does not select the correct candidate from this modular relation.

### What an optimality claim would require

“Most optimized” requires a declared computational model, an algorithm class, a cost metric, and an input distribution or worst-case promise. The exact residue counts prove the size of a fully enumerated raw candidate relation. The terminal-window counterfamily proves failure of one specified window rule. Neither is a lower bound against all classical factoring algorithms. No global optimality theorem or comparison victory over general number field sieve methods is established by these experiments.

## 11. Reproduction, formal scope, and complete cost accounting

The fresh replay verifies the six files listed in the original checksum manifest, reproduces all exact fields of the original audit, and checks **1,501,715 assertions with zero failures**. It reproduces all five generated examples through 256 bits, including their factors, products, gap promises, window residues, and the successful first Fermat checks. Timings are regenerated and are not required to equal the archived timings.

The main replay is deterministic and uses the Python standard library. The optional generated-family replay additionally uses python-flint. It constructs only the documented close-factor inputs. Cached factorial and binomial tables in the audit are shared verification infrastructure, so the whole audit time is not a per-instance factoring benchmark.

The accompanying Lean 4.19.0 project contains **36 proved theorems and 3 definitions**, with all **39 public declarations** audited. It proves factorial recovery for all ordered semiprimes including squares; the exact terminal-window criterion; close-gap and small-factor promises; the balanced correction and upper-half selectors; local lift arithmetic; and seven numerical witnesses. Compiler and axiom-audit exit codes are zero, with warnings treated as errors. The observed dependencies are only the standard Lean foundations propext, Classical.choice, and Quot.sound.

This used the existing Mathlib v4.19.0 cache; a fresh Lake dependency build was not performed. Analytic asymptotics, local candidate cardinalities, full dyadic telescoping, the valuation/binary-digit identity, the polynomial-time reduction, and the infinite counterfamily remain paper proofs. Neither a general efficient evaluator nor cryptographic security is inferred from the formal components.

### The terminal-product ledger

For fixed \(c\ge1\), \(w=b^c\), the direct product has at most \(w+1\) terms. Under schoolbook integer arithmetic the following ledger is sufficient:

| Quantity | Cost or status |
|---|---|
| \(T_{\rm build}\) | Zero persistent precomputation for this evaluator. |
| \(T_{\rm setup}\) | Polynomial in \(b\): bit length, exact integer square root, width, and endpoints. |
| \(T_{\rm online}\) | \(O((w+1)b^2)+\operatorname{poly}(b)\), including modular products and the gcd. |
| \(T_{\rm verify}\) | Polynomial in \(b\) for exact division and product checking; primality verification can be charged separately if the semiprime promise is not trusted. |
| \(S_{\rm index}\) | Zero persistent index. |
| \(S_{\rm peak}\) | \(O(b+\log w)=O(b)\) arithmetic storage for fixed \(c\), excluding the independent audit's tables. |

Thus first-answer cost is \(T_{\rm build}+T_{\rm setup}+T_{\rm online}+T_{\rm verify}\). There is no hidden amortized preprocessing benefit in this evaluator. For any separate proposal with a reusable index and \(M\) uses, report \(T_{\rm build}/M\) as well as the unamortized first answer. The archived generated-example timings separately record generation/primality work and combined setup/evaluation; they do not separately measure every ledger component or peak memory. The table above is a theoretical bound, not a measurement.

### Coverage of the conversation requests

| Recovered request | Where this edition addresses it |
|---|---|
| Start with remainders modulo 1, 5, and other moduli | Section 2 gives exact counts and lift rules, including the general modulus. |
| Construct a sequence that recovers both factors | Sections 3–5 prove the factorial, dyadic, and binomial-gcd reductions. |
| Guarantee low-bit correctness and scale the method | Sections 2 and 9 give invariants and bounded checks; Sections 5–7 state cost and coverage limits. |
| Develop and apply a rigorous framework | Section 1 states the obligations; Sections 3–9 carry them out. |
| Prove a polynomial-time method | Section 6 proves promised-family bounds; Section 5 isolates the unresolved general evaluator. |
| Prove secure RSA-2048 families | Section 10 separates classified easy families from the unproved security request. |
| Prove polynomial-time RSA-2048 recovery before publication | No such proof was recovered or produced. This open obligation remains explicit. |
