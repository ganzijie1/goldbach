# Clean Prime-Weighted Rough Connector

## 1. Prime-weighted coefficient matrix

Let `R,S` be P-smooth coefficient sets in dyadic ranges `r asymp A` and
`s asymp B`, and let `h:{1,...,N-1}->C`. Ignore proper prime powers, already
proved negligible in `rough-smooth-coefficient-split.md`, and define

`G_(N;P,h)(r,s)
 =a_P^2 sum_(q,l primes outside P;rq+sl=N)
   (log q)(log l)h(rq)`.                               `(1.1)`

For `alpha in l2(R)`, put

`F_alpha(x)=sum_(r in R,q outside P;rq=x)alpha_r log q`. `(1.2)`

The rough-factorization isometry says that the sum in (1.2) has at most one
term and that the supports belonging to distinct `r` are disjoint.

## 2. Reflection--Cauchy bound

For arbitrary `alpha,beta`, exact rearrangement gives

`sum_(r,s)alpha_r beta_s G_(N;P,h)(r,s)
 =a_P^2 sum_(x=1)^(N-1)F_alpha(x)h(x)F_beta(N-x)`.     `(2.1)`

Reflection is an `l2` isometry, so Cauchy--Schwarz gives

`|(2.1)|<=a_P^2||h||_infinity
 ||F_alpha||_2||F_beta||_2`.                           `(2.2)`

Moreover, exactly,

`||F_alpha||_2^2
 =sum_(r in R)|alpha_r|^2
   sum_(q<=N/r,q outside P)(log q)^2`.                 `(2.3)`

Chebyshev's estimate implies

`sum_(q<=X)(log q)^2<<X log(2X)`.                      `(2.4)`

Therefore

`||G_(N;P,h)||_(l2(S)->l2(R))
 <<a_P^2 ||h||_infinity N/sqrt(AB)
   sqrt(log(2N/A)log(2N/B))`.                          `(CPRC)`

No GRH, sieve asymptotic, or Kloosterman estimate is used.

## 3. Relative local contraction

Put `rho=N/(AB)` and

`M_(N;A,B)=sqrt(AB)max(1,rho)`.                        `(3.1)`

Since `N/sqrt(AB)=rho sqrt(AB)`, `(CPRC)` gives

`||G_(N;P,h)||/M_(N;A,B)
 <<a_P^2 ||h||_infinity min(1,rho)
   sqrt(log(2N/A)log(2N/B))`                           `(3.2)`

For `||h||_infinity<=1`, this is

`<<a_P^2 log N
 <<(log log N)^2/log N=o(1)`.                          `(3.3)`

The local area model assigned to this coefficient pair has size
`a_P^2 N/(rs)` and hence operator norm `O(a_P^2 M_(N;A,B))`; it obeys an
even stronger relative bound.  Thus a clean prime-weighted rough edge is a
contractive connector at every coefficient product and aspect ratio,
including the one-active/one-small range.

## 4. Trace stability and its boundary

The multiplier `h` may be an arbitrary bounded function of the physical
endpoint `x=rq` (equivalently of the reflected pair `(x,N-x)`). After all
other trace endpoints are conditioned, the two adjacent Hardy Gram factors,
physical interval cutoffs, and any stopping factor depending only on the
current endpoint combine into exactly such an `h`.  They do not destroy
`(CPRC)`.

The theorem also permits arbitrary coefficients depending on the outer
labels `r,s`. What it does not permit is

1. a numerical prime label `q` shared with a different, still unconditioned
   trace edge;
2. a multiplier depending jointly and nonseparably on the current internal
   prime and another unconditioned outer label;
3. replacement of the local area term by a model allocation which is not
   kept inside the same connected trace pattern.

The first boundary item has a complementary treatment. If the shared prime
is retained as a Hilbert coordinate instead of summed, the reflection is a
weighted partial permutation; `resolved-rough-label-complete-contraction.md`
gives normalized norm `N^(-1/2+o(1))`, including arbitrary Hilbert-space
amplification and norm-one equality-copy tensors.

Consequently `(CPRC)` proves the prime-weighted connector certificate for a
clean forest leaf even with its conditioned Hardy endpoint weights. It also
removes the one-active numerical-scale objection in that clean class. The
remaining `(OSP)` theorem is now the stopped mixed-channel synthesis and
joint-model stability of this contraction, rather than concentration of a
pure rough internal prime or arbitrary one-variable endpoint weighting.

This distinction is essential: the clean theorem is an elementary Hilbert-
space consequence of unique factorization, while the conditioned theorem is
the reflected binary Type-II problem.
