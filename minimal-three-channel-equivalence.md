# Minimal Three-Channel Equivalence

## 1. Quantitative equivalence

Use the half-space decomposition from `(VB1)`:

`H=[[0,B],[B^*,C]]`, `rank(C)<=2`.

On the upper half put

`M_j=int_(N/2)^N rho_N(X)g(X)^j dX`, `j=0,1,2`,

`D=M_0M_2-M_1^2>=0`.

The rank-two formula `(TM1)` gives

`Tr(C)=4pi M_1`, `det_nonzero(C)=-(2pi)^2D`.          `(MC1)`

The two eigenvalues are

`2pi[M_1+sqrt(M_1^2+D)]`,

`2pi[M_1-sqrt(M_1^2+D)]`.

Consequently

`||C||=2pi[|M_1|+sqrt(M_1^2+D)]`.                    `(MC2)`

Compression and the triangle inequality give the exact sandwich

`max{||B||,||C||}<=||H||<=||B||+||C||`,              `(MC3)`

and in particular

`max{||B||,4pi|M_1|,2pi sqrt(D)} <= ||H||`

`<=||B||+4pi|M_1|+2pi sqrt(D)`.                      `(MC4)`

Indeed, `||B||<=||H||` and `||C||<=||H||`. Conversely,

`||H||<=||B||+||C||`

and `(MC2)` gives the stated upper bounds.

Consequently projected slow S is equivalent, with no entropy or compactness
qualification, to the following three statements:

`M_1=o(S(N))`,                                        `(MC-T)`

`D=o(S(N)^2)`,                                        `(MC-V)`

`||B||=o(S(N))`.                                      `(MC-B)`

The first is `(TW-G)`. The second is one upper-half variance determinant.
The third is the only genuinely cross-half operator channel. Together
`(MC-V)+(MC-B)` are an explicit decomposition of the minimal exterior input
`(VE-OP)` once `(MC-T)` is imposed.

## 2. Exact Volterra commutator for the cross channel

Reflect the upper variable by `Y=N-y`. On `I=(0,N/2)`, the cross block is
unitarily equivalent to

`(Vf)(X)=2pi int_(0,X)
 [F(X)-F(y)]/[X(N-y)] f(y)dcheck_mu_N(y)`.             `(MC5)`

Thus `V` is a two-weight Volterra commutator, not a free matrix. Let

`dnu_N(t)=dF(t)=sqrt(t(N-t))d sigma_N(t)`,

`a_t(X)=1_(t<=X<N/2)/X`,

`b_t(y)=1_(0<y<t)/(N-y)`.

Fubini gives the signed rank-one integral

`V=2pi int_(0,N/2) a_t tensor b_t dnu_N(t)`.          `(MC6)`

Its two Euclidean Gram kernels are explicit:

`<a_s,a_t>=int_(max(s,t))^(N/2)dmu_N(X)/X^2`,

`<b_s,b_t>=int_0^(min(s,t))dcheck_mu_N(y)/(N-y)^2`.   `(MC7)`

Equivalently,

`||B||/(2pi)=sup_(||f||=||h||=1)
 |int_(0,N/2) P_f(t)Q_h(t)dnu_N(t)|`,                 `(MC8)`

where

`P_f(t)=int_0^t f(y)/(N-y)dcheck_mu_N(y)`,

`Q_h(t)=int_t^(N/2) h(X)/X dmu_N(X)`.

This is the exact remaining cross-half theorem: a signed bilinear Carleson
embedding for the fixed-target Goldbach discrepancy measure. It is the
natural interface for two-weight Hardy theory, commutator estimates,
operator-space factorization and Euclidean tensor routing. Those theories
identify the norm without proving the required arithmetic cancellation in
`dnu_N`.

## 3. Relation to the exterior formulations

`(VE-OP)` implies `||B||^2<=||wedge^2H||_op=o(S^2)` and
`D<= (2pi)^(-2)||wedge^2H||_op=o(S^2)`, so it implies
`(MC-B)+(MC-V)`. Conversely, `(MC-T)+(MC-B)+(MC-V)` imply `||H||=o(S)` by
`(MC4)`, and hence `(VE-OP)` automatically. Therefore the two-input frontier
`(TW-G)+(VE-OP)` and the three-channel frontier above are equivalent.

The Hilbert--Schmidt law `(VE-SCALAR)` controls much more: it sums all
Volterra `2x2` minors. The cross channel needs only the operator norm in
`(MC8)`, and the upper channel needs only the single variance determinant
`D(N/2)`.

## 4. What remains unproved

This reduction does not prove any of `(MC-T)--(MC-B)`. In particular,
`(MC-T)` already implies pointwise binary Goldbach. Dirichlet GRH controls
individual prime sums but does not supply the fixed-target reflected
correlation in `(MC-T)`, the variance saving in `(MC-V)`, or the signed
bilinear embedding `(MC8)` for every even target.

## 5. Verification

`verify_minimal_three_channel.py` checks:

- the discrete Volterra commutator and rank-one integral `(MC5)--(MC6)`;
- the min--max Gram kernels `(MC7)` and bilinear formula `(MC8)`;
- the trace and determinant identities `(MC1)` in exact arithmetic;
- the exact upper-block norm `(MC2)` and both sides of `(MC3)--(MC4)`.
