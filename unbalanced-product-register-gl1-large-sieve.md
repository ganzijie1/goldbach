# GL(1) Large-Sieve Baseline for the Unbalanced Product Register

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

## 2. Exact local operator exponent

The coefficient-normalized trivial scale is `(AMN)^(1/2)`. Since `x>=y`,
the exponent of the square of `(GLR4)` relative to `AMN` is

`x+max(y,2x-1-y)-(3x+y-1)`.                               `(GLR5)`

Taking the square root gives

`E_GL1=1/2-x`,                 if `x-y<=1/2`,

`E_GL1=-y`,                    if `x-y>=1/2`,               `(GLR6)`

or equivalently

`E_GL1=-min(x-1/2,y)`.                                      `(GLR7)`

Consequently the local grouped trilinear form improves on its
coefficient-normalized Cauchy scale whenever

`x>1/2` and `y>0`,                                                `(GLR-C)`

subject to the product-register derivation and `y<1` prime-unit condition.
No exceptional-spectrum estimate and no hypothesis on Dirichlet
`L`-functions is used.  This is only a local operator gain; it is not yet
a power saving relative to the full Ratios family scale.

On the natural extreme slice

`y=1/2`, `x=1/2+gamma`, `0<gamma<1/2`,                     `(GLR8)`

the local Cauchy-relative bound is

`q^(-gamma+epsilon)`.                                      `(GLR9)`

It exists beyond the Bettin--Chandee endpoint, but the complete
normalization below shows that it exactly removes only the first flat
large-sieve loss.

## 3. Full Ratios normalization: the missing second `H`

For the symmetric long reciprocal block put

`P=q^(1/2)`, `X=q^rho`, `H=X/P`, `M=N=X`, `A=H^2`.       `(GLR10)`

The reciprocal coefficient norms contribute `X^(-2eta)`, while the
normalized product coefficient has polylogarithmic norm.  Since
`A/N=X/q<=X`, equation `(GLR4)` gives only

`K_GL1 << X^(1-2eta+epsilon)`.                            `(GLR11)`

Restoring the two smooth critical-line weights contributes `P^(-1)` and
prime-character orthogonality contributes `q`.  The full block is therefore

`q P^(-1) K_GL1`
` << q^(1/2+rho(1-2eta)+epsilon)`.                       `(GLR12)`

At `eta=0` this is `qH`, whereas a power-saving Ratios remainder must
be `O(q^(1-omega))`.  The local estimate saves one factor `H` from the
trilinear Cauchy scale `HX`, but the Ratios target requires a second gain

`X -> P q^(-omega)`, namely `H q^omega`.                   `(GLR-T)`

After the later contour cost `q^(2eta)`, the exponent above the family
scale is

`rho-1/2+2eta(1-rho)>0`                              `(GLR13)`

for `1/2<rho<1` and `eta>=0`.  Thus ordinary GL(1) large sieve does
not prove a fixed-conductor `2/2` Ratios power saving.  It reproduces the
flat baseline in `rectangular-mobius-kloosterman-relative-trace.md`.

## 4. Exact nonunit descent

The coprimality restriction with the multiplier can also be removed without
returning to the spectral theorem. Partition by

`d=(v,vartheta)`, `v=d v'`, `vartheta=d vartheta'`.             `(GLR14)`

Then `(v',vartheta')=1`, and reduction of the original inverse gives the
exact phase identity

`e_v(vartheta a inverse(u))=e_(v')(vartheta' a inverse(u))`. `(GLR15)`

Apply `(GLR4)` with denominator length `N/d` on each divisor block.
The blocks partition the `beta`-norm, so Cauchy--Schwarz over `d|vartheta`
costs only `tau(vartheta)^(1/2)=(MN)^o(1)`. Write `d=q^delta`.
Relative to the original scale `(AMN)^(1/2)`, the block exponent is

`E_d=1/2[max(y-delta,2x-1-y+delta)-(2x-1)-y]`.       `(GLR16)`

The maximum over `0<=delta<=y` occurs at an endpoint and is

`max_d E_d=-min(x-1/2,y/2)`.                             `(GLR17)`

Thus the gcd descent retains a local Cauchy-relative improvement for
`x>1/2` and `y>0`. On the natural slice that local factor is
`q^(-min(gamma,1/4)+epsilon)`. It removes the coprimality restriction
inside the flat baseline, but it neither supplies the missing second `H` in
`(GLR-T)` nor proves the imprimitive-character conductor assembly.

## 5. Why the short-amplifier spectral idea does not close the gap

If an automorphic amplifier is chosen with `30NL/M<1`, the positive dyadic
parameter `G` in Pascadi's off-diagonal supremum has no admissible block.
This does not justify deleting only the final spectral term: the earlier
pre-spectral estimate still contains `|vartheta|A^2`. The correct routing
is instead to stop at Lemma 3.1, where the whole sum is already controlled
by the elementary multiplicative large sieve as in `(GLR4)`.

This also changes the status of the proposed coefficient-sensitive second
spectral large sieve. In the completed spectral block its fixed Kuznetsov
argument is

`k=d0 |vartheta Delta1|`.                                  `(GLR18)`

Therefore an `A`-aspect second large sieve is not independent of the growing
prime `q=|vartheta|`; it must retain the same sparse large-prime spectral
geometry. Since the GL(1) baseline does not meet `(GLR-T)`, such a
coefficient-sensitive estimate remains potentially relevant, but only if its
gain survives the full Ratios normalization.

## 6. Scope

This audit proves a local GL(1) baseline and its exact multiplier-gcd descent.
It disproves the claim that the local Cauchy-relative factor alone closes the
fixed-conductor `2/2` Ratios block. The remaining obligations are:

1. gain the second factor `H q^omega` in `(GLR-T)` using the simultaneous
   Mobius or linked-ratio structure discarded by the arbitrary-coefficient
   large sieve;
2. retain direct and swapped main-term subtraction before absolute values;
3. propagate that gain through primitive-conductor and remaining gcd layers;
4. control reciprocal tails and the logarithmic-height shift box uniformly.

The public Our Proof Goldbach page is useful as a bibliography and progress
ledger, but its displayed percentage is an editorial milestone estimate.
No item inspected there is used to justify `(GLR4)`; the analytic input is
Pascadi's published Lemma 3.1.

## 7. Source and verification

- A. Pascadi, *Sums of Kloosterman fractions and applications*, Lemma 3.1
  and the setup preceding it, arXiv:2611.34917v1:
  `https://arxiv.org/abs/2611.34917`.
- Our Proof Goldbach project: `https://our-proof.com/goldbach`.

`verify_unbalanced_product_register_gl1.py` checks the exact exponent
identity, both branches of `(GLR6)`, the nonunit divisor optimization, the
natural-slice local gain, the complete symmetric Ratios normalization, the
remaining second-`H` deficit, finite product-fiber energy and the prime-unit
dyadic cutoff. It verifies the no-go ledger, not a Ratios power saving.
