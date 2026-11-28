# Amplifier Absorption and the Balanced Edge

## 1. The amplifier is not a fifth determinant leg

Let `a_z` be one reciprocal coefficient sequence and let

`P_chi=sum_(h asymp H)p_h chi(h)`.

In the character phase the product `chi(z)chi(h)` can be combined into the
single coefficient

`c_n=sum_(zh=n)a_z p_h`.                             `(AAB1)`

Thus a linear amplifier can be absorbed into one of Pascadi's two arbitrary
determinant legs.  If all variables are dyadically restricted, the number of
representations `n=zh` is at most `tau(n)`, and Cauchy gives

`||c||_2^2<=max_(n asymp ZH)tau(n)||a||_2^2||p||_2^2`
`          <=q^o(1)||a||_2^2||p||_2^2.`             `(AAB2)`

There is no power-size `l1` loss from the amplifier.  Logarithmic weights
created by the mixed derivatives are also `q^o(1)` on a dyadic block.

## 2. Balanced Pascadi placement

Pascadi's published determinant theorem used here requires all four legs to
have a common length `X`.  At the fixed-conductor Ratios scale,

`X=q^(1/2)`.                                         `(AAB3)`

Keep the other reciprocal leg at length `q^(1/2)` and absorb an amplifier of
length

`H=q^theta`, `theta=2beta`,                          `(AAB4)`

into a reciprocal block of length `Z=q^(1/2-theta)`.  Then `ZH=X`, and the
two reciprocal factors before absorption have total exponent

`alpha=1/2+(1/2-theta)=1-theta=1-2beta`.             `(AAB5)`

Consequently

`alpha+beta=1-beta<1` for `beta>0`.                  `(AAB6)`

This whole balanced absorbable face is already inside the region closed by
the dual-resonance divisor bound.  Absorption is analytically clean, but it
does not reach the first genuinely extreme line

`alpha>=1-beta`.                                     `(AAB7)`

The exponent gap between `(AAB5)` and `(AAB7)` is exactly `beta`.

## 3. The endpoint it does close locally

At `beta=0`, the amplifier has bounded length and `(AAB5)` gives `alpha=1`.
This is the balanced no-amplifier corner of the extreme wedge.  After the
direct and swapped local main terms are removed, Pascadi's theorem gives the
relative saving `q^(-1/40+epsilon)` for the prime-conductor nonzero-
determinant block, uniformly for polylogarithmic Mellin shifts.  Cauchy
differentiation costs only powers of `log q`.

This is a genuine local closure of the point `(alpha,beta)=(1,0)`.  It is
not a full closure of `(AD2R)`: arbitrary even conductor assembly and every
`beta>0` extreme block remain.  On the primitive-first additive route the
zero and nonunit frequencies vanish before this estimate; a
fixed-determinant route would still require `(TPA-Z)`.

## 4. Consequence

The remaining obstacle is not the formal presence of a fifth amplifier
variable.  It is an unbalanced four-leg determinant/Ratios estimate that
retains the convolution norm `(AAB2)` and covers the extra reciprocal length
`beta` in `(AAB7)`.  Treating the amplifier by `l1` would obscure this exact
location of the gap.

The amplifier also cannot be relabeled as the external variable in
Pascadi's balanced trilinear theorem.  After Poisson summation it remains
inside an inverse product; see `pascadi-trilinear-amplifier-routing.md`.

The Li--Liu slow spectral hypothesis is not proved.
