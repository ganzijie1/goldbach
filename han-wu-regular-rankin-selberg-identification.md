# Han Wu Regular Spectrum as a Rankin--Selberg Moment

## 1. The minimal Eisenstein representation

Let

`E_3=1 boxplus 1 boxplus 1`                          `(HWRR1)`

be the standard minimal Eisenstein representation of `GL(3)`. For every
generic `PGL(2)` representation `sigma`, local Langlands multiplicativity
gives

`L(s,E_3 times sigma)=L(s,sigma)^3`.                 `(HWRR2)`

Thus the cubic `GL(2)` moment on the regular side of Han Wu's Motohashi
formula is exactly a `GL(3) times GL(2)` Rankin--Selberg first moment.
This holds for both the cuspidal and Eisenstein `GL(2)` spectra.

## 2. Exact cancellation at a test prime

BFW normalize a finite local weight by

`H_p(sigma_p)=h_p(sigma_p)`

` *L_p(1,sigma_p times sigma_p)/L_p(1/2,sigma_p)^3`. `(HWRR3)`

For trivial central character,

`L_p(s,sigma_p times sigma_p)`

`=zeta_p(s)L_p(s,Ad sigma_p)`.                        `(HWRR4)`

Insert `(HWRR3)` into the global spectral density

`L(1/2,sigma)^3/L(1,Ad sigma)`.                       `(HWRR5)`

At every test prime the three standard factors and the adjoint factor
cancel exactly, leaving

`zeta_p(1) h_p(sigma_p)`.                            `(HWRR6)`

The factor `zeta_p(1)` depends only on the place, not on `sigma_p`, and
is a diagonal Haar normalization. No Satake multiplier or reciprocal
Euler factor remains hidden in the regular local test.

## 3. Natural Gram interpretation

For a positive-type matrix test `Psi_p=bar(phi_p^vee)*phi_p`, BFW identify

`h_p(sigma_p;Psi_p)=||Proj_(sigma_p) tilde(phi_p)||^2`. `(HWRR7)`

For a general matrix test, polarization expresses `h_p` as the cross Gram
of two such projection vectors. Hence the local direct weight in
`(HWRR6)` is exactly the natural spectral synthesis Gram. After Gram
whitening, the fixed zeta/Haar scalar is a partial isometry and consumes
no wrapper power.

At the real place, the test constructed in
`archimedean-dual-weight-realization.md` is fixed and Schwartz. Its direct
transform is the corresponding Archimedean Rankin--Selberg test vector;
no separate residue term remains by
`central-test-annihilates-degenerate-terms.md`.

## 4. Consequence for the frontier

The regular spectral distribution in the Han Wu/BFW identity is exactly
the generic Rankin--Selberg map, with `E_3` as the `GL(3)` datum and the
matrix test entering through natural local Grams. It is therefore the
same kind of generic map bounded in
`rankin-selberg-translated-whittaker-energy.md`; there is no additional
non-generic or local-normalization operator to estimate.

What remains is arithmetic test synthesis: prove that the single
factorizable matrix test carrying the signed determinant register and the
two linked coefficient legs produces the corrected output-dependent
incidence block before absolute values. This note does not construct that
test or prove the full wrapper, projected Li--Liu hypothesis or Goldbach.

## 5. Verification

`verify_han_wu_regular_rankin_selberg_identification.py` checks the
standard-cube factorization, the `sigma times sigma = 1 plus Ad(sigma)`
Euler identity, and the exact cancellation in `(HWRR6)` as rational
functions of formal Satake parameters.
