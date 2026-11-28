# GL(3) Two-Cocharacter Gram Bound

## 1. Cartan geometry of the proposed vector

For positive integers `m,n`, put

`t(m,n)=diag(mn,n,1) in PGL(3,A_f)`.                  `(G3G1)`

At a prime `p`, the relative translate between `(m,n)` and `(m',n')`
has exponent triple

`(A+B,B,0)`,                                          `(G3G2)`

where `A=nu_p(m'/m)` and `B=nu_p(n'/n)`.  After a Weyl permutation into
the dominant chamber, its `GL(3)` Cartan length is

`L_p=max(A+B,B,0)-min(A+B,B,0)`.                      `(G3G3)`

The elementary hexagonal norm inequality is

`L_p>=max(|A|,|B|,|A+B|)>= (|A|+|B|)/2`.             `(G3G4)`

For the Ratios vector, `(m,n)=(v,qj)`.  The common external prime cancels
from the relative coordinate:

`nu_p(qj'/qj)=nu_p(j'/j)`.                            `(G3G5)`

Thus the large Hecke shift `q` causes no growth in this Gram operator.

## 2. Harish--Chandra majorization

Let `pi_p` be unramified tempered and `xi_p` its unit spherical vector.
Herz--Harish--Chandra majorization and the non-Archimedean Macdonald bound
give, uniformly in the tempered Satake parameter,

`|<pi_p(g)xi_p,xi_p>|<=Xi_p(g)`

`Xi_p(a_lambda)<=C(1+||lambda||)^C p^(-<rho,lambda>)`.
                                                               `(G3G6)`

For `PGL(3)`, `<rho,lambda>` on the dominant representative of `(G3G2)`
is exactly `L_p`.  Combining `(G3G4)` and `(G3G6)` yields

`|<pi_p(t(m,n)^(-1)t(m',n'))xi_p,xi_p>|`

` <=C(1+|A|+|B|)^C p^(-(|A|+|B|)/2)`.               `(G3G7)`

The constant and exponent `C` depend only on the root system, not on `p`
or on the tempered unramified representation.

## 3. Global two-register synthesis

Set

`r_m=mm'/(m,m')^2`, `r_n=nn'/(n,n')^2`.              `(G3G8)`

Multiplying `(G3G7)` over all primes and absorbing its polynomial factors
into a fixed divisor-function power gives

`|G((m,n),(m',n'))|`

` <<tau(r_m r_n)^C/sqrt(r_m r_n)`.                   `(G3G9)`

On a rectangle `m,m' asymp X`, `n,n' asymp H`, the right side is bounded,
up to `(XH)^epsilon`, by the tensor product of the two rank-one kernels

`(m,m')/sqrt(mm')` and `(n,n')/sqrt(nn')`.            `(G3G10)`

The gcd identity and Schur's test from
`tempered-spherical-translate-gram.md` apply in each coordinate.  Hence
the synthesis map

`S c=sum_(m asymp X,n asymp H)c_(m,n)pi(t(m,n))xi`    `(G3G11)`

satisfies

`||S||_(l2 -> H_pi)^2<<_epsilon (XH)^epsilon`.        `(G3G12)`

In particular, the candidate Yang input with `(m,n)=(v,qj)` can be
assembled in Hilbert norm without an `l1` loss, without a factor depending
on the common prime `q`, and without charging the primorial common
stabilizer.

## 4. What this closes and what remains

Equation `(G3G12)` closes the spherical tempered Hilbert-Gram part of item
2 in `(YMWV)`.  It does not yet show that the vector `(G3G11)` has the
required Whittaker samples: right translation produces a two-variable
convolution, and the exact good-prime Hecke polynomials must be inserted
and evaluated in Yang's chosen minimal/maximal Eisenstein model.

It also does not prove that Yang's regularized Rankin--Selberg restriction
maps are bounded only by `(G3G12)`.  A bound stated in terms of a common
finite level or an uncontrolled local Sobolev norm could reintroduce a
large cost.  The next theorem is therefore a Whittaker-interpolation and
restriction-continuity statement for this explicit translate span, not a
new matrix-coefficient estimate.

No `(YMWV)`, `(THCC)`, projected Li--Liu hypothesis, or Goldbach theorem is
claimed.

## 5. Sources and verification

- I. G. Macdonald, *Spherical Functions on a Group of p-adic Type*, 1971.
- M. Cowling, U. Haagerup and R. Howe, *Almost L2 matrix coefficients*,
  J. Reine Angew. Math. 387 (1988), 97--110.
- S. Marshall, *On Sarnak's Density Conjecture and Its Applications*,
  Forum Math. Sigma 11 (2023), Theorem 4.5 for the uniform
  non-Archimedean `Xi` bound.

`verify_gl3_two_cocharacter_gram_bound.py` checks `(G3G2)--(G3G5)` on
exhaustive valuation grids, the factorized arithmetic majorant `(G3G9)`,
and finite two-register Schur/operator bounds.
