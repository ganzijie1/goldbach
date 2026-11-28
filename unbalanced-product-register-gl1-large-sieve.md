# GL(1) Large-Sieve Closure of the Unbalanced Product Register

## 1. The overlooked preliminary estimate

Keep the prime-conductor, unit/gcd-one, nonzero lift-frequency block from
`unbalanced-product-register-bettin-chandee.md`. Its grouped fraction sum is

`sum_(u~M,v~N,(u,v)=1) sum_(a~A) alpha_u beta_v nu_a`

`                    * e(vartheta a inverse(u)/v)`,          `(GLR1)`

with

`M=q^x`, `N=q^y`, `A=q^(2x-1)`, `vartheta=-q`, `x>=y`.       `(GLR2)`

The coefficient is the normalized product register

`nu_a=H^(-1) sum_(jk=a)c_jd_k`, `H=q^(x-1/2)`,               `(GLR3)`

and `||nu||_2<<log^(3/2)q`. A constant number of sign and dyadic
decompositions puts `(GLR1)` exactly in Pascadi's notation.

Before any automorphic amplification, Pascadi's Lemma 3.1 gives

`|S|^2 << N^o ||alpha||_2^2||beta||_2^2||nu||_2^2`

`          *(M+N) min(N+A/N,(N+A)/C)`                       `(GLR4)`

when `beta_v` is supported on `(v,vartheta)=1` and
`v/rad(v)>=C`. Taking `C=1` includes every positive integer, and the first
member of the minimum is available. For prime `q` and fixed `y<1`, the
dyadic interval `v~q^y` lies below `q` for all sufficiently large `q`, so
`(v,q)=1` automatically. Thus `(GLR4)` has no large-multiplier or
large-`B` loss.

## 2. Exact relative exponent

The coefficient-normalized trivial scale is `(AMN)^(1/2)`. Since `x>=y`,
the exponent of the square of `(GLR4)` relative to `AMN` is

`x+max(y,2x-1-y)-(3x+y-1)`.                               `(GLR5)`

Taking the square root gives

`E_GL1=1/2-x`,                 if `x-y<=1/2`,

`E_GL1=-y`,                    if `x-y>=1/2`,               `(GLR6)`

or equivalently

`E_GL1=-min(x-1/2,y)`.                                      `(GLR7)`

Consequently the local grouped block has a power saving whenever

`x>1/2` and `y>0`,                                                `(GLR-C)`

subject to the product-register derivation and `y<1` prime-unit condition.
No exceptional-spectrum estimate and no hypothesis on Dirichlet
`L`-functions is used.

On the natural extreme slice

`y=1/2`, `x=1/2+gamma`, `0<gamma<1/2`,                     `(GLR8)`

the relative bound is simply

`q^(-gamma+epsilon)`.                                      `(GLR9)`

This continues through and beyond the Bettin--Chandee endpoint
`gamma=1/12`. Near the balanced point the grouped Bettin--Chandee estimate
is quantitatively stronger until `gamma=1/52`; after that `(GLR9)` is
stronger. Their union has a fixed power saving on every fixed natural-slice
ray with `0<=gamma<1/2`, using Bettin--Chandee at `gamma=0`.

## 3. Exact nonunit descent

The coprimality restriction with the multiplier can also be removed without
returning to the spectral theorem. Partition by

`d=(v,vartheta)`, `v=d v'`, `vartheta=d vartheta'`.             `(GLR10)`

Then `(v',vartheta')=1`, and reduction of the original inverse gives the
exact phase identity

`e_v(vartheta a inverse(u))=e_(v')(vartheta' a inverse(u))`. `(GLR11)`

Apply `(GLR4)` with denominator length `N/d` on each divisor block.
The blocks partition the `beta`-norm, so Cauchy--Schwarz over `d|vartheta`
costs only `tau(vartheta)^(1/2)=(MN)^o(1)`. Write `d=q^delta`.
Relative to the original scale `(AMN)^(1/2)`, the block exponent is

`E_d=1/2[max(y-delta,2x-1-y+delta)-(2x-1)-y]`.       `(GLR12)`

The maximum over `0<=delta<=y` occurs at an endpoint and is

`max_d E_d=-min(x-1/2,y/2)`.                             `(GLR13)`

Thus the complete gcd-with-the-multiplier descent still has a power saving
for `x>1/2` and `y>0`. On the natural slice it saves
`q^(-min(gamma,1/4)+epsilon)`. This closes the elementary nonunit
fraction-sum layer, not the full imprimitive-character conductor assembly.

## 4. Why the short-amplifier spectral idea was unnecessary

If an automorphic amplifier is chosen with `30NL/M<1`, the positive dyadic
parameter `G` in Pascadi's off-diagonal supremum has no admissible block.
This does not justify deleting only the final spectral term: the earlier
pre-spectral estimate still contains `|vartheta|A^2`. The correct routing
is instead to stop at Lemma 3.1, where the whole sum is already controlled
by the elementary multiplicative large sieve as in `(GLR4)`.

This also changes the status of the proposed coefficient-sensitive second
spectral large sieve. In the completed spectral block its fixed Kuznetsov
argument is

`k=d0 |vartheta Delta1|`.                                  `(GLR14)`

Therefore an `A`-aspect second large sieve is not independent of the growing
prime `q=|vartheta|`; it must retain the same sparse large-prime spectral
geometry. It remains a possible theorem in other parameter regions, but it
is not needed for the local product-register block covered by `(GLR-C)`.

## 5. Scope

This is a local theorem for the smooth nonzero lift-frequency product
register, including its exact gcd-with-the-multiplier descent. It does not
prove the fixed-conductor `2/2` Ratios formula. The remaining obligations
are:

1. propagate the estimate through every primitive-conductor divisor layer
   and the other gcd variables created before the product register;
2. match imprimitive bad Euler factors and conductor weights exactly;
3. assemble the two functional-equation placements and all Type-I faces;
4. identify or annihilate every zero frequency with the exact centered
   direct/swapped Ratios model;
5. make the transition between the balanced and unbalanced decompositions
   uniform when `x-1/2` tends to zero with `q`.

The public Our Proof Goldbach page is useful as a bibliography and progress
ledger, but its displayed percentage is an editorial milestone estimate.
No item inspected there is used to justify `(GLR4)`; the analytic input is
Pascadi's published Lemma 3.1.

## 6. Source and verification

- A. Pascadi, *Sums of Kloosterman fractions and applications*, Lemma 3.1
  and the setup preceding it, arXiv:2611.34917v1:
  `https://arxiv.org/abs/2611.34917`.
- Our Proof Goldbach project: `https://our-proof.com/goldbach`.

`verify_unbalanced_product_register_gl1.py` checks the exact exponent
identity, both branches of `(GLR6)`, the nonunit divisor optimization, the
natural-slice saving, the overlap with the previous Bettin--Chandee estimate,
finite product-fiber energy and the prime-unit dyadic cutoff. It verifies the
local exponent ledger, not the global Ratios assembly.
