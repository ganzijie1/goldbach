# BFW--Jacquet Lattice Incidence

## 1. Regular translated lattice

The calculations below use a unit representative `beta` and the original
variables `gamma,rho`.  By `jacquet-central-beta-normalization.md`, their
scale-free meanings are `alpha=gamma/beta`, `R=rho/beta`; for unit beta,
`v(gamma)=v(alpha)` and `rho` is a unit exactly when `R` is.  The displayed
formulas retain beta rather than silently setting it to one.

On the conductor-one BFW regular chart write

`C=[[c_11,varpi^(-1)b_12],[varpi b_21,c_22]]`,        `(BJLI1)`

where all four displayed coefficients are units and `det C` is a unit.
The corrected maximal-parabolic Jacquet first column is

`Cq`, `q=(-gamma/beta,(rho-gamma y)/beta)^t`,         `(BJLI2)`

with `beta,rho in O^x`.  This note resolves its two first conductor
shells.  The second one is the shell that carries the nontrivial additive
character.

## 2. Integral shell

If `gamma,y in O`, then both coordinates of `q` are integral.  The second
coordinate of `Cq` is automatically integral, while the first is integral
if and only if

`rho-gamma y=0 mod varpi`.                            `(BJLI3)`

Thus, for unit `rho`, the integral shell is empty when `y=0 mod varpi`;
when `y` is a unit it selects the unique residue
`gamma=rho y^(-1)`.  With the standard additive character of conductor
`O`, however, `bar(psi)(gamma)=1` on this shell.  It is an incidence
selector but not the conductor-one Fourier phase.

## 3. First ramified shell

Put

`gamma=varpi^(-1)a`, `a in O^x`, and `y=varpi Y`, `Y in O`.

Then

`q=(-varpi^(-1)a/beta,(rho-aY)/beta)^t`.              `(BJLI4)`

The second coordinate of `Cq` is again automatically integral.  The
first coordinate equals

`varpi^(-1)beta^(-1)`

`  *[-a c_11+b_12(rho-aY)]`,

and hence the cutoff is exactly

`a(c_11+b_12Y)=b_12rho mod varpi`.                    `(BJLI5)`

If `c_11+b_12Y` is nonzero, `(BJLI5)` selects the unique unit

`a=b_12rho/(c_11+b_12Y)`.                             `(BJLI6)`

If the denominator vanishes, there is no solution because `b_12rho` is a
unit.  Therefore the moving lattice becomes a rank-one finite-field
incidence selector, with one excluded divisor, rather than a radial
cutoff.

Normalize `psi(varpi^(-1)r)=e_p(r)` on residue representatives.  The
Jacquet phase on the selected shell is then

`bar(psi)(gamma)=e_p(-a)`,                            `(BJLI7)`

which is exactly the middle additive phase in the BFW two-Fourier normal
form.  This identifies the origin of that phase without yet identifying
the two shifted-character vectors on its sides.

## 4. Consequence for `(GJH_p)`

The regular local comparison no longer needs an arbitrary
matrix-dependent cutoff estimate.  On the first ramified shell, it needs
the following exact operations:

1. use `(BJLI5)` to eliminate `a` (or `Y`) and retain the phase
   `e_p(-a)`;
2. express `c_11/b_12` in the BFW coordinates
   `u,X,y_0` and match the two remaining character factors with
   `A_chi(x)=bar(chi)(x)chi(x+1)`;
3. show that the integral shell `(BJLI3)` and the denominator divisor in
   `(BJLI6)` lie in the projected residual/boundary sector;
4. keep the Whittaker shell index explicit until it is proved to be zero.

Equations `(BJLI5)--(BJLI7)` establish the BFW middle Fourier phase, but
not the full operator identity `(GJH_p)`.  No `(MEU_p^diag)`, `(THCC)`,
projected Li--Liu hypothesis, or Goldbach theorem is claimed.

## 5. Verification

`verify_bfw_jacquet_lattice_incidence.py` samples every relevant residue
on regular matrices over several prime fields and checks the p-adic
integrality conditions directly over rational lifts.  It verifies the
integral selector `(BJLI3)`, the ramified selector `(BJLI5)`, uniqueness
and the denominator boundary.
