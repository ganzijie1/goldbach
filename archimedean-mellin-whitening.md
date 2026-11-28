# Archimedean Mellin Whitening

## 1. Direct-integral form

Let the Archimedean Mellin parameter be `lambda in iR`.  Both BHKM's
holomorphic weight and Yang's type-I dual local period act diagonally in
this parameter.  After separating the finite conductor character space,
the regular cross operator has direct-integral form

`C=int_(iR)^oplus A(lambda)K(lambda)B(lambda)dlambda`, `(AMW1)`

where `A(lambda),B(lambda)` are scalar or diagonal Archimedean/Gamma
multipliers and `K(lambda)` is the finite conductor crossing, possibly
conjugated by unit phases.

The natural Grams are the multiplication operators

`G_A(lambda)=A(lambda)^*A(lambda)`,

`G_B(lambda)=B(lambda)^*B(lambda)`.                    `(AMW2)`

Moore--Penrose whitening is fiberwise, so polar decomposition gives

`G_A^(-1/2) C G_B^(-1/2)`

`=int_(iR)^oplus U_A(lambda)K(lambda)U_B(lambda)dlambda`. `(AMW3)`

Consequently

`||G_A^(-1/2) C G_B^(-1/2)||`

`=ess sup_lambda ||P_A(lambda)K(lambda)P_B(lambda)||`. `(AMW4)`

Zeros of the test weight only remove fibers.  Gamma factors, rapid decay
and the size of `F(lambda)` do not create a wrapper loss.

## 2. Consequence for BHKM--Yang comparison

Literal equality between BHKM's `F(z)` and Yang's chosen Archimedean
Whittaker vector is stronger than required for `(THCC)`.  It suffices to
prove:

1. both local transforms are diagonal in the same Mellin parameter;
2. the finite conductor operator on almost every fiber is diagonally
   equivalent to the same centered `K_p`;
3. the Ratios row and column Grams use these natural weighted `L2` forms.

Items 1 and the direct-integral description follow from the Mellin
definitions of the two local periods.  Item 2 is the finite-place
long-Weyl target `(MEU_p^diag)`.  Item 3 remains part of the global test
embedding.

This argument does not remove contour-shift residues.  Those are discrete
fibers outside the regular `iR` direct integral and must remain in the
residue-compression identity.

No `(MEU_p^diag)`, `(THCC)`, projected Li--Liu hypothesis, or Goldbach
theorem is claimed.

## 3. Verification

`verify_archimedean_mellin_whitening.py` checks the finite direct-integral
model with highly nonuniform weights, zeros and parameter-dependent
unitary phases, and compares the whitened norm with the maximum compressed
fiber norm.
