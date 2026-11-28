# Multiscale Cotlar and matrix-Carleson audit

## 1. The exact block-Schur reduction

Let `H=direct_sum_(j=1)^J H_j` and let `E=(E_jk)` be a block operator. If

`||E_jk|| <= a_jk`,

for a nonnegative scalar matrix `a`, then

`||E||_(H->H) <= ||a||_(l2^J->l2^J)`.                `(BS)`

This is immediate after replacing each block component by its norm. It is
also sharp: take every `H_j=C` and `E_jk=a_jk`.

Consequently, a multiscale version of the compressed-Gram target follows if
the residual scale blocks satisfy

`||2P_-V_(N,j)^*V_(N,k)P_- - B_(N,jk)|| <= a_(N,jk)`

and

`||a_N||_(l2->l2)=o(S(N))`.                           `(BAS)`

This is a genuine deterministic connector from the matrix-valued
equidistribution target `(MEI)` to `(DFG)`.

## 2. What decay would remove the number of scales

If `J=O(log log N)` and only `a_jk<=epsilon_N` is known, then `(BS)` gives
`J epsilon_N`, and this is optimal because the all-ones matrix has norm `J`.
No abstract almost-orthogonality lemma removes that loss.

On the other hand, either of the following is sufficient without a factor
`J`:

- finite interaction width: `a_jk=0` for `|j-k|>w` and
  `a_jk<=epsilon_N`, giving `||a||<= (2w+1)epsilon_N`;
- exponential separation: `a_jk<=epsilon_N rho^|j-k|`, `0<rho<1`, giving
  `||a||<=epsilon_N(1+rho)/(1-rho)`.

Thus the new useful arithmetic question is not merely whether each scale is
small, but whether separated Hardy/Mellin scale pairs have summable centered
covariance after the exact `D_N+K_N` subtraction.

## 3. Cotlar--Stein does not lower the arithmetic order

For a decomposition `E=sum_j T_j`, Cotlar--Stein controls `E` from summable
cross-products `||T_j^*T_k||^(1/2)` and
`||T_jT_k^*||^(1/2)`. This can be stronger than estimating `||T_j||`
separately when the scale pieces are genuinely almost orthogonal.

In the present problem those cross-products are fourth-order expressions in
the centered binary-prime features. Proving their decay is not supplied by
GRH or scalar residue equidistribution. It is a close relative of the same
connected four-zero target `(C4E)/(Z4_N)`. Cotlar--Stein is therefore a clean
assembly theorem, not a replacement for the arithmetic connector.

Exact Mellin frequency separation would make the cross-products vanish.
The already isolated boundary/model commutator `(BMC)` is precisely what
prevents this ideal orthogonality from being used for free.

## 4. Matrix Carleson embedding: useful but dimension-sensitive

Culiuc--Treil prove a martingale Carleson embedding with matrix weights in
both domain and target. Its testing condition is a positive-semidefinite
matrix inequality, but the stated embedding constant grows polynomially with
matrix dimension.

The dimension issue is structural, not only a proof artifact. The matrix
Carleson literature records at least logarithmic dimensional growth even for
an unweighted matrix measure. Petermichl--Pott--Reguera obtain a bilinear
result by restricting to a scalar Carleson measure. Domelevo--Petermichl--
Skreb show that the natural matrix-weighted bilinear formulation fails and
that a uniform conditioning hypothesis is needed for their positive form.

Here the target/Hilbert dimension grows with `N`. Therefore an appeal to a
matrix Carleson theorem without tracking dimension cannot prove a little-oh
spectral estimate. A dimension-free application needs extra structure such
as

`0 <= A_I <= alpha_I I`,                              `(SCD)`

with a scalar Carleson sequence `alpha_I`, or a uniform condition number for
the relevant model weights. Establishing `(SCD)` for the centered prime
blocks is itself a uniform vector-state estimate, not a formal consequence
of positivity.

## 5. The best surviving harmonic-analysis route

The useful target is the following three-part theorem.

1. Decompose the finite slow-S window into Mellin/endpoint scale blocks.
2. Prove a scalar majorant `(BAS)` with summable decay in `|j-k|`, or prove
   Cotlar cross-product decay after exact model subtraction.
3. Control the boundary leakage `(BMC)` at the same summable scale.

This would assemble `(DFG)` with no `log log N` loss. Compared with `(QRE)`,
it is more local and may be accessible to bilinear large-sieve, dispersion or
Ratios estimates. Compared with a raw fourth moment, it records exactly which
off-diagonal scale pairs require cancellation.

The present literature supplies the assembly mechanisms and sharp warnings,
not step 2 for fixed-target primes.

## 6. Primary sources

- A. Culiuc and S. Treil, *The Carleson embedding theorem with matrix
  weights*, arXiv:1508.01716.
- S. Petermichl, S. Pott and M. C. Reguera, *A matrix weighted bilinear
  Carleson lemma and maximal function*, arXiv:1811.05838.
- K. Domelevo, S. Petermichl and K. A. Skreb, *Failure of the matrix weighted
  bilinear Carleson embedding theorem*, arXiv:1906.08715.

