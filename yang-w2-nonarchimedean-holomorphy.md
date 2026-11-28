# Yang `w_2` Non-Archimedean Holomorphy

## 1. The apparent exception

In Yang's minimal Type-I Proposition 5.1, the normalized local factor for
`J_degen(w_2)` is stated only to be meromorphic.  This is the sole one of
the six degenerate Weyl channels not stated to be holomorphic.  For a
varying squarefree conductor, one must exclude a collision pole at every
ramified prime.

## 2. Two local zeta-ideal steps

Yang's proof writes the `w_2` integral as

`int_(F_v^x) W_2(diag(z,1)) W_3(diag(z,1)) d^x z`.    `(YW2H1)`

The first Whittaker function is built from the fixed inner
`Phi_(1x2)` Schwartz function.  Lemma 5.1 states that its defining
Whittaker integral converges for all inducing parameters.  At a finite
place it is therefore an entire Laurent family in
`q^(-nu_2),q^(-nu_3)`.

For the Type-I specialization, the auxiliary function `h` used to build
`W_3` also converges for all `(s,nu)` and is Schwartz in its two Kirillov
variables.  Its remaining multiplicative integral is a local Tate zeta
integral.  Dividing by its local Tate `L`-generator leaves a Laurent
polynomial.

Finally `(YW2H1)` is the standard local `GL(2) x GL(2)` Rankin--Selberg
integral.  The Jacquet--Piatetski-Shapiro--Shalika zeta-ideal theorem says
that all such integrals form

`L_v(1,pi_1 times pi_2) C[X_1^(+/-1),...,X_r^(+/-1)]`.

For Yang's two principal series the four formal pair factors are exactly

`L_v(1+nu_1+nu_3+2s,chi_1 chi_3 omega')`,

`L_v(1+nu_1+nu_2+2s,chi_1 chi_2 omega')`,

`L_v(1+nu_1-nu_2,chi_1 bar(chi_2))`,

`L_v(1+nu_1-nu_3,chi_1 bar(chi_3))`.                 `(YW2H2)`

These are the four numerator factors printed in Yang's
`L(s,nu,pi,omega';w_2)`.  Its remaining factor is

`L_v(2+2nu_1+2s,chi_1^2 omega')^(-1)`,              `(YW2H3)`

which is itself a polynomial in the local Satake monomial.  Consequently
the BFW-specialized normalized `P_v^heart(w_2)` is a Laurent polynomial at
every non-Archimedean place.  The identity is first valid for generic
inducing parameters and then extends algebraically across the reducibility
hyperplanes.

## 3. Collision consequence

No finite conductor prime contributes a pole to the Cauchy collision.
Thus the possible pole order of the complete `w_2` channel comes only from
the fixed global completed `L`-factors and the fixed set of Archimedean
places.  It is independent of `omega(U)`.

Together with the other five holomorphic channels, this closes the
pole-order part of `(YUCT)`.  The shrinking-Cauchy lemma is therefore
applicable at the exponent level.

This argument does not identify the Laurent-polynomial boundary operator
with the Ratios projections and does not prove its exact natural-Gram
normalization.  Those remain in `(YDRT)`.  It also does not turn Yang's
published Archimedean decay vector into the exact BHKM endpoint-zero test.

## 4. Sources

- L. Yang, *Spectral Reciprocity: A Fourier--Analytic Approach*, Lemma
  5.1 and Proposition 5.1, especially `(fc5.22)--(fc5.25)` and the Type-I
  specialization in Section 5.6.
- H. Jacquet, I. Piatetski-Shapiro and J. Shalika,
  *Rankin--Selberg Convolutions*, the non-Archimedean local fractional-ideal
  theorem for `GL(n) x GL(m)` zeta integrals.
