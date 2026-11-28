# Gauss-Derivative Jacobi Bridge

## 1. An exact character-shift differencing identity

Let `Ghat` be the `d=q-1` multiplicative characters modulo a prime `q`, and
put

`W(chi)=tau(bar(chi))Z(chi)`.

For any nonempty set `A` of `H` character shifts, translation invariance and
Cauchy give the exact amplification inequality

`|sum_chi W(chi)|^2`

` <=d/H^2 sum_chi |sum_(eta in A)W(chi eta)|^2`.        `(GDJ1)`

The diagonal pairs contribute `d||W||_2^2/H`.  Every off-diagonal pair is a
weighted Gauss-phase derivative correlation.  The expansion is valid and,
unlike the earlier raw Schatten proposal, it does not identify independent
edge variables with one common additive variable.

However, the complete character sum is translation invariant. In Fourier
coordinates the right side of `(GDJ1)` contains `|sum_chi W(chi)|^2` as its
trivial dual-frequency term, plus nonnegative remaining frequencies. Thus
`(GDJ1)` alone is a zero-mode tautology, not an amplifier that creates a
gain. See `character-shift-zero-mode-audit.md`.

Conditionally, if the signed off-diagonal aggregate is independently shown
to be negligible, `H=q^theta` leaves relative diagonal amplitude
`q^(-theta/2)`. To pay the two-line Mellin cost `q^(2eta)`, such an argument
would require

`theta>4eta`.                                            `(GDJ1a)`

## 2. Exact Fourier spectrum of a Gauss derivative

For a nonprincipal character `psi`, define

`D_psi(chi)=tau(chi psi)bar(tau(chi))`.                 `(GDJ2)`

Its character-group Fourier transform is

`Dhat_psi(a)=sum_chi D_psi(chi)bar(chi(a))`

` =0`,                         if `a=1`,

` =d tau(psi) psi(a/(a-1))`,   if `a!=1`.              `(GDJ3)`

This follows directly by expanding both Gauss sums and applying character
orthogonality.  A first character shift therefore turns the root-number
phase into a fractional-linear trace function.  The bridge is exact and
keeps the phase discarded by positive singular-value spectra.

Equivalently, for generic `chi`,

`D_psi(chi)=chi(-1)tau(psi)J(chi psi,bar(chi))`,         `(GDJ4)`

with the usual corrections when a character in the Jacobi identity is
principal.

## 3. Expansion against a Dirichlet vector

Let

`Z(chi)=sum_(n in F_q^*) z_n chi(n)`.                   `(GDJ5)`

Then `(GDJ3)` gives the exact weighted shift correlation

`sum_chi D_psi(chi)Z(chi psi)bar(Z(chi))`

` =d tau(psi) sum_(n!=m) z_n bar(z_m)`

`    *psi(mn/(m-n))`.                                  `(GDJ6)`

Thus a legitimate van der Corput step converts `(GPC-R)` into a bilinear
fractional-character kernel.  Iterating the step produces products of
fractional-linear factors; this is the correct entry point for finite-field
trace-function stratification and the polynomial-alignment invariant
`Delta^*`.

For the actual Ratios vector, `z_n` is not arbitrary: it is the residue
grouping of the two numerator and two Mobius reciprocal polynomials after
main-term subtraction.  Any use of `(GDJ6)` must retain that factorization.

## 4. The Jacobi operator is still almost flat

Define, with zero diagonal,

`B_psi(n,m)=psi(mn/(m-n))`.                             `(GDJ7)`

Writing `r=n/m` factors it as a multiplicative convolution followed by a
character twist.  On a character vector `f_chi(m)=chi(m)`,

`B_psi f_chi=J(bar(chi),bar(psi)) f_(psi chi)`.          `(GDJ8)`

Consequently its singular values are `sqrt(q)` in all generic directions
and `1` in the two Jacobi-exceptional directions.  After normalization by
`sqrt(q)`, the operator is again flat on a codimension-two sector.

This rules out a coefficient-free gain from one Gauss derivative.  The
advance is structural: `(GDJ6)` supplies the previously missing valid
amplification-to-rational-phase map.  The next target is a coefficient-
sensitive higher moment of `(GDJ6)`, with every deep alignment layer counted
and with diagonal/swapped Ratios terms removed.

## 5. Updated alignment target

For an amplifier `A`, expand the off-diagonal part of `(GDJ1)` by `(GDJ6)`.
A sufficient result is a bound of the form

`sum_(eta_1!=eta_2 in A) C(eta_1 bar(eta_2);z)`

` <<H^2 q^(-2omega)||W||_2^2`,                         `(JACM-R)`

where `C` denotes the correctly normalized signed correlation in `(GDJ6)`
and the bound includes all conductor and Mellin costs.  A high-moment proof
of `(JACM-R)` must separate generic configurations from every nonzero
`Delta^*` stratum; exact pairing alone is insufficient at prime powers.

`(JACM-R)` is open.  It is more precise than the former `(PACM-R)` wording
because the amplification and the fractional rational function are now
explicit.

## 6. Verification

`verify_gauss_derivative_jacobi.py` checks `(GDJ1)--(GDJ3)`, `(GDJ6)`, the
Jacobi shift law `(GDJ8)`, its singular spectrum and tensor factorization for
prime moduli.
