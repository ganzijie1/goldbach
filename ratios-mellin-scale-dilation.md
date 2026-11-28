# Ratios Mellin Scale-Dilation Law

## 1. Dilation on the Mellin contours

Let `f_R(u)=f(u/R)`. Its Mellin transform is

`tilde(f_R)(s)=R^s tilde(f)(s)`.                        `(1.1)`

The Gou--Wang--Xu Goldbach calculation uses two Mellin variables whose real
parts are displaced from the critical line by `eta`. For a product weight,
the two dilation factors therefore have size

`R^(1+2eta)`.                                          `(1.2)`

Their fixed-scale Ratios error is

`N^(1-omega+2eta+epsilon)`.                            `(1.3)`

The main mass of a block with endpoint scale `X=RN` is `RN`. After dividing
by that scale, (1.2)--(1.3) give the relative error

`N^(-omega+2eta+epsilon)R^(2eta)`.                     `(1.4)`

For `R=N^(j-1)`, this is

`N^(-omega+2eta j+epsilon)`.                           `(MSD)`

This is the precise scale cost hidden when the source's compact product
weights are described as fixed.

## 2. Fixed blocks versus the full finite window

For every fixed `j`, Hypothesis `RC_D(omega_D)` permits choosing a sufficiently
small fixed `eta` so that `2eta j<omega`; hence the scalar Mellin calculation
retains a power saving for fixed smooth product tests on any prescribed finite
collection of scales. This statement alone is not an operator block bound.

The slow-S window instead has `j<=A log log N`. No fixed positive `eta` can
make `2eta j<omega` throughout that growing range. The constants in
`RC_D(omega_D)` may depend arbitrarily on the fixed `eta`, so setting
`eta=eta_N` is not allowed by its stated quantifiers.

If a strengthened ratios theorem were uniform down to

`eta_N=c/log N`                                         `(2.1)`

with at most polynomial loss in `1/eta_N`, then for
`j<=A log log N`,

`N^(2eta_N j)<=exp(2cA log log N)=(log N)^(2cA)`.       `(2.2)`

The scale loss would be only polylogarithmic and any fixed conductor power
saving would absorb it.

## 3. Why Appendix A does not provide (2.1) for Goldbach

Appendix A of Gou--Wang--Xu takes moving lines of order `1/log X` for the
zeta prime-difference and angular applications under qualitative ratios
errors. It explicitly states that the character/Goldbach argument continues
to require a positive power saving. The ordinary Dirichlet-character
hypothesis is formulated for every **fixed** `eta`, without a rate for its
constant as `eta->0`.

Therefore (2.1) is a genuine strengthening, not an omitted substitution in
the published theorem.

## 4. Refined sufficient input

Call `(MLRC_D)` the odd-character or parity-projected differentiated Ratios
estimate with:

1. conductor error `N^(1-omega)(log N)^C` for some fixed `omega>0`;
2. polynomial height growth on `|Im s|,|Im t|<=C_0 log N`;
3. uniformity for `c/log N<=eta<=eta_0`, with polynomial loss in `1/eta`.

The Hardy--Mellin Volterra isometry then amplifies `(MLRC_D)` to the low
Mellin Hardy unit ball without a dimension loss, and (2.2) keeps every block
in the proven finite window within the same power saving. The only remaining
Ratios-side analytic term is the centered high-Mellin-frequency remainder.

This does not assert `(MLRC_D)`; it proves that moving-scale uniformity, not
the number of finite-window blocks, is the exact low-frequency bottleneck.

Primary source:

https://arxiv.org/abs/2611.18825
