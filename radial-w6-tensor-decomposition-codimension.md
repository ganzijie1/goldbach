# Radial `W_6` Tensor-Decomposition Locus Has Codimension Three

## 1. Statement

Let `a=(a_1,...,a_6)` lie in the pairwise-distinct nonzero direction
stratum over an algebraically closed field of characteristic `p>47`, and
let `V_a=Delta_a^*W_6`.  Suppose that the identity component of the
geometric monodromy acts irreducibly on the rank-44 generic stalk.  Let
`Z_td` be the locus where that connected representation is tensor
decomposable and proper in `SL_44`.  Then

`codim Z_td>=3`.                                      `(TD3)`

Together with the self-duality theorem `(SD3)`, this excludes every proper
connected irreducible single-ray monodromy mechanism below codimension
three.  `radial-w6-npd3-closure.md` uses a one-point tame-cover argument and
subdirect-product Goursat to close the resulting disconnected/imprimitive
and multi-ray cases.

## 2. Why only `2 x 22` and `4 x 11` occur

After the determinant Artin--Schreier character is removed, the connected
center acts by scalars and has trivial determinant, hence acts trivially.
The identity component is semisimple.  An irreducible representation of a
semisimple product is an exterior tensor product, and its factor dimensions
multiply to 44.  A nontrivial tensor decomposition therefore refines one of

`44=2*22=4*11=2*2*11`.                               `(TD1)`

Dynkin's classification of connected irreducible subgroups of a classical
group leaves, besides tensor-product and self-dual classical subgroups, an
almost-simple irreducible subgroup.  The low-dimensional Weyl calculation
at dimension 44 gives

`A_1(43), B_4(2 omega_1), C_5(omega_2),`
`C_22(omega_1), D_22(omega_1), A_43(omega_1 or omega_43)`. `(TD2)`

The first five representations are self-dual.  The last two are the
standard and dual representations of `SL_44`, not proper connected
subgroups.  The exceptional types have no irreducible representation of
dimension 44.  Thus every proper connected irreducible nonseldual case is
tensor decomposable as in `(TD1)`.

This use of the connected-subgroup classification is separate from the
Guralnick--Tiep fourth-moment criterion: no unproved specialized fourth
moment is being inserted.

## 3. The twelvefold exponent forces small support

At radial infinity the exponent multiset is

`E(a)={L_epsilon(a)^2: epsilon_1=1} union {0 repeated 12 times}`, `(TD4)`

where `L_epsilon=sum_i epsilon_i sqrt(a_i)`.  It has total size 44.
Twisting to remove the determinant translates all exponents and does not
change their support size or the existence of a value of multiplicity
twelve.

If a 44-dimensional representation is a tensor product of dimensions
`d,e`, its additive exponent multiset is a multiset sum `A+B`, with
`|A|=d`, `|B|=e`.  This remains true for wild inertia in the normalizer of
the connected tensor product: the possible factor-permutation group has
order dividing six, while `p>47`, so the pro-`p` wild inertia cannot
permute the factors.

Let `r=|supp A|`, `s=|supp B|`, and let `t` be the number of support pairs
producing the value of multiplicity twelve.  If their positive
multiplicities are `alpha_i,beta_i`, then

`sum_(i=1)^t alpha_i beta_i=12`,
`sum alpha_i<=d`, `sum beta_i<=e`,
`|supp(A+B)|<=rs-t+1`.                               `(TD5)`

The finite integer optimization in `(TD5)` gives

`|supp(A+B)|<=23` for `(d,e)=(2,22)`,
`|supp(A+B)|<=19` for `(d,e)=(4,11)`.                `(TD6)`

For `2*2*11`, group the first two factors and use the second line.  The
bounds are elementary.  For `2*22`, two distinct support values in `A`
allow at most twelve support values in `B`, giving `24-2+1=23`; all other
multiplicity patterns are smaller.  For `4*11`, four distinct `A` values
cannot produce multiplicity twelve because the total `B` multiplicity is
only eleven.  With three `A` values their multiplicities are `2,1,1`; the
largest case has seven `B` support values and three matched pairs, giving
`3*7-3+1=19`.  The cases with at most two `A` support values are smaller.

## 4. Exact collision-arrangement bound

Pass to the finite square-root cover `a_i=s_i^2`.  There are 32 linear
forms

`L_epsilon(s)=sum_i epsilon_i s_i`, `epsilon_1=1`.    `(TD7)`

Two critical squares coincide precisely on
`L_epsilon-L_delta=0` or `L_epsilon+L_delta=0`; a critical square joins the
tame zero value on `L_epsilon=0`.  Hence every fixed support-collapse
stratum is a flat of this rational hyperplane arrangement.

The distinct nonzero direction stratum removes the flats containing any

`s_i=0` or `s_i+s_j=0` or `s_i-s_j=0`.               `(TD8)`

An exhaustive exact enumeration gives:

`minimum support on an allowed codimension-one flat =29`,
`minimum support on an allowed codimension-two flat =25`. `(TD9)`

For completeness, the enumeration uses 364 primitive projective normals
and 45,051 rank-two spans.  On a span `R`, restricted squares are grouped
by

`epsilon congruent to delta mod R` or
`epsilon congruent to -delta mod R`,                  `(TD10)`

and a critical value is zero precisely when `epsilon in R`.  These are
integer row-span tests; no finite-field sampling or floating-point
calculation is used.

If a support-collapse locus had an irreducible component of codimension at
most two, the finitely many equalities holding at its generic point would
place it in one of the enumerated allowed flats.  But `(TD9)` gives support
at least 25, whereas `(TD6)` gives support at most 23 for every nontrivial
factorization of 44.  This contradiction proves `(TD3)`.  The finite
square-root cover preserves codimension.

## 5. Effect on `(NPD3)`

The sixth-replica geometric ledger is now:

- standard/dual pairings: codimension at least three by `(PUSS3)`;
- self-dual connected specializations: codimension at least three by
  `(SD3)`;
- tensor-decomposable connected irreducible specializations: codimension
  at least three by `(TD3)`.

The remaining cases at this stage are a ray whose identity component acts
reducibly, or a primitive invariant coupling several rays.  They are closed
in `radial-w6-npd3-closure.md`: the former reduces back to a tensor
decomposition, and the latter reduces to a perfect matching.  The analytic
short-box saving `(RSB3)` remains open.

## 6. Verification and sources

`verify_radial_w6_tensor_decomposition_codimension.py` checks the two
multiset optimizations, the displayed 44-dimensional classical
representations, all 364 collision normals, all 45,051 rank-two flats, the
distinct-stratum exclusions and the sharp minima in `(TD9)`.

Primary structural sources:

- E. B. Dynkin, *Maximal subgroups of the classical groups*, Amer. Math.
  Soc. Transl. (2) 6 (1957), 245--378.
- R. M. Guralnick and P. H. Tiep, *Decompositions of Small Tensor Powers
  and Larsen's Conjecture*, Represent. Theory 9 (2005), 138--208.  The
  latter is used only as a consistency check on the small-tensor landscape,
  not as a substitute for a specialized ray moment.
