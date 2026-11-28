# GRH Tail Bound for Opposite Residue Vectors

## 1. Definition

Fix an even `N` satisfying Dirichlet GRH and a reduced residue `r mod N`.
In the Fourier--Laplace coordinates of `fourier-laplace-residual.md`, define
the opposite-residue vector

`E_(N,r)(X)=sqrt(2pi)/X * [
  sum_(n<=X,n=r mod N) Lambda(n)sqrt(n)
 -sum_(n<=X,n=-r mod N) Lambda(n)sqrt(n)]`.              `(1.1)`

It belongs to `L2((0,infinity),dmu_N)`, where

`dmu_N(X)=[X^(-2alpha_N)+X^(-2beta)]dX/X`,
`alpha_N=1/log N`, `beta=1/8`.

The vector (1.1) is the exact prime-side difference selected by odd
characters.  It is therefore the natural object for testing whether the
published opposite-shift obstruction can be amplified at arbitrarily high
prime scales.

## 2. GRH pointwise estimate

The standard GRH prime-number theorem in progressions gives, uniformly for
reduced `a mod N`,

`psi(X;N,a)=X/phi(N)+O(sqrt(X)log^2(2NX))`.              `(2.1)`

Subtracting (2.1) for `a=r` and `a=-r` cancels the main term.  Partial
summation with the weight `sqrt(n)` gives

`sum_(n<=X,n=r mod N) Lambda(n)sqrt(n)
 -sum_(n<=X,n=-r mod N) Lambda(n)sqrt(n)
 =O(X log^2(2NX))`.                                     `(2.2)`

Indeed, if `D(t)` denotes the difference of the two unweighted Chebyshev
sums, then

`int_(1-)^X sqrt(t)dD(t)
 =sqrt(X)D(X)-(1/2)int_1^X D(t)t^(-1/2)dt`,

and both terms have the size in (2.2).  Hence

`|E_(N,r)(X)|<<log^2(2NX)`.                              `(2.3)`

## 3. Quantitative Hardy tail

Let `Q_>=X0` be multiplication by `1_(X>=X0)`.  For every `gamma>0`,

`int_X0^infinity log^4(2NX)X^(-2gamma)dX/X
 <<X0^(-2gamma)gamma^(-1)
   [log(2NX0)+gamma^(-1)]^4`.                            `(3.1)`

This follows by putting `X=X0 exp(y)` and integrating the fourth-degree
polynomial against `exp(-2gamma y)`.  Combining (2.3) and (3.1) for
`gamma=alpha_N,beta` proves

`||Q_>=X0 E_(N,r)||
 <<X0^(-alpha_N)alpha_N^(-1/2)
   [log(2NX0)+alpha_N^(-1)]^2
  +X0^(-beta)beta^(-1/2)
   [log(2NX0)+beta^(-1)]^2`.                             `(3.2)`

The bound is uniform in the reduced residue `r`.

## 4. A vanishing remote-scale cutoff

Take

`X0=N^(A log log N)`.

Then `X0^(-alpha_N)=(log N)^(-A)`, and (3.2) becomes

`||Q_>=X0 E_(N,r)||
 <<(log N)^(5/2-A)(log log N)^2+o(1)`.                   `(4.1)`

Thus every fixed `A>5/2` gives a uniform `o(1)` tail for each opposite
residue vector.  More generally, for coefficients supported on a set `R_N`,

`||Q_>=X0 sum_(r in R_N)c_r E_(N,r)||
 <=sup_r ||Q_>=X0 E_(N,r)|| sum_r |c_r|`.                `(4.2)`

Consequently polynomially many logarithmic losses or a polylogarithmic
number of endpoint residues can be absorbed by increasing `A`.

## 5. Consequence and limitation

The known R counterexample uses a polylogarithmic collection of small
residues and compares the opposite classes `N-m` and `N+m`.  Formula (4.1)
shows that this mechanism cannot acquire a nonvanishing slow-S obstruction
by moving its large prime variable beyond
`N^(A log log N)`; its remote Fourier--Laplace tail is `o(1)` under GRH.

This does not prove Hypothesis S.  It leaves the growing middle range

`1<=X<=N^(A log log N)`,

all reduced residues, and the centered covariance after subtracting `D_N`
and `K_N`.  Summing (3.2) naively over all `phi(N)` residues loses the saving.
The remaining task is therefore a collective covariance estimate, not an
individual progression estimate.

## 6. Aggregate Parseval improvement

The loss from summing (3.2) separately is avoidable.  Put

`A_r(X)=sum_(n<=X,n=r mod N)Lambda(n)sqrt(n)`.

Finite Fourier Parseval on the reduced residue group gives the exact identity

`sum_r |A_r(X)-A_(-r)(X)|^2
 =(4/phi(N))sum_(chi odd)|F_chi(X)|^2`,                  `(6.1)`

where

`F_chi(X)=sum_(n<=X)Lambda(n)chi(n)sqrt(n)`.

Under Dirichlet GRH, uniformly for every nonprincipal character modulo `N`,

`sum_(n<=X)Lambda(n)chi(n)<<sqrt(X)log^2(2NX)`.

Partial summation therefore gives

`F_chi(X)<<X log^2(2NX)`.                               `(6.2)`

All odd characters are nonprincipal.  Combining (6.1), (6.2), and the
definition of `E_(N,r)` proves the aggregate pointwise bound

`sum_r |E_(N,r)(X)|^2<<log^4(2NX)`.                     `(6.3)`

Consequently, for `Q=1_(X>=X0)`, Tonelli and (3.1) give

`sum_r ||QE_(N,r)||^2
 <<X0^(-2alpha_N)alpha_N^(-1)
   [log(2NX0)+alpha_N^(-1)]^4
   +X0^(-2beta)beta^(-1)
   [log(2NX0)+beta^(-1)]^4`.                            `(6.4)`

At `X0=N^(A log log N)`, the first term in (6.4) is

`O((log N)^(5-2A)(log log N)^4)`.                       `(6.5)`

Thus the collective squared tail tends to zero for `A>5/2`, with no factor
`phi(N)`.  This strengthens the individual statement and is the estimate
used for the full positive-operator compression in
`positive-tail-localization.md`.
