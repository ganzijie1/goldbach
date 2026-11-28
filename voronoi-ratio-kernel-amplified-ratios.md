# Voronoi Ratio Kernel and Amplified Ratios Bridge

## 1. The dual kernel is intrinsically a ratio kernel

On the long checkerboard side let `A asymp q^alpha`.  The original restricted
divisor sum has length

`N_A asymp q^2/A`.                                   `(VRK1)`

On the additive-conductor layer `r=(h,q)`, the reduced Voronoi modulus is
`Q=q/r`.  The standard divisor Voronoi transform has dual length and
dimensionless Bessel argument

`M_A^*=Q^2/N_A=A/r^2`,                               `(VRK2)`

`m N_A/Q^2=m r^2/A`.                                `(VRK3)`

Thus the transformed weight is of the form

`Psi_plus_or_minus(m r^2/A)`,                        `(VRK4)`

not a function of the product `Am`.  The product-only locking criterion in
`mobius-eisenstein-mellin-locking.md` therefore does not hold termwise for
the actual Voronoi kernel.

The Mellin transform of `(VRK4)` is

`Psi(x)=(2pi i)^(-1)int Psi_hat(z)x^(-z) dz`,         `(VRK5)`

so the arithmetic factors acquire linked shifts `s-z` on `A` and `s+z` on
`m`.  Smoothness makes `Psi_hat(z)` rapidly decreasing in `Im(z)`, but does
not concentrate it at `z=0`.

## 2. Exact differentiated-ratio form

After the Vaughan reduction, the `A` coefficient is the convolution of two
copies of `f=-mu log`; the dual `m` coefficient is `d_2`.  In the absolute
half-plane, `(VRK5)` therefore gives

`F(s-z,chi)^2 L(s+z,chi)^2`
` =L'(s-z,chi)^2 L(s+z,chi)^2/L(s-z,chi)^4`.         `(VRK6)`

Define the same-character ratio

`Q_chi(a,b;s,z)`
` =L(s+z,chi)^2`
`   /[L(s-z+a,chi)L(s-z+b,chi)].`                   `(VRK7)`

Then the hard long factor is exactly

`partial_a partial_b Q_chi(a,b;s,z)|_(a=b=0).`       `(VRK8)`

This is an algebraic identity.  Moving it to the critical boundary still
requires smoothed truncation, contour residues and uniformity through zeros.

## 3. Conversion to the ordinary `2/2` orientation

Write the functional equation as

`L(w,chi)=epsilon_chi X_(q,e)(w)L(1-w,bar(chi)).`    `(VRK9)`

Apply `(VRK9)` to one numerator copy `L(s+z,chi)` and to the corresponding
denominator copy `L(s-z+b,chi)`.  Their root numbers cancel exactly, giving

`Q_chi(a,b;s,z)`
` =[X(s+z)/X(s-z+b)]`
`  *L(s+z,chi)L(1-s-z,bar(chi))`
`   /[L(s-z+a,chi)L(1-s+z-b,bar(chi))].`            `(VRK10)`

The right side has the standard two-numerator/two-denominator Ratios
orientation: one `chi` and one `bar(chi)` in both numerator and denominator.
Differentiating `(VRK10)` also differentiates the gamma quotient; these
archimedean lower-order terms are part of the exact bridge and may not be
dropped.

## 4. The remaining amplifier

The extreme resonance is not the unamplified family mean of `(VRK8)`.  It is
paired with the short checkerboard vector

`P_chi=sum_(h<=H)p_h chi(h)`, `H<=q^(2beta)<=q^(4/15)`, `(VRK11)`

after the principal, imprimitive, parity and Voronoi zero-mode contractions
have been removed.  A sufficient theorem is therefore the centered estimate

`sum_chi partial_a partial_b Q_chi(a,b;s,z)|_0`
`  *overline(P_chi)=o(natural scale)`,                `(AD2R)`

uniformly for the extreme length polytope, the effective Mellin-height
range of `Psi_hat`, arbitrary even conductor layers, and the structured
Type-I coefficients `p_h`.

The two amplifier-dependent AFE diagonals are now explicit.  For fixed `h`
they are `ml=nzh` and `nl=mzh`; each `p^c||h` inserts the finite local factor
`rho_(p,c)` from `amplified-ratios-diagonal-deformation.md`.  Thus
"centered" in `(AD2R)` means subtraction of those two explicit deformed
main terms, not an unspecified amplifier constant.  Matching every
transformed determinant zero-frequency sector to the two-piece AFE with the
correct signs, and without counting the swapped equality diagonal twice,
remains the assembly obligation `(TPA-Z)`.

Cauchy's formula shows that a power-saving Ratios remainder uniform on
`|a|=|b|=1/log q` would lose only `(log q)^2` when differentiated.  Thus the
derivatives are not the main obstruction.  The unresolved features are the
linear amplifier of length `q^(4/15)`, unbalanced reciprocal blocks, exact
centering and conductor-layer assembly.

## 5. Comparison with audited theorems

The exact AFE Ratios module identifies both unamplified direct and swapped
main terms, including gamma and parity factors, and the amplified diagonal
deformation module extends the main-term algebra to `(VRK11)`.  Pascadi's
determinant theorem proves a power saving for the balanced unamplified local
block.  None of these results supplies the centered amplified remainder or
all unbalanced blocks.

Gao--Wu--Zhao allow a positive quadratic mollifier in a fourth moment only
up to `q^(1/22-epsilon)` for an asymptotic.  Their object is not the linear,
model-centered differentiated Ratios average `(AD2R)`, and the required
length `q^(4/15)` is larger even than the `q^(1/4-epsilon)` upper-bound range
quoted in their remarks.

The linear amplifier can be convolved into one arbitrary reciprocal
coefficient with only a divisor-function `l2` loss.  However, fitting that
convolution into Pascadi's balanced four-leg theorem forces
`alpha=1-2beta`; it reaches the extreme boundary only at `beta=0`.  See
`amplifier-absorption-balanced-edge.md`.

Consequently `(AD2R)` is a specialization of the existing `2/2` Ratios
frontier, but not a proved corollary of it.  This bridge replaces a generic
negative-moment request by a linked, amplified and differentiated Ratios
remainder.  The Li--Liu slow spectral hypothesis remains open.
