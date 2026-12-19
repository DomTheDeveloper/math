# Halver: Exact Candidate Reduction in Affine Binary Systems

**Dominic Aziz Dabish**  
**December 19, 2026**

## Abstract

A Halver is an operation that retains every solution of a stated problem while reducing its current candidate set by one half. This note gives an expository formulation for consistent affine systems over the two-element field. If the current coefficient matrix has rank \(r\) on \(d\) variables, its candidate set has \(2^{d-r}\) elements. An independent supplied equation raises the rank by one and halves that set exactly. A dependent equation is either redundant or inconsistent. A nullspace pairing provides a certificate of the equal split, and Gaussian elimination maintains the representation without enumerating candidates. We describe a reference implementation, exhaustive validation over small affine states, and a reproducible protocol for larger dense systems. These are applications of classical linear algebra, not a new elimination algorithm or an integer-factorization result.

## 1. Scope and input model

All variables take values in \(\mathbb F_2=\{0,1\}\). Addition is XOR and multiplication is ordinary multiplication modulo two. The public input consists of a dimension \(d\), coefficient rows, and their right-hand sides. The solver receives the equations; it does not receive a designated solution.

For a consistent full input, every equation processed by the solver is true of every solution to that input. A unique-answer promise additionally requires full column rank. Consistency alone does not imply uniqueness: if the final rank is below \(d\), the correct result is an affine solution family, together with any requested representative.

The name *Halver* describes the effect of an independent equation on the represented candidates. It does not assert constant execution time. Redundant input rows are processed but produce no halving stage. Contradictory rows invalidate the consistency promise and must be reported rather than silently discarded.

The mathematical ingredients are rank-nullity, affine solution spaces, and Gaussian elimination. Efficient dense elimination over \(\mathbb F_2\) is an established subject; Albrecht, Bard, and Pernet describe algorithms and implementations in the M4RI library [1]. The present implementation emphasizes a transparent contract and reproducibility. It makes no speed comparison with that library and no claim to a new elimination method.

## 2. Exact halving theorem

Let the current nonempty candidate set be

\[
C=\{x\in\mathbb F_2^d:Ax=b\},
\]

where \(A\) has rank \(r\). A new supplied equation has the form

\[
a\cdot x=\beta.
\]

**Theorem 1 (candidate cardinality).** The current set has exactly

\[
|C|=2^{d-r}
\]

elements.

**Proof.** Choose any \(x_0\in C\). Then \(C=x_0+\ker A\): the difference of two solutions is in the kernel, and adding a kernel vector to a solution preserves the equations. Rank-nullity gives \(\dim\ker A=d-r\). A binary vector space of dimension \(d-r\) has \(2^{d-r}\) elements, since every basis coefficient can independently be zero or one. Translation preserves cardinality. \(\square\)

**Theorem 2 (independent equations halve).** If

\[
a\notin\operatorname{rowspan}(A),
\]

then either choice \(\beta\in\mathbb F_2\) retains exactly \(|C|/2\) candidates. When the equation belongs to the consistent full input, it also preserves every solution to that input.

**Proof.** The orthogonal complement of \(\ker A\) is the row space of \(A\). Thus there exists \(v\in\ker A\) with \(a\cdot v=1\). Define

\[
\phi(x)=x+v.
\]

For \(x\in C\), one has \(A\phi(x)=Ax+Av=b\), so the paired candidate remains in \(C\). Also,

\[
a\cdot\phi(x)=a\cdot x+1.
\]

The map is an involution without fixed points, and it exchanges the two values of the new equation. The candidates therefore form disjoint accepting–rejecting pairs. The supplied right-hand side specifies which member of each pair survives. \(\square\)

The vector \(v\) is a compact certificate of this split. It can be checked against the previous coefficient system by verifying \(Av=0\) and \(a\cdot v=1\). No list of candidate assignments is needed for that verification.

**Theorem 3 (dependent equations).** If \(a=\lambda^{\mathsf T}A\), then every \(x\in C\) satisfies

\[
a\cdot x=\lambda^{\mathsf T}b.
\]

Consequently the new equation retains all candidates when \(\beta=\lambda^{\mathsf T}b\), and none otherwise.

**Proof.** Substitute \(Ax=b\) into \(a\cdot x=\lambda^{\mathsf T}Ax\). The resulting value is constant on \(C\). \(\square\)

Together these theorems give an exact progress measure:

\[
\boxed{\text{one rank increase}=\text{one exact halving}.}
\]

Starting from the full binary cube, rank \(r\) records exactly \(r\) halving stages. Full rank isolates one vector after \(d\) such stages. Starting with rank \(r_0\), at most \(d-r_0\) further independent stages are possible. For \(d=0\), the initial set already contains the unique empty vector.

## 3. Implementation and realistic cost

The reference implementation stores a row-echelon basis of augmented equations. A coefficient row is packed into a Python integer; its right-hand side is stored separately. Incoming rows are reduced by XOR with existing pivot rows.

Three outcomes correspond to the theorems. A nonzero reduced coefficient row adds a new pivot and increases rank. A zero row with right-hand side zero is redundant. A zero row with right-hand side one marks the state inconsistent. Inconsistency is absorbing, and the candidate count is then zero; the formula \(2^{d-r}\) applies only to consistent states.

For a consistent state, extraction assigns zero to the free variables and solves the pivot equations in dependency order. If rank is \(d\), the resulting assignment is the unique answer. Otherwise it is one representative of a family of \(2^{d-r}\) solutions. A representative need not equal a particular witness used by a test generator.

