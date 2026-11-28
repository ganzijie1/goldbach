# Phase Retention in Pascadi's Kloosterman-Fraction Argument

## 1. The apparent long-reciprocal obstruction

For one fixed nonzero lift in an unbalanced determinant block, the two
reciprocal variables have a common length `X=q^rho`, while the two smooth
numerator variables retain length `q^(1/2)`.  The nonzero Poisson frequency
has natural length

`A=q^(rho-1/2)`,

and the Kloosterman-fraction multiplier is `vartheta=q`.  Thus Pascadi's
general trilinear theorem is evaluated at

`M=N=X=q^rho`, `A=q^(rho-1/2)`, `|vartheta|=q`.       `(PRR1)`

Theorem 4.7 contains the squared-bound term

`|vartheta| A^2`.                                    `(PRR2)`

With the Poisson norm `||nu||_2asympA^(-1/2)`, the two reciprocal critical-
line norms, the two smooth factors and the character-family factor
included, `(PRR2)` leads formally to

`q^(3/4+rho/2-2rho eta).`                            `(PRR3)`

At `eta=0`, this is already at the target scale when `rho=1/2` and exceeds
it for every `rho>1/2`.  The source proof shows that `(PRR2)` is not an
exceptional-spectrum term.

## 2. Exact source of the term

In Pascadi's equation (3.13), after switching to the complementary divisor,
additive reciprocity leaves the extra phase

`e(-vartheta d a_1/(g g_2 u_1 u_2 ell_2)).`          `(PRR4)`

Equation (3.14) gives, on every dyadic block,

`|vartheta d a_1/(g g_2 u_1 u_2 ell_2)|`

` <<B:=|vartheta|A/(MN).`                            `(PRR5)`

The published proof replaces `(PRR4)` by `1`.  Equations (3.15)--(3.16)
bound the resulting first-order error by `O(B)` after absolute values.
After restoring the outer factor `MNA`, this is exactly

`MNA B=|vartheta|A^2`.                               `(PRR6)`

So the term that blocks `(PRR1)` is a first-order phase-truncation loss,
not an unavoidable diagonal in the Kuznetsov spectrum.

## 3. High-order phase retention

For any fixed integer `J>=1`, expand `(PRR4)` before equation (3.15):

`e(-x)=sum_(0<=j<J)(-2pi i x)^j/j!+R_J(x)`,

`|R_J(x)|<<_J |x|^J`.                               `(PRR7)`

Every Taylor monomial is completely separable:

`x^j=vartheta^j d^j a_1^j g^(-j)g_2^(-j)`

`    *u_1^(-j)u_2^(-j)ell_2^(-j).`                  `(PRR8)`

After division by the corresponding dyadic scales, all seven new factors
are bounded.  They can be absorbed into the existing coefficient and
smooth-weight slots in Propositions 3.4, 3.5, 3.7 and 4.6.  Those steps use
absolute values, Cauchy--Schwarz, Mellin separation and large-sieve norms;
bounded separable multipliers preserve every displayed norm.  The
level-dependent exceptional-spectrum large sieve also permits the resulting
bounded level weights.  Summing the fixed `J` Taylor terms costs only a
constant depending on `J`.

The remainder in Proposition 3.3 is therefore sharpened from first order
to `B^J`, and Theorem 4.7 may replace `(PRR2)` by

`MNA (|vartheta|A/(MN))^J`                           `(PRR9)`

for each fixed `J`, with the other displayed terms unchanged.  This is a
proof-level refinement of the small-phase truncation; it does not improve
the automorphic large sieve itself.

For `(PRR1)`,

`B=q^(1/2-rho).`                                     `(PRR10)`

Hence for every fixed `rho>1/2`, choosing fixed `J` large enough makes
`(PRR9)` smaller than any prescribed fixed-power target.

## 4. The remaining spectral terms and the exact new strip

Removing `(PRR2)` does not make the rest of Theorem 4.7 free.  Substitute
`(PRR1)` and the unconditional exceptional-eigenvalue exponent
`theta=7/64` into its four `(K,b)` pairs.  After the Poisson, critical-line
and family normalizations, the two largest candidate exponents are

`E_a(rho)=(181+252rho)/316`,

`E_c(rho)=(161+252rho)/296`.                         `(PRR11)`

They cross at `rho=15/28`, where both equal `1`.  All other terms are no
larger on `1/2<=rho<=15/28`.  Therefore the phase-retained spectral
estimate has a fixed saving precisely on the formal symmetric strip

`1/2<rho<15/28`.                                     `(PRR12)`

The reciprocal weights contribute `q^(-2rho eta)` and the later Mellin
displacement may cost `q^(2eta)`.  Since `E_a` is the largest branch before
the crossing, the post-Mellin inequality is

`E_a(rho)+2eta(1-rho)<1`,

or equivalently

`rho<(135-632eta)/(252-632eta).`                     `(PRR13)`

This interval is nonempty for `eta<9/316`; in particular it is nonempty
through the balanced-block condition `eta<1/40`.

## 5. Fixed-lift scope and the second long parameter

Equations `(PRR7)--(PRR9)` repair a real loss in the published
Kloosterman-fraction proof.  Equations `(PRR11)--(PRR13)` are the resulting
exact exponent polytope for the symmetric reciprocal lengths.

There are two interfaces before `(PRR12)` can contribute to the full `2/2`
Ratios block.  First, the unbalanced determinant Poisson transform has a
smooth kernel depending jointly on the two reciprocal variables and the
frequency.  It must be decomposed by partial summation/Mellin inversion
into the coefficient format of Theorem 4.7 without losing the saving.

More decisively, the full congruence contains determinant lifts

`m z-n l=kq`

with `k` itself ranging to `H=q^(rho-1/2)`.  Section 1 fixed `k` while the
Poisson frequency ranged to `H`.  On the top layer `j,k asymp H`, the
Kloosterman numerator is `jkq`, not merely `jq`.  Grouping `a=jk` gives
length `H^2` and

`q H^2/X^2=1`.

Thus the small phase `(PRR10)` is available only for fixed or sufficiently
short lift layers.  It does not remove the top lift-frequency layer of the
full unbalanced Ratios block.  The exact saturation is audited separately
in `pascadi-lift-frequency-saturation.md`.

Thus the certified advance is:

1. for a fixed small lift, the `|vartheta|A^2` obstruction is removable by
   an explicit high-order, separable phase expansion;
2. the remaining fixed-lift automorphic spectrum can at most cover the new
   strip ending at `15/28` by this direct route;
3. the full top lift-frequency layer already saturates the phase before
   that fixed-lift strip can be assembled;
4. a two-parameter large sieve, linked-coefficient cancellation, or a
   different relative trace formula is still needed.

No full Ratios asymptotic or Li--Liu spectral hypothesis is claimed here.

## 6. Primary source and verification

- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917v1, equations (3.13)--(3.16), Propositions 3.3--3.8,
  Proposition 4.6 and Theorem 4.7,
  `https://arxiv.org/abs/2611.34917`.

`verify_pascadi_phase_retention_refinement.py` checks the Taylor remainder,
the exact separability in `(PRR8)`, the four `(K,b)` exponent families, the
dominant branches, the `15/28` crossing and the Mellin-adjusted boundary.
