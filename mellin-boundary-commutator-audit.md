# Mellin Boundary-Commutator Audit

## 1. The proposed estimate

The ideal smooth-dilation operator is convolution on logarithmic
coordinates, with multiplier `M_P(tau)`.  The actual finite Goldbach block
is a Wiener--Hopf compression to a finite interval and also contains a
variable endpoint cutoff.  The proposed bridge in
`mellin-dilation-spectrum.md` was

`||P_hi(U_N^(P)-S_P)P_hi||=o(a_P)`.                    `(BMC)`

Frequency decay proves `||P_hi S_P P_hi||=O(a_P)` on the high band.  It does
not by itself give the extra little-oh in `(BMC)`.

## 2. Generic Wiener--Hopf obstruction

Let `T_h f(x)=f(x-h)`, let `W_L` be multiplication by `1_[0,L]`, and let
`Q_Omega` project to a frequency interval `Omega` having nonempty interior.
If `0<h<L`, choose a modulated band-limited wave packet whose Fourier support
lies in `Omega` and whose spatial mass is concentrated within `o(h)` of the
right endpoint.  Then

`||(1-W_L)T_h W_L Q_Omega f||_2=(1-o(1))||f||_2`.      `(2.1)`

The packet can be made arbitrarily concentrated when the available band
width tends to infinity.  The band

`1/log Y<=|tau|<=Y^(1/3)`                              `(2.2)`

has more than enough width, while every nontrivial dilation shift has
`h=log r>=log Y`.

Thus high frequency does not suppress boundary leakage.  For an averaged
translation operator, modulation replaces the leakage amplitude by the
corresponding Fourier multiplier.  On frequencies where
`|M_P(tau)|asymp a_P`, the generic boundary term is of order `a_P`, not
automatically `o(a_P)`.  Positivity of the shift measure does not create an
extra small parameter at the boundary.

This is a structural norm obstruction, not a claim that every specially
weighted Goldbach commutator attains the lower bound.

## 3. Corrected interior statement

Let `chi_int` be supported at logarithmic distance at least `log R` from the
window boundary, and split the smooth law into `r<=R` and `r>R`.  For the
small-dilation part,

`chi_int U_N^(P) chi_int=chi_int S_(P,<=R) chi_int`     `(3.1)`

up to the already explicit endpoint weight, because no shift crosses the
boundary.  The ideal Mellin multiplier estimate is then valid without a
commutator loss.

The complement consists of

1. spatial boundary strips, to be estimated with the exact Hardy endpoint
   norm and the local model kept inside the subtraction;
2. dilations `r>R`, which must be routed through the large-multiplier
   factor dichotomy, moving-coefficient reindexing, or the sieved connector.

This is an interior/arithmetic split, not a purely spectral proof.

## 4. Consequence for the proof frontier

The ideal high-Mellin contraction remains correct.  What is withdrawn is
the expectation that an unrestricted high-frequency projection alone
proves `(BMC)`.  A valid replacement must state a spatial margin or a
quantitative boundary norm.  The low band remains the binary parity branch,
and the high-band boundary tail rejoins the same large-dilation structural
classification as `(AFEC)`.

Accordingly, `(BMC)` should be treated as a target requiring additional
spatial hypotheses, not as an independent analytic lemma waiting only for a
standard commutator estimate.
