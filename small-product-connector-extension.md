# Small-Product Extension of the Uniform Connector

## 1. Distance below the hyperbola

Let `2<=A<=B`, `n>=2(A+B)`, and put

`R=B/A`, `rho=max(1,n/(AB))`.                           `(1.1)`

The preceding uniform connector treated `rho=O(1)`. The same proofs retain
explicit dependence on `rho`.

## 2. DFI dependence

The general DFI mode bound contains

`(|h|n+AB)^(3/8)
 <<(h rho AB)^(3/8)`.                                  `(2.1)`

Repeating the Vaaler optimization therefore gives the normalized estimate

`D(A,R,rho)
 <<A^(-1/66)R^(5/66+epsilon)rho^(3/11)`.               `(2.2)`

The exponent `3/11` appears because the factor `rho^(3/8)` in the nonzero
mode is raised to `8/11` when balancing against the zero mode.

## 3. Large-sieve dependence

In the reciprocal sawtooth, the smooth weight is

`w_h(a,b)=e(h(n/a-1)/b)`.                              `(3.1)`

Its Hardy--Krause variation is `O((h rho)^2)`. The optimized large-sieve
bound becomes

`L(A,R,rho)
 <<R^(-1/6+epsilon)rho^(2/3)`, if `1<=R<=A`,           `(3.2)`

and

`L(A,R,rho)
 <<A^(-1/6+epsilon)rho^(2/3)`, if `R>=A`.              `(3.3)`

## 4. Uniform optimization in the aspect ratio

For `R<=A`, equating (2.2) and (3.2) gives

`R=A^(1/16)rho^(13/8)`.                                `(4.1)`

At this crossover both estimates equal

`A^(-1/96+epsilon)rho^(19/48)`.                        `(4.2)`

For `R` on either side, the smaller of the two estimates is no larger. When
`R>=A`, (3.3) is also bounded by (4.2) throughout the saving range below.
Consequently

`||(AB)^(-1/2)mathcal E_(n;A,B)||
 <<_epsilon A^(-1/96+epsilon)rho^(19/48)`.             `(SPC)`

The same bound holds for the rectangular cofactor truncations in
`truncated-popoviciu-connector.md`, with polylogarithmic loss absorbed into
`epsilon`.

## 5. Remaining small-product region

Fix `delta>0`. If

`rho<=A^(1/38-delta)`,                                 `(5.1)`

then (4.2) is

`<<A^(-19delta/48+epsilon)`.                           `(5.2)`

Indeed, `(19/48)(1/38)=1/96`. Thus arbitrary-coefficient connector
cancellation holds not only for `AB>=c n`, but throughout

`AB>=n/A^(1/38-delta)`.                                `(5.3)`

After the active-multiplier cutoff `A>=N^(1/(log log N)^2)`, this power of
`A` absorbs every fixed polyloglogarithmic trace entropy. The unhandled
small-product class is narrowed to

`n/(AB)>A^(1/38-o(1))`.                                `(5.4)`

This note does not estimate that deeper small-product region; there the
solution count has many points per coefficient pair and a global
main-term/CRT assembly is still required.
