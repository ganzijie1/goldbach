# Maximal-Eisenstein Hankel Reduction

## 1. Long-Weyl involution on Yang's type-I slice

Let

`w=[[0,0,1],[0,1,0],[1,0,0]]`,

`A(z)=diag(z,1,1)`, `B(y)=I_3+yE_21`, and `g_Y(z,y)=A(z)B(y)w`.

Yang's local type-I dual period evaluates `W_(phi^iota)` on `g_Y(z,y)`.
Since `phi^iota(g)=phi(w g^iota)` and `g^iota=(g^(-1))^t`, direct
matrix multiplication gives

`z w g_Y(z,y)^iota=[[z,0,0],[0,z,0],[0,-y,1]]=:g_0(z,y)`. `(MEHR1)`

Thus, up to the central-character multiplier `omega(z)^(-1)`, the dual
Whittaker value is the original Whittaker function evaluated on `g_0`.
This justifies the dual slice used in
`yang-dual-slice-gauss-selector.md`; it is not an ad hoc replacement of
Yang's long-Weyl cell.

## 2. Exact collapse at the section-Whittaker layer

Write `g'=[[a,b],[c,d]]` and regard `(0,g')` as a `2 x 3` matrix. Then

`(0,g')g_0(z,y)`

`=[[0,az-by,b],[0,cz-dy,d]]`

`=[0 | g' h(z,y)]`,

`h(z,y)=[[z,0],[-y,1]]`.                              `(MEHR2)`

For the isometric embedding

`E(Psi)([c_0|C])=1_(O^2)(c_0)Psi(C)`,

equation `(MEHR2)` implies the literal identity

`E(Psi)((0,g')g_0(z,y))=Psi(g'h(z,y))`.                `(MEHR3)`

Substitution into the Whittaker functional of the **induced section** gives

`W_f(g_0(z,y))`

`=c(z,y) int_(GL_2) Psi(g'h(z,y))`

`  W_sigma(g'^(-1)) M(z,y,g') dg'`.                  `(MEHR4)`

The full-group domain is forced by Yang's preceding Godement formula
(6.1): applying the Whittaker functional to its `GL_2`-valued integrand
does not change the domain of integration.  The printed quotient
`G'(F_v)/N'(F_v)` in (6.3) cannot be read literally, because its displayed
integrand is not right-`N'`-invariant.  This source-level correction and the
exact full-group change of variables are audited separately in
`yang-godement-full-group-correction.md`.

This is not yet the generic `GL_3` Whittaker function in Yang (7.4).
Between `(MEHR4)` and that function lies the two-variable
maximal-parabolic Jacquet integral with open representative `w_1w_2`.
After inserting it, the actual matrix is

`[g'(rho,0)^t | g'[[-beta y,beta],[rho-gamma y,gamma]]]`,

not `[0|g'h(z,y)]`.  The complete corrected reduction is proved in
`maximal-parabolic-jacquet-matrix-reduction.md`.

## 3. The exact remaining local theorem

BFW's matrix-space dual distribution is

`h_tilde_xi(Psi)=zeta_F(1)^4 int_(F^4) Psi(X)`

` xi(x_1 x_4/(x_2 x_3)) |x_1x_2x_3x_4|^(-1/2) dX`,   `(MEHR5)`

on the regular locus, with the equivalent invariant formulation in BFW
Proposition 2.6.  For their conductor-one translated `K_0(varpi)` test,
BFW compute `(MEHR5)` as the five-factor kernel

`bar(xi(x))xi(x+1)bar(xi(y))xi(y+1)chi_0(xy-1)`.       `(MEHR6)`

The desired comparison is

`(GJH_p)  Y_(sigma,xi)(Psi_chi0)`

`=d_out(sigma,xi) h_tilde_xi(Psi_chi0)d_sel(chi_0)+B_(xi,chi_0)`, `(MEHR7)`

where `B` is supported on the principal, singular-determinant, or omitted
boundary orbits.  The desired regular statement is obtained after projecting
these explicitly listed channels.

The local Godement--Jacquet functional equation gives the correct mechanism
for `(MEHR7)`: the `W_sigma` convolution is a Hankel transform whose
multiplicative Mellin transform is diagonal with multiplier
`gamma(s,sigma tensor xi,psi)`.  In the present conductor-one situation,
`sigma` is unramified and `xi` is ramified, so its local `L`-factor is one;
the remaining gamma/epsilon value is an output-diagonal scalar and is removed
by natural Gram whitening.

What is not yet proved is that the maximal-parabolic Jacquet integral,
Yang's two outer Tate transforms and the first-column cutoff together give
exactly the two multiplicative Fourier convolutions of the standard
Godement--Jacquet Hankel transform on every regular fiber.  The shell index
and all boundary divisors must also be identified.  These are genuine
operator obligations in `(GJH_p)` and cannot be replaced by a formal appeal
to the functional equation.

## 4. Consequence and scope

Equations `(MEHR1)--(MEHR4)` prove the long-Weyl involution and the section-
level Godement collapse.  They do not prove that the complete type-I matrix
is `Psi(g'h)`.  After the Jacquet layer, the extra first-column cutoff
exposed in `maximal-parabolic-jacquet-matrix-reduction.md` must be retained.
Ramified normalization whitening still removes diagonal constants, but not
that coupling, off-diagonal mixing, shell changes or boundary terms.

No `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu hypothesis, or
Goldbach theorem is claimed.

## 5. Verification

`verify_maximal_eisenstein_hankel_reduction.py` checks `(MEHR1)--(MEHR3)`
over many prime fields and checks the finite cyclic-group fact that convolution
is diagonalized by multiplicative characters.  The latter is a model of the
Mellin mechanism, not a proof of the p-adic identification `(MEHR7)`.
