# Archimedean Dual-Weight Realization

## 1. A global cross-ratio chart

Work at the real place. On the full-measure chart `x_1x_2x_3!=0`, put

`t=x_1x_4/(x_2x_3)`,

`x_4=t x_2x_3/x_1`.                                  `(ADWR1)`

The change `(x_1,x_2,x_3,t)->(x_1,x_2,x_3,x_4)` has

`|Jac|=|x_2x_3/x_1|`.                                `(ADWR2)`

Moreover

`|x_1x_2x_3x_4|^(-1/2)=|t|^(-1/2)|x_2x_3|^(-1)`.    `(ADWR3)`

Multiplying `(ADWR2)` and `(ADWR3)` gives the exact factorization

`|x_1x_2x_3x_4|^(-1/2) dx_1dx_2dx_3dx_4`

`=|t|^(1/2)d^x t dx_1dx_2dx_3/|x_1|`.               `(ADWR4)`

This is precisely the measure in BFW's local dual matrix distribution.

## 2. Exact right inverse to the dual transform

Choose a smooth compactly supported function `kappa(x_1,x_2,x_3)` away
from the coordinate hyperplanes and normalize it by

`zeta_R(1)^4 int kappa(x_1,x_2,x_3)`

`                 dx_1dx_2dx_3/|x_1|=1`.            `(ADWR5)`

For a multiplicative Schwartz function `f` on `R^x`, define on the chart

`Psi_f(X)=f(x_1x_4/(x_2x_3))kappa(x_1,x_2,x_3)`,     `(ADWR6)`

and extend by zero. If `f(+/-e^u)` and all derivatives decay faster than
every exponential as `u->+/-infinity`, then `Psi_f` is a Schwartz function
on `Mat_2(R)`. BFW's exact local formula and `(ADWR4)--(ADWR5)` give

`tilde(h)_R(chi;Psi_f)`

`=int_(R^x) f(t)chi(t)|t|^(1/2)d^x t`.               `(ADWR7)`

Thus the Archimedean dual-weight map has an explicit right inverse on the
multiplicative Schwartz class. The positive and negative components of
`f` independently prescribe the two parity transforms.

## 3. Realizing the BHKM test

For `t>0`, set `u=log t` and

`f_0(t)=(2sqrt(pi))^(-1)exp(-u^2/4)`.                `(ADWR8)`

Then

`int_0^infinity f_0(t)t^z d^x t=exp(z^2)`.           `(ADWR9)`

Let `D=t partial_t=partial_u`. Integration by parts gives

`M[D^2f](z)=z^2 M[f](z)`.                            `(ADWR10)`

Consequently every BHKM test of the form

`F(z)=exp(z^2) Q(z^2)`,                              `(ADWR11)`

with `Q` a polynomial, is realized exactly by

`f_F=Q(D^2)f_0`.                                     `(ADWR12)`

The zeros inserted by BHKM at the unwanted polar locations therefore
have a literal Archimedean matrix-space test. No approximation or density
argument is required.

## 4. Scope

This closes existence of an Archimedean Han Wu/BFW test with the exact
BHKM dual Mellin factor, including its full Laurent germ at
`z=+/-1/2`. Combined with the conductor jets, no unknown local scalar
remains on the dual geometric-residue side.

It does not by itself prove that the direct spectral transform of
`Psi_f` is the precise growing Rankin--Selberg vector used in the generic
wrapper estimate. That direct-side compatibility and the identification
of the resulting global residues with the Ratios projections remain.

Rational determinant compensation does not spoil the endpoint residue
annihilation.  Multiplicative rescaling replaces `F(z)` by an entire
nonvanishing monomial multiple such as `|h|^zF(z)`, which preserves the
fifth-order zeros at `z=+/-1/2`.  What remains open is stronger: the direct
transform of this same rescaled test must equal the actual smooth
Poisson/Mellin coefficient in the translated Rankin--Selberg synthesis.
This is the Archimedean component `(GATI-infinity)` of
`global-compensated-assembly-audit.md`.

## 5. Verification

`verify_archimedean_dual_weight_realization.py` checks the chart inverse,
Jacobian and half-density factorization symbolically, and verifies the
Gaussian Mellin identity and the `D^2` multiplier numerically on vertical
lines.
