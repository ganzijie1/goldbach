# Uniform Irreducibility of Distinct `W_6` Rays

## 1. Statement

Let `k` be an algebraically closed field of characteristic `p>47`, let
`a=(a_1,...,a_6)` have nonzero pairwise distinct coordinates, and let

`V_a=Delta_a^* W_6` on `G_m,x`, `Delta_a(x)=x a`.       `(URI1)`

Then

`V_a is geometrically irreducible`.                    `(SRI1)`

The assertion remains valid when the `a_i` lie in any algebraically closed
extension field.  In particular it applies at the generic point of every
direction divisor contained in the distinct-coordinate stratum.

This is an irreducibility statement, not a claim that every specialized ray
has connected monodromy `SL_44`.  Symmetric directions may have a smaller
classical monodromy group, as noted by Ebadi, without contradicting `(SRI1)`.

## 2. The source tensor is irreducible

On `G_m,y` put

`K_a=tensor_(i=1)^6 [times a_i]^* Kl_2`.               `(URI2)`

The rank-two Kloosterman sheaf has geometric monodromy `Sp_2=SL_2`, is
self-dual, and has trivial projective automorphism group.  Fouvry--Kowalski--
Michel, *A study in sums of products*, Section 2 and Section 3.2, prove that
for distinct scalars the family

`([times a_i]^* Kl_2)_(1<=i<=6)`

is strictly `G_m`-generous.  Equivalently, the connected monodromy of their
direct sum is the product `SL_2^6`.  The representation

`Std_2 boxtimes ... boxtimes Std_2`

of this product is irreducible.  Hence `K_a` is geometrically irreducible.
This argument is geometric and survives extension of the ground field.

## 3. Middle Fourier transform gives the top-weight ray

Let `j:G_m,y -> A^1_y` and define the middle-extension perverse sheaf

`P_a=j_!* K_a[1]`.                                    `(URI3)`

Because `K_a` is irreducible, `P_a` is simple.  Laumon's Fourier transform
is an exact autoequivalence of the perverse category, with Fourier inversion,
so

`FT_psi(P_a)` is simple.                               `(URI4)`

For `z!=0`, its nonpunctual restriction is the parabolic-cohomology local
system

`H^1(P^1_y,j_* (K_a tensor L_psi(yz)))`.              `(URI5)`

Indeed, the Fourier stalk formula first gives compactly supported
cohomology from `j_!K_a[1]`.  Replacing `j_!` by `j_!*` replaces compact
cohomology by the image in ordinary cohomology, namely parabolic
cohomology.  The boundary quotient at `y=0` is punctual before Fourier
transform and becomes exactly the lower-weight constant part after Fourier
transform.

Ebadi's Theorem 2.5(ii) identifies the top-weight fibre by

`W_(6,h)=H^1(P^1,j_* N_h)`,                            `(URI6)`

and Proposition 2.7 gives the same Fourier model along rays.  After the
change of variables `y=xt` and `z=lambda/x`, `(URI5)` becomes

`FT_psi(P_a)|_(G_m,z) = sigma_* V_a[1]`,
`sigma(x)=lambda/x`.                                  `(URI7)`

It is nonzero and lisse of rank `44`.  A nonzero lisse restriction of a
simple middle-extension perverse sheaf is an irreducible local system:
otherwise the middle extension of a proper sub-local-system would be a
proper perverse subobject.  Equations `(URI4)--(URI7)` prove `(SRI1)`.

This also explains why the rank drops from `64` for the compactly supported
Fourier model to `44`: the `20=binom(6,3)` boundary invariants form the
lower-weight part removed by middle extension.

## 4. Pairwise ray identifications cannot fill a divisor

For a six-tuple `a`, the full rank-44 exponent cumulants are

`Q(a)=25(sum a_i)^2-22 sum a_i^2`,
`R(a)=1151(sum a_i)^3-3102(sum a_i)(sum a_i^2)+1936 sum a_i^3`. `(URI8)`

For disjoint six-tuples `a,b`, a twist isomorphism `V_a ~= V_b tensor L`
implies

`Q(a)=Q(b), R(a)=R(b)`,                                `(URI9)`

while a twist-dual isomorphism implies

`Q(a)=Q(b), R(a)=-R(b)`.                              `(URI10)`

The Hessian of `Q` is `50J_6-44I_6`, with eigenvalues `256,-44,...,-44`.
Thus `Q(a)-Q(b)` is a nondegenerate quadratic form in twelve variables and
is irreducible.  It divides neither cubic in `(URI9)` or `(URI10)`: at
`a=e_1,b=-e_1` the direct cubic difference is `-30`, and at `a=b=e_1`
the dual cubic sum is `-30`.  Therefore both projective-isomorphism loci
have codimension at least two for `p>47`.              `(URI11)`

## 5. Divisor projection closes `(ODI1)`

For an opposite pair, such as `(a_1,a_3)=(A union B,C union D)`, the two
directions use disjoint six-label blocks.  Let `D` be an irreducible divisor
of their product direction space.

If `D` dominates both direction factors, Ebadi's geometric-generic-ray
theorem base-changes to give connected group `SL_44` for both projections.
Equation `(URI11)` excludes a diagonal standard/dual coupling at the generic
point of `D`; Goursat--Kolchin--Ribet gives product projective monodromy, so
`V_(a_1) tensor V_(a_3)` is irreducible.

If one projection is not dominant, the irreducible hypersurface is the
pullback of a divisor from that factor.  The other projection is dominant:
both projections cannot have image dimension at most five because `D` has
dimension eleven.  The dominant ray has connected group `SL_44`, while the
vertical ray is irreducible by `(SRI1)`.  A failure of product projective
monodromy would give a common `PGL_44` quotient.  Since both rank-44
representations are irreducible, Schur's lemma and the automorphisms of
`PGL_44` would then identify them up to a rank-one twist and possibly duality,
contrary to `(URI11)`.  Their tensor product is again irreducible.

The same argument applies to the other opposite pair `(a_2,a_4)`.  Hence

`(SRI1)+(URI11) => (ODI1)`.                            `(URI12)`

Combining this with the cumulant divisor exclusion proves the four-ray chain

`(ODI1) => (NPD1) => (USS2) => (RRC4) => (AN4)`.       `(URI13)`

Thus the formerly open four-ray divisorial gate is closed.  This does not
prove the pointwise norm estimate `(TSF6)`: the fixed-replica ladder still
requires `(USS_k)` and `(RSB_k)` for every fixed `k>=3`.

## 6. Verification boundary

`verify_radial_w6_uniform_ray.py` checks the Hessian rank, the direct/dual
cubic witnesses, the divisor-dimension dichotomy, the opposite-edge support
decompositions and the implication ledger `(URI12)--(URI13)`.  The script
does not machine-prove the cited l-adic theorems, Fourier equivalence or the
Goursat--Kolchin--Ribet criterion.

Primary sources:

- E. Fouvry, E. Kowalski and P. Michel, *A study in sums of products*,
  arXiv:1405.2293, especially the strictly generous scaled-Kloosterman
  example.
- H. Ebadi, *Cohomology of Linearly Constrained Kloosterman Families*,
  arXiv:2610.03081v3, Theorem A and the middle-convolution construction.
- H. Ebadi, *Stationary Phase along Rays and the Determinant of Linearly
  Constrained Kloosterman Families*, arXiv:2611.16254, Theorem 2.5,
  Proposition 2.7 and Theorem 15.6.
