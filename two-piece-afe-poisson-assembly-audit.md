# Two-Piece AFE / Poisson Assembly Audit

## 1. Equality diagonals and Poisson zero frequencies are different terms

In the first half of the exact product AFE, character orthogonality imposes

`ml congruent nzh (mod q)`.                              `(TPA1)`

Writing `ml-nzh=kq`, the equality diagonal is `k=0`.  It gives the direct
deformed Ratios product `(ARD13)`.  The layers `k!=0` are separate exact
summands.  Applying Pascadi's determinant theorem to one such layer writes
it as its Poisson zero frequency plus a centered remainder.

In the dual AFE half the congruence and equality diagonal are

`nl congruent mzh (mod q)`, `nl=mzh`.                  `(TPA2)`

This equality diagonal gives the swapped deformed Ratios product `(ARD14)`.
Its nonzero determinant layers again have their own Poisson zero frequencies.

Therefore an equality diagonal and a Poisson zero frequency from `k!=0`
cannot be identified merely because their analytically continued Euler
factors agree.  They occupy disjoint pieces of the exact congruence
decomposition.

## 2. The double-counting test

Let `D_P` and `S_P` denote the direct and swapped AFE equality diagonals.
The exact two-piece AFE already contains

`D_P+S_P`.                                             `(TPA3)`

Suppose one independently declares the summed positive-lift zero frequency
to be another copy of `S_P`.  Then the claimed main term becomes

`D_P+2S_P`,                                            `(TPA4)`

which is not the Ratios main function unless a reflected AFE half, negative
lift, contour residue or boundary term contributes `-S_P`.  The local
identity `(AZE-M)` supplies compatibility for such a cancellation, but it
does not prove the signed global cancellation.

## 3. Correct assembly target

For parity `e`, let `R_(e,+)^(1)`, `R_(e,-)^(1)` be the summed Poisson zero
frequencies of the positive and negative nonzero determinant layers in the
first AFE half, and define `R_(e,+/-)^(2)` for the dual half.  All AFE kernel,
root-number, conductor and gamma coefficients are included in these terms.
After the equality diagonals are removed, the required zero-mode statement
is the signed two-piece assembly

`sum_e [R_(e,+)^(1)+R_(e,-)^(1)`
`       +R_(e,+)^(2)+R_(e,-)^(2)]`
` = prescribed centered correction + o(natural scale).` `(TPA-Z)`

In the primitive Ratios normalization where `(ARD13)--(ARD14)` are the full
predicted main terms, the prescribed additional correction is zero.  If a
different smoothing convention moves a boundary residue between diagonal
and off-diagonal pieces, that transfer must be written explicitly before
`(TPA-Z)` is used.

The prime-by-prime results prove that every term in `(TPA-Z)` has the right
finite local vocabulary.  The exact AFE proves the target archimedean
coefficient of the equality diagonals.  Neither fact alone proves `(TPA-Z)`.

There is now a second, cleaner resolution.  If the complete primitive
character projector is retained before additive Poisson summation, its
additive zero frequency vanishes exactly in each AFE half, parity sector and
amplifier twist.  Moreover every nonunit frequency vanishes.  This is
`(PZA-Z)` and `(PGF-S)` in
`primitive-projector-additive-zero-annihilation.md` and
`primitive-gauss-fourier-support.md`.  In that order of operations there is
no extra Poisson zero term to assemble, so `(TPA-Z)` is bypassed rather than
assumed.

## 4. Consequence

The amplified main-term frontier is now precise:

1. direct and swapped equality diagonals are explicit, including parity and
   amplifier deformations;
2. good-prime Poisson zero-frequency factors match those deformations;
3. fixed amplifier labels introduce no new contour poles;
4. the fixed-determinant route still needs the signed global two-piece
   assembly `(TPA-Z)`, while the primitive-first additive route removes that
   channel exactly and leaves only nonzero unit frequencies.

This audit prevents a false proof by double counting the swapped term.  It
does not prove `(AD2R)` or the Li--Liu slow spectral hypothesis.

Primary source for the exact distinction between a determinant layer and
its Poisson zero frequency:

- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917v1, Corollary 1.5 and Theorem 5.3.
