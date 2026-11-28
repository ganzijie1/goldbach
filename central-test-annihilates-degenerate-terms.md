# Central Test Annihilates the Degenerate Terms

## 1. The BHKM central test

At `s_B=u_B=v_B=1/2`, BHKM's displayed admissible test becomes

`F_0(z)=exp(z^2)(z^2-1/4)^5`

`       *prod_(j=2)^50 [z^2-(j-1/2)^2]`.             `(CTAD1)`

Indeed, the factors attached to `1-u_B` and `v_B-1` each contribute
`(z^2-1/4)^2`, while the `j=1` factor contributes one more copy.
Therefore

`ord_(z=+/-1/2) F_0=5`.                              `(CTAD2)`

The remaining factors and `exp(z^2)` are nonzero at both endpoints.

## 2. Exact realization in Han Wu's formula

By `archimedean-dual-weight-realization.md`, there is a real Schwartz
matrix test `Psi_infinity` whose BFW/Han Wu dual weight is exactly

`tilde(h)_infinity(z,0)=F_0(z)`.                      `(CTAD3)`

At every odd conductor prime use the conductor-one BFW test. Its
normalized geometric factor `tilde(H)_p(z,0)` is holomorphic at
`z=+/-1/2` by the explicit formula and jet in
`conductor-one-geometric-residue-jet.md`. At good finite primes the
normalized factor is `1`.

## 3. The geometric residue is zero

Over `Q`, BFW write the complete geometric degenerate term as

`DG(Psi)=sum_(sign=+/-) sign Res_(z=sign/2)`

` [zeta(1/2+z)^2 zeta(1/2-z)^2`

`  *tilde(h)_infinity(z,0) prod_(p|U)tilde(H)_p(z,0)]`, `(CTAD4)`

up to a fixed nonzero discriminant scalar. At `z=1/2`, only
`zeta(1/2+z)^2` has a pole, of order two; at `z=-1/2`, only
`zeta(1/2-z)^2` has a pole, also of order two. Equations
`(CTAD2)--(CTAD3)` therefore leave a zero of order at least three at both
points. Hence

`DG(Psi)=0`.                                          `(CTAD5)`

This is exact annihilation, not a bound.

## 4. The continuous degenerate term is also zero

At any conductor-one finite place, BFW's selector lemma gives

`cond(pi(|.|^w,|.|^(-w)) tensor chi_0^(-1))=2>1`.    `(CTAD6)`

Therefore the local continuous degenerate weight is identically zero for
all `w`, and

`DS(Psi)=0`.                                          `(CTAD7)`

Combining `(CTAD5)` and `(CTAD7)`, the Han Wu/BFW centered Motohashi
identity for this central test has no degenerate contribution.

## 5. Consequence and scope

This closes the non-generic distributions for the specific admissible
central test `(CTAD1)`. No matching of individual Yang/BHKM residues is
needed on this route: the two geometric residues and the continuous term
are annihilated before estimating the regular spectrum.

The remaining theorem is the direct-side one: identify the regular
spectral transform of the same factorizable matrix test with the generic
Rankin--Selberg map carrying the corrected `B_1` incidence block, with the
determinant register and growing coefficient legs in their natural Grams.
This note does not prove that regular-test identity, the full Motohashi
wrapper, the projected Li--Liu hypothesis or Goldbach.

## 6. Verification

`verify_central_test_annihilates_degenerate_terms.py` checks the exact
factor multiplicity at both endpoints, the nonvanishing of every other
factor, and the zero-minus-pole order ledger `5-2=3`.
