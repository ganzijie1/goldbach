# Harmonic Shared-Twist Orbit Rigidity

## 1. Question

The full interval-cube orbit has the exact fusion-frame price

`||(q-1)^(-1) sum_lambda Pi_lambda||=H/(q-1)`.          `(HOR1)`

The cubic chaos decomposition removes the `H`-dimensional
`lambda_+(H)` sector before the remaining fourth-Schatten estimate is
formed.  This note checks whether that harmonic projection also improves
the orbit price.  It does not: it changes only a constant, and that
constant tends to one as `H` grows.

## 2. The all-equal coordinate of the outlier

Write `N=q-1`.  In the singleton block indexed by `j`, the normalized
all-equal coordinate and the normalized sum of the repeated-label
coordinates span the matrix

`[[5, 2 sqrt(3(H-1))],`
` [2 sqrt(3(H-1)), 3H]]`.                              `(HOR2)`

Its larger eigenvalue is `lambda_+(H)`.  If `u_j` is its normalized
outlier vector, then the squared mass of `u_j` at `(j,j,j)` is

`alpha_H=(1-(3H-5)/sqrt(9H^2+18H-23))/2`.             `(HOR3)`

The singleton blocks are disjoint.  Hence, for
`P_harm=1-sum_j u_j u_j^*`,

`<e_(j,j,j),P_harm e_(j,j,j)>=1-alpha_H`.             `(HOR4)`

For every `H>=2`, `0<alpha_H<=3/7`, and

`alpha_H=4/(3H)+O(H^(-2))`.                           `(HOR5)`

Thus the harmonic projector removes a vanishing proportion of each
all-equal coordinate.

## 3. Exact shared-orbit lower bound

Let `E_I` embed `ell^2(I^3)` into `ell^2(G^3)`, let `T_lambda` dilate all
three coordinates by the same `lambda`, and define

`Pi_lambda^harm=T_lambda E_I P_harm E_I^*T_lambda^*`.  `(HOR6)`

Since `0<=P_harm<=1`, the full-orbit theorem gives

`||(1/N)sum_lambda Pi_lambda^harm||<=H/N`.             `(HOR7)`

Fix any `x in G` and test on the physical diagonal vector
`e_(x,x,x)`.  For each `j in I` there is exactly one dilation
`lambda=x/j` whose preimage is `(j,j,j)`.  Equations `(HOR4)--(HOR6)`
therefore give the exact diagonal matrix element

`<e_(x,x,x),(1/N)sum_lambda Pi_lambda^harm e_(x,x,x)>`
`     =H(1-alpha_H)/N`.                               `(HOR8)`

Consequently

`H(1-alpha_H)/N`
` <=||(1/N)sum_lambda Pi_lambda^harm||<=H/N`.          `(HOR9)`

The exponent is unchanged, and the two bounds become asymptotically equal.

## 4. Fixed and slowly growing replicas

Replicate the harmonic plane `k` times while retaining one common twist:

`A_(H,k)=(1/N)sum_lambda (Pi_lambda^harm)^(tensor k)`. `(HOR10)`

The full-orbit comparison still gives `||A_(H,k)||<=H/N`.  Testing on
`e_(x,x,x)^(tensor k)` gives

`H(1-alpha_H)^k/N <=||A_(H,k)||<=H/N`.                `(HOR11)`

For every fixed `k`, and more generally for `k=o(H)`,

`||A_(H,k)||=(1-o(1))H/N`.                            `(HOR12)`

Thus neither the canonical outlier removal nor a fixed/slowly growing
Strassen replica hierarchy supplies an additional orbit-dilution power.
The common aggregate-character wire remains load-bearing.

## 5. Consequence for the current frontier

`(HOR9)--(HOR12)` do not disprove `(HCS4)`.  They show that its missing
`q^(2/5)` four-cycle cancellation cannot be obtained by combining the
harmonic projector with the fusion-frame average and then tensorizing.
Any proof must use the entries of the Gauss--Hankel/Kloosterman kernel, or
an equivalent connected sheaf correlation; subspace incidence alone has
already spent its full price.

This also narrows the role of the arithmetic-geometry catalog.  Derived
fiber products, six operations and spectral-action idempotents can define
the harmonic/connected projector canonically, but the required saving must
come from the weighted Frobenius trace on that projected correspondence,
not from the projector's orbit geometry.

## 6. Verification

`verify_harmonic_shared_twist_orbit.py` checks `(HOR2)--(HOR5)`, constructs
the averaged projectors over sampled prime fields, verifies the exact
diagonal witness in `(HOR8)` and tests `(HOR11)` for shared replicas.

All statements in this note are finite-dimensional identities or bounds.
They do not prove `(HCS4)`, `(TSF6)` or the surviving Li--Liu hypothesis.
