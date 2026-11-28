# Sakellaridis Torus--Kuznetsov Closure Audit

## 1. The exact local transfer theorem

Let `F` be a local field, `G=PGL_2(F)`, `A` the split diagonal torus and
`(N,psi)` the Whittaker subgroup.  Sakellaridis proves a topological
isomorphism

`T:S^-_(L(Std,1/2)^2)((N,psi)\G/(N,psi))`

`  ->S(A\G/A)`.                                         `(STK1)`

In the common affine-line coordinate it is the explicit operator

`T=F_(Id,1) o F_(Id,1)`,                               `(STK2)`

where `F_(Id,1)` is multiplicative convolution with

`D_1(x)=psi(x)|x|d^x x=psi(x)dx`.                      `(STK3)`

The theorem includes all singular germs.  In particular, the logarithmic
germ at infinity on the nonstandard Kuznetsov side is mapped to the two
singular torus germs; it is not an identity only on the regular orbit.

For every tempered representation `pi`, with `I_pi` the split-torus
relative character and `J_pi` the Kuznetsov relative character,

`T^* I_pi=J_pi`.                                       `(STK4)`

At an unramified non-Archimedean place, the basic-vector normalization is

`T(h f_L)=zeta_F(1)^2 h f_A`.                          `(STK5)`

Thus the scalar is fixed by the theorem and is not an unspecified Haar
constant.

## 2. Placement of the BFW matrix test

For `Psi in S(Mat_2(F))` supported on `GL_2(F)`, BFW form the central
quotient

`phi(g)=|det g| int_(F^x)Psi(zg)|z|^2d^x z`.           `(STK6)`

Its image in `S(A\G/A)` is denoted `f_A(Psi)`.  The two BFW local weights
are the two standard descriptions of this same quotient:

1. `h(pi;Psi)=I_pi(f_A(Psi))` is its relative spectral transform;
2. `tilde h(chi;Psi)` is the Mellin transform of its affine-base orbital
   integral.

Consequently there is a unique nonstandard Kuznetsov test

`f_W(Psi)=T^(-1)f_A(Psi)`                               `(STK7)`

and `(STK4)` gives

`J_pi(f_W(Psi))=h(pi;Psi)`.                            `(STK8)`

This is the non-elementary uniqueness statement needed by the regular
Motohashi channel.  It proves that the regular spectral weight and the
BFW dual kernel are not two independently chosen local tests.

## 3. Conductor-one scalar and the finite crossing

Take `F=Q_q`, `q` odd, and BFW characters `chi,chi_0` both of conductor
one.  All nonunit terms in BFW `(DecompBis)` vanish.  Every surviving pair
of residue classes has additive mass `q^(-2)`, while the outside factor is
`zeta_q(1)^3q^(-1)`.  Therefore

`tilde h_q(chi;Psi_(chi_0))`

` =zeta_q(1)^3q^(-3)K_q(chi,chi_0)`

` =K_q(chi,chi_0)/(q-1)^3`.                            `(STK9)`

The raw kernel `K_q` is not yet the corrected crossing used by the Yang
ledger.  Composing it with the already proved output-dependent projective
modulation `eta=lambda^2` gives `M_1`.  The finite double Mellin identity
proved in `twisted-bfw-incidence-correspondence.md` is

`M_1=F B_1F^T`, `U=(q-1)^(-1/2)F`,                    `(STK10)`

so

`tilde H_q^corr=(q-1)^(-2)U B_1U^T`.                  `(STK11)`

Here `tilde H_q^corr` means the raw matrix in `(STK9)` after the exact
Yang character modulation.  The distinction is essential: `K_q` and
`M_1` are not equal entry by entry, even though the modulation introduces
no new radial size or Haar power.

The canonical crossing used by the global Gram ledger is

`T_q=(q-1)^(-1)P B_1P`.                               `(STK12)`

This last normalization is also exact.  Normalize multiplicative Haar
measure by `vol(O^x)=1`.  The `q-1` residue-class idempotents in `O^x`
are orthogonal and each has squared norm `(q-1)^(-1)`.  Hence the source
and target synthesis Grams of the two residue legs are