The optional pairing certificate is computed from the system before inserting an independent row. Its purpose is to expose the mathematical split for inspection and validation. It is not required for the basic elimination path and is reported separately from ordinary scaling measurements.

In a straightforward dense bit-operation model, one insertion uses at most \(d\) row reductions, each touching \(O(d)\) bits. Processing \(m\) equations therefore costs \(O(md^2)\) bit operations, with \(O(d^2)\) bits for the stored basis. For \(m=O(d)\), this is \(O(d^3)\) total work. Extraction is polynomial and can be bounded by \(O(d^2)\) bit operations. Packed integer instructions improve practical throughput; they do not justify charging an arbitrarily long row operation as constant time.

The logarithmic candidate-reduction count and the execution cost are different quantities. The initial cube has \(M=2^d\) candidates, so \(d=\log_2 M\) independent stages suffice. Each stage still performs elimination work. This implements efficient halving for the stated family without realizing an instantaneous-operation axiom.

## 4. Conditional independence matters

Consider the following six-variable fixture. Variables are ordered \((x_0,x_1,x_2,x_3,x_4,x_5)\).

| Added equation | Rank | Remaining candidates |
|---|---:|---:|
| Initial state | 0 | 64 |
| \(x_0\oplus x_1=1\) | 1 | 32 |
| \(x_1\oplus x_2=0\) | 2 | 16 |
| \(x_0\oplus x_2=1\) | 2 | 16 |
| \(x_2\oplus x_3=1\) | 3 | 8 |
| \(x_3\oplus x_4=0\) | 4 | 4 |
| \(x_4\oplus x_5=1\) | 5 | 2 |
| \(x_0=1\) | 6 | 1 |

The final assignment is \((1,0,0,1,1,0)\). The third equation is the XOR of the first two, including their right-hand sides. It adds no information after they have been imposed.

Each of the first three equations individually accepts half of the original cube. Any two accept one quarter, because their two coefficient rows are independent. Nevertheless, all three still accept one quarter. Individual balance and pairwise independence do not guarantee sequential halving. The required property is balance conditioned on all constraints already imposed; rank certifies that property in the affine case.

## 5. Validation and scaling protocol

### Exhaustive small-domain validation

The independent reference represents a candidate set explicitly as a truth-table bitmask. It begins with the full cube and closes the collection under intersection with every linear equation and either right-hand side. Every nonempty affine subset is reachable, because it is the solution set of some finite linear system.

For each discovered set, a canonical equation path reconstructs the implementation state. Every possible next equation is then checked against explicit intersection. Checks cover the insertion status, rank-derived count, inconsistency, returned assignment, and optional pairing certificate. The fixture above and the absorbing inconsistent state receive separate checks.

This covers every reachable affine candidate set and every one-equation transition in the stated dimensions. It does not enumerate every syntactic equation sequence, every row ordering, or every internal basis representing the same set. The theorem supplies the general mathematical guarantee; finite exhaustive checks assess this implementation within their declared domain.

<!-- ROOT: replace this paragraph with validated counts and runtime. -->
**Small-domain results:** [VALIDATION_COUNTS].

### Dense-system scaling

For each reported dimension \(d\), generate \(m=d+32\) independent uniformly sampled coefficient rows. Generate a witness separately and compute the right-hand sides from it. The solver receives only the coefficient rows and right-hand sides. The witness is retained solely by the experiment harness for validation.

Consistency is guaranteed by generation, while full rank is measured rather than assumed. No deficient sample is rerolled or excluded. When rank is full, the returned assignment must equal the generated witness. When rank is deficient, every original equation must still be satisfied, and the result is reported as a nonunique solution family.

For this sampling model, a fixed nonzero kernel vector survives all \(m\) rows with probability \(2^{-m}\). A union bound gives

\[
\Pr(\operatorname{rank}(A)<d)
\le (2^d-1)2^{-m}<2^{-32}.
\]

The bound describes the random model; it is not a substitute for checking the actual sampled matrices.

Record generation, insertion, extraction, and verification times separately, together with their total, dimensions, rank, deterministic seeds, environment, and input hashes. Report every trial. Timing results characterize the declared implementation and environment; they do not establish superiority over specialized linear-algebra libraries.

<!-- ROOT: replace this paragraph with the benchmark table and measured scope. -->
**Scaling results:** [BENCHMARK_TABLE].

## 6. Limits of transfer to nonlinear arithmetic

The exact halving theorem assumes that the current candidates form an affine binary space. Arbitrary additional restrictions can destroy its pairing structure.

For example, the Boolean relation \(z=uv\) admits

\[
(0,0,0),\quad(0,1,0),\quad(1,0,0),\quad(1,1,1).
\]

This set contains zero but is not closed under XOR: the XOR of \((0,1,0)\) and \((1,0,0)\) is \((1,1,0)\), which is not admitted. It is therefore not an affine subspace. Introducing a variable for a nonlinear expression does not remove the constraint relating that variable to its inputs.

Nonlinearity alone is not a hardness proof. It identifies the boundary of the theorem established here. Applying this framework to factor sums or other arithmetic searches would require a separately justified reduction that preserves solutions and has controlled construction, processing, and decoding costs. No such reduction is supplied in this note. The scaling experiments concern binary linear systems, not integer factorization or RSA recovery.

## Reference

[1] Martin R. Albrecht, Gregory V. Bard, and Clément Pernet. *Efficient Dense Gaussian Elimination over the Finite Field with Two Elements*. 2011. arXiv:1111.6549. <https://arxiv.org/abs/1111.6549>.
