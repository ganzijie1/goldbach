# Post-Diagonal Low-Rank Residue Barrier

## 1. Abstract theorem

Let `E` be a finite-dimensional Hilbert space, let `T:E->E` satisfy
`||T||=kappa<1`, and let `A,B` be contractions.  Suppose a proposed
post-diagonal conversion has the operator form

`I_E=A^* T B+R`.                                      `(PLRB1)`

Then

`sigma_min(R)>=1-kappa`,                              `(PLRB2)`

so `R` is invertible and `rank(R)=dim(E)`.

Indeed, for every `x`,

`||Rx||=||(I-A^*TB)x||`

`      >=||x||-||A^*TBx|| >=(1-kappa)||x||`.          `(PLRB3)`

The same statement holds after compression to any isometrically embedded
coefficient subspace `S`: if the identity is required for every vector in
`S`, the compressed residue has rank at least `dim(S)`.

## 2. Application to the corrected crossing

On the centered conductor-one character space let

`T_p=(p-1)^(-1)P B_(1,p)P`.

The pointed fourth-price theorem gives `||T_p||<<p^(-1/4)` and in
particular `||T_p||<1` for the conductor range after enlarging the fixed
small-prime constant.  Therefore a coefficient-blind identity that starts
from the one-character diagonal pairing and inserts the corrected crossing
with contractive synthesis maps cannot be repaired by finitely many
low-rank polar terms.  Their sum must have full rank on every coefficient
subspace on which the identity is asserted.

This is stronger than the inverse-budget loss in one qualitative respect:
even before endpoint exponents are counted, a low-rank residue correction
cannot turn the strict contraction into the identity.

## 3. Consequence for `(CSMC-RT)`

The following post-diagonal version is false:

`(CSMC-RT-low-rank)` After Mellin/character diagonalization, obtain the`

`two-character crossing by coefficient-independent contractions, plus a`

`bounded number of fixed-rank direct/zero/swapped residue operators.`

Any valid `(CSMC-RT)` must instead do at least one of the following:

1. introduce the crossing before the one-character diagonalization, by an
   equality of global distributions for the same adelic test;
2. use boundary distributions that act with full rank on the arithmetic
   coefficient register and then prove their exact cancellation against
   the Ratios projections;
3. restrict to a genuinely smaller arithmetic synthesis space and prove
   that its dimension is no larger than the retained boundary rank.

Options 2 and 3 do not by themselves yield a norm saving.  The viable
route remains option 1, namely the Yang/Han--Wu same-test comparison
`(GATI)+(YHCI)` before absolute values.

This theorem does not disprove `(CSMC-RT)` in its pre-diagonal
distributional form.  It disproves a precise shortcut and fixes the rank
that any proposed residue dictionary must carry.

## 4. Verification

`verify_postdiagonal_low_rank_residue_barrier.py` constructs the actual
finite-field incidence blocks on centered unit spaces, checks their strict
contraction for sampled conductor primes, and verifies `(PLRB2)` for the
identity and deterministic random contraction pairs.
