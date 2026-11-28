# Kloosterman Matrix Khintchine Square Function

## 1. The twist family is a matrix-valued Fourier transform

Let `A=U_qP_I`, let `v_t` be the rowwise third tensor power of the
`t`-th row of `A`, and put

`B_t=v_t^T v_t`.                                       `(MK1)`

Thus `B_t` is a rank-one complex-symmetric matrix on `ell^2(I^3)`.  The
twisted Schur flattening is exactly

`M_lambda=sum_(t in F_q)e_q(lambda t)B_t`.             `(MK2)`

This is a matrix-valued, unnormalized additive Fourier transform.  The
ordinary noncommutative Hausdorff--Young inequality does not see enough
cancellation.  For `p>=2`, `1/p+1/p'=1`, it gives

`(sum_lambda||M_lambda||_(S_p)^p)^(1/p)`
` <=q^(1/p)(sum_t||B_t||_(S_(p'))^(p'))^(1/p')`.       `(MK3)`

Since `B_t` is rank one and

`||B_t||_(S_r)=||v_t||_2^2`,                           `(MK4)`

the Weil bound makes the right side at most
`O(H^3q^(-2))`.  At `H=q^(1/5)` this is `q^(-7/5)`, far
above the required `q^(-2)` scale.  Varying `p` does not repair the loss:
`(MK3)` has collapsed to the `ell^1` size of the coefficient matrices.

## 2. The noncommutative square function

Put

`beta_t=||v_t||_2^2=(sum_(h in I)|U_q(t,h)|^2)^3`,     `(MK5)`

and define

`sigma=max(||sum_tB_tB_t^*||_op^(1/2),`
`          ||sum_tB_t^*B_t||_op^(1/2))`.              `(MK6)`

If `V` is the matrix with rows `v_t`, direct multiplication gives

`sum_tB_tB_t^*=V^T diag(beta_t) conjugate(V)`,         `(MK7)`

with the conjugate identity for the other orientation.  Hence

`sigma^2<=beta_max||V||_op^2`.                         `(MK8)`

The Weil bound `|K_q(th)|<=2sqrt(q)` gives

`beta_max<=64H^3q^(-3)`.                               `(MK9)`

The remaining factor in `(MK8)` has a useful coarse bound that is weaker
than the open connected-frame theorem and is already provable.

## 3. A proved coarse Schur-cube frame bound

The entries of `Q=V^*V` are normalized complete sixfold Kloosterman
correlations.  The standard fixed-tuple Deligne--Katz correlation theorem
gives

`|Q(alpha,beta)|<<q^(-2)`                              `(MK10)`

when every label in the combined six-tuple occurs with even multiplicity,
and

`|Q(alpha,beta)|<<q^(-5/2)`                            `(MK11)`

otherwise.  The implied constants are absolute because the tensor order is
fixed.

For a fixed triple `alpha`, at most `15H` triples `beta` are exceptional.
Indeed, cover the even-multiplicity locus by the 15 pair partitions of six
positions.  A partition has at most one pair formed from two `beta`
positions, so after `alpha` is fixed it has at most one free label in `I`.

Gershgorin applied to the Hermitian matrix `Q` therefore gives

`||V||_op^2<<Hq^(-2)+H^3q^(-5/2)`.                    `(MK12)`

For `H<=q^(1/4)`, the second term is bounded by the first, so

`||V||_op^2<<Hq^(-2)`.                                 `(MK13)`

Combining `(MK8)`, `(MK9)` and `(MK13)` proves the square-function estimate

`sigma<<H^2q^(-5/2)`.                                  `(MKSF)`

At the balanced length `H=q^(1/5)`, this is

`sigma<<q^(-21/10)`.                                   `(MK14)`

Thus the square function has an extra `q^(-1/10)` beyond the target.  This
is a rigorous consequence of the fixed-tuple correlation theorem; it is
not one of the remaining conjectural estimates.

## 4. What independent phases would prove

Let `xi_t` be independent Steinhaus phases.  The noncommutative Khintchine
inequality gives, for `n=H^3`,

`E Tr|sum_txi_tB_t|^(2k)`
` <=n(Ck)^k sigma^(2k)`.                               `(MK15)`

For `k` growing logarithmically, `(MK14)--(MK15)` put the random matrix
strictly below the required `q^(-2)` operator scale.  The 2026 Fock-space
matrix-concentration framework organizes these pairing moments and their
free/commuting corrections, but it assumes random or prescribed
noncommutative independence.  The deterministic phases `e_q(lambda t)` do
not satisfy that hypothesis.

At fourth order the random benchmark is completely explicit.  Write

`S_L=sum_tB_tB_t^*`, `S_R=sum_tB_t^*B_t`.

Steinhaus orthogonality gives

`E Tr|sum_txi_tB_t|^4`
` =Tr(S_L^2)+Tr(S_R^2)-sum_t beta_t^4`.                `(MK15a)`

Since `Tr(S_L)=Tr(S_R)=sum_t beta_t^2<=q beta_max^2`,
`(MK8)--(MK9)` imply

`E Tr|sum_txi_tB_t|^4`
` <=2sigma^2 q beta_max^2<<H^10q^(-10)`.              `(MK15b)`

For `H=q^(1/5)`, the right side is exactly `q^(-8)`, the `(NTS4)`
scale.  Thus the random fourth moment is rigorously at the target; only the
comparison with the deterministic additive phases is missing.

## 5. The minimal arithmetic Khintchine comparison

The remaining input can now tolerate a power loss.  For some
`k=k(q)->infinity`, define `(AKC_theta)` by

