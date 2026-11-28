# Twisted BFW Projective-Modulation Kernel

## 1. The matrix-test character shift

Let `kappa` denote the inducing character multiplying `det C`, and let
`chi_0` be the BFW matrix-test character.  In the regular conductor-one
chart,

`det C=z^2u`, `phi_0(C)=bar(chi_0)(u)`,

up to factors independent of the projective variables.  The change
`u=(1+x+y)^(-1)` therefore gives

`kappa(u)bar(chi_0)(u)=(chi_0 bar(kappa))(1+x+y)`.       `(TBPM1)`

Thus the selector entering the finite BFW kernel is not `chi_0` by
itself but

`psi=chi_0 bar(kappa)`.                                `(TBPM2)`

The remaining factor `kappa(z^2)` belongs to the separate central
Mellin/Tate coordinate.  It is not discarded here.

## 2. The projectively twisted kernel

For multiplicative characters `lambda,psi,eta` of `k^x`, extend every
character by zero at zero and put

`A_lambda(x)=bar(lambda)(x)lambda(1+x)`.                `(TBPM3)`

The shell calculations produce a modulation by the BFW projective
coordinate

`r=(1+x)/y`.

It must be composed with the matrix kernel before taking a norm.  The
resulting finite sum is

`T(lambda,psi;eta)`

` =sum_(x,y in k) A_lambda(x)A_lambda(y)psi(1+x+y)`

`                    *eta(1+x)bar(eta)(y)`.             `(TBPM4)`

On the support of the two shifted-character factors, the last line is
exactly `eta((1+x)/y)`.  Formula `(TBPM4)` also gives a canonical
zero-extended definition on the excluded divisors.

This is the correct warning against treating the shell modulation as a
global scalar.  For fixed output it is a norm-one translation of Mellin
labels, but its label may depend on the output character, so its
composition with the BFW crossing must be evaluated.

## 3. Exact two-Jacobi--Gauss factorization

Fix a nontrivial additive character `e` of `k`.  Define

`F_(lambda,eta)(a)`

` =sum_x bar(lambda)(x)(lambda eta)(1+x)e(ax)`,          `(TBPM5)`

`G_(lambda,eta)(a)`

` =sum_y overline(lambda eta)(y)lambda(1+y)e(ay)`.      `(TBPM6)`

If `psi` is nonprincipal, finite Fourier inversion gives the exact
identity

`T(lambda,psi;eta)`

` =tau(bar(psi))^(-1) sum_(a in k^x)`

`      bar(psi)(a)e(a)F_(lambda,eta)(a)G_(lambda,eta)(a)`, `(TBPM7)`

where `tau(bar(psi))=sum_(a in k^x)bar(psi)(a)e(a)`.
Thus the projective modulation does not create an arbitrary dense tensor:
it changes the two shifted-character Fourier vectors in opposite
directions and leaves a one-dimensional Mellin contraction.

The principal selector must be treated separately.  With
`epsilon(s)=1_(s!=0)`, universal Fourier inversion yields

`T(lambda,epsilon;eta)`

` =q^(-1)[(q-1)F(0)G(0)`

`            -sum_(a in k^x)e(a)F(a)G(a)]`.            `(TBPM8)`

The `a=0` term in `(TBPM8)` is real and cannot be removed by the
nonprincipal Gauss formula.

## 4. Consequence for the local frontier

For the surviving Yang--Jacquet shells, `eta` is the character found in
`unit-R-shell-character-diagonalization.md` or
`positive-R-resonant-character-diagonalization.md`, while `(TBPM2)`
supplies the selector.  The local comparison has therefore been reduced
to the singular-value analysis of the explicit hypergeometric family
`(TBPM7)--(TBPM8)`, together with the independent `z`-Mellin factor and
the positive-R Satake boundary.

The factorization is exact, but it does not by itself prove that the
twisted family has the same norm as the untwisted BFW operator.  That
requires a common character-label matrix and its Gram operator.  No full
`(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu hypothesis, or
Goldbach theorem is claimed.

## 5. Verification

`verify_twisted_bfw_projective_modulation_kernel.py` exhausts character
labels over sampled prime fields.  It checks the matrix-test shift,
the projective-ratio identity, the direct double sum against `(TBPM7)`
for every nonprincipal selector, and the principal correction `(TBPM8)`.

