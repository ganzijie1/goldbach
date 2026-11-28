# Rankin--Selberg Relative Cartan Coordinate

## 1. The homogeneous space is a matrix space

Let

`G=GL_3 x GL_2`, `H=Delta GL_2`,

where `h in GL_2` enters the upper-left block of `GL_3`.  The map

`H\G -> GL_3`, `H(g_3,g_2) |-> iota(g_2^(-1))g_3`       `(RCC1)`

is well defined and bijective.  Under the right action of `(a,b) in G`,

`x |-> iota(b^(-1)) x a`.                               `(RCC2)`

Thus an `H`-invariant Rankin--Selberg functional evaluated on a pair of
translated spherical vectors is a relative spherical coefficient at the
single matrix `x=iota(t_2^(-1))t_3`.

For the BHKM--Yang registers

`t_3(v,qj)=diag(vqj,qj,1)`, `t_2(k)=diag(k,1)`,

the exact point is

`x(v,j,k)=diag(vqj/k,qj,1)`.                            `(RCC3)`

This is the correct input to the unramified spherical-variety formula.  It
also shows why a formula for a positive dominant `GL_3` translate alone is
insufficient: the first relative valuation can be negative.

## 2. Complete local Weyl-chamber classification

At a fixed prime put

`V=nu_p(v)`, `J=nu_p(qj)`, `K=nu_p(k)`.                 `(RCC4)`

Before Weyl sorting, the `GL_3` valuation signature is

`lambda=(V+J-K,J,0)`.                                  `(RCC5)`

There are exactly three chambers:

1. `K<=V`: `V+J-K>=J>=0`, and `L=V+J-K`;
2. `V<K<=V+J`: `J>=V+J-K>=0`, and `L=J`;
3. `K>V+J`: `J>=0>V+J-K`, and `L=K-V`.

Here

`L=max(lambda)-min(lambda)`                             `(RCC6)`

is the `PGL_3` Cartan length.  Equivalently,

`L=J+max(V-K,0)+max(K-V-J,0)`.                         `(RCC7)`

The middle chamber is the genuine Gelfand--Tsetlin interlacing range.  The
first and third chambers are its two boundary continuations and must be
included in any skew Hall--Littlewood or affine-Hecke computation.

The common external prime contributes to this quotient Cartan coordinate.
It does **not**, however, force the absolute central Rankin--Selberg sample
to pay this Cartan length.  The exact Whittaker integral computed in
`rankin-selberg-translated-whittaker-energy.md` reindexes its central
Iwasawa variable by `mu_2 -> mu_2+J`; `J` then survives only as a
unit-modulus central-character phase.  Thus `(RCC5)--(RCC7)` remain the
correct homogeneous-space geometry, but a direct `PGL_3` spherical bound
would be non-sharp for the functional actually used here.

## 3. Resolved local functional theorem

Let `Omega_(lambda,nu)` be the normalized unramified Rankin--Selberg
functional on the translated spherical vectors.  Its geometric argument is

`Omega_(lambda,nu)(diag(p^(V+J-K),p^J,1))`              `(RCC8)`

The direct Iwasawa and Casselman--Shalika expansion proves, uniformly in
unitary Satake parameters and all three chambers,

`|Omega(x(V,J,K))|`

` <=poly(V+K) p^(-sigma(V,K))`,                        `(RCC9)`

where `sigma(V,K)=V` for `V>=K` and
`sigma(V,K)=(V+K)/2` for `K>V`.

The absolute value is independent of `J`.  Globally this gives sample
energy `H^(1+o(1))`, hence generic wrapper exponent `c=1/2`.  No
affine-Hecke continuation is needed for this specific central functional.

The generic estimate `(RCC9)` is now proved.  Degenerate and residual
wrapper terms, the full Motohashi factorization, projected Li--Liu
hypothesis and Goldbach remain unproved.

## 4. Sources and verification

- Y. Sakellaridis, *Spherical Functions on Spherical Varieties*.
- R. Van Peski, *Hall--Littlewood Polynomials, Boundaries, and p-adic
  Random Matrices*, for explicit skew Hall--Littlewood branching weights.
- K. Y. Chan, *Quotient Branching Law for p-adic (GL_(n+1),GL_n) I*.

`verify_rankin_selberg_relative_cartan_coordinate.py` checks the quotient
invariance in finite matrix groups, the exact diagonal reduction, and the
three-chamber Cartan formula on exhaustive valuation boxes.
