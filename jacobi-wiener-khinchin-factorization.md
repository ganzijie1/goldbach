# Jacobi--Wiener--Khinchin Factorization

## 1. Fiber sums are additive autocorrelations

For a residue vector `z_n`, define its reciprocal permutation on `F_q` by

`u_x=z_(1/x)` for `x!=0`, and `u_0=0`.                   `(JWK1)`

The weighted fiber of `R(n,m)=mn/(m-n)` is

`F(r)=sum_(R(n,m)=r) z_n bar(z_m)`.

Since `1/m=1/n-1/r`, this is exactly

`F(r)=C_u(1/r)`,

`C_u(t)=sum_x u_x bar(u_(x-t))`.                        `(JWK2)`

Thus the balanced rational fibers are translations of one additive
autorrelation sequence, rather than unrelated incidence sets.

## 2. Double Fourier diagonalization

Use the additive Fourier transform

`uhat(h)=sum_x u_x e(-hx/q)`.

Wiener--Khinchin gives

`C_u(t)=q^(-1)sum_h |uhat(h)|^2 e(ht/q)`.               `(JWK3)`

For every nonprincipal multiplicative character `psi`, the Jacobi
correlation from `(JAE5)` therefore factorizes as

`T_psi(z)=sum_r F(r)psi(r)`

` =tau(bar(psi))/q`

`   *sum_(h in F_q^*) |uhat(h)|^2 psi(h)`.              `(JWK4)`

The root-number derivative has become a multiplicative Fourier coefficient
of the nonnegative additive power spectrum.  This is a second exact,
phase-sensitive spectral representation of `(JACM-R)`.

## 3. Exact mean square equals spectral non-flatness

Put `p_h=|uhat(h)|^2` for `h!=0`, `d=q-1`, and
`P=sum_(h!=0)p_h`.  Multiplicative Parseval and
`|tau(psi)|^2=q` give

`sum_(psi!=1)|T_psi(z)|^2`

` =q^(-1)[d sum_(h!=0)p_h^2-P^2]`

` =(d/q)sum_(h!=0)(p_h-P/d)^2`.                         `(JWK5)`

Hence all nonprincipal Gauss-derivative correlations are small on average
if and only if the nonzero additive power spectrum of the reciprocal vector
is flat in `L^2`.

This is not automatic.  An additive character has a concentrated power
spectrum and makes the right side large; a point mass has a perfectly flat
power spectrum and makes every nonprincipal `T_psi` vanish.  The target must
use the actual Ratios vector.

## 4. New sufficient arithmetic target

Let `u` be the reciprocal permutation of the residue vector obtained from
the two numerator and two Mobius reciprocal polynomials after exact
diagonal/swapped subtraction.  A sufficient mean-square input is

`sum_(h!=0)(|uhat(h)|^2-P/d)^2`

` <=q^(-2omega) P^2/d`,                                `(APSF-R)`

uniformly through the dyadic, shift and conductor layers and with
`omega>2eta`.  By `(JWK5)`, this controls the average nontrivial character
shift.  Combined with a selection or amplifier argument whose diagonal has
`theta>4eta`, it would imply the required signed covariance.

`(APSF-R)` is an additive fourth-moment statement for an inverse-permuted
multiplicative convolution.  It is not supplied by GRH, by ordinary
multiplicative large sieves, or by the non-solvable trace-function theorem.
It is, however, a concrete interface for additive energy, restriction and
inverse-theorem methods.

The finite-modulus test in
`actual-ratios-power-flatness-diagnostic.md` finds flatness ratios of order
one for the raw actual one-swap blocks after principal-character projection,
through reciprocal exponent `delta=2`.  Since the exact diagonal/one-swap
projection was not included, this is not a disproof of `(APSF-R)`.  It does
show that `(APSF-R)` is too strong to assume from generic Mobius/product
pseudorandomness.  It is retained as a diagnostic sufficient condition, not
as the primary proof route; signed cancellation in `(JACM-R)` is weaker and
remains the main target.

## 5. Relation to tensor spectra

The two consecutive transforms are:

`Ratios product coefficients`

` -> reciprocal permutation u`

` -> additive power spectrum |uhat|^2`

` -> multiplicative Fourier coefficient T_psi`.

Positive tensor spectra see the norms at each arrow but not the flatness
defect in `(JWK5)`.  The scalar variance in `(APSF-R)` is the missing
phase-sensitive datum.  Tensor powers multiply it only after an arithmetic
flatness estimate is available; they do not create that estimate.

## 6. Verification

`verify_jacobi_wiener_khinchin.py` checks the fiber/autocorrelation identity,
Wiener--Khinchin, `(JWK4)--(JWK5)`, and the point-mass versus additive-
character extremizers over prime fields.