`1/(q-1) sum_(lambda!=0)Tr|M_lambda|^(2k)`
` <=q^(theta k) E Tr|sum_txi_tB_t|^(2k)`.              `(AKC_theta)`

Equations `(MK14)--(MK15)` and the trace method give

`max_(lambda!=0)||M_lambda||_op`
` <<q^(2alpha-5/2+theta/2+o(1))`, `H=q^alpha`.         `(MK16)`

Therefore any

`theta<1-4alpha`                                      `(MK17)`

proves `(TSF6)`.  At `alpha=1/5`, it is enough to establish

`theta<1/5`.                                           `(MK18)`

An ideal random comparison has `theta=0`, but the proof does not need it.
The square-function reserve permits almost `q^(k/5)` loss in the
`2k`-th moment.  This is weaker and more structured than asking directly
for `(RDSM)`.

At `k=1`, the comparison is already exact up to removal of `lambda=0`:
additive Plancherel gives

`1/q sum_(lambda in F_q)||M_lambda||_(HS)^2`
` =sum_t||B_t||_(HS)^2`
` =E||sum_txi_tB_t||_(HS)^2`.                         `(MK19)`

At `k=2` the defect has an exact connected-parallelogram formula.  Put

`omega_q(Delta)=1` if `Delta=0`, and `-1/(q-1)` otherwise,

and let `W(t_1,t_2,t_3,t_4)` be one when the multisets
`{t_1,t_3}` and `{t_2,t_4}` agree, and zero otherwise.  Then

`1/(q-1)sum_(lambda!=0)Tr|M_lambda|^4`
` -E Tr|sum_txi_tB_t|^4`
` =sum_(t_1,...,t_4)[omega_q(t_1-t_2+t_3-t_4)-W(t)]`
`   Tr(B_(t_1)B_(t_2)^*B_(t_3)B_(t_4)^*)`.           `(MK19a)`

Thus the fourth-order problem is not an unspecified matrix estimate: it
is cancellation of the non-Wick additive parallelograms after the zero
additive character is removed.  The finite data in Section 7 make the
left side negative, but no general sign theorem is asserted.

For `k>=2`, the additive-character average admits every solution of

`t_1-t_2+...+t_(2k-1)-t_(2k)=0`,                      `(MK20)`

whereas independent phases retain only equality pairings.  Controlling the
connected, non-pairing solutions in `(MK20)` with exponent
`theta<1/5` is the exact missing arithmetic theorem.

## 6. Relation to OpenAI/Strassen geometry

The three frameworks now have separate roles.

1. The Schur-cube tensor geometry identifies the coefficient matrices
   `B_t` and proves the scale-sensitive square function `(MKSF)`.
2. The Strassen direct sum over `lambda` and the `2k` replica trace turn
   `(AKC_theta)` into the worst-twist operator bound.
3. Fock-space pairing operators provide the correct random benchmark for
   the replica diagrams.  Arithmetic geometry must show that the connected
   additive-balance diagrams are within the allowed `q^(theta k)` defect.

Euclidean placement alone still cannot prove the comparison, but it now
routes an already favorable square function rather than the larger raw
matrix coefficients.

## 7. Finite diagnostics

For `H=round(q^(1/5))`, direct computation gives:

| `q` | `H` | `q^2||V||^2` | `q^2 sigma` | `q^(12/5) beta_max` |
|---:|---:|---:|---:|---:|
| 1009 | 4 | 16.1581 | 2.4871 | 21.3408 |
| 5003 | 5 | 19.8136 | 1.6483 | 21.4121 |
| 10007 | 6 | 22.2958 | 1.3941 | 17.2693 |
| 20011 | 7 | 25.2512 | 1.2273 | 15.3154 |

The decreasing `q^2 sigma` is consistent with the `q^(-1/10)` reserve in
`(MK14)`.  These values test normalization only; the proof of `(MKSF)` is
the analytic argument `(MK9)--(MK13)`.

The exact nonzero-twist fourth-moment average divided by the exact random
quantity `(MK15a)` is:

| `q` | `H` | deterministic nonzero average / random fourth moment |
|---:|---:|---:|
| 251 | 3 | 0.8687 |
| 509 | 3 | 0.9041 |
| 1009 | 4 | 0.9245 |

The ratios below one are evidence for `(AKC_0)` at `k=2`, not a proof of
that inequality.  Including `lambda=0` makes the ratios `1.36`, `1.76` and
`1.75`, respectively; removing the untwisted pairing-dominated block is
therefore essential.

## 8. Status and sources

`(MKSF)` is proved conditional only on the standard complete sixfold
Kloosterman correlation theorem already used throughout this package.
`(AKC_theta)` with `theta<1/5` remains unproved.

Relevant primary sources:

- N. Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*, for the
  Kloosterman-sheaf monodromy and fixed-tuple correlation mechanism.
- E. Fouvry, E. Kowalski and P. Michel, *A study in sums of products*,
  arXiv:1405.2293, for a general fixed-tuple trace-function correlation
  theorem based on the Goursat--Kolchin--Ribet criterion.
- A. S. Bandeira, D. Kunisky, P. Nizic-Nikolac, L. Pesenti and R. Wang,
  *Matrix Concentration and Equivalent Operators on Fock Spaces*,
  arXiv:2610.01982, for the Fock-space matrix Khintchine benchmark.

`verify_kloosterman_matrix_khintchine.py` checks all finite-dimensional
identities, additive Plancherel, the exceptional-tuple count and the
exponent ledger.  It does not prove `(AKC_theta)`.
