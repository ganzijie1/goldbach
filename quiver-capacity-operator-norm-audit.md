# Quiver capacity, Harder--Narasimhan filtrations and the norm target

## 1. Why this route must be checked

Alman--Li--Pratt connect edge points of the tensor asymptotic spectrum to
Harder--Narasimhan filtrations of Kronecker-quiver representations and to
matrix multiplication capacity. Chindris--Derksen relate quiver capacity to
operator scaling, Kempf--Ness theory and Brascamp--Lieb constants. These tools
retain more algebraic structure than a flattening rank and are algorithmic,
so they are a natural candidate for the missing high-order Goldbach estimate.

For a completely positive map

`Phi(X)=sum_i A_i X A_i^*` on `n` by `n` matrices, define

`cap(Phi)=inf_(X positive, det X=1) det Phi(X)`.        `(QC1)`

The capacity is positive precisely in the relevant semistable regime, and it
factorizes along the quiver decompositions covered by the published theorem.

## 2. Exact scale law and single-matrix reduction

Scaling every Kraus operator by `c` gives

`cap(Phi_(cA))=|c|^(2n) cap(Phi_A)`.                  `(QC2)`

Thus raw capacity is genuinely scale-sensitive. But for one square Kraus
operator `A`,

`det(A X A^*)=|det A|^2 det X`,

and hence

`cap(Phi_A)=|det A|^2=prod_j sigma_j(A)^2`.            `(QC3)`

Capacity is a volume/product statistic, not a top-singular-value statistic.

## 3. Two decisive counterexamples

Let

`A_M=diag(M,M^(-1))`.

Then

`cap(Phi_(A_M))=1`, while `||A_M||_op=M`.              `(QC4)`

The capacity stays fixed while the required norm is arbitrarily large.

Conversely, let `P=diag(1,0)`. Then

`cap(Phi_P)=0`, while `||P||_op=1`.                    `(QC5)`

Even vanishing capacity does not imply a small operator norm. These examples
survive tensor powers: determinant products and top singular values simply
raise to the corresponding powers.

Therefore neither small capacity nor a favorable Harder--Narasimhan polygon
can be used as an upper certificate for the Li--Liu operator norm.

## 4. Why direct-sum factorization is not the needed spectral law

Quiver capacity factorizes multiplicatively along the block/extension
decompositions in its natural balanced category. This is not the Strassen
direct-sum addition law

`F(T direct_sum U)=F(T)+F(U)`.

After logarithms, capacity turns block factorization into addition, whereas
OpenAI's positive spectral prices require the logarithm of a sum. Raw
capacity is therefore better viewed as a determinant potential for operator
scaling, not as a replacement for the projective/injective contractive
spectrum.

The 2026 edge and higher-mode spectral points derived from this structure are
ordinary restriction spectral points. They remain scalar-invariant even
though the unnormalized capacity used inside their algorithms is not.

## 5. The only viable use: conditioned preconditioning

Operator scaling may still be useful as a preprocessing step. If local
changes of basis turn a high-order Goldbach tensor into a balanced geometric
datum, and if both the scaling matrices and their inverses have uniformly
bounded operator norm, then an injective-norm estimate for the scaled tensor
can be transported back.

The condition-number requirement is essential. The family `(QC4)` is already
balanced in determinant while its condition number is `M^2`; determinant
control alone provides no bound. A useful theorem would therefore need the
additional arithmetic estimate

`max_j cond(g_(j,N)) <= (log N)^(O(1))`                `(QCOND)`

together with a small injective norm after scaling. No audited quiver,
operator-scaling or Brascamp--Lieb theorem supplies `(QCOND)` for the centered
Goldbach addition/reflection tensor.

## 6. Verdict

Harder--Narasimhan filtrations and quiver capacity organize support,
semistability, shrunk subspaces and determinant volume. They do not upper-
bound the largest singular value. Their possible role is limited to a
well-conditioned preprocessing stage feeding the multicopy injective
criterion `(HIN)`; without `(QCOND)`, the route is blocked by `(QC4)--(QC5)`.

## 7. Primary sources

- J. Alman, B. Li and K. Pratt, *The edge of the asymptotic spectrum of
  tensors*, arXiv:2604.01386.
- C. Chindris and H. Derksen, *The capacity of quiver representations and
  Brascamp--Lieb constants*, arXiv:1905.04783.
- K. Sakabe, M. L. Dogan and M. Walter, *Strassen's support functionals
  coincide with the quantum functionals*, arXiv:2601.21553.

