# All-Scale Popoviciu Connector

## 1. Natural local scale

Let `2<=A<=B`, `a asymp A`, `b asymp B`, and `n>=2(A+B)`. Put

`rho=n/(AB)`.                                           `(1.1)`

The area matrix has entries `n/(ab)asymp rho` and is rank one. Its operator
norm is

`n ||(1/a)_(a asymp A)||_2 ||(1/b)_(b asymp B)||_2
 asymp rho sqrt(AB)`.                                  `(1.2)`

Thus the natural local mass scale is

`M_(n;A,B)=sqrt(AB) max(1,rho)`.                        `(1.3)`

The earlier normalization by `sqrt(AB)` is the special case `rho=O(1)`.

## 2. Hyperbolic and large-product ranges

If `rho<=C`, the combined DFI and extreme-aspect large-sieve connector gives

`||mathcal E_(n;A,B)||
 <<sqrt(AB) A^(-1/96+epsilon)`.                         `(2.1)`

Division by (1.3) proves the same relative contraction.

## 3. Intermediate small-product range

Suppose `1<=rho<=A^(1/38-delta)`. The explicit small-product extension gives

`||mathcal E_(n;A,B)||
 <<sqrt(AB) A^(-1/96+epsilon)rho^(19/48)`.              `(3.1)`

After division by the correct main scale `rho sqrt(AB)`, this is

`<<A^(-1/96+epsilon)rho^(-29/48)`.                     `(3.2)`

It is no larger than the hyperbolic connector bound.

## 4. Deep small-product range

Popoviciu's formula is a sum of two sawtooths, so

`|E_n(a,b)|<=1`.                                       `(4.1)`

The Hilbert--Schmidt bound therefore gives

`||mathcal E_(n;A,B)||<=sqrt(AB)`.                     `(4.2)`

If `rho>A^(1/38-delta)`, division by (1.3) gives

`||mathcal E||/M_(n;A,B)
 <=rho^(-1)
 <=A^(-1/38+delta)`.                                  `(4.3)`

For fixed sufficiently small `delta`, this is stronger than
`A^(-1/96+epsilon)`.

## 5. Uniform theorem

Combining Sections 2--4 proves, for every feasible dyadic coefficient box,

`||mathcal E_(n;A,B)||/M_(n;A,B)
 <<_epsilon A^(-1/96+epsilon)`.                        `(ASC)`

If `A+B>n`, the positive solution count vanishes and the area/boundary matrix
is explicit and separable. In the transition where only part of the dyadic
box satisfies `a+b<=n`, the feasibility set is a Ferrers mask; the
triangular-truncation argument from the truncated connector costs only
`O(log N)`. Therefore no coefficient-product or aspect-ratio region remains
without a full-matrix contraction.

The truncated connector inherits the same conclusion after each shifted
target is normalized by its own scale (1.3); finite inclusion--exclusion and
triangular truncation cost only polylogarithmic factors.

## 6. Consequence for the proof frontier

Once a full Popoviciu solution-count matrix is exposed at an active
coefficient scale

`A>=N^(1/(log log N)^2)`,                               `(6.1)`

(ASC) supplies

`exp(-c log N/(log log N)^2)`                           `(6.2)`

negative connector energy, enough to absorb all fixed polyloglogarithmic
trace entropy. The unresolved problem is no longer a numerical scale region.
It is purely structural: prove that each centered trace pattern exposes the
full or truncated connector, a CRT contraction, or nonzero determinant rank
before absolute values are taken.
