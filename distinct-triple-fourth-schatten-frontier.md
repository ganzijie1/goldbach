# Distinct-Triple Fourth-Schatten Frontier

## 1. The last large chaos sector

The pure projector from `(PCS4)` is `P_3+P_6`.  The eigenvalue-six sector
has the explicit orthonormal basis

`d_{i,j,k}=6^(-1/2) sum_(sigma in S_3)`
`             e_(sigma(i,j,k)),  i<j<k`.              `(DTS1)`

It has dimension `binom(H,3)`, and every basis vector has
`||d_{i,j,k}||_1^2=6`.

The eigenvalue-three sector is smaller and admits a uniformly localized
basis.  Fix a singleton label `j`, enumerate the other labels as
`i_1,...,i_(H-1)`, and put

`s_(i|j)=3^(-1/2)(e_(i,i,j)+e_(i,j,i)+e_(j,i,i))`.    `(DTS2)`

For `r=1,...,H-2`, the Helmert vector

`h_(j,r)=[sum_(a<=r)s_(i_a|j)-r s_(i_(r+1)|j)]`
`          /sqrt(r(r+1))`                             `(DTS3)`

is orthonormal, spans the sum-zero repeated-label sector, and satisfies

`||h_(j,r)||_1<=2sqrt(3)`.                            `(DTS4)`

Thus an orthonormal basis of `P_3` has total squared `ell^1` budget

`B_3=sum_(j,r)||h_(j,r)||_1^2<=12H(H-2)=O(H^2)`.      `(DTS5)`

The two singleton eigenvectors in each `j` block have support `3H-2`, so
their corresponding budget is

`B_sing<=2H(3H-2)=O(H^2)`.                            `(DTS6)`

For `P_nd=P_sing+P_3`, `(DTS5)--(DTS6)` give

`B_nd=O(H^2)`, while `B_6=6binom(H,3)=O(H^3)`.        `(DTS7)`

## 2. Coefficient-budget lemma

Let `E` be any matrix in the ordered-triple coordinate basis with
`max_(a,b)|E(a,b)|<=delta`.  If `U,V` have orthonormal bases with squared
`ell^1` budgets `B_U,B_V`, then

`||P_U E P_V||op<=||P_U E P_V||HS`
`                  <=delta sqrt(B_U B_V)`.             `(DTS8)`

Indeed each basis matrix coefficient is at most
`delta||u||_1||v||_1`, and summing its square proves `(DTS8)`.

Apply this to the nonzero-twist residual in

`M_lambda=-q^(-3)W_H+E_lambda`,

`delta<<q^(-5/2)`.                                    `(DTS9)`

Equations `(DTS7)--(DTS8)` give

`||P_nd E_lambda P_nd||<<H^2q^(-5/2)`,                `(DTS10)`

`||P_nd E_lambda P_6||<<H^(5/2)q^(-5/2)`.             `(DTS11)`

At `H=q^(1/5)`, these are `q^(-21/10)` and `q^(-2)`.
The model `W_H` is diagonal across these spectral sectors; its largest
non-distinct contribution is `O(Hq^(-3))`.  Therefore every block touching
`P_nd` is already controlled at the signed target scale.

## 3. Smallest current positive target

Let

`R=Q-q^(-2)W_H`,

`R_dist=P_6RP_6`.                                     `(DTS12)`

Since `P_6W_HP_6=6P_6`, it is now sufficient to prove

**Distinct-triple fourth-Schatten theorem `(DTS4)`.**

`Tr(R_dist^4)<<q^(-8+epsilon)`                        `(DTS13)`

uniformly for `H<=q^(1/5+o(1))` and multiplicative interval dilations.
Then `||P_6QP_6||<<q^(-2+epsilon)`, and `(DTS10)--(DTS11)` restore every
non-distinct block.  Hence

`(DTS4) => (TSF6) => (TIF6)`.                         `(DTS14)`

This target is strictly weaker than `(PCS4)` and `(HCS4)`.  It asks only
for collective cancellation between unordered triples of pairwise
distinct interval labels.  In the `d_{i,j,k}` basis, every residual entry
is still `O(q^(-5/2))`; the dimension `H^3` leaves exactly the familiar
`q^(1/10)` operator gap.

## 4. Geometric interpretation

All collision strata have now been removed from the open block.  The
remaining fixed sixfold sheaf is a tensor product of six pairwise-distinct
rank-two Kloosterman pullbacks on each edge, with the invariant scalar
subtracted.  The fourth trace forms a cycle of four such edges.

This is the cleanest point at which to use the catalog's derived fiber
products and six operations: the open locus is the configuration space of
distinct labels, and boundary diagonals are no longer part of the unknown
operator.  A proof of `(DTS13)` still requires a weighted Frobenius estimate
over four complete variables and twelve short labels.  Formal purity or
the absence of a constant constituent for each fixed tuple supplies only
the entrywise `q^(-5/2)` bound and does not perform the interval sum.

## 5. Verification and status

`verify_distinct_triple_fourth_schatten.py` constructs `(DTS1)--(DTS3)`,
checks orthonormality and the exact spectral projectors, verifies the
`ell^1` budgets and `(DTS8)`, checks the exponent ledger, and tests sampled
finite-field distinct-sector residuals.

It does not prove `(DTS4)`, `(TSF6)` or the surviving Li--Liu hypothesis.
