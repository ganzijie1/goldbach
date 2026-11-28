# Positive-R Integral-Alpha Classification

## 1. Radial parameters

Work in the central-normalized variables and assume

`R=varpi^m R_0`, `m>=1`,

`alpha=varpi^g a`, `g>=0`,

with `R_0,a` units.  Since `alpha` is integral, the regular lattice cutoff
is equivalent to

`R-alpha y=varpi z`, `z in O`.                        `(PRIAC1)`

Thus `y=(R-varpi z)/alpha`.  Put `u=Cq` for
`q=(-alpha,varpi z)^t`.  The bottom-row identity gives

`D_21=varpi(zc_22-varpi^g a b_21)/Delta`,

`D_22=(varpi^g a c_11-b_12z)/Delta`.                 `(PRIAC2)`

## 2. Exact bottom-depth formula

Let `h=v(z)`, with `h=+infinity` for `z=0`, and let `k` be the common
valuation of the bottom row of `D=H_0C^(-1)`.  The coefficient matrix

`[[c_11,-b_12],[-b_21,c_22]]`                        `(PRIAC3)`

has unit determinant `Delta`.  It preserves the minimum valuation of the
vector `(varpi^g a,z)`.  The extra factor `varpi` in `D_21` then gives

`k=min(g,h)`                                          `(PRIAC4)`

except on the unique equal-depth incidence

`h=g`, `z/varpi^g=a c_11/b_12 mod varpi`,             `(PRIAC5)`

where

`k=g+1`.                                              `(PRIAC6)`

There are no further jumps: on `(PRIAC5)` the second component in
`(PRIAC3)` is a unit because its determinant is a unit.

## 3. Spherical Whittaker output

Since

`v(det D)=v(-R/Delta)=m`,

right Iwasawa reduction gives diagonal valuations `(m-k,k)`.  After
removing the central scalar, the dominant index is

`n=m-2k`.                                             `(PRIAC7)`

Therefore

`W_sigma(D)=0` if `m<2k`,                             `(PRIAC8)`

while for `m>=2k` it is, up to the fixed central-character convention,

`omega_sigma(varpi)^k W_sigma(diag(varpi^(m-2k),1))`. `(PRIAC9)`

This completely classifies the positive-`R`, nonzero integral-alpha
sector into radial Satake coefficients.  It does not yet show that their
weighted sum is an outside diagonal factor or a projected residual term.
That requires inserting the exact character ledger and summing over
`g,z,m`.

The point `alpha=0` is excluded from this regular multiplicative shell;
as an additive Jacquet point it has measure zero, but any distributional
residue at that point belongs to the singular-channel audit.

No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 4. Verification

`verify_positive_R_integral_alpha_classification.py` constructs exact
rational p-adic lifts for generic and exceptional equal-depth cases and
checks `(PRIAC1)--(PRIAC8)`, including the no-further-jump assertion.
