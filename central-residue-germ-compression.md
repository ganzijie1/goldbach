# Central Residue-Germ Compression

## 1. The exact one-parameter specialization

Write `sigma=s_Y` for Yang's type-I deformation parameter. In the BHKM
formula take the path

`s_B=v_B=1/2`, `u_B=1/2+2 sigma`.                    `(CRGC1)`

The two spectral arguments on the BHKM side are then identically

`(s_B+u_B-1+2v_B)/2=1/2+sigma`,

`(1-s_B+u_B)/2=1/2+sigma`.                           `(CRGC2)`

For the maximal Eisenstein representation `pi=1 boxplus f`, Yang's
Rankin--Selberg factor is

`L(1/2+sigma,pi times tau)`

`=L(1/2+sigma,tau)L(1/2+sigma,f times tau)`.          `(CRGC3)`

Thus `(CRGC1)` is an exact meromorphic-parameter embedding, not merely a
match at the central point.

## 2. BHKM's two polar families coalesce

BHKM equation `P3` has possible continuous-spectrum poles at

`t=+/- i(1+s_B-u_B)/2`,

`t=+/- i(3-s_B-u_B-2v_B)/2`.                         `(CRGC4)`

On `(CRGC1)` both affine forms are exactly `1-2 sigma`. Hence the two
families coincide along the whole path:

`t=+/- i(1/2-sigma)`.                                `(CRGC5)`

This is a collision of polar germs. At `sigma=0` the two locations are
`t=+/- i/2`; if two simple factors meet there, the regularized constant
term can contain derivatives. It is therefore invalid to match the two
printed BHKM families term by term after setting all parameters to
`1/2`.

## 3. Yang's four residue tracks have only two central germs

For `pi=1 boxplus f`, trivial central characters and `omega'=1`, Yang's
sets in Proposition 4.1 reduce to

`X_(pi,1)=X_(pi,1)^+=X_(pi,1)^-={1}`.                `(CRGC6)`

The type-I and dual contour shifts therefore occur at

`R_I^+: lambda=1/2-sigma`,

`R_I^-: lambda=sigma-1/2`,

`R_dual^+: lambda=1/2`,

`R_dual^-: lambda=2sigma-1/2`.                       `(CRGC7)`

At `sigma=0`, the plus tracks meet at `lambda=1/2` and the minus tracks
meet at `lambda=-1/2`. With the Eisenstein dictionary `lambda=-it`, the
moving type-I pair in `(CRGC7)` is exactly `(CRGC5)`. The fixed/moving
dual pair reaches the same two central germs, but follows different
affine paths away from the center.

Consequently Yang's complete correction

`C_Y=J_sing-J_degen+J_degen^dagger`

`    +(R_dual^+-R_dual^-)-(R_I^+-R_I^-)`             `(CRGC8)`

must be compared as a regularized meromorphic germ. Individual residues
in `(CRGC8)` need not match an individual occurrence in BHKM `P3`.

## 4. The reduced coefficient theorem

Let `CT_0` denote Yang's Cauchy constant-term regularization at
`sigma=0`. After the regular dual test has been identified, the entire
non-generic comparison is reduced to two local assertions:

`(LG_+)` equality of the complete Laurent germ at `lambda=1/2`,

`(LG_-)` equality of the complete Laurent germ at `lambda=-1/2`.         `(CRGC9)`

Here "complete" includes the principal-character correction, scattering
normalization, degenerate terms and every Haar factor. Equality of only
the pole locations or only the residues is insufficient when colliding
simple poles create a double pole or a derivative constant term.

This replaces a six-term visual matching problem by two coefficient
identities. It does not prove `(LG_+)` or `(LG_-)`: their coefficients
still require the exact ramified test normalization. In particular, no
`(RDM)`, residue-compression identity, full Motohashi wrapper, projected
Li--Liu hypothesis or Goldbach theorem is claimed.

The derivative terms created by the collision are not independent data.
`colliding-residue-divided-difference.md` proves that the sum of two
separated simple-pole residues is the first divided difference of their
common numerator, and that its collision limit is the residue of the
resulting double pole. Hence `(LG_+)` and `(LG_-)` reduce further to
equality of the two complete numerator germs.

## 5. Source and verification

The calculation uses BHKM equations `defMaass` and `P3`, and Yang
Proposition 4.1, Proposition 4.5 and the regularization in Section 8.1.
`verify_central_residue_germ_compression.py` checks the parameter embedding,
the two BHKM affine polar forms, all four Yang residue tracks and their
central two-point collision using exact rational arithmetic.
