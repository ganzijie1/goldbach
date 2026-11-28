# Lift--Frequency Saturation in the Unbalanced Ratios Block

## 1. Two long parameters, not one

Let the smooth numerator variables have length

`P=q^(1/2)`

and the two Mobius reciprocal variables have common length

`X=q^rho`, `rho>1/2`.

The congruence in the separated ordinary `2/2` Ratios block lifts to

`m z-n l=kq`.                                         `(LFS1)`

Since both products have size `PX`, the determinant-lift parameter has
length

`K=PX/q=X/P=q^(rho-1/2)=:H`.                         `(LFS2)`

Now write `d=(l,z)`, `l=du`, `z=dv`.  For `d|kq`, equation `(LFS1)` gives

`n ==-(kq/d) bar(u) (mod v).`                        `(LFS3)`

Poisson summation in the smooth variable `n` of length `P`, modulo
`vasympX/d`, has nonzero frequency length

`Jasympv/PasympH/d`.                                 `(LFS4)`

Its Kloosterman-fraction phase is

`e(-(j k q/d) bar(u)/v).`                            `(LFS5)`

The unbalanced block therefore has two long parameters of the same size:
the determinant lift `k` and the Poisson frequency `j`.

## 2. Exact saturation of Pascadi's small-phase parameter

On the generic `d=1` top block `j,kasympH`, group the product `a=jk`.
It has length

`AasympH^2=q^(2rho-1)`.                              `(LFS6)`

The two Kloosterman-fraction denominator variables have length `M=N=X`,
and the fixed multiplier is `vartheta=q`.  Hence the dimensionless phase
parameter in Pascadi's equations (3.14)--(3.16) is exactly

`B=|vartheta|A/(MN)=qH^2/X^2=q/P^2=1`.              `(LFS7)`

This identity is independent of `rho`.  High-order Taylor retention cannot
gain a power on `(LFS7)`: its remainder is `B^J=1` at every order.

Equivalently, if `k` is kept fixed and Theorem 4.7 is applied to the
`j`-sum, then

`B_k=(kq)H/X^2=k/H`.                                 `(LFS8)`

Small lifts `k<<H` benefit from phase retention, but the top dyadic lift
block `kasympH` again has `B_kasymp1`.

## 3. Product grouping does not restore a norm saving

Poisson summation contributes a coefficient of size `H^(-1)` per
frequency `j`.  After grouping `a=jk`, the coefficient has the form

`nu_a=H^(-1) sum_(jk=a) w_j`,                        `(LFS9)`

with bounded smooth `w_j`.  Divisor energy gives

`sum_a |nu_a|^2<<H^(-2)sum_(a<=4H^2)tau(a)^2`

`                 <<(log H)^3`.                     `(LFS10)`

Thus product grouping keeps the `l2` norm only polylogarithmic, which is
useful, but supplies no negative power of `H` capable of offsetting the
phase saturation `(LFS7)`.

## 4. What saturation rules out, and what it does not

The balanced block `H=1` is already closed by Pascadi's older
`N^(19/20)` determinant branch.  For `H>1`, the published proof's
first-order replacement of the reciprocity phase cannot be improved by a
Taylor remainder on the top layer, because `(LFS7)` is exactly one.

This does not rule out retaining that bounded phase exactly.  On normalized
dyadic boxes it is a smooth function with uniformly bounded derivatives,
so a multivariable Mellin decomposition can keep it through the spectral
argument.  That stronger correction is carried out in
`pascadi-exact-mellin-unbalanced-ratios-strip.md`; it yields a thin
nonbalanced range but still stops before general long reciprocal blocks.

Beyond that thin range, the missing input can be stated narrowly.  One needs a two-parameter
estimate for

`sum_(k,j) sum_(u,v) alpha_u beta_v omega_(j,k)`

` *e(-(jkq)bar(u)/v)`,                               `(LFS11)`

where `omega_(j,k)` is the actual Poisson/determinant weight and the
zero-frequency, diagonal and swapped Ratios projections are removed before
absolute values.  It must exploit the rectangular `(j,k)` structure rather
than only the product sequence `a=jk`.

This is a relative-trace or quadrilinear Kloosterman-fraction problem.  The
ordinary Strassen spectrum can preserve a saving proved for `(LFS11)`, but
it cannot distinguish the rectangular factorization after it has been
compressed to the scalar product index `a`.

No full Ratios asymptotic or projected Li--Liu hypothesis is claimed.

## 5. Verification

`verify_pascadi_lift_frequency_saturation.py` checks the support lengths,
the residue and phase formulas, the exact identities `(LFS7)--(LFS8)`, and
finite product-fiber energies for `(LFS9)--(LFS10)`.
