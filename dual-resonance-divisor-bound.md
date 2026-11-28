# Dual-Resonance Divisor Bound

## 1. Dyadic exponent setup

Continue with the prime-unit model after the double Voronoi transform.  Let

`A,m asymp q^alpha`, `B,n asymp q^beta`,              `(DRD1)`

where `alpha>=1/2` is the long checkerboard dilation and
`beta<=2/15-o(1)` is the product of the two Type-I short factors.  The
positive or negative dual resonance is

`A m plus_or_minus B n=t q`.                          `(DRD2)`

All coefficient sequences in this block are divisor-bounded, so powers of
the divisor function cost only `q^o(1)`.

## 2. Counting the resonant quadruples

The product `Am` has size `q^(2alpha)`, hence

`|t|<<1+q^(2alpha-1)`.                               `(DRD3)`

Fix `B,n,t`.  Equation `(DRD2)` fixes the integer

`A m=tq minus_or_plus Bn`.

The number of factorizations of this integer into the prescribed dyadic
ranges is at most its divisor count, `q^o(1)`.  There are `q^(2beta+o(1))`
choices of `(B,n)` and `q^(2alpha-1+o(1))` choices of `t`.  Therefore

`#resonant quadruples<<q^(2alpha+2beta-1+o(1)).`      `(DRD4)`

This bound is at the natural density scale: the congruence removes one
power of `q` from the unrestricted `q^(2alpha+2beta)` quadruples.

## 3. Restoring the Voronoi normalization

For a divisor sum of original length `q^(2-alpha)`, the nonzero Voronoi
transform at modulus `q` has length `q^alpha` and scale `q^(1-alpha)`.
The two transforms and the original additive projector `q^(-1)` therefore
give the common prefactor

`q^(1-alpha-beta+o(1)).`                              `(DRD5)`

Away from resonance, `(DVR+/-)` has size `q`; summing absolutely over all
`q^(2alpha+2beta)` dual quadruples gives

`q^(1-alpha-beta) * q * q^(2alpha+2beta)`
` =q^(2+alpha+beta).`                                `(DRD6)`

At resonance the correlation has size `q^2`, but `(DRD4)` supplies the
missing density factor:

`q^(1-alpha-beta) * q^2 * q^(2alpha+2beta-1)`
` =q^(2+alpha+beta).`                                `(DRD7)`

Thus both pieces obey the same bound

`E_checker(alpha,beta)<<q^(2+alpha+beta+o(1)).`       `(DRD8)`

relative to the generic centered-energy scale `q^3`.

## 4. Closed and open wedges

Equation `(DRD8)` is power-saving whenever

`alpha+beta<1`.                                      `(DRD9)`

Since `beta<=2/15-o(1)`, it closes all long-dilation blocks with

`alpha<13/15-o(1)`.                                  `(DRD10)`

The first checkerboard gap is therefore reduced to

`alpha+beta>=1`, `beta<=2/15`,                       `(DRD-R)`

in particular `alpha>=13/15-o(1)` at the largest Type-I cutoff.  In this
extreme wedge, the product `A=ac` of the two Type-II arithmetic factors is
almost of size `q`; equivalently at least one complementary plain factor in
the original Vaughan decomposition is very short.

## 5. Composite-modulus extension

For composite `q`, split by

`r=(q,Am plus_or_minus Bn)`.

The reduced additive modulus is `q/r`, both dual lengths acquire a factor
`r^(-2)`, and the two transform scales acquire `r`.  Expanding the
Ramanujan sum by divisors and repeating the factor count gives the layer
bound

`q^(2+alpha+beta+o(1))r^(-3)`.

It is summable over `r|q`.  Hence `(DRD8)` holds for the unit-variable part
at arbitrary modulus.  See `composite-additive-conductor-descent.md`.
Nonunit prime-power terms and the imprimitive/zero-frequency model still
have to be treated separately.

## 6. Status

The resonance count `(DRD4)` and exponent balance `(DRD6)--(DRD10)` are
exact, and the additive-conductor descent extends them to unit variables at
arbitrary modulus.  They close the checkerboard region `alpha+beta<1` and
isolate the extreme wedge `(DRD-R)`.  Nonunit/imprimitive model matching,
transform main terms and the extreme wedge remain open; hence `(VTK-E)` and
the Li--Liu slow spectral hypothesis are not yet proved.
