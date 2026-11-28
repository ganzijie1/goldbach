# Radial `W_6` Generic Product Monodromy

## 1. The four-edge family over the label base

On the twelve-label open stratum let `A,B,C,D` be four disjoint ordered
triples and put

`a_1=A union B`, `a_2=B union C`,
`a_3=C union D`, `a_4=D union A`.                     `(RGP1)`

Let `B_12` be this open label space and let `X=G_m,x times B_12`.  Define

`f_i:X->G_m^6`, `f_i(x,A,B,C,D)=x a_i`,
`F_i=f_i^*W_6`.                                       `(RGP2)`

Duals are inserted on the second and fourth factors in the Schatten cycle.
The eleven-label stratum is obtained by identifying one coordinate of
`A` and `C`; the same construction applies there.

## 2. Global monodromy on `X` is the full product

Each `f_i` has a section after fixing `x=1` and the six unused label
coordinates, so `F_i` has the same connected geometric monodromy
`SL_44` as `W_6`.

For every `i!=j`, one label coordinate occurs in `a_i` but not in `a_j`.
Along its coordinate boundary, `F_i` has the nontrivial unipotent inertia
of `W_6`, whereas `F_j` is constant.  Therefore

`F_i not_isomorphic F_j tensor L`,
`F_i not_isomorphic F_j^vee tensor L`                 `(RGP3)`

for every rank-one lisse `L`.  The private-coordinate argument remains
valid after the one-coordinate identification on the eleven-label stratum.
The robust Goursat--Kolchin--Ribet criterion consequently gives

`G_geom^0(direct_sum_i F_i)=SL_44^4`.                 `(RGP4)`

This is the radial-family version of the already proved four-pullback
monodromy on the label base; adding the common parameter `x` does not erase
the private label coordinates.

## 3. The geometric generic radial fibre also has product monodromy

Let `K=overline(F_q(B_12))` and restrict `(RGP2)` to the geometric generic
fibre `G_m/K` of the projection `X->B_12`.  Write `H` for the connected
geometric monodromy of the direct sum on this curve.

Ebadi's normality lemma for a geometric generic fibre makes `H` a connected
normal subgroup of the global group `(RGP4)`.  Each direction `a_i` is a
geometric generic six-variable direction over its corresponding rational
function field.  Ebadi's Theorem 15.6 therefore makes every projection

`pr_i(H)=SL_44`.                                       `(RGP5)`

A connected normal subgroup of a product of simple connected groups is a
product of a subset of the factors.  Since every projection in `(RGP5)` is
nontrivial, all four factors occur:

`H=SL_44^4`.                                          `(GP4)`

The same proof applies on the eleven-label generic fibre.  Hence the
four-ray tensor has no geometrically constant summand at the geometric
generic label point, and Deligne gives `q^(-1/2)` normalized cancellation
in the radial variable on every specialization retaining `(GP4)`.

## 4. What generic product monodromy does not supply

Let `Z_const` be the specialization locus in the label base where

`F_1 tensor F_2^vee tensor F_3 tensor F_4^vee`        `(RGP6)`

acquires a geometrically constant subquotient on the radial curve.
Equation `(GP4)` proves only that `Z_const` is a proper constructible locus,
so every irreducible component has codimension at least one.  A divisor
would contain `O(H^11)` points of `I^12`; with the unsaved edge scale
`q^(-10)` this is `q^(-39/5)`, still above the target `q^(-8)`.

The fourth-average route needs the sharper specialization statement

`codim_(B_12) Z_const>=2`,                             `(USS2)`

with uniformly bounded defining complexity.  Then a Cartesian interval
box contains `O(H^(10+epsilon))` bad points, while the good points receive
the `q^(-1/2)` radial saving.  On the eleven-label stratum, codimension one
already gives `O(H^10)` and is sufficient.

## 5. Isomorphism mechanisms already have codimension two

The full rank-44 additive-exponent multiset gives the twist-invariant
second cumulant

`Q(a)=25(sum_i a_i)^2-22sum_i a_i^2`.                `(RGP7)`

If the four sheaves in `(RGP6)` split into two isomorphic standard/dual
pairs, each pair has equal `Q`.  The three possible matchings give two
quadratic equations whose common zero sets contain only `O(H^10)` points
in `I^12`.

The third full cumulant proves more: a direct isomorphism between the two
opposite ray tensor products also has codimension at least two.  Both
calculations are in `radial-w6-cumulant-divisor-exclusion.md`.  Thus
`(USS2)` is proved for ordinary pairings and for the general tensor-product
isomorphism mechanism.  The only remaining possibility is a **non-pairing
divisorial monodromy drop** on which the opposite tensor products become
reducible and acquire a common proper constituent.

Equivalently, define

`(NPD1):` no irreducible divisor of `B_12` is contained in `Z_const`
outside the three paired loci.                         `(RGP8)`

Then

`(GP4)+(NPD1)=>(USS2)=>(RRC4)=>(AN4)`.                `(RGP9)`

Define `(ODI1)` to be geometric irreducibility of both opposite tensor
products at the generic point of every non-pairing divisor.  Schur's lemma
and the cumulant calculation give

`(ODI1)=>(NPD1)`.                                     `(RGP9a)`

The uniform-ray argument in `radial-w6-uniform-ray-irreducibility.md` now
proves `(ODI1)`.  For pairwise distinct direction coordinates, the source
tensor of six scaled `Kl_2` sheaves is irreducible by the strictly generous
criterion.  Its simple middle extension remains simple under Laumon's
Fourier equivalence, and its nonpunctual transform is exactly the top-weight
ray `Delta_a^*W_6`.  Pairwise standard/dual identifications of two rays have
codimension at least two by the full second and third cumulants.  On any
divisor at least one opposite direction projection is dominant, so the
generic-ray `SL_44` theorem and Goursat--Kolchin--Ribet make the opposite
tensor product irreducible.  Consequently `(NPD1)` and `(USS2)` are proved.

This is strictly more precise than asking for uniform large monodromy on
every ray: special symplectic or smaller groups are allowed as long as
their fourfold cycle does not acquire a non-pairing constant on a divisor.

## 6. The remaining specialization problem

Theorem 15.6 of arXiv:2611.16254 proves `(GP4)` after the normality argument,
while Remark 15.9 correctly says that this theorem alone does not give
uniform specialization.  The separate middle-Fourier argument supplies the
needed uniform **irreducibility**, without claiming uniform full `SL_44`
monodromy.  This distinction permits special symplectic directions and is
exactly what the divisor argument needs.

The unresolved specialization problem begins at replica order `k>=3`:
one needs `(USS_k)` and the additional short-box saving `(RSB_k)`, not a
reopening of the four-ray condition `(USS2)`.

## 7. Verification boundary

`verify_radial_w6_generic_product.py` checks:

1. private-coordinate separation for every pair of four edge supports on
   both open strata;
2. the normal-subgroup projection logic for `SL_44^4`;
3. the codimension/exponent threshold distinguishing divisors from
   codimension-two loci;
4. the exact implication ledger `(RGP9)`.

The verifier checks finite incidence and exponent logic.  The source-theorem
proof of `(ODI1)--(AN4)` is audited separately by
`verify_radial_w6_uniform_ray.py`.  Neither verifier proves `(USS_k)` or
`(RSB_k)` for `k>=3`, `(TSF6)` or slow Hypothesis S.
