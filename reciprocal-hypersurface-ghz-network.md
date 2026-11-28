# Reciprocal-Hypersurface GHZ Network

## 1. Complete six-axis Fourier support

Let

`Gamma(x_1,...,x_6)=sum_(t in F_q^*)prod_(i=1)^6 U_q(t,x_i)`,
`U_q(t,x)=K_q(tx)/q`.                                 `(RHG1)`

Use the nonunitary additive Fourier transform in all six physical
coordinates.  From

`sum_x K_q(tx)e_q(-xi x)=q e_q(t/xi)` for `t,xi!=0`, `(RHG2)`

and zero when `t!=0`, `xi=0`, one obtains the exact formula

`hat(Gamma)(xi)=q 1_V(xi)-1_((F_q^*)^6)(xi)`,         `(RHG3)`

where

`V={xi in (F_q^*)^6: sum_(i=1)^6 xi_i^(-1)=0}`.     `(RHG4)`

The cardinality is

`|V|=((q-1)^6+(q-1))/q`.                             `(RHG5)`

For `x_i!=0`, Fourier inversion simplifies to

`Gamma(x)=q^(-5)sum_(xi in V)e_q(sum_i x_i xi_i)-q^(-6).` `(RHG6)`

Thus the connected sixth moment is a diagonal-punctured local Fourier
restriction of one explicit smooth torus hypersurface, plus a harmless
rank-one boundary correction.

## 2. Coordinate inversion turns the surface into zero-sum

Let

`Z_G(y_1,...,y_6)=1_(y_i!=0 for all i)1_(sum_i y_i=0)`. `(RHG7)`

The coordinatewise inversion permutation `y_i=xi_i^(-1)` sends `V`
bijectively to the support of `Z_G`.  Hence the reciprocal hypersurface
tensor is locally permutation-equivalent to the nonzero restriction of the
ordinary additive zero-sum tensor.

On all of `F_q`, the latter has the character decomposition

`1_(sum_i y_i=0)=q^(-1)sum_(r in F_q)prod_i e_q(r y_i).` `(RHG8)`

If `F_q` denotes the unitary additive Fourier matrix, `(RHG8)` says that
the full zero-sum tensor is locally unitary-equivalent to

`q^2 GHZ_q`, `GHZ_q=sum_(r in F_q)e_r^(tensor 6)`.    `(RHG9)`

This is the precise Strassen-spectrum content of the complete support: it
is a projected group/GHZ tensor, not a new high-rank arithmetic tensor.

## 3. Exact short-interval local network

For `I subset F_q^*`, define the `H` by `q-1` local matrix

`M_I(x,y)=q^(-1/2)e_q(x/y)`, `x in I`, `y in F_q^*`. `(RHG10)`

Then `(RHG6)` becomes the tensor-network identity

`P_I^(tensor 6)Gamma`
` =q^(-2) M_I^(tensor 6) Z_G-q^(-6)1_I^(tensor 6)`.  `(RHG11)`

Here `(M_I^6 Z_G)(x)` means contraction of the six `y` legs.  The
normalization follows from `q^(-5)(sqrt(q))^6=q^(-2)`.

The one-leg Euclidean geometry is completely flat:

`M_I M_I^*=I_H-q^(-1)J_H`.                           `(RHG12)`

Thus the singular values are `1` with multiplicity `H-1` and
`sqrt(1-H/q)` once.  Individual local maps are near coisometries and contain
no factor `q^(-1/10)`.

Moreover, for the normalized additive character

`u_r(y)=q^(-1/2)e_q(ry)`, `y!=0`,

one has

`(M_Iu_r)(x)=K_q(rx)/q=U_q(r,x)`.                    `(RHG13)`

Thus the GHZ network `(RHG11)` is exactly the original Kloosterman common-
parameter tensor, not merely an analogy.

## 4. Consequence for Euclidean and Strassen routes

Ordinary Strassen monotonicity sees `(RHG9)`, the six local contractions and
the scalar normalization.  Euclidean singular-value functionals see only
the spectrum in `(RHG12)`.  Neither datum distinguishes the pairwise-
distinct physical sector from the Wick collision sector, although that
subtraction is exactly where the desired saving occurs.

After removing the all-even/Wick coordinates, the local target is

`||Conn(M_I^(tensor 6)Z_G)||_epsilon << q^epsilon`,   `(RHG14)`

which is `(OCF6)/(K26)` after the external factor `q^(-2)` in `(RHG11)`.
Therefore a successful asymptotic-spectrum functional must be sensitive to
the diagonal-punctured alignment of the six nearly coisometric maps with the
GHZ support.  Any functional depending only on the local singular values,
tensor rank, subrank or unrestricted support entropy cannot by itself prove
`(RHG14)`.

The positive square-free fifth-Veronese Gram kernel `(PCE5)` is precisely a
coefficient-sensitive statistic of that alignment.  This explains why the
new cumulant target retains information discarded by ordinary order-two
Euclidean geometry.

## 5. Status

`verify_reciprocal_hypersurface_ghz_network.py` checks `(RHG2)--(RHG13)` by
complete finite-field expansion, including the six-dimensional Fourier
support, surface size, GHZ decomposition, local Gram spectrum and recovery
of the Kloosterman transform.  These identities are proved.  The connected
alignment estimate `(RHG14)=(PCE5)=(PRF5)`, K26 and slow Hypothesis S remain
unproved.
