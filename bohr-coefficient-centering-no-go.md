# Bohr Coefficientwise Centering No-Go

## 1. The local-embedding target

The corrected KLM prime head has Dirichlet coefficients

`a_n=sqrt(phi(N))/N * n Lambda(n)g_m(n)`,              `(BC1)`

where

`g_m(n)=cos(2pi mn/N)-1`.                              `(BC2)`

The 2026 local-embedding theorem can localize a Dirichlet polynomial after
one proves a small global Bohr norm.  A tempting implementation of `(DLE12)`
is to subtract a smooth coefficient model `b_(N,m)(n)` and use

`Q_(N,m)(s)=sqrt(phi(N))/N`

`  *sum_(n<=N,(n,N)=1)n[Lambda(n)-b_(N,m)(n)]g_m(n)n^(-s)`. `(BC3)`

This note proves that every model which is small compared with the prime
spikes leaves the full factor-`N` Bohr energy.  Thus a continuous singular-
series or local-density profile cannot establish `(DLE12)` coefficientwise.

## 2. Prime-spike lower bound

Assume `m<=log^A N` and that, on the prime support,

`|b_(N,m)(p)|<=eta_N log p`, `eta_N->0`.               `(BC4)`

The Bohr correspondence gives

`||Q_(N,m)||_(H^2)^2=phi(N)/N^2`

` *sum_(n<=N,(n,N)=1)n^2|Lambda(n)-b_(N,m)(n)|^2g_m(n)^2`. `(BC5)`

Keep only primes in `[N/4,3N/4]`.  All but `omega(N)` of them are coprime
to `N`.  On primes, `(BC4)` gives

`|Lambda(p)-b_(N,m)(p)|>=(1-eta_N)log p`.             `(BC6)`

The weighted prime number theorem, uniformly for polylogarithmic `m`, gives

`sum_(N/4<p<3N/4)p^2(log p)^2g_m(p)^2`

` =(c_m+o(1))N^3log N`,                               `(BC7)`

where

`c_m=int_(1/4)^(3/4)u^2[cos(2pi m u)-1]^2du`.         `(BC8)`

The constants `c_m` are bounded below uniformly for integer `m>=1`.  This
follows either from the explicit trigonometric integral or by retaining a
fixed proportion of each period on which `|cos(2pi m u)-1|>=1`.

Combining `(BC5)--(BC8)` yields

`||Q_(N,m)||_(H^2)^2 >>phi(N)Nlog N`,                 `(BC9)`

uniformly for `m<=log^A N`.  Since the Bohr torus has probability measure,

`||Q||_(H^p)>=||Q||_(H^2)`, `p>=2`.                   `(BC10)`

Therefore no finite-`p` local embedding estimate can turn `(BC3)` into the
required

`||Q_(N,m)||_(H^p)^2=o(phi(N)log N)`.                 `(BC11)`

It misses by a factor comparable with `N`.

## 3. Models covered by the theorem

Condition `(BC4)` includes:

1. every bounded continuous profile `b(n)=B(n/N)`;
2. every fixed local-density or Ramanujan model of size `log^C log N`;
3. a finite combination of low additive or multiplicative modes whose
   pointwise value on primes is `o(log N)`;
4. the continuous singular-series/Beta model used after the Goldbach
   product is formed.

A coefficient model can evade `(BC9)` only by matching `Lambda(p)=log p`
on almost all prime positions contributing to `(BC7)`.  Such a model already
contains the prime support at coefficient resolution.  It is not the smooth
Goldbach main term and supplies no independent arithmetic simplification.

This is a scale statement, not a claim that arbitrary coefficientwise
centering is logically impossible: taking `b=Lambda` makes `(BC3)` zero,
but merely inserts the unknown arithmetic object itself as the model.

## 4. What remains viable

The no-go applies only when the subtraction is made on the one-factor
Dirichlet coefficients before the Goldbach/KLM contraction.  It does not
rule out centering after products have been joined.  The remaining viable
order is

`prime/zero product`

`-> subtract its exact diagonal and singular-series model`

`-> retain connected diagrams and reflection phase`

`-> prove a small Euclidean or Bohr moment`

`-> apply local embedding`.                            `(BC12)`

This is the connected-diagram form of `(DLE12)`.  It agrees with the
branch-lift no-go: arithmetic and model terms must meet on the same local
coefficient/diagram before a positive norm or tensor price is applied.

## 5. Spectral interpretation

At `p=2`, `(BC9)` is exactly a positive Euclidean squared norm.  Direct sums
add the prime-spike energies and tensor powers multiply them.  Hence

`F_2(Q^(tensor k))^(1/k)=F_2(Q)`                       `(BC13)`

and neither OpenAI Euclidean placement nor Strassen regularization removes
the factor `N`.  Ordinary restriction spectral points are additionally
scalar-invariant and cannot measure the needed amplitude.

The result eliminates coefficientwise smooth centering as the missing
arithmetic input.  The terminal research target is consequently the
parity-twisted connected product law `(PTZR)/(LC4)`, or an equivalent
connected replica estimate, rather than a smoother choice of `b_n` in
`(BC3)`.

