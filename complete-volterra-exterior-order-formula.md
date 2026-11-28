# Complete Volterra Exterior Order Formula

## 1. Two-weight Volterra kernel

After the reflection unitary, the Goldbach operator has kernel

`C(X,y)=2pi [F(X)-F(y)]/[X(N-y)] 1_(y<X)`            `(VE1)`

from `L2(check_mu_N)` to `L2(mu_N)`.  Absorb the separable denominators into
the positive trace densities

`r(X)dX=dmu_N(X)/X^2`,

`s(y)dy=dcheck_mu_N(y)/(N-y)^2=r(N-y)dy`.             `(VE2)`

Reflection is unitary, so `C` and `H` have identical singular values and
identical exterior Hilbert--Schmidt energies.

For ordered rows `X_1<X_2` and columns `y_1<y_2`, let

`Delta=det [[C(X_1,y_1),C(X_1,y_2)],
            [C(X_2,y_1),C(X_2,y_2)]]/(2pi)^2`.        `(VE3)`

Cross-coordinate equalities have measure zero.

## 2. Complete order classification

There are only two nonzero order types.

If

`y_1<y_2<X_1<X_2`,

all four Volterra entries are active and

`Delta=[F(X_2)-F(X_1)][F(y_2)-F(y_1)]`.               `(VE4)`

If

`y_1<X_1<y_2<X_2`,

the upper-right entry vanishes and

`Delta=[F(X_1)-F(y_1)][F(X_2)-F(y_2)]`.               `(VE5)`

In every other order type, the first row or the second column is zero, so
`Delta=0`.  Equations `(VE4)--(VE5)` exhaust the exterior square; there is no
unclassified four-variable geometry.

Because ordering removes the `2!2!` repetition in the standard minor
integral,

`||wedge^2H||_HS^2=(2pi)^4(E_sep+E_nest)`,             `(VE6)`

where

`E_sep=int_(y_1<y_2<X_1<X_2)
 [F(X_2)-F(X_1)]^2[F(y_2)-F(y_1)]^2
 s(y_1)s(y_2)r(X_1)r(X_2)`,                           `(VE7)`

and

`E_nest=int_(y_1<X_1<y_2<X_2)
 [F(X_1)-F(y_1)]^2[F(X_2)-F(y_2)]^2
 s(y_1)r(X_1)s(y_2)r(X_2)`.                           `(VE8)`

Both terms are nonnegative.

## 3. One-dimensional collapsed form

Define the separated lower and upper increment energies

`L(x)=int_(y_1<y_2<x)
       [F(y_2)-F(y_1)]^2s(y_1)s(y_2)dy_1dy_2`,

`U(x)=int_(z>x)[F(z)-F(x)]^2r(z)dz`.                  `(VE9)`

Then Fubini turns `(VE7)` into

`E_sep=int r(x)L(x)U(x)dx`.                            `(VE10)`

For the nested term put

`P(x)=int_(y<x)[F(x)-F(y)]^2s(y)dy`,

`Q(y)=int_(x>y)[F(x)-F(y)]^2r(x)dx`,

`S(y)=int_(x<y)r(x)P(x)dx`.                            `(VE11)`

Then

`E_nest=int s(y)Q(y)S(y)dy`.                           `(VE12)`

Thus the full exterior target is the sum of two one-dimensional positive
Volterra integrals:

`||wedge^2H||_HS^2/(2pi)^4
 =int rLU+int sQS`.                                    `(VE13)`

## 4. Arithmetic meaning

Every occurrence of `F(b)-F(a)` is the centered weighted Goldbach mass of
one split interval `(a,b]`.  Formula `(VE13)` therefore replaces the generic
eight-von-Mangoldt description of `(ZAE4)` by two explicit products of
interval-discrepancy energies.

This is not yet an estimate.  Squaring the increments still opens a
fixed-target four-von-Mangoldt correlation, and the products in `(VE13)` are
quartic in the centered path.  However:

1. all four-variable order entropy is gone;
2. positivity is retained exactly;
3. path-Laplacian high-frequency compression applies directly to every
   increment energy;
4. only the polylogarithmic low path modes remain arithmetic.

Together with `tail-rank-two-mean-variance-connector.md`, projected slow S
now follows from the scalar trace law `(TM-SCALAR)` and the one-dimensional
positive estimate

`int rLU+int sQS=o(S(N)^4)`.                           `(VE-SCALAR)`

The latter remains a fixed-target binary-prime covariance theorem and is not
implied by Dirichlet GRH alone.

## 5. Verification

`verify_complete_volterra_exterior.py` uses exact rational arithmetic on
interlaced row/source grids to check:

- every order type in `(VE4)--(VE5)`;
- equality of the full ordered minor sum and `E_sep+E_nest`;
- the one-dimensional collapses `(VE10)` and `(VE12)`;
- nonnegativity for arbitrary signed paths and positive two-weight measures.

