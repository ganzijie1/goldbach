# Unbalanced Product-Register Bettin--Chandee Extension

## 1. The top lift-frequency block

Work on the prime-conductor, unit/gcd-one, nonzero-frequency block. Let the
two arbitrary legs have lengths

`M=q^x`, `N=q^y`, `x>=y`,

and let both smooth numerator variables have length `P=q^(1/2)`. At the
maximal determinant scale, the forced lift is

`Delta=j q`, `j asymp H=q^(x-1/2)`.                         `(UPR1)`

Poisson summation in the shortened smooth variable has a nonzero frequency

`k asymp H=q^(x-1/2)`,                                     `(UPR2)`

and contributes normalization `H^(-1)`. The fraction phase is

`e_v(-q j k bar(u))`, `u asymp M`, `v asymp N`.             `(UPR3)`

The previous unbalanced audit fixed `j`, applied Bettin--Chandee to the
`k`-sum, and then paid for the lift family. The forced progression in (UPR1)
allows a better order: group the lift and Poisson frequency before applying
the theorem.

## 2. Exact product-register norm

After smooth dyadic localization, multivariable Mellin inversion separates
the joint weight into an absolutely convergent integral of products
`c_j d_k`. Define

`nu_a=H^(-1) sum_(jk=a) c_j d_k`, `a asymp A=H^2`.          `(UPR4)`

For bounded smooth coefficients, divisor energy gives

`||nu||_2^2`

` <=H^(-2) sum_(a<=4H^2) tau(a)^2`

` <<(log(2H))^3`.                                           `(UPR5)`

Thus the two variables can be compressed to one arbitrary Bettin--Chandee
coefficient without losing a power of `H`. The fixed multiplier remains
literally `vartheta=q`; it is not hidden in the support of `nu`.

The resulting trilinear form has parameters

`A=q^(2x-1)`, `M=q^x`, `N=q^y`, `vartheta=q`.                `(UPR6)`

Its large-numerator factor is fully retained:

`(1+qA/(MN))^(1/2) asymp q^((x-y)/2)`.                      `(UPR7)`

## 3. Recalculated Bettin--Chandee exponents

Bettin--Chandee bounds the form, apart from coefficient norms and `q^epsilon`,
by

`(1+|vartheta|A/(MN))^(1/2)`

` *[(AMN)^(7/20)(M+N)^(1/4)`

`   +(AMN)^(3/8)(A(M+N))^(1/8)].`                           `(UPR8)`

Relative to the trivial scale `(AMN)^(1/2)`, the two exponents after (UPR6)
are

`E_1^prod=(6x-13y+3)/20`,                                  `(UPR9)`

`E_2^prod=x/2-5y/8`.                                       `(UPR10)`

The second exponent is unchanged from the fixed-lift treatment. The first
improves by

`E_1^old-E_1^prod=3(2x-1)/40`,                             `(UPR11)`

which is strictly positive once the long leg exceeds the square-root
conductor.

Put

`S=x+y`, `gamma=x-y>=0`.                                   `(UPR12)`

Then

`E_1^prod=(-7S+19gamma+6)/40`,

`E_2^prod=(-S+9gamma)/16`.                                 `(UPR13)`

Consequently the grouped top block has a power saving in the cone

`S>6/7`,

`gamma<min((7S-6)/19,S/9)`.                                `(UPR-C)`

No conjectural spectral hypothesis is used in this local corollary.

## 4. Combined local frontier

The older fixed-lift treatment remains better at smaller total length. Its
cone is

`S>3/4`, `gamma<(4S-3)/22`.                                `(UPR14)`

The first grouped boundary crosses (UPR14) at

`S=25/26`,                                                  `(UPR15)`

and the two grouped terms cross at

`S=27/22`.                                                  `(UPR16)`

Taking the better of the two legal applications gives the combined local
top-block range

`3/4<S<=25/26: gamma<(4S-3)/22`,

`25/26<=S<=27/22: gamma<(7S-6)/19`,

`27/22<=S<=19/15: gamma<S/9`.                               `(UPR17)`

The endpoint equalities are immaterial because a strict power saving is
required.

## 5. Natural extreme slice

On

`y=1/2`, `x=1/2+gamma`,                                    `(UPR18)`

the new exponents are

`E_1^prod=-1/40+3gamma/10`,

`E_2^prod=-1/16+gamma/2`.                                  `(UPR19)`

The first remains decisive, so the relative saving is

`delta_prod=1/40-3gamma/10`, `gamma<1/12`.                  `(UPR20)`

Since `gamma=alpha+2beta-1` on this placement, the local extreme strip
extends from the previous

`alpha+2beta<19/18`

to

`alpha+2beta<13/12`.                                       `(UPR21)`

On the first extreme boundary `alpha=1-beta`, this becomes

`beta<1/12`,                                                `(UPR22)`

improving the previous `beta<1/18`. At the old endpoint `beta=1/18`, the
new grouping still saves `q^(-1/120+epsilon)`.

## 6. Scope and remaining work

This proves a stronger local estimate only for the smooth top
lift-frequency, prime-unit, gcd-one, nonzero-frequency block. It does not
by itself prove the fixed-conductor `2/2` ratios formula. A complete argument
still must:

1. propagate the product grouping through every gcd and primitive-conductor
   divisor layer;
2. identify Poisson-zero terms with the direct and swapped ratios model;
3. assemble the zero/one-Type-I logarithmic-Mobius faces;
4. retain both numerator functional-equation placements and all bad Euler
   factors;
5. cover the still more unbalanced region outside (UPR17).

The result does remove a genuine part of the previously open cone. The next
local target on the natural slice begins at `gamma=1/12`, not `1/18`.

## 7. Source and verification

- Bettin and Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1:
  https://arxiv.org/abs/1502.00769

`verify_unbalanced_product_register_bc.py` checks the product-fiber energy,
both exponent derivations, the two cone crossings, the combined piecewise
frontier, the natural-slice saving, and finite multiplication-table fibers.
It does not verify the remaining global assembly obligations in Section 6.
