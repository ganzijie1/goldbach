# Integral Jacquet Generic Gauss Vanishing

## 1. Integral radial parametrization

The formulas retain a unit beta representative and the original
`gamma,rho`.  Their scale-free variables are `alpha=gamma/beta` and
`R=rho/beta` by `jacquet-central-beta-normalization.md`.

On the regular BFW matrix, take an integral Jacquet shell

`gamma=varpi^g a`, `y=varpi^(-g)Y`,

where `g>=0` and `a,Y` are units.  The lattice cutoff requires
`rho-gamma y in varpi O`; write

`rho=aY+varpi r`.                                     `(IJGV1)`

For

`D=HC^(-1)`

and `C` as in `jacquet-lattice-shell-classification.md`, direct
calculation gives

`D_12=beta(varpi^(-g-1)Yb_12+c_11)/Delta`,

`D_22=(-rb_12+varpi^gac_11)/Delta`.                   `(IJGV2)`

## 2. Generic unit-slack cell

Assume `g>=1` and `r in O^x`.  Then `D_22` is a unit.  Right multiplication
by

`k=[[1,0],[-D_21/D_22,1]] in GL_2(O)`

puts `D` in upper-triangular form:

`Dk=[[det(D)/D_22,D_12],[0,D_22]]`.

Both diagonal entries are units, so for a normalized spherical Whittaker
vector

`W_sigma(D)=psi(D_12/D_22)`.                           `(IJGV3)`

Equation `(IJGV2)` has

`D_12/D_22=A Y+B`,

`A=beta varpi^(-g-1)b_12/(-rb_12+varpi^gac_11)`,

`B=beta c_11/(-rb_12+varpi^gac_11)`,                 `(IJGV4)`

with `v(A)=-g-1` and `B in O`.

## 3. Conductor-one cancellation

Let `chi` have conductor exponent one and let `psi` have conductor `O`.
On each residue class `Y=Y_0(1+varpi t)` modulo `varpi^(g+1)`, `chi(Y)`
is constant, whereas `(IJGV4)` contributes a nontrivial additive
character in `t modulo varpi^g`.  Therefore

`int_(O^x) chi(Y)psi(D_12/D_22)dY=0`, `g>=1`,         `(IJGV5)`

on the generic cell `r in O^x`.  This is exact orthogonality, not a Weil
bound.  For `g=0`, the same integral is a conductor-one Gauss sum and need
not vanish; this is the integral shell that can contribute to the BFW
finite kernel.

The locus `r in varpi O` is not covered: there `D_22` ceases to be a unit
and the right-Iwasawa cell changes.  It must be analyzed separately rather
than labeled a boundary by fiat.

Thus all generic integral shells with `g>=1` vanish, leaving the compact
negative shell `g=-1`, the conductor-matched integral shell `g=0`, and
the nonunit-slack strata.  No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`,
projected Li--Liu hypothesis, or Goldbach theorem is claimed.

## 4. Verification

`verify_integral_jacquet_generic_gauss_vanishing.py` checks `(IJGV1)--
(IJGV4)` on rational `p`-adic lifts, verifies the right-Iwasawa matrix
identity and valuations, and evaluates the finite conductor-one class
sums for `g=1,2,3` over sampled prime fields.
