# A Contractive Asymptotic Spectrum for Order-Two Tensors

## 1. Resource order

Let the objects be finite-dimensional operators between Hilbert spaces. Define

`B <=_c A`

when `B=L A R` for contractions `L` and `R`, meaning
`||L||_op<=1` and `||R||_op<=1`. Equip the objects with block direct sum and
Kronecker tensor product.

This is a norm-enriched replacement for ordinary tensor restriction. It is
the minimal change needed to prevent a local map from arbitrarily amplifying
the tensor. In particular, for a scalar `c`,

`cA <=_c A` holds when `|c|<=1`,

but the reverse relation generally fails. The absolute scale is retained.

## 2. Schatten spectral points

For every real `p>0`, define

`F_p(A)=Tr(|A|^p)=sum_j sigma_j(A)^p`.

Then:

1. **Normalization:** `F_p(I_r)=r`.
2. **Direct-sum additivity:**
   `F_p(A direct_sum B)=F_p(A)+F_p(B)`.
3. **Tensor multiplicativity:**
   `F_p(A tensor B)=F_p(A)F_p(B)`.
4. **Contractive monotonicity:** if `B<=_c A`, then `F_p(B)<=F_p(A)`.

The first three statements follow directly from the singular values of an
identity, block sum, and Kronecker product. For the fourth, the Schatten ideal
singular-value inequality gives, for every index `j`,

`sigma_j(LAR)<=||L||_op||R||_op sigma_j(A)<=sigma_j(A)`.

Summing the `p`th powers proves monotonicity, including `0<p<1`. Thus `F_p` obeys the same
semiring laws as a Strassen spectral point, but for a contraction preorder
rather than arbitrary local restriction.

The classification is now complete for order-two tensors: as proved in
`classification-order-two-contractive-spectrum.md`, every normalized
contractive spectral point is `F_p` for a unique `p>=0`, with `p=0` equal to
rank. A universal classification for higher-order Hilbert tensors is not
asserted here.

## 3. Recovery of operator norm

For a compact operator `A` with singular values in `ell^p`,

`F_p(A)^(1/p)=||sigma(A)||_(ell^p)`.

Hence

`lim_(p->infinity) F_p(A)^(1/p)=||A||_op`.

For compact self-adjoint `T_N` and even integers `p=2m`,

`F_(2m)(T_N)=Tr(T_N^(2m))=sum_j |mu_j(N)|^(2m)`.

The global Goldbach spectral profile is therefore exactly the sequence of
prices supplied by this contractive spectrum.

## 4. Asymptotic tensor powers

Tensor multiplicativity gives

`F_p(A^(tensor n))=F_p(A)^n`.

Thus the regularized logarithmic price per copy is already single-letter:

`lim_(n->infinity) (1/n) log F_p(A^(tensor n))=log F_p(A)`.

For Li-Liu, the useful asymptotic is instead `p=2m -> infinity`, because it
selects the largest eigenvalue. Both asymptotics are exact and should not be
conflated:

- tensor-power asymptotics concerns resource conversion over many copies;
- high-`p` asymptotics concerns the top singular value of one compact
  arithmetic operator.

## 5. Relation to OpenAI's Euclidean theorem

OpenAI's paper starts from spectral points monotone under arbitrary local
linear restriction. Its Euclidean placement theorem prices the geometry of
party communication. Replacing that order by contractions changes a basic
axiom, so the published Euclidean theorem cannot simply be quoted for `F_p`.

A full spectral-point extension would have to reprove the crossing, gluing,
and shared-label results in a metric-enriched category and track operator
norms of every local map.  An exact partial extension is now given in
`crofton-schatten-euclidean-price.md`: integrating the logarithm of each cut
flattening's Schatten price over Crofton hyperplanes retains tensor-product
additivity, contractive monotonicity, the mean-width shared-label formula,
and scalar sensitivity.  It has a log-sum-exp law rather than direct-sum
additivity, so the remaining decay must still come from arithmetic
cancellation.

## 6. Status

The norm-sensitive spectral framework is proved at the matrix/operator level.
It converts Hypotheses S and R into exact Schatten-moment targets. It does not
prove the required moment bound; that is the centered fixed-modulus arithmetic
problem isolated in `arithmetic-covariance-tool.md`.
