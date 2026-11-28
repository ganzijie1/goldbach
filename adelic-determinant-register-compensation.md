# Adelic Determinant-Register Compensation

## 1. Local shells are not global test summands

For an odd prime `q` and `h in F_q^*`, the sets

`S_h={X in Mat_2(Z/q^2 Z): det X=q h (mod q^2)}`       `(ADRC1)`

are pairwise disjoint.  Therefore their indicator functions are orthogonal
in the finite local `L^2` space.  This is the exact statement proved in
`valuation-one-determinant-shell-spectrum.md`.

It does not by itself imply that the corresponding terms are orthogonal
summands of Han Wu's global Motohashi test.  The rank-two part of his kernel
is

`K_K(x,y)=sum_(xi in GL_2(Q)) Psi(x^(-1) xi y)`.       `(ADRC2)`

All nonsingular rational matrices form one
`GL_2(Q) x GL_2(Q)` orbit.  If `M_1` has determinant `q` and

`a(h)=diag(h,1)`, `M_h=a(h)M_1`,                      `(ADRC3)`

then `det M_h=hq` and

`Psi(x^(-1)M_h y)=Psi((a(h)^(-1)x)^(-1)M_1y)`.       `(ADRC4)`

Since `a(h)` is rational, left translation by it is trivial on
`GL_2(Q)\GL_2(A)`.  Equivalently, reindexing `xi -> a(h)xi` is a
bijection of the sum in `(ADRC2)`.  Thus the unweighted automorphic kernel
does not contain `h` as an independent rank-two orbit label.

The label survives only because the Ratios problem inserts entry weights,
dyadic cutoffs and linked Euler polynomials that are not invariant under
`M -> a(h)M`.  Moving the factor `h` into the `q`-adic component also moves
its inverse through the Archimedean component and every finite place
dividing `h`.  This is the adelic compensation that a correct wrapper must
retain.

## 2. What finite linearity does and does not prove

If all places away from `q` had one common test `Psi^q`, then any finite
superposition would still be a single pure tensor:

`sum_h c_h(Psi_(h,q) tensor Psi^q)`

` =(sum_h c_h Psi_(h,q)) tensor Psi^q`.               `(ADRC5)`

The local sum is compactly supported and locally constant, so `(ADRC5)` is
a valid Schwartz--Bruhat test.  There is no formal obstruction coming from
the phrase "factorizable test".

For the arithmetic determinant family, however, the away-from-`q` factor
is not common.  The relation

`m z-n l=hq`                                          `(ADRC6)`

couples `h` to the two Mobius legs, both smooth numerator legs and the
Archimedean support.  Rational compensation changes those factors.  Hence
`(ADRC5)` cannot be used to promote the local orthogonality of `(ADRC1)`
to a global `H^0` bound.

This distinction also explains why the BFW conductor test and the
valuation-one shell should not be intersected as subsets of the same
matrix variable.  The BFW test is supported on matrices of unit
determinant before the left/right unipotent translations.  In `(ADRC2)`,
the condition `v_q(det xi)=1` is reconciled with that support by the
determinant ratio `det(y)/det(x)`.  The lift quotient is carried by the
outer torus variables and their Mellin characters, not by replacing the
BFW test with `1_(S_h)`.

## 3. The global quantitative control already proved

After determinant lifting and Poisson summation, the two short registers
are the lift `j` and the Poisson frequency `k` in

`e_v(q j k bar(u))`, `j,k asymp H`.                   `(ADRC7)`

The exact BHKM dictionary is recorded in
`bhkm-yang-forward-phase-embedding.md`.  On the generic spectral side,
`rankin-selberg-translated-whittaker-energy.md` realizes these registers
by the translated local sample `Z_p(V,J,K)`.  Its global square energy is

`sum_(v,j,k)|Omega(v,j,k)|^2 << H (XH)^epsilon`.       `(ADRC8)`

Thus the currently proved global wrapper cost of the short determinant and
frequency registers is `H^(1/2+o(1))`, not a consequence of the local
disjointness in `(ADRC1)`.  With the corrected conductor block

`||T_q|| << q^(-1/4+o(1))`,                           `(ADRC9)`

this leaves

`omega=1/4-(3/2)(9/554)=125/554>0`.                  `(ADRC10)`

No additional cardinality factor in `h` may be charged once `(ADRC8)` is
used, because `j` is already one of the summed Rankin--Selberg sample
coordinates.

## 4. Exact remaining compensation identity

The final arithmetic statement in this route can now be posed without an
independent determinant-orbit fiction.

`(ADRC)` After the direct, swapped and Poisson-zero projections are removed,
the adelically compensated family attached to `(ADRC6)` and its Poisson
frequency has a regular cross-Gram factorization

`C_H=A_H^* U_H T_q V_H B_H`,                          `(ADRC11)`

where:

1. the conductor component of `T_q` is the corrected output-dependent
   incidence block `P B_1 P/(q-1)`;
2. the factors at primes dividing `h`, and the Archimedean rescaling forced
   by `(ADRC4)`, are exactly the translated Hecke--Mobius and
   Rankin--Selberg samples already used in `(ADRC8)`;
3. `U_H,V_H` consist only of the proved Mellin, Hankel, character and
   Whittaker restriction maps, with
   `||U_H||||V_H|| << H^(1/2+o(1))`;
4. no term is estimated before the two Ratios main projections are
   subtracted.

The compensation and Hecke interpolation in item 2 are now proved at every
place away from `q` in
`lift-frequency-rankin-selberg-translate-dictionary.md`: the BHKM variables
are exactly the `GL(3) x GL(2)` translates used in the sample-energy
theorem.  The complete conductor-local equality `(CMEU_q)` between the
long-Weyl/Jacquet distribution and `T_q`, including its boundary germs, is
now proved in `sakellaridis-torus-kuznetsov-closure-audit.md`.

What is not yet proved is the global arithmetic-test intertwiner `(GATI)`
isolated in `global-compensated-assembly-audit.md`: one must construct the
same adelic matrix test on both sides and prove that its centered geometric
unfolding is the determinant-lift sum while its regular spectral unfolding
is the translated Rankin--Selberg vector.  Prime-by-prime local identities
do not construct that correlated global synthesis map.

If `(ADRC)`, equivalently its remaining `(GATI)` content, is proved,
`(ADRC9)--(ADRC10)` give the required positive-power
two-leg canonical-correlation estimate.  This note corrects the wrapper
interface; it does not prove `(ADRC)`, the projected Li--Liu hypothesis or
Goldbach.

## 5. Sources and verification

- H. Wu, *On Motohashi's Formula*, arXiv:2001.09733, especially the kernel
  `K_K(x,y)` and the rank-one/rank-two orbit decomposition.
- O. Balkanova, D. Frolenkov and H. Wu, *On Weyl's Subconvex Bound for
  Cube-Free Hecke Characters: Totally Real Case*, arXiv:2108.12283, for the
  conductor-one matrix test and its dual weight.

`verify_adelic_determinant_register_compensation.py` checks the determinant
scaling, the kernel change of variables on exact rational matrices, local
shell orthogonality, finite Mellin unitarity and the endpoint exponent in
`(ADRC10)`.
