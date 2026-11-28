# `W_6` Four-Pullback Monodromy

## 1. Coordinate projections on the two open strata

On the twelve-label stratum write the four disjoint three-blocks as
`A,B,C,D`.  The four signed edges are pulled back from `G_m^6` along

`pi_1=A union B`, `pi_2=B union C`,

`pi_3=C union D`, `pi_4=D union A`.                   `(WPM1)`

On the eleven-label stratum, one coordinate of `A` and `C` is identified;
the same four formulas hold on that diagonal base.  In both cases the four
six-coordinate supports are pairwise distinct, and every ordered pair of
supports has a coordinate that belongs to the first but not the second.

Let `F_i=pi_i^*W_6`, with duals inserted according to the Hermitian cycle.
Each coordinate projection has a section, so the geometric monodromy image
of `F_i` is the same as that of `W_6`.

## 2. Pairwise twist independence

Ebadi proves that `W_6` is geometrically irreducible and primitive, is not
geometrically self-dual up to a rank-one twist in odd characteristic, and
has connected geometric monodromy `SL_44`.  The companion coordinate-line
result gives nontrivial unipotent local monodromy at the origin in every
coordinate.

Fix `i!=j` and choose a coordinate contained in `supp(pi_i)` but not in
`supp(pi_j)`.  Along its boundary inertia, `F_i` has a nontrivial unipotent
Jordan part, while `F_j` is constant.  A rank-one twist changes only a
scalar character and cannot turn a nontrivial unipotent Jordan block into
the identity.  Hence

`F_i not_isomorphic F_j tensor L`,

`F_i not_isomorphic F_j^vee tensor L`                 `(WPM2)`

for every rank-one lisse `L`.  The argument survives the one-coordinate
identification in the eleven-label stratum because every pair of the four
supports still has a private coordinate.

## 3. Product monodromy and absence of constants

The robust Goursat--Kolchin--Ribet criterion applied to `(WPM2)` gives

`G_geom^0(direct_sum_i F_i)=SL_44^4`.                 `(WPM3)`

In the four-cycle tensor, each `SL_44` factor acts through one standard or
dual standard representation and trivially on the other three legs.
Neither standard representation has invariant vectors.  Therefore

`(F_1 tensor F_2^vee tensor F_3 tensor F_4^vee)`
`        ^(SL_44^4)=0`.                               `(WPM4)`

Thus neither the twelve-label generic pullback nor the eleven-label
codimension-one pullback has a geometrically constant top-weight summand.
Deligne's theorem consequently gives square-root cancellation for the
corresponding **complete** sums over the full base, after the usual bounded
boundary terms are separated.

## 4. Why this still does not prove the short-box estimate

After the local normalization, four top-weight edge traces carry the
factor `q^(-10)`.  A complete `d`-dimensional sum supplied by `(WPM4)` is
of size

`O(q^(d-1/2)q^(-10))`,                                `(WPM5)`

namely `q^(3/2)` for `d=12` and `q^(1/2)` for `d=11`.  The target short
boxes contain only `H^d=q^(d/5)` points and ask for absolute size `q^(-8)`.
Coordinatewise completion would pay for all `d` short cutoffs and loses far
more than the required saving.  Hence complete purity is the geometric
input to a future large sieve, not the large sieve itself.

The load-bearing theorem is now purely analytic: a multivariable
arbitrary-`ell^2` restriction estimate for the four independent `W_6`
pullbacks on boxes of side `q^(1/5)`.  The existing FKMS theorem treats a
one-dimensional trace kernel after a special bilinear monomial
parameterization and does not state this result.

## 5. Verification and sources

`verify_w6_four_pullback_monodromy.py` checks the support incidence on both
strata, the private-coordinate criterion for every pair, the product-group
invariant logic and all complete/short exponent comparisons.

Primary inputs:

- H. Ebadi, arXiv:2610.04099v2, Theorem C and Corollary D;
- the coordinate-line unipotence theorem cited there from the companion
  arXiv:2610.03081;
- E. Fouvry, E. Kowalski, P. Michel and W. Sawin,
  arXiv:2511.09459v4, robust Goursat--Kolchin--Ribet criterion.

The monodromy conclusion does not prove the short-box theorem, `(DTE4)` or
the surviving Li--Liu hypothesis.
