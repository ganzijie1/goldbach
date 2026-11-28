# FKMS Large-Value Tail Audit

## 1. Why the large-value route is legitimate

Let `A=U_qP_I`, normalize `||a||_2=1`, and put `y=Aa`.  For
`lambda=q^(-gamma)`, write

`T_lambda={t: |y(t)|>=lambda}`, `|T_lambda|=q^beta`.    `(LVT1)`

The sixth moment is obtained by integrating the distribution function of
`|y|`.  Hence a bilinear estimate for the submatrix `P_T A P_I`, uniform
for arbitrary `T`, can be converted into a tail bound.

The Kloosterman sheaf has non-solvable geometric monodromy, so Theorem 1.2
of Fouvry--Kowalski--Michel--Sawin, arXiv:2511.09459v4, applies to

`sum_(t in T) sum_(h in I) b_t a_h Kl_q(th)`,           `(LVT2)`

where `Kl_q=K_q/sqrt(q)` and `U_q=Kl_q/sqrt(q)`.

## 2. The already proved fourth moment

The fourfold Kloosterman correlation has only pairing main terms and a
square-root off-diagonal error.  For `H=q^alpha`, this proves

`sum_t |y(t)|^4 <<q^(-1+epsilon)`                      `(LVT3)`

through `alpha<1/4`.  At the required `alpha=1/5`, Chebyshev gives

`beta<=-1+4gamma`.                                     `(LVT4)`

The coherence bound `|y(t)|<<sqrt(H/q)` means that the large-value range
starts at `gamma=(1-alpha)/2=2/5`.

Using `(LVT4)` alone in the layer-cake integral gives

`sum_t |y(t)|^6 <<q^(-9/5+epsilon)`,                   `(LVT5)`

which is the familiar `q^(1/5)` excess over `q^(-2)`.

## 3. Exact FKMS exponent

For an integer `l>=8`, the detailed FKMS Type II estimate gives, after
the `q^(-1/2)` normalization from `Kl_q` to `U_q`,

`||P_T A P_I||_(2->2)^2`
` <<q^(-1+alpha+beta+epsilon)`
`   [q^(-beta)+q^((theta_l-alpha-beta)/l)]`,            `(LVT6)`

where

`theta_l=3/4+7/(4l)`.                                  `(LVT7)`

Since `|T|lambda^2<=||P_Ty||_2^2`, the second term in `(LVT6)` implies

`beta<=theta_l-alpha+l(2gamma-1+alpha)`.               `(LVT8)`

At `alpha=1/5`, write `gamma=2/5+delta`.  Optimizing `(LVT8)` over `l`
gives the continuous envelope

`beta_F(delta)=11/20+sqrt(14delta)`                    `(LVT9)`

until the constraint `l>=8` becomes active.  The fourth-moment envelope
is

`beta_4(delta)=3/5+4delta`.                            `(LVT10)`

Their first crossing occurs at

`delta_0=((sqrt(14)-sqrt(66/5))/8)^2`
`       =0.000183863300839...`.                        `(LVT11)`

The dominant sixth-moment exponent is therefore only improved from
`-9/5` to

`-9/5-2delta_0=-1.800367726601...`.                    `(LVT12)`

Integer optimization over `l>=8` gives the same value to the displayed
precision.

## 4. Consequence

The direct large-value use of FKMS leaves a deficit

`2-(9/5+2delta_0)=0.199632273398...`.                  `(LVT13)`

Thus the published one-dimensional Type II theorem does not prove
`(KSR6)`.  The issue is not merely that `H^2=q^(2/5)` must be grouped to
cross the `q^(3/4)` product threshold.  In the tail formulation, FKMS
improves only an extremely narrow layer adjacent to the coherence maximum;
the next layer is still governed by the fourth moment.

This audit rules out the following circular shortcut:

1. apply FKMS to the large values of `Ua`;
2. combine with the fourth moment;
3. claim the random-scale sixth moment.

A successful bilinear route needs a submatrix estimate at random-matrix
scale, or a genuinely multivariable estimate that gains before the large
values are compressed to a one-dimensional set.

## 5. The apparent `0.2` match with the Khintchine reserve is false

The matrix-Khintchine route permits a comparison loss `theta<1/5`, while
`(LVT13)` is numerically `0.199632...`.  These numbers do not combine.

To retain the additive phase directly, decompose `y=Aa` into a level set
`T` with `|y(t)| about q^(-gamma)`, `|T|=q^beta`, and write

`sum_(t in T)e_q(lambda t)y(t)^6=<b,P_TAa>`,
`||b||_2 about q^(-5gamma+beta/2)`.                    `(LVT14)`

The two terms of `(LVT6)` then give contribution exponents

`E_1=(-1+alpha)/2-5gamma+beta/2`,                      `(LVT15)`

`E_2=-5gamma+beta/2`
`    +1/2[-1+alpha+beta+(theta_l-alpha-beta)/l]`.      `(LVT16)`

At `alpha=1/5`, `gamma=2/5+delta`, the fourth-moment envelope makes
`E_1<=-21/10-3delta`, which is strong enough.  The second term is the
obstruction.  Optimizing it in `l` gives, when `beta>11/20`,

`E_2=-12/5-5delta+beta-(beta-11/20)^2/14`.             `(LVT17)`

At the crossing `delta=delta_0`, `beta=3/5+4delta_0`, this is exactly

`E_2=-1.800367726601...`.                              `(LVT18)`

Thus phase-sensitive dualization reproduces the old large-value exponent;
it does not turn the `0.199632...` deficit into an admissible Khintchine
loss.  Relative to the proved square-function exponent `-21/10`, the
pointwise gap is `0.299632...`; after squaring in a moment comparison it is
`0.599264...`, not less than `1/5`.

The missing input remains cancellation in the connected non-Wick replica
diagrams, not another use of the published one-dimensional FKMS operator
bound.

## 6. Verification

`verify_fkms_large_value_tail.py` checks the algebraic exponents, the
continuous crossing, the integer-`l` envelope and `(LVT14)--(LVT18)`.  It
does not prove the FKMS theorem, `(AKC_theta)` or `(KSR6)`.
