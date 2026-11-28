# Squarefree Cubic Fixed-Kernel Reduction

## 1. Remove the moving common-neighbor set

Let `I` contain `H` labels and let

`u_h(t)=K_q(th)/q`.

For a three-subset `A` put

`x_A(t)=sqrt(6) prod_(h in A)u_h(t)`.                `(SF1)`

The full distinct-triple signed flattening is

`M(A,B)=sum_t e_q(lambda t)x_A(t)x_B(t)`.            `(SF2)`

When `A intersect B=empty`, `(SF2)` is exactly the far edge `E(A,B)`.
For all distinct-triple indices, including overlapping pairs, the
nonzero-twist correlation theorem gives

`|M(A,B)|<<q^(-5/2)`,                                `(SF3)`

with the smaller diagonal invariant term absorbed in this bound.

Fix `A,C` with `|A intersect C|=a`, `a=0,1`, and define

`c_far(A,C)=sum_(B disjoint A union C)M(A,B)bar(M(C,B))`,
`c_full(A,C)=sum_(B in binom(I,3))M(A,B)bar(M(C,B))`. `(SF4)`

The number of deleted columns is exactly

`D_a=binom(H,3)-binom(H-6+a,3)=O(H^2)`.              `(SF5)`

There are

`N_a=binom(H,3)binom(3,a)binom(H-3,3-a)=O(H^(6-a))` `(SF6)`

ordered pairs `(A,C)`.  Therefore `(SF3)` and Minkowski give

`| ||c_far||_(ell2(A,C)) - ||c_full||_(ell2(A,C)) |`
` <<sqrt(N_a)D_a q^(-5)`,                            `(SF7)`

and the squared error is

`N_aD_a^2q^(-10)<<H^(10-a)q^(-10)<<q^(-8)`          `(SF8)`

for `H<=q^(1/5)`.  Thus the moving set
`binom(I\(A union C),3)` may be replaced by one fixed triple space at the
target scale.  This is a two-sided reduction, not merely an upper bound.

## 2. Exact fixed spectral kernel

Let `X` be the `q` by `binom(H,3)` matrix with entries `(SF1)`, let
`D_lambda=diag(e_q(lambda t))`, and put

`G_dist=XX^*`.                                       `(SF9)`

Then the complete row-correlation matrix is exactly

`C_full=MM^*=X^T D_lambda G_dist D_lambda^* bar(X)`. `(SF10)`

For fixed spectral parameters `t,s`, set

`z_h(t,s)=u_h(t)bar(u_h(s))`,
`p_r(t,s)=sum_(h in I)z_h(t,s)^r`.                   `(SF11)`

Newton's identity gives the exact squarefree cubic kernel

`G_dist(t,s)=6e_3(z_h:h in I)`
` =p_1(t,s)^3-3p_1(t,s)p_2(t,s)+2p_3(t,s)`.          `(SF12)`

In particular, the dependence on `(A,C)` has disappeared completely from
the middle kernel.

## 3. Collision columns cost only the target scale

Let `U_I` be the `q` by `H` matrix with columns `u_h`.  Then

`p_1=U_IU_I^*`.                                      `(SF13)`

The ordered cubic Gram is `p_1^3`, where the power is entrywise.  Its
collision part is

`G_coll=3p_1p_2-2p_3`.                               `(SF14)`

Equation `(SF14)` is positive semidefinite: it is the Gram matrix of the
`3H^2-2H` ordered triples with at least one repeated label.  Hence

`p_1^3=G_dist+G_coll`.                               `(SF15)`

Let `X_coll` be the corresponding ordered collision feature matrix and

`B_coll=X^T D_lambda X_coll`.                        `(SF16)`

An outer distinct triple cannot form an invariant pairing with a triple
having at most two distinct labels.  Every entry of `(SF16)` is therefore
`O(q^(-5/2))`.  Since `(SF16)` has `O(H^3)` rows and `O(H^2)` columns,

`||B_coll||_HS<<H^(5/2)q^(-5/2)`,                   `(SF17)`

and

`||B_coll B_coll^*||_HS^2<=||B_coll||_HS^4`
` <<H^10q^(-10)<<q^(-8)`.                            `(SF18)`

Thus replacing `G_dist` by the fixed ordered kernel

`(U_IU_I^*)^(circle 3)`                              `(SF19)`

also changes the row-energy target by at most `O(q^(-8))`.  Combining
`(SF7)--(SF19)`, `(KJ-RLS)` is target-scale equivalent to the same masked
row-energy estimate with the single middle kernel `(SF19)`.

This is an actual simplification of the formula, but not a proof.  It also
shows that the Kneser--Johnson route has reached the same Schur-cube
arithmetic core as `(TSF6)`; the remaining saving is not hidden in the
moving common-neighbor restriction or in repeated labels.

## 4. Exact phase-splitting identity

The common spectral parameter can be isolated in a form adapted to
Euclidean tensor placement.  For `nu in F_q`, define the one-coordinate
signed matrix

`A_nu=U_I^T D_nu U_I`.                               `(SF20)`

On the full ordered three-tensor coefficient space, let

`M_lambda^ord((h_1,h_2,h_3),(k_1,k_2,k_3))`
` =sum_t e_q(lambda t)prod_(j=1)^3u_(h_j)(t)u_(k_j)(t)`. `(SF21)`

For any `lambda_1+lambda_2+lambda_3=lambda`, additive orthogonality gives

`M_lambda^ord=q^(-2)sum_(r,s in F_q)`
` A_(lambda_1+r+s) tensor A_(lambda_2-r)`
`                         tensor A_(lambda_3-s)`.     `(SF22)`

The two frequency averages impose `t_1=t_2=t_3`.  Formula `(SF22)` is the
precise Euclidean-placement cost of sharing one spectral label among three
tensor copies.

Taking absolute values in `(SF22)` loses its `q^(-2)` prefactor against
the `q^2` frequency pairs.  Ordinary Strassen spectral points also erase
that scalar.  A successful use of `(SF22)` must therefore prove
operator-valued cancellation in the actual Kloosterman family `A_nu`; the
identity alone does not imply `(TSF6)`.

For `lambda!=0`, the two-variable constrained identity makes each
one-coordinate block explicit:

`A_lambda(h,k)=q^(-1)`
` [e_q(-(h+k)/lambda)K_q(hk/lambda^2)-1]`.            `(SF23)`

Consequently the next analytic question is a structured operator-valued
convolution estimate for the explicit family `(SF23)`, not a generic
tensor-spectrum inequality.

## 5. Critical-scale diagnostic

For `q=100003`, `H=round(q^(1/5))=10`, `I=[H,2H)` and `lambda=1`, direct
FFT construction gives

`q^8 R_0=0.0024807453`,
`q^8 R_1=0.0110985870`,
`q^8 Tr((E_far E_far^*)^2)=0.0429977933`.             `(SF24)`

These values are compatible with `(KJ-RLS)`.  They are finite diagnostics,
not uniform bounds.

## 6. Verification and status

`verify_squarefree_cubic_fixed_kernel.py` checks the fixed-neighbor
replacement count, Newton identity, positive collision Gram, row-kernel
factorization, collision exponent and the phase-splitting identity over
sampled prime fields.

No open estimate is asserted.  `(KJ-RLS)`, `(DTE4)`, `(TSF6)`, `(TIF6)`
and slow S remain unproved.
