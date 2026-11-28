# Exact Mellin Retention and an Unbalanced Ratios Strip

## 1. Retain the reciprocity phase exactly

Pascadi's equation (3.13) contains the factor

`F=e(-vartheta d a_1/(g g_2 u_1 u_2 ell_2)).`        `(EMR1)`

The published proof replaces `F` by `1` and pays the first-order error
`|vartheta|A^2` in Theorem 4.7.  The theorem already reduces to the range

`B=|vartheta|A/(MN)<=1`.                             `(EMR2)`

On each signed dyadic block, normalize all seven positive variables by
their block lengths.  With compactly supported smooth cutoffs inserted,
`F` becomes a smooth function on a fixed compact subset of
`(0,infinity)^7`.  Every derivative of fixed order is bounded uniformly
for `0<=B<=1`.

The seven-variable Mellin transform therefore satisfies, for every fixed
`R`,

`|Fhat(t_1,...,t_7)|<<_R prod_i(1+|t_i|)^(-R)`,     `(EMR3)`

uniformly in `B`.  Mellin inversion writes `(EMR1)` exactly as an absolutely
convergent integral of the separable factors

`d^(it_1)a_1^(it_2)g^(it_3)g_2^(it_4)`

` *u_1^(it_5)u_2^(it_6)ell_2^(it_7)`.               `(EMR4)`

Each twist has modulus one.  It is absorbed into the arbitrary sequences
and smooth dyadic weights in Propositions 3.4, 3.5, 3.7 and 4.6.  Theorem
4.1 explicitly allows arbitrary complex level-dependent weights
`w_(q,t)`; multiplication by the bounded Mellin factors preserves both
`||w||_1` and its collision majorant `W`.  The integral of `(EMR3)` is
finite, so all subsequent displayed estimates are unchanged up to their
implicit constants.

Consequently the proof of Theorem 4.7 remains valid with the term

`|vartheta|A^2`                                      `(EMR5)`

deleted.  This is a proposition-level refinement of the paper's proof, not
a theorem stated verbatim in the source.  It replaces the finite-order
Taylor repair in `pascadi-phase-retention-refinement.md` and remains valid
at the saturated endpoint `B=1`.

## 2. Full lift--frequency reduction

Take a prime conductor `q`, smooth numerator lengths

`P=q^(1/2)`,

and symmetric reciprocal lengths

`X=q^rho`, `1/2<=rho<1`.

Write the determinant lift as

`m z-n l=kq`                                         `(EMR6)`

and put `d=(l,z)`, `l=du`, `z=dv`.  Since `d<q`, the equation forces
`d|k`; write `k=dr`.  Poisson summation in `n` gives

`e(-j r q bar(u)/v)`                                 `(EMR7)`

with

`u,v asymp X/d`, `j,r<<H/d`, `H=X/P`.               `(EMR8)`

The transformed smooth kernel is jointly smooth in the normalized
variables.  A further compactly supported Mellin decomposition separates
`j,r,u,v`.  Grouping `a=jr` then gives a sequence of length

`A_d=(H/d)^2`.                                       `(EMR9)`

Poisson summation supplies size `d/H` per `j`.  The standard divisor-square
bound yields

`||nu^(d)||_2^2<<(d/H)^2 sum_(a<<A_d)tau(a)^2`

`                 <<(log q)^3`.                     `(EMR10)`

The two reciprocal coefficient norms contribute

`<<d^(-1)X^(-2eta)`.                                 `(EMR11)`

Thus the `d`-sum is logarithmic.  Moreover, increasing `d` shortens every
spectral variable and improves the final power, so the worst block is
`d=1`.

## 3. Exact exponent calculation

For `d=1`, insert into the refined Theorem 4.7

`M=N=q^rho`, `A=q^(2rho-1)`, `|vartheta|=q`,

and use the unconditional spectral exponent `theta=7/64`.  After removing
`(EMR5)`, the two potentially largest squared-bound terms are

`F_a(rho)=(277rho-64)/79`,

`F_c(rho)=(277rho-69)/74`.                           `(EMR12)`

They cross at

`rho_0=143/277`,                                     `(EMR13)`

where both equal one.  On `1/2<=rho<rho_0`, `F_a` is the largest of every
term in Theorem 4.7.

The two smooth critical-line weights contribute `q^(-1/2)`, the reciprocal
norms contribute `q^(-2rho eta)`, and primitive prime-character
orthogonality contributes `q`.  Taking the square root of the theorem's
squared bound therefore gives the complete nonzero-frequency estimate

`O(q^((15+277rho)/158-2rho eta+epsilon)).`           `(EMR14)`

At `rho=1/2`, the exponent before the reciprocal displacement is
`307/316`, a saving `9/316`.  It remains below one exactly for
`rho<143/277`.

If the later contour displacement costs `q^(2eta)`, `(EMR14)` remains
power-saving in the range

`rho<(143-316eta)/(277-316eta).`                     `(EMR15)`

This interval is nonempty whenever `eta<9/316`, including every
`eta<1/40` used by the balanced-block bridge.

## 4. What remains outside the strip

The local theorem `(EMR14)` controls all nonzero determinant lifts and all
nonzero Poisson frequencies in the symmetric prime-conductor dyadic block.
It does not by itself prove the fixed-conductor `2/2` Ratios asymptotic:

1. the Poisson zero frequencies must be matched exactly to the diagonal and
   swapped Ratios Euler products;
2. asymmetric reciprocal lengths and blocks with
   `rho>=143/277` remain outside the power-saving polytope;
3. composite primitive conductors require divisor-layer descent and bad
   Euler-factor matching;
4. both numerator placements used in parity inversion must be assembled
   uniformly over the logarithmic-height shift box.

The next analytic target is no longer the balanced square.  It is the
adjacent long-reciprocal region beginning at `rho=143/277`, together with
the signed zero-frequency/main-term identity.

No full Ratios asymptotic or projected Li--Liu hypothesis is claimed.

## 5. Primary source and verification

- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917v1, equations (3.13)--(3.16), Theorem 4.1,
  Propositions 3.3--3.8 and 4.6, and Theorem 4.7,
  `https://arxiv.org/abs/2611.34917`.

`verify_pascadi_exact_mellin_unbalanced_strip.py` checks the exact support
and phase reduction, grouped product energy, all sixteen spectral exponent
terms, the dominant-branch crossing, divisor-scale monotonicity and the
Mellin-adjusted boundary.
