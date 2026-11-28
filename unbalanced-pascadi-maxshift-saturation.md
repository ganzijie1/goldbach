# Unbalanced Pascadi Maximal-Shift Saturation

## 1. General determinant-to-fraction scales

Consider an unbalanced determinant block

`m_1 n_2-m_2 n_1=Delta`,                            `(UPM1)`

with smooth numerator lengths `m_1,m_2 asymp q^(1/2)` and arbitrary
coefficient lengths

`n_1 asymp q^x`, `n_2 asymp q^y`, `x>=y`.            `(UPM2)`

After removing the gcd and applying Poisson summation in `m_2`, the common
variation length is

`q^(1/2+y-x)`,                                       `(UPM3)`

so the nonzero Poisson frequency has length

`A_P=q^(x-1/2)`                                      `(UPM4)`

when `x>=1/2`.  The Kloosterman-fraction variables have lengths

`M=q^x`, `N=q^y`,                                    `(UPM5)`

and the fixed multiplier in Pascadi's notation is `vartheta=Delta`.

The largest nonempty determinant has size

`|Delta|asymp q^(x+1/2)`.                            `(UPM6)`

These are scale identities; gcd layers only insert their corresponding
common factors and do not change the exponent comparison below.

## 2. The unavoidable term in the published bound

Pascadi's general unbalanced spectral theorem contains, after squaring, the
term

`|vartheta| A_P^2`.                                  `(UPM7)`

The squared trivial scale of the three-variable fraction sum is

`M N A_P`.                                           `(UPM8)`

At the maximal determinant `(UPM6)`, their exponents are

`exp_q(|vartheta|A_P^2)=3x-1/2`,

`exp_q(MNA_P)=2x+y-1/2`.                             `(UPM9)`

Thus `(UPM7)` exceeds the trivial squared scale by

`q^(x-y)`.                                           `(UPM10)`

At `x=y` it is exactly critical; at `x>y` one must fall back to the trivial
bound.  The other spectral terms cannot repair a positive term already
present in the upper bound.

For a determinant restricted to `|Delta|<=q^d`, the first-term obstruction
is power-saving only if

`d<y+1/2`.                                           `(UPM11)`

Hence the theorem can potentially help on the small-shift portion, but it
does not by itself control the full range
`y+1/2<=d<=x+1/2`.

## 3. Identification with the extreme amplifier gap

After absorbing an amplifier of length `q^(2beta)`, the first extreme line
has total arbitrary-leg exponent

`x+y=alpha+2beta>=1+beta`.                           `(UPM12)`

The natural placement keeps one leg at `y=1/2` and puts the excess on the
other leg, so at the boundary `alpha=1-beta`,

`x=1/2+beta`, `y=1/2`.                               `(UPM13)`

Consequently `(UPM10)` is exactly the previously isolated gap

`x-y=beta`.                                          `(UPM14)`

This independently confirms that coefficient absorption and the general
unbalanced spectral theorem do not close any positive-`beta` extreme block.

## 4. Correct next estimate

The maximal shifts are not arbitrary: `Delta=j q`.  The next valid target
must retain this progression together with the Poisson frequency, as in the
proved double-Type-I determinant-progression argument.  It must either:

1. replace the saturated term `(UPM7)` by a Bettin--Chandee type estimate
   whose dependence is through `1+|vartheta|A_P/(MN)`; or
2. average the forced shift label `j` jointly with the Poisson frequency and
   recover an `l2` saving exceeding `q^beta`.

The remaining calculation is an unbalanced analogue of `(DPT13)`, with the
absorbed logarithmic-Mobius coefficients and exact Ratios/Voronoi zero-mode
subtraction.  Bettin--Chandee's uniform large-numerator theorem supplies the
needed gain on the local strip `x-y<1/18`; see
`unbalanced-bettin-chandee-extreme-strip.md`.  Beyond that strip no published
determinant corollary audited here states the required estimate.  The
Li--Liu slow spectral hypothesis remains open.
