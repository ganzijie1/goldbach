# BFW--Han Wu Local-Test Compatibility

## 1. The same matrix-space test

Balkanova--Frolenkov--Wu work with the same local Schwartz space
`S(Mat_2(F_q))` that enters Han Wu's Motohashi distribution.  If `chi_0`
has conductor exponent `n>=1`, they set `t=varpi^(-n)` and choose

`Psi=L_(n(t))R_(n(t))phi_0`,                              `(BHW1)`

`phi_0(X)=chi_0(x_4/x_1)1_(K_0(varpi^n))(X)`.            `(BHW2)`

Because `phi_0` is a character on its compact-open support,

`phi_0*phi_0=vol(K_0(varpi^n))phi_0`,                    `(BHW3)`

so `Psi` is of positive type.  It is therefore simultaneously an
admissible local input for Han Wu's matrix-space formula and a positive
spectral selector.

## 2. Conductor-one dual weight and exact scalar

Assume the residue characteristic is odd and

`cond(chi_0)=cond(chi)=1`.                               `(BHW4)`

For `F=Q_q`, with the self-dual additive measure normalized by
`vol(Z_q)=1`, BFW's local calculation changes variables to
`x=-(u+1)`, `y=-(v+1)`.  Every nonunit shell vanishes when `m=n=1`, and
their equations `(Decomp)` and `(DecompBis)` give the exact identity

`tilde h_q(chi;Psi_(chi_0))`

` =zeta_q(1)^3 q^(-3) K_q(chi,chi_0)`

` =K_q(chi,chi_0)/(q-1)^3`,                           `(BHW5a)`

where

`g'_q(chi,chi_0)`

`=sum_(x,y in F_q^*; x,y!=-1; xy!=1)`

` bar(chi(x))chi(x+1)bar(chi(y))chi(y+1)chi_0(xy-1)`.
                                                               `(BHW5)`

This is exactly the kernel `K_q(chi,chi_0)` in
`finite-motohashi-crossing-spectrum.md`.  No comparison of asymptotic
shapes is involved: the summation domain and all five character factors
coincide.

For this raw, untwisted BFW kernel, the Steinberg--Kloosterman convolution
theorem proves

`||P_0 K_q P_0||<=2(q-1)sqrt(q)`

after the exact parity-null direction is quotiented.  This theorem remains
valid.  It must not be identified with the output-dependent Yang crossing:
the modulation `eta=lambda^2` varies with the output row, so it is not a
fixed unitary conjugation of `K_q`.

After that modulation the corrected incidence is `B_1`.  The exact
`q=113` certificate in `twisted-bfw-ramanujan-counterexample.md` disproves
the different assertion `||P B_1P||<=2sqrt(q)`.  The valid replacement for
the corrected crossing is the fourth-Schatten estimate

`||P B_1P||_(S^4)^4<<q^3`,                              `(BHW6)`

proved in `twisted-bfw-fourth-schatten-sheaf-bound.md`.  Hence the
flat-double-Mellin normalized crossing

`T_q=(q-1)^(-1)P B_1P`

satisfies `||T_q||<<q^(-1/4)`.  This is the only operator estimate used
after this correction.

## 3. The continuous degenerate term vanishes

BFW's selector lemma says the local cubic weight can be nonzero only if

`cond(pi tensor chi_0^(-1))<=n`.                         `(BHW7)`

For the principal series occurring in Han Wu's continuous degenerate
residue,

`pi=pi(|.|^s,|.|^(-s))`,                                `(BHW8)`

and ramified `chi_0` of exponent `n` gives

`cond(pi tensor chi_0^(-1))=2n>n`.                       `(BHW9)`

Hence its local weight is identically zero for every `s`.  The global
continuous degenerate term `DS(Psi)` therefore vanishes as soon as one
finite place, in particular the conductor prime `q`, carries this ramified
test.  This is an exact local projector, not a decay estimate.

The geometric degenerate term `DG` does not vanish.  Han Wu identifies it
at the center as

`DG=zeta_F^*(-1)[Res_(s=1)M_4(1,s)-Res_(s=0)M_4(1,s)]`. `(BHW10)`

These are precisely the two residue channels that must be retained and
matched to the direct and swapped Ratios terms.

Their conductor-one finite-place normalization is now explicit, not an
unknown scalar. `conductor-one-geometric-residue-jet.md` specializes BFW's
closed formula for `tilde(H)_p(s,0)` and computes its derivatives through
order three at `s=+/-1/2`. This is the complete local jet needed for BFW's
possible fourth-order endpoint poles. The value and first derivative are
parity-independent; `chi_0(-1)` enters only at orders two and three.

## 4. Consequence for `(MCGF)`

The conductor-place part of the proposed global factorization no longer
requires a new local test:

1. `(BHW1)--(BHW3)` provide a published positive-type matrix test;
2. `(BHW5)--(BHW5a)` identify its dual crossing and exact raw Haar scalar;
3. `(BHW9)` removes the continuous degenerate channel at the ramified
   place;
4. `(BHW10)` leaves two explicit geometric residues, rather than an
   uncontrolled singular remainder.

The local conductor contribution to those residues is completely fixed by
the endpoint jet above. The remaining residue task is global: combine it
with the good-prime and Archimedean germs and identify the result with the
two Ratios projections.

`arbitrary-selector-global-motohashi-factorization.md` additionally proves
that arbitrary conductor-one selector superpositions pass through the
global Euler product with their `l2` geometry intact.  The remaining work
is to identify the concrete linked Ratios legs with those synthesis
columns, construct the `0<|h|<=H` determinant register, and evaluate the
two geometric residues for that growing factorizable test with uniform
norms.  No full `(MCGF)`, `(THCC)` or projected Li--Liu hypothesis is
claimed here.

## 5. Primary sources and verification

- O. Balkanova, D. Frolenkov and H. Wu, *On Weyl's Subconvex Bound for
  Cube-Free Hecke Characters: Totally Real Case*, arXiv:2108.12283,
  equations defining the non-Archimedean test, the conductor-one proof of
  the dual-weight estimate, and the lemma on `DS(Psi)`.
- H. Wu, *On Motohashi's Formula*, arXiv:2001.09733, the centered identity
  and the residue formulas for `DG` and `DS`.

`verify_bfw_han_wu_local_test_compatibility.py` checks the raw BFW finite
kernel, its discriminant-incidence transform, its valid untwisted operator
ceiling, the exact scalar `(BHW5a)`, and the conductor inequality that
kills the continuous term. The corrected operator estimate, corrected
incidence transform and the separate counterexample are checked by the
verifiers attached to their respective notes.
