# Positive-R Boundary Satake Channel

## 1. First nonunit normalized diagonal sector

Use the central-normalized variables of
`jacquet-central-beta-normalization.md`.  Let

`R=varpi^m R_0`, `m>=1`, `R_0 in O^x`,

and take the negative conductor shell

`alpha=varpi^(-1)a`, `y=varpi Y`, `a in O^x`.         `(PRBS1)`

For the regular BFW matrix `C`, the cutoff `Cq in O^2` with

`q=(-varpi^(-1)a,R-aY)^t`

is equivalent modulo `varpi` to

`c_11+b_12Y=0`.                                       `(PRBS2)`

Thus the nonunit `R` sector is supported on the unique residue

`Y=-c_11/b_12`.                                       `(PRBS3)`

This is precisely the denominator divisor that had no solution when
`R` was a unit.

## 2. Whittaker radial coefficient

Put

`S=c_11+b_12Y`, `T=b_21+c_22Y`.

On `(PRBS2)`, `S in varpi O`, while

`T=-Delta/b_12 mod varpi`                             `(PRBS4)`

is a unit.  For `D=H_0C^(-1)`, the exact entries satisfy

`D_11=-varpi T/Delta in varpi O`,

`D_12=S/Delta in varpi O`,

`D_21=(R c_22-aT)/Delta in O^x`,

`D_22=varpi^(-1)(-Rb_12+aS)/Delta in O`.              `(PRBS5)`

Hence `D` is integral with a primitive bottom row, while

`v(det D)=v(-R/Delta)=m`.                             `(PRBS6)`

Right `GL_2(O)` reduction puts it in the dominant Iwasawa cell with
diagonal valuations `(m,0)`.  Therefore a normalized spherical vector
contributes the radial Casselman--Shalika coefficient

`W_sigma(diag(varpi^m,1))`,                           `(PRBS7)`

not the compact value `1`.

For each `m>=1`, `(PRBS3)` is a one-residue boundary channel.  The infinite
radial sequence `(PRBS7)` is summed exactly in
`positive-R-boundary-satake-resummation.md`: with the Tate weight from the
complete ledger it is

`L_p(1/2+a,sigma tensor theta)-1`.

It is therefore an outside diagonal multiplier with subpower squarefree
cost, not a new dense crossing.  Its fixed Haar/Jacobi scalar and final
residue assignment still require exact normalization matching.

No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 3. Verification

`verify_positive_R_boundary_satake_channel.py` exhausts the residue
cutoff, then checks `(PRBS4)--(PRBS6)` over rational `p`-adic lifts for
several positive radial depths.
