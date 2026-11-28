# BFW--Jacquet Open-Cell Map

## 1. The two coordinate systems

BFW use the regular matrix chart

`M_B(z,u,x,y)`

`=diag(z,z)n_-(x)n_+(y)diag(u,1)`

`=[[zu,zy],[zux,z(1+xy)]]`.                           `(BJOC1)`

In the `GL_2` verification of Jacquet's standard Hankel transform,
Sakellaridis uses the Kuznetsov open-cell representative

`M_J(a_1,a_2,X,Y)`

`=w[[a_1,a_1 X],[-a_1 Y,a_2-a_1 X Y]]`

`=[[-a_1Y,a_2-a_1XY],[a_1,a_1X]]`.                   `(BJOC2)`

Both charts occur before any asymptotic estimate.

## 2. Exact birational identification

On `zux != 0`, set

`a_1=zux`, `a_2=-z/x`,

`X=(1+xy)/(ux)`, `Y=-1/x`.                            `(BJOC3)`

Direct substitution gives

`M_J(a_1,a_2,X,Y)=M_B(z,u,x,y)`.                      `(BJOC4)`

The inverse map, on `a_2Y != 0`, is

`x=-1/Y`, `z=a_2/Y`,

`u=-a_1Y^2/a_2`, `y=Y+Xu`.                           `(BJOC5)`

Thus the BFW matrix calculation and Jacquet's `GL_2` Hankel calculation
use the same regular four-dimensional matrix orbit.  Their apparently
different variables are birational coordinates on that orbit.

## 3. Measure conversion

The additive Jacobian of `(BJOC3)` is

`det d(a_1,a_2,X,Y)/d(z,u,x,y)=-z/(ux^2)`.            `(BJOC6)`

This is nonzero on the regular chart.  It also identifies exactly where
the coordinate comparison fails: `z=0`, `u=0`, or `x=0`, all of which are
singular/boundary loci already excluded from the regular BFW sum.

Equation `(BJOC6)` is not by itself the equality of the two local
half-density normalizations.  Jacquet's Hankel theorem pushes a matrix
half-density through two Whittaker coinvariants, whereas BFW Proposition
2.6 writes a Haar measure on `PGL_2` and then Mellin-transforms the invariant
`t=x_1x_4/(x_2x_3)`.  The modular characters and the fixed Haar measure on
`N x N` must still be inserted before comparing constants.

## 4. Consequence for the local frontier

Jacquet's standard `GL_2` Hankel transform is

`H_Std=F_(-eps_1,1/2) o psi(e^(-alpha_1))`

`      o F_(-eps_2,1/2)`.                             `(BJOC7)`

The two multiplicative Fourier convolutions in `(BJOC7)` are the structural
counterpart of the two unipotent translations in the BFW test.  Equations
`(BJOC3)--(BJOC6)` remove the open-orbit coordinate mismatch from
`(GJH_p)`.  What remains is a normalization theorem:

1. push `E(Psi_chi0)` through Yang's two Whittaker coinvariants;
2. express the resulting half-density in `(a_1,a_2,X,Y)` coordinates;
3. use `(BJOC3)` and `(BJOC6)` to compare it with BFW `(2.6)`;
4. assign the excluded divisors to the already projected boundary channels.

No equality of the half-densities, `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`,
projected Li--Liu hypothesis, or Goldbach theorem is claimed.

## 5. Verification

`verify_bfw_jacquet_open_cell_map.py` checks the forward and inverse maps
over rational samples and all regular points of small prime fields, and
checks the symbolic Jacobian `(BJOC6)`.
