# Finite-Field Cone Restriction Localization Audit

## 1. Exact localization density

After combining the `h` rows with arbitrary coefficients, the five physical
coordinates range over `F_q^5`.  The punctured interval box has

`|Omega|=H^5+O(H^4)`, `alpha=|Omega|/q^5=q^(-4+o(1))` `(FCR1)`

at `H=q^(1/5+o(1))`.  Complete orthogonality gives the normalized global
scale

`||F_a||_(L^2(F_q^5))=q^(-5/2+o(1))||a||_2`.          `(FCR2)`

The target `(PRF5)` says that the prescribed box receives only its density
share `alpha` of the squared global energy.

## 2. Why a fixed global Lp theorem cannot localize enough

Suppose a global extension theorem gives, at the same scale as `(FCR2)`,

`||F_a||_p << q^(-5/2+epsilon)||a||_2`                `(FCR3)`

for one fixed `p>2`.  Holder on `Omega` yields

`||1_Omega F_a||_2^2`
` << alpha^(1-2/p)||a||_2^2`.                         `(FCR4)`

Compared with the desired `alpha||a||_2^2`, this loses

`alpha^(-2/p)=q^(8/p+o(1))`.                          `(FCR5)`

Thus a fixed `L^2 -> L^4` cone extension theorem loses `q^2` in squared
energy.  No fixed finite exponent gives a `q^epsilon` loss for every
`epsilon>0`.

The formal `p=infinity` endpoint would remove the density loss only if it
held at the global `L^2` scale.  The actual fixed-tuple Katz--Deligne bound
and Cauchy over `H` row coefficients give instead

`||F_a||_infinity << H^(1/2)q^(-5/2+epsilon)||a||_2`. `(FCR6)`

Consequently

`||1_Omega F_a||_2^2`
` << H^6q^(-5+epsilon)||a||_2^2`,                     `(FCR7)`

whereas `(PRF5)` needs `H^5q^(-5+epsilon)`.  At the critical length the
squared-energy gap is `H=q^(1/5)` and the operator-norm gap is exactly
`q^(1/10)`.  Interpolating `(FCR2)` and `(FCR6)` cannot improve `(FCR7)`.

## 3. Audit of the finite-field cone literature

Gonzalez-Riquelme--Oliveira e Silva, arXiv:2405.16647, and
Gonzalez-Riquelme--Ismoilov, arXiv:2509.05600, prove sharp global
`L^2 -> L^4` inequalities and classify maximizers for quadratic cones in
four ambient dimensions.  Their results do not state a prescribed-box
energy theorem.  Formula `(FCR5)` shows that even a dimension-matched
analogue for the reciprocal cone would not close `(PRF5)`.

There are two additional structural mismatches:

1. the reciprocal cone is the degree-five toric hypersurface
   `sum_i prod_(j!=i)xi_j=0` in six dimensions, with four angular curvature
   directions, not one of the audited nondegenerate quadratic cones;
2. `(PRF5)` uses a coefficient subspace constant on reciprocal-sum fibres
   and a pairwise-distinct observation mask, not arbitrary global surface
   data measured on all physical points.

Mockenhaupt--Tao and later global finite-field restriction theorems supply
valuable Fourier-decay and incidence machinery, but their global norm
conclusions still face the deterministic localization loss `(FCR5)`.

## 4. What theorem would suffice

After the degree-16 singular stratum is removed at target Frobenius scale,
the needed theorem is genuinely local:

`||1_(I times Conf_5(I)) E_cone f||_2^2`
` << q^epsilon (H/q)^5 ||f||_(radial L2)^2`,           `(FCR8)`

for the radial/fibre-constant coefficient class arising from `(KRF6)`.
Equivalently one may prove the configuration-space family large sieve
`(CSLS5)` or the positive cumulant kernel `(PCE5)`.

A viable decoupling theorem must therefore retain the physical box and
ordered-distinct mask throughout its induction or square-function
decomposition.  A global extension estimate followed by Holder is
provably too lossy.

## 5. Status

`verify_finite_field_cone_localization.py` checks the density, Holder loss,
interpolation ledger and the exact `q^(1/10)` endpoint deficit.  This audit
rules out a proof template; it does not prove `(FCR8)`, `(PCE5)`, K26 or
slow Hypothesis S.

Primary sources:

- C. Gonzalez-Riquelme and D. Oliveira e Silva, *Sharp extension
  inequalities on finite fields*, arXiv:2405.16647.
- C. Gonzalez-Riquelme and T. Ismoilov, *Maximizers of the L2 to L4 Fourier
  extension inequality for cones in finite fields*, arXiv:2509.05600.
- G. Mockenhaupt and T. Tao, *Restriction and Kakeya phenomena for finite
  fields*, arXiv:math/0204234.

