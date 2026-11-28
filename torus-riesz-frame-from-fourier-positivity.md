# Torus Riesz Frame from Fourier Positivity

## 1. Spectral density of spherical torus translates

Let `pi_p` be a unitary tempered spherical representation of `PGL_n(Q_p)`,
let `v_p` be its unit spherical vector, and let `L_p=A_p/(A_p cap K_p)` be
the split cocharacter lattice.  Put

`phi_p(a)=<pi_p(a)v_p,v_p>`, `a in L_p`.                 `(TRF1)`

Bjoerklund--Liu--Yu--Zhang prove that `phi_p` belongs to `l1(L_p)` and
that its Fourier transform on the compact dual torus is strictly positive:

`rho_p(theta)=sum_(a in L_p)phi_p(a)bar(theta(a))>0`.   `(TRF2)`

Their explicit recursive Rankin--Selberg formula gives a quantitative
lower bound.  Since the non-Archimedean unitary parameter spaces are
compact, for each fixed `p` there are constants

`0<c_p<=rho_p(theta)<=C_p<infinity`.                    `(TRF3)`

The upper bound also follows directly from `phi_p in l1(L_p)`.

For large `p`, Herz--Harish--Chandra majorization makes the constants
uniform.  The root-system-uniform Macdonald estimate and the polynomial
growth of `A_(n-1)` cocharacter spheres give

`sum_(a!=1)|phi_p(a)| <<_n p^(-1)`.                    `(TRF4)`

Because `phi_p(1)=1`, Fourier inversion yields

`1-C_n/p <=rho_p(theta)<=1+C_n/p`                      `(TRF5)`

for all sufficiently large `p`.  The finitely many remaining primes are
covered by `(TRF3)`.

## 2. Exact lower and upper frame bounds

For finitely supported coefficients on distinct cocharacters,

`||sum_a x_a pi_p(a)v_p||^2`

` =int_(dual L_p)|sum_a x_a theta(a)|^2rho_p(theta)dtheta`. `(TRF6)`

Character orthogonality and `(TRF3)` therefore give

`c_p sum_a|x_a|^2 <= ||sum_a x_a pi_p(a)v_p||^2`

` <=C_p sum_a|x_a|^2`.                                 `(TRF7)`

Thus the local torus translates form a Riesz sequence.  In particular,
the small-eigenvalue problem left open by a one-sided Schur bound is absent.

For a global finite-adelic tensor over the primes dividing the translate
indices, the density is `prod_p rho_p`.  Equations `(TRF3)--(TRF5)` imply

`(mn)^(-epsilon)sum|x_(m,n)|^2`

` <<_epsilon ||sum x_(m,n)pi(t(m,n))v||^2`

` <<_epsilon (mn)^epsilon sum|x_(m,n)|^2`,              `(TRF8)`

on dyadic two-cocharacter boxes.  Indeed, the finite small-prime constants
occur once, while

`prod_(p|mn,p>p_0)(1+O(1/p))=(mn)^o(1)`.               `(TRF9)`

The same argument applies to the `GL_2` split-torus register.  Tensoring
the `GL_3` and `GL_2` inequalities gives a Riesz frame for the full generic
BHKM--Yang translate triple.

## 3. Consequence for the rank-one period target

Use the notation of `rank-one-rankin-selberg-period-reduction.md`:

`G_std=S^*S`, `G_rel=kappa b b^*`.                      `(TRF10)`

The lower half of `(TRF8)` gives

`b^*G_std^dagger b <=(XH)^o(1)||b||_2^2`.              `(TRF11)`

Hence the generic wrapper theorem no longer requires a delicate inversion
of the translate Gram.  The explicit sample estimate

`sum_i |Z(1/2,W_(pi_3(t_i)f),W_(pi_2(s_i)f'))|^2`

` <=H^(1+o(1))`,                                      `(TRF12)`

after the fixed zeta-ratio normalization is proved in
`rankin-selberg-translated-whittaker-energy.md`.  Thus the generic wrapper
has `c=1/2`.

The degenerate/residual terms and full Motohashi factorization remain
unmatched; no projected Li--Liu hypothesis or Goldbach theorem is proved.

## 4. Sources and verification

- M. Bjoerklund, D. Liu, J. Yu and G. Zhang, *Fourier Positivity for
  Spherical Functions I: Split Tori and Spherical Principal Series*,
  Theorems A, B and 4.3, arXiv:2606.07286.
- I. G. Macdonald, *Spherical Functions on a Group of p-adic Type*.
- M. Cowling, U. Haagerup and R. Howe, *Almost L2 matrix coefficients*.

`verify_torus_riesz_frame_from_fourier_positivity.py` checks the exact
Fourier/Gram identity on finite torus models, the min--max frame bounds,
tensor products and the subpolynomial Euler-product ledger.
