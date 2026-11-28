# Conductor-One Unit-Shell Normalization

## 1. Ramification forces the unit shell

Let `c(xi)=c(chi_0)=1`.  In BFW's valuation decomposition of the dual
matrix distribution, every term with `(k,l)!=(0,0)` vanishes in the case
`m=n=1`.  The surviving regular term is therefore supported on residue
classes for which

`z,u,x,y,1+x,1+y,1+x+y in O^x`,                     `(CUSN1)`

before BFW's final change of variables.  In the equivalent five-factor
form this is

`x,y,x+1,y+1,xy-1 in k^x`.                           `(CUSN2)`

The omitted divisors are precisely the principal/boundary incidence
channels of the finite crossing operator.

## 2. All open-cell modulus factors are constant

The BFW matrix chart

`M_B=[[zu,zy],[zux,z(1+xy)]]`

has

`det(M_B)=z^2u`,

`det d(M_B)/d(z,u,x,y)=z^3u`.                        `(CUSN3)`

The BFW--Jacquet coordinate map has

`det d(a_1,a_2,X,Y)/d(z,u,x,y)=-z/(ux^2)`.           `(CUSN4)`

On `(CUSN1)`, every factor in `(CUSN3)--(CUSN4)` has absolute value one.
The same is true for all explicit powers of determinants and diagonal
entries in Yang equations (6.3) and (7.4).  Consequently the regular
conductor-one residue kernel acquires no variable-dependent `q`-power
from:

1. matrix additive measure versus `GL_2` Haar measure;
2. the BFW-to-Jacquet birational change of coordinates;
3. normalized parabolic induction or Mellin half-density powers.

Only a nonzero scalar depending on the fixed Haar convention, the local
field, and the output/input character labels can remain.  Such row and
column scalars are exactly the diagonal factors removed by natural Gram
whitening.

## 3. Reduced local target

The regular part of `(GJH_p)` no longer needs a delicate measure estimate.
It is enough to establish the finite residue-field identity

`C_reg(xi,chi_0)=d_out(xi) K_p(xi,chi_0)d_sel(chi_0)`, `(CUSN5)`

with no additional regular kernel.  All nonunit divisors must be assigned
to the projected boundary sector before `(CUSN5)` is invoked.

This does not prove `(CUSN5)`: a unit Jacobian prevents amplitude distortion
but does not rule out off-diagonal character mixing.  The remaining task is
to identify the two Jacquet multiplicative Fourier convolutions, including
their character orientations, with the two BFW unipotent translations.

No `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu hypothesis, or
Goldbach theorem is claimed.

## 4. Verification

`verify_conductor_one_unit_shell_normalization.py` symbolically checks
`(CUSN3)--(CUSN4)` and exhaustively checks that the relevant determinants
and Jacobians are nonzero units on all regular residue points over sampled
prime fields.
