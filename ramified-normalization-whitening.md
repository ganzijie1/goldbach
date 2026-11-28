# Ramified Normalization Whitening

## 1. Diagonal local constants are Gram data

Let `K` be the centered conductor crossing on the regular character
spaces.  Suppose an unfolded Yang/BFW comparison gives

`C=D_out K D_sel`,                                      `(RNW1)`

where `D_out` and `D_sel` are arbitrary diagonal matrices, possibly
containing local zeta normalizations, Gauss sums, root numbers and Haar
constants.  The natural synthesis Grams are

`G_out=D_out D_out^*`, `G_sel=D_sel^*D_sel`.           `(RNW2)`

On their supports, polar decomposition gives

`G_out^(-1/2)D_out=U_out`,

`D_sel G_sel^(-1/2)=U_sel`,                            `(RNW3)`

where both `U_out,U_sel` are diagonal partial unitaries.  Hence

`G_out^(-1/2) C G_sel^(-1/2)=U_out K U_sel`,           `(RNW4)`

and

`||G_out^(-1/2) C G_sel^(-1/2)||=||P_out K P_sel||`.   `(RNW5)`

No upper or lower bound for the nonzero diagonal entries is needed.
Vanishing entries merely restrict to the support already used by the
Moore--Penrose whitening.

## 2. Consequence for the local unfolding target

For the regular canonical-correlation estimate, `(MEU_p)` may be weakened
to

`(MEU_p^diag) C_p=D_out,p K_p D_sel,p+B_p`,            `(RNW6)`

where `B_p` is a sum of the explicitly identified principal, boundary and
degenerate finite-rank channels.  After projecting those channels out,
the local norm is exactly the proved norm of `K_p`, independent of the
unknown ramified normalization constants.

This removes the need to compute `c_p(chi)` merely for size control.  Its
phase and exact value are still required if one wants literal equality
with BHKM's unwhitened formula or a termwise residue identity.

## 3. What remains structural

Whitening does not remove:

1. off-diagonal mixing between different character labels;
2. an additional regular operator not factoring through `K_p`;
3. a boundary distribution whose range is not among the projected
   coherent channels;
4. a mismatch between the Yang and Ratios natural Gram forms.

Thus the long-Weyl calculation must still establish diagonal equivalence
to the BFW crossing and list every finite-rank boundary term.  It no
longer needs delicate pointwise estimates for local scalar factors.

No `(MEU_p^diag)`, `(THCC)`, projected Li--Liu hypothesis, or Goldbach
theorem is claimed.

## 4. Verification

`verify_ramified_normalization_whitening.py` checks `(RNW3)--(RNW5)` for
random complex diagonal factors spanning sixteen orders of magnitude,
including support defects and rectangular crossing matrices.
