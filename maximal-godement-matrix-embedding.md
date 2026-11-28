# Maximal Godement Matrix Embedding

## 1. An isometric Schwartz-space embedding

Let `F` be a non-Archimedean local field.  Write a matrix in
`Mat_(2x3)(F)` as `[c_0 | C]`, where `c_0 in F^2` and
`C in Mat_2(F)`.  Define

`E(Psi)([c_0|C])=1_(O^2)(c_0)Psi(C)`.                 `(MGME1)`

With self-dual product measure and `vol(O)=1`,

`||E(Psi)||_2=||Psi||_2`.                             `(MGME2)`

Thus every BFW/Han Wu test in `S(Mat_2(F))` is an undistorted Yang
Godement test in `S(Mat_(2x3)(F))`.

## 2. Exact Levi restriction

Let `iota(h)=diag(1,h)` for `h in GL_2(F)`.  Yang's maximal-Eisenstein
Godement section uses the row block `(0,g')`.  Matrix multiplication gives

`(0,g')iota(h)=(0,g'h)`.                              `(MGME3)`

Therefore

`E(Psi)[(0,g')iota(h)]=Psi(g'h)`.                     `(MGME4)`

Substitution into Yang equation (6.1), with `chi=1` and `mu=0`, gives

`f_Psi(iota(h))`

`=int_(GL_2(F)) Psi(g'h) phi(g'^(-1))|det g'|^(3/2)dg'`. `(MGME5)`

Equation `(MGME5)` is precisely a `GL(2)` Godement--Jacquet convolution.
Choosing `Psi=Psi_(chi_0)` to be the BFW positive-type matrix test embeds
the published Han Wu/BFW local object into Yang's maximal Eisenstein
section without changing its matrix variable or Haar scale.

## 3. Intertwining of matrix translations

For `a,b in GL_2(F)`, put

`(L_aR_b Psi)(C)=Psi(a^(-1)Cb)`.

The embedding satisfies

`E(L_aR_b Psi)([c_0|C])`

`=E(Psi)([c_0|a^(-1)Cb])`.                            `(MGME6)`

In particular, the two unipotent translations used in the BFW test remain
literal block transformations of the final two columns.  Positive type,
orthogonality of the `chi_0` selectors and their common Haar scalar are
preserved by `(MGME1)`.

## 4. The remaining long-Weyl calculation

The Levi identity `(MGME5)` is not yet the full type-I dual weight.  Yang's
local functional evaluates the maximal-Eisenstein Whittaker function on
a long-Weyl cell.  The exact remaining local identity is

`(MEU_p) H_(E(Psi_chi0))(xi,lambda;1,0)`

`=c_p(lambda) epsilon(bar(xi))^(-1)K_p(xi,chi_0)`,    `(MGME7)`

with `c_p(lambda)` independent of `xi` and `chi_0`.  Proving `(MGME7)`
requires first expressing the generic `GL_3` Whittaker function in `f7.4`
as the maximal-parabolic Jacquet integral of the section Whittaker
functional.  Yang equation (6.3) must then be read, by (6.1), as a full
`GL_2` Godement integral; see
`yang-godement-full-group-correction.md`.  Only after both layers are
inserted can one check that the resulting matrix Mellin variables are
exactly BFW's `x,y` variables.  The earlier local theorem then controls
arbitrary selector superpositions.

The important reduction is that no new Schwartz space or new test
function has to be invented: `(MEU_p)` is an explicit unfolding of the
already published BFW matrix test inside the already published Yang
Godement section.

No `(MEU_p)`, `(YSW_p)`, `(RDM)`, `(YMWV)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 5. Verification

`verify_maximal_godement_matrix_embedding.py` checks `(MGME1)--(MGME6)`
over finite matrix models, including norm preservation, Levi restriction,
translation intertwining and selector Gram preservation.
