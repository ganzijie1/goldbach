# Pascadi Spectral Variable-Incidence Audit

## 1. Exact determinant parametrization

Pascadi's Theorem 5.3 starts from a determinant sum of the form

`S_Delta=sum_(m1 n2-m2 n1=Delta)`

`  alpha_(n1) beta_(n2) f(m1/N) g(m2/N).`            `(PSV1)`

Fix `n1,n2`, put

`d=(n1,n2)`, `n1=du`, `n2=dv`, `(u,v)=1`.            `(PSV2)`

The determinant equation is soluble only when `d|Delta`, and then

`m1=(u m2+Delta/d)/v`,

`m2 == -(Delta/d) inverse(u) (mod v).`                `(PSV3)`

This is an exact bijection, not a heuristic spectral decomposition.

## 2. What Poisson summation leaves exposed

Poisson summation in `m2` gives Pascadi's page-50 formula

`sum_(d|Delta) sum_h sum_((u,v)=1)`

` alpha_(du) beta_(dv) e(-h Delta inverse(u)/(dv)) /v`

` *int_R f((u y+Delta/d)/(vN)) g(y/N)e(-hy/v)dy.`    `(PSV4)`

After `y=Nz`, both original smooth variables `m1,m2` have been absorbed
into a two-variable smooth kernel `K_(d,h)(du/N,dv/N)`.  The only arithmetic
coefficient variables left in the Kloosterman fraction are `u,v`, carrying
`alpha_(du),beta_(dv)`.  The `h=0` term is the explicit Poisson main term;
the nonzero `h` terms are bounded by Corollary 4.9.

The incidence map is therefore

`(m1,m2) -> smooth Poisson/Bessel kernel`,

`(n1,n2) -> (du,dv) -> Kloosterman coefficient legs`. `(PSV5)`

It is not

`(m1,m2) -> L(a,f),L(b,f)`                            `(PSV6)`

on a common automorphic form.

## 3. Consequence for the inverse-L proposal

For Mobius reciprocal coefficients, the local identities

`sum mu(n)lambda_f(n)n^(-s)=C_f(s)/L(s,f)`

and

`L(a,f)/L(s,f)=sum c_f(n;a,s)`                       `(PSV7)`

remain correct.  But Theorem 5.3 and Corollary 4.9 do not supply the
numerator `L(a,f)` in `(PSV7)`.  The AFE before character orthogonality is
the AFE of a Dirichlet `L(s,chi)`; it cannot be relabelled as the AFE of a
Kuznetsov form after Poisson summation.

Therefore the GL(2) linked-ratio compression is not an input to the current
Pascadi black box.  To use it, one would need a new pre-Cauchy formula with
all of the following properties:

1. a Hecke numerator polynomial and a Mobius-Hecke reciprocal polynomial
   occur on the same spectral form;
2. their smooth cutoffs admit a joint Mellin representation before absolute
   values are taken;
3. the diagonal, Eisenstein residue, and dual-AFE diagonal are subtracted
   in that representation;
4. the remaining centered trace gains `H=X/sqrt(q)` and a fixed power.

This is a strictly sharper research target than an unspecified negative
moment, but it is not proved by the existing determinant theorem.  In
particular, ordinary Strassen spectral points cannot change the incidence
map `(PSV5)` or manufacture the absent numerator Hecke polynomial.

## 4. Source and verification

- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917v1, Theorem 5.3 and its proof on pages 49--50,
  `https://arxiv.org/abs/2611.34917`.

`verify_pascadi_spectral_variable_incidence.py` checks the determinant
parametrization `(PSV2)--(PSV3)`, the residue projector underlying `(PSV4)`,
and the bijection between direct determinant solutions and the exposed
`(d,u,v,m2)` variables on exhaustive finite grids.
