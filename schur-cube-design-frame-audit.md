# Schur-Cube Design-Frame Audit

## 1. The smaller spectral model

Let

`A(t,h)=K_q(th)/q`,  `t in F_q^*`, `h in I`,

and let `r_t` denote the `t`-th row of `A`.  The rowwise cubic matrix is

`V(t;h_1,h_2,h_3)=A(t,h_1)A(t,h_2)A(t,h_3)`.

The sixth-moment Gram operator is `Q=V^*V` on the ordered tensor cube of
`ell^2(I)`.  If `B=AA^*`, then

`VV^*=B circle B circle B=B^(circle 3)`,                 `(SC1)`

where `circle` is the Schur product.  Consequently

`lambda_nonzero(Q)=lambda_nonzero(B^(circle 3))`.        `(SC2)`

This replaces an `H^3` by `H^3` spectral problem with a `(q-1)` by `(q-1)`
one without changing any nonzero singular value.  It is also the direct
frame formulation: `Q` is the frame operator of the vectors
`r_t^(tensor 3)`.

## 2. Exact near-unitarity of the Kloosterman transform

For all nonzero `h,k`, additive orthogonality gives

`sum_(t!=0) A(t,h) conjugate(A(t,k))`

` = 1-(q+1)/q^2` if `h=k`, and `=-(q+1)/q^2` otherwise.

Thus the full nonzero Kloosterman matrix satisfies

`U^*U=I-((q+1)/q^2)J`.                                  `(SC3)`

After restricting the columns to `I`,

`A^*A=I_H-((q+1)/q^2)J_H`.                              `(SC4)`

Its squared singular values are exactly `1` with multiplicity `H-1` and
`1-H(q+1)/q^2` once.  In particular `||A||=||B||=1` for `H>=2`.

Formula `(SC4)` shows that failure of the cubic estimate is not caused by
loss of orthogonality at degree one.  It is a genuinely degree-three
phenomenon.

## 3. What generic Schur-product theory gives

If `M,N` are positive semidefinite, the Schur multiplier inequality gives

`||M circle N||_op <= (max_i M_ii)||N||_op`.             `(SC5)`

Weil's pointwise bound implies

`B_tt=sum_(h in I)|A(t,h)|^2 <= 4H/q`.

Applying `(SC5)` twice and `(SC4)` once yields only

`||B^(circle 3)||_op <= 16 H^2/q^2`.                    `(SC6)`

The following full Schur-cube estimate would be sufficient for the desired
Kloosterman sixth-moment restriction:

`||B^(circle 3)||_op << q^(-2+epsilon)`.                `(SC7)`

It is not equivalent to the restriction estimate.  The latter tests only
the Veronese vectors `a^(tensor 3)`, whereas `(SC7)` tests arbitrary,
possibly entangled, vectors in the third tensor power.  Therefore
positivity, degree-one near-unitarity and coherence alone lose `H^2` for
this stronger relaxation.  Any proof of `(SC7)` must use arithmetic
cancellation or a degree-three design property.

## 4. Symmetric-cube design interpretation

Although the original coefficient space uses ordered triples, every row
`r_t^(tensor 3)` lies in `Sym^3(C^H)`, whose dimension is

`D=binom(H+2,3)`.                                        `(SC8)`

The Tannakian main term has trace

`q^(-2) sum_(h_1,h_2,h_3) W_H(h,h)`
` =q^(-2) H(H^2+3H+1)`.                                 `(SC9)`

Indeed the diagonal weights are `1`, `2`, and `5` according as a triple
has multiplicity type `1+1+1`, `2+1`, or `3`.  Dividing `(SC9)` by `(SC8)`
gives an average nonzero eigenvalue asymptotic to `6q^(-2)`.

Hence the stronger statement `(SC7)` is the assertion that the cubic
Kloosterman orbit frame has
a uniformly bounded upper frame constant relative to its Welch scale.  In
quantum-information terminology it is an upper approximate projective
three-design statement, with the independent `SL_2`/Haar moment replacing
the unitary Haar moment.

This interpretation also explains why the fourth-Schatten test is useful:
it measures concentration of the frame spectrum rather than merely the
entrywise size of the covariance error.

## 5. The Hilbert--Schmidt shortcut is false at the required scale

Let `R=Q-q^(-2)W_H`.  The implication

`||R||_(S_2)<<q^(-2) => ||R||_(S_4)<<q^(-2)`

would be sufficient, but finite diagnostics reject its premise.  For the
samples `(q,H)=(1009,4),(5003,5),(10007,6)`, the values of
`q^4||R||_(S_2)^2` are respectively

`14.150862`, `17.343224`, `19.041357`.

They grow roughly with the number of label directions, while the tested
values of `q^8||R||_(S_4)^4` remain `26.895340`, `42.950709`, and
`23.606070`.  Thus the four-cycle product retains cancellation that is
destroyed by the Frobenius norm.

## 6. A precise strong surrogate

The Schur-cube formulation isolates the following sufficient but stronger
surrogate:

**Cubic Kloosterman design bound (CKD3).**  Uniformly for intervals
`I subset F_q^*` with `H<=q^(1/5)`,

`lambda_max((U P_I U^*)^(circle 3)) << q^(-2+epsilon)`.  `(SC10)`

Equivalently, the row cubes `r_t^(tensor 3)` form a Bessel sequence with
bound `O(q^(-2+epsilon))`.  This is not the economical pointed target: the
rank-one estimate `(KSR6)`, its Mellin form `(JCR3-mu)`, or the connected
operator theorem `(CSCF3)` can hold even when `(SC10)` fails because of an
entangled pairing eigenvector.  The Temperley--Lieb fourth-Schatten theorem
is another centered strong route; it removes the design main term before
taking a Schatten norm.

The reciprocal-fiber module rewrites the full cubic Gram, and hence this
strong surrogate, as a short projection theorem for the fibers of
`v_1^(-1)+v_2^(-1)+v_3^(-1)`.  The two descriptions identify the required
new input for the strong route: an arithmetic approximate-design theorem
for a deterministic Kloosterman orbit, not a new tensor-rank inequality.
For the original problem it remains possible to exploit the rank-one
Veronese restriction and prove only `(JCR3-mu)`.

## 7. Verification boundary

`verify_schur_cube_design_frame.py` checks `(SC1)--(SC4)`, equality of the
nonzero spectra, the symmetric-cube dimension and the trace combinatorics
over small prime fields.  It also checks the generic Schur bound
numerically.  It does not prove `(SC10)`.
