# Integral Jacquet Nonunit-Slack Support Vanishing

## 1. Complement of the generic Gauss cell

As in the preceding shell modules, the formulas retain a unit beta
representative; their scale-free variables are `alpha=gamma/beta` and
`R=rho/beta`.

Use the integral-shell parametrization

`gamma=varpi^g a`, `y=varpi^(-g)Y`,

`rho=aY+varpi r`, `g>=1`,

with `a,Y,rho` units.  The generic cell `r in O^x` vanishes by
`integral-jacquet-generic-gauss-vanishing.md`.  Suppose now

`r in varpi O`.                                       `(IJNS1)`

The lower row of `D=HC^(-1)` is

`D_21=varpi(r c_22-varpi^g a b_21)/Delta`,

`D_22=(-r b_12+varpi^g a c_11)/Delta`.                `(IJNS2)`

Since `g>=1` and `(IJNS1)` holds,

`D_21 in varpi^2O`, `D_22 in varpi O`.                `(IJNS3)`

## 2. Spherical support obstruction

Let `m>0` be the minimum valuation of the nonzero entries in the bottom
row.  Elementary column operations give `k in GL_2(O)` such that

`Dk=[[delta_1,*],[0,delta_2]]`,

with `v(delta_2)=m`.  Since `det D=-beta rho/Delta` is a unit,

`v(delta_1)=-m`.                                      `(IJNS4)`

After removing the upper-unipotent coordinate, the diagonal ratio has
valuation

`v(delta_1/delta_2)=-2m<0`.                           `(IJNS5)`

For the normalized spherical `GL_2` Whittaker newvector with upper
unipotent character, Casselman--Shalika support is the dominant cone:

`W_sigma(diag(varpi^n,1))=0` for `n<0`.

Equations `(IJNS4)--(IJNS5)` therefore imply

`W_sigma(D)=0`                                        `(IJNS6)`

throughout the nonunit-slack cell.

Together with the generic Gauss cancellation, `(IJNS6)` removes every
integral shell `g>=1`.  The only regular conductor-relevant Jacquet shells
left are:

1. `g=-1`, where the moving lattice supplies `e_p(-a)` and `D in GL_2(O)`;
2. `g=0`, where the Whittaker phase has conductor one and can supply the
   remaining finite Gauss transform.

This is a shell reduction, not yet the equality of the resulting `g=-1`
and `g=0` sums with the full BFW kernel.  Nonregular matrices are also
outside the statement.  No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`,
projected Li--Liu hypothesis, or Goldbach theorem is claimed.

## 3. Verification

`verify_integral_jacquet_nonunit_support_vanishing.py` checks the exact
lower-row formulas, divisibilities, unit determinant, and the resulting
negative diagonal-ratio valuation over rational `p`-adic lifts, including
the cases where one lower-row entry has extra cancellation.
