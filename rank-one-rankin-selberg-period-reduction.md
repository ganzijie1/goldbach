# Rank-One Rankin--Selberg Period Reduction

## 1. Exact factorization of the generic relative form

Let `F` be a local field, let `pi_lambda` and `pi_nu` be unitary
principal-series representations of `GL_n(F)` and `GL_(n-1)(F)`, and embed
`GL_(n-1)` in the upper-left block of `GL_n`.  For smooth vectors define

`alpha(f tensor f', f^vee tensor f'^vee)`

` =int_(GL_(n-1)) <iota(g)f,f^vee><g f',f'^vee> dg`.       `(RKR1)`

The open-orbit calculation of Bjoerklund--Liu--Yu--Zhang, Lemma 3.1 and
Theorem 3.2, gives for arbitrary smooth vectors

`alpha(f tensor f', f^vee tensor f'^vee)`

` =kappa_n Lambda(f,f')Lambda(f^vee,f'^vee)`,              `(RKR2)`

where `kappa_n>0` is independent of the unitary parameters and `Lambda` is
the absolutely convergent open-orbit functional.  Equivalently, after the
fixed zeta-ratio normalization,

`Lambda(f,f')=c(lambda,nu)Z(1/2,W_f,W_f')`.                `(RKR3)`

Thus on any finite-dimensional subspace `V` of the tensor representation,
the positive relative period form is rank one:

`alpha_V(v,w)=kappa_n ell(v)overline(ell(w))`.              `(RKR4)`

This applies in particular to the generic unramified `GL_3 x GL_2` channel
of the BHKM--Yang vector.  It does not include the degenerate, residual or
polar channels, which must still be matched separately.

## 2. Correct generalized-Gram target

Let `S:C^I -> V` synthesize the required two-cocharacter translates and
write

`G_std=S^*S`, `b_i=ell(S e_i)`.                            `(RKR5)`

Then

`G_rel=kappa_n b b^*`,                                    `(RKR6)`

and, on the support of `G_std`,

`||G_std^(-1/2)G_rel G_std^(-1/2)||`

` =kappa_n b^*G_std^dagger b`.                            `(RKR7)`

Consequently the wrapper exponent is controlled by the single scalar
restriction theorem

`kappa_n b^*G_std^dagger b <=H^(2c+o(1))`,                 `(RKR8)`

not by entrywise estimates for a two-index relative kernel.  Equation
`(RKR8)` is exactly the squared norm of `ell|_(ran S)` in the ordinary
representation Hilbert norm.  Linear dependencies among translates cause
no defect: `(RKR2)` implies `b` annihilates `ker S=ker G_std`.

The corrected endpoint ledger therefore remains:

`c<=14  =>  omega_c=[277-18(c+1)]/1108>0`,                 `(RKR9)`

with `omega_14=7/1108`.  A uniform restriction norm gives `c=0` and every
`omega<259/1108`.

## 3. Spherical Plancherel information

For the spherical vectors, the same source proves the restriction formula

`Phi_lambda^n(iota(g))`

` =int Phi_nu^(n-1)(g) P_n(lambda,-nu)|c_(n-1)(nu)|^(-2)dnu`, `(RKR10)`

where

`P_n(lambda,nu)`

` =prod_(i,k)|zeta_F(1/2+lambda_i+nu_k)|^2`

`  /[prod_(i<j)|zeta_F(1+lambda_i-lambda_j)|^2`

`    prod_(k<l)|zeta_F(1+nu_k-nu_l)|^2]`.                 `(RKR11)`

At a non-Archimedean place, unitary parameters lie on the unit circle.  If
`a=q^(-1/2)` and `b=q^(-1)`, every half-line factor lies between
`(1+a)^(-1)` and `(1-a)^(-1)`, while every adjoint factor lies between
`(1+b)^(-1)` and `(1-b)^(-1)`.  Hence for `n=3` the ratio of the maximum
and minimum of the unnormalized density is at most

`R_q=((1+a)/(1-a))^12 ((1+b)/(1-b))^8`,                  `(RKR12)`

which is bounded uniformly for all `q>=2`.  After probability
normalization, the spherical restriction density is therefore uniformly
bounded above and below.

This closes the zero-translate spherical density issue.  It does **not**
prove `(RKR8)` for individual torus translates: those vectors are not
`K_(n-1)`-spherical, and point evaluation of a growing Hecke-polynomial
span is not bounded merely because its base spectral density is bounded.

## 4. Translated sample calculation

By `(RKR3)`, the needed sample vector is explicitly

`b_(m,n,k)=c(lambda,nu) Z(1/2,`

` W_(pi_3(t(m,n))f_lambda),W_(pi_2(s(k))f_nu))`.           `(RKR13)`

The required calculation is carried out in
`rankin-selberg-translated-whittaker-energy.md`.  Casselman--Shalika and an
exact central Iwasawa reindexing give

`|b_p(V,J,K)|<=poly(V+K)p^(-(V+K)/2)`,                 `(RKR14)`

with a stronger exponent `p^(-V)` when `V>=K`; `J` contributes only a unit
phase.  Therefore `||b||_2^2<=H^(1+o(1))`, and `(RKR8)` holds with
`c=1/2`.  The dangerous local positive valuation cost does not occur in the
generic channel.

The generic bound `(RKR8)` is proved.  The full Motohashi factorization,
its degenerate/residual terms, projected Li--Liu hypothesis and Goldbach
remain unproved.

## 5. Primary source and verification

- M. Bjoerklund, D. Liu, J. Yu and G. Zhang, *Fourier Positivity for
  Spherical Functions I: Split Tori and Spherical Principal Series*,
  Lemma 3.1, Theorem 3.2, Proposition 3.4, arXiv:2606.07286.

`verify_rank_one_rankin_selberg_period_reduction.py` checks the rank-one
generalized-Gram identity, kernel compatibility, probability-density
normalization bound, and the corrected endpoint exponent ledger.