`G_in=G_out=(q-1)^(-1)I`.                              `(STK12a)`

Whitening `(STK11)` on both sides gives

`G_out^(-1/2) tilde H_q^corr G_in^(-1/2)`

` =(q-1)^(-1)U B_1U^T`.                               `(STK12b)`

The normalized Mellin matrix `U` takes the principal character to the
constant residue vector and its orthogonal complement to the mean-zero
space.  Thus `(STK12b)`, after the principal/boundary projection, is
unitarily equivalent to `(STK12)`.  The formerly missing factor `q-1` is
exactly the two-sided Gram whitening factor, not an extra local theorem.

## 4. What the transfer theorem closes

The theorem closes three formerly separate issues:

1. the torus and Kuznetsov regular tests are related by a proven
   topological isomorphism, not by a conjectural analogy;
2. all boundary germs are carried by the same isomorphism, so a separate
   shell-by-shell boundary assignment is unnecessary once the concrete
   test is identified;
3. relative characters match exactly, and the unramified normalization
   is the published factor `zeta_F(1)^2`.

It also corrects the role of Jacquet's standard Hankel transform.  The
operator relevant to the BFW `A\G/A` comparison is `(STK2)`, whose
nonstandard Kuznetsov space contains two standard `L`-factors.  Jacquet's
`GL_2` standard Hankel transform descends matrix Fourier transform between
two Kuznetsov spaces carrying one standard factor.  The two operators have
parallel two-Fourier formulas but are not interchangeable.

## 5. Conductor-local closure

For the concrete Yang/BHKM long-Weyl section the required diagram is

`f_Y(Psi_(chi_0)) = f_W(Psi_(chi_0))=T^(-1)f_A(Psi_(chi_0))`. `(STK13)`

The open-cell birational map, unit Jacobian on the conductor-one shell,
Whittaker value `1`, vanishing negative shells and the complete positive
radial resummation prove equality on the regular affine base with the
character orientations in `(STK10)`.  Equations `(STK9)--(STK12b)` fix
the remaining scalar.  Since `(STK1)` is a topological isomorphism of the
full orbital-integral spaces and regular orbital integrals are dense, the
singular germs are then forced; they are not additional choices.

Therefore `(STK13)` and the Gram-normalized conductor identity

`(CMEU_q): C_q^white ~= (q-1)^(-1)P B_1P`              `(STK14)`

hold, where `~=` denotes the explicit normalized Mellin transforms,
character inversion/permutation and diagonal Tate phases already recorded
in the shell ledger.  These are unitary or Gram-whitened identifications,
not losses.

This closes the conductor-local regular distribution.  It does not by
itself prove the compensated global identity `(ADRC11)`, the projected
Li--Liu hypothesis or Goldbach; those require a fresh global assembly
audit.  It also rules out using the superficially similar Jacquet Hankel
operator in place of the torus transfer.

## 6. Primary sources and verification

- Y. Sakellaridis, *Beyond Endoscopy for the Relative Trace Formula I:
  Local Theory*, Theorems 5.1 and 5.4.
- Y. Sakellaridis, *Beyond Endoscopy for the Relative Trace Formula II:
  Global Theory*, Theorem 7.1 on matching relative characters.
- Y. Sakellaridis, *Transfer Operators and Hankel Transforms Between
  Relative Trace Formulas I: Character Theory*, Section 4.5.
- O. Balkanova, D. Frolenkov and H. Wu, *On Weyl's Subconvex Bound for
  Cube-Free Hecke Characters: Totally Real Case*, equations `(Decomp)` and
  `(DecompBis)`.

`verify_sakellaridis_torus_kuznetsov_closure.py` checks the exact
conductor-one scalar, the corrected finite Mellin/incidence scaling, the
two-sided Gram whitening identity and the nonvanishing Mellin multipliers
of the two Fourier convolutions on every nonprincipal residue character
for sampled odd primes.
