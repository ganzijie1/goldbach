# A Mobius--PBK Geometric/Spectral Uncertainty Principle

## 1. The two triangular transforms

At one prime `p`, write a finite signed PBK test as

`f=sum_(r>=0) q_r f_(<=r)`,                          `(MPU1)`

where `f_(<=r)=nu(p^r)1_(ZK_0(p^r))`.  There are two
different triangular transforms of the coefficient vector `q`.

The multiplier of the classical Kloosterman orbit of valuation `k` is

`b_k=sum_(0<=r<=k) q_r nu(p^r)`.                    `(MPU2)`

The trace on a generic representation of conductor exponent `a` is

`s_a=sum_(r>=a) q_r(r-a+1)`.                        `(MPU3)`

The inverses are exact finite differences:

`q_k=(b_k-b_(k-1))/nu(p^k)`,                        `(MPU4)`

`q_a=s_a-2s_(a+1)+s_(a+2)`.                        `(MPU5)`

Here `b_(-1)=0`.  Equations `(MPU4)--(MPU5)` make the duality precise:
first differences control geometric modulus valuations, whereas second
differences control spectral conductor valuations.

## 2. The Mobius orbit fixes spectral curvature

Requiring

`b_0=1`, `b_1=-1`, `b_k=0` for `2<=k<=K`           `(MPU6)`

forces

`q_0=1`, `q_1=-2/(p+1)`, `q_2=1/(p(p+1))`,

`q_k=0` for `3<=k<=K`.                              `(MPU7)`

Coefficients above `K` are geometrically invisible on all moduli
`p^k<=p^K`.  They may be used as spectral preconditioners.  However,
`(MPU5)` and `q_0=1` imply the invariant

`s_0-2s_1+s_2=1`.                                  `(MPU8)`

Consequently every such preconditioner obeys

`max(|s_0|,|s_1|,|s_2|)>=1/4`.                     `(MPU9)`

Thus no range-null combination of higher-level projectors can make the
local spectral transform uniformly small.  It can move mass among
conductor strata, but it cannot remove the fixed curvature imposed by the
unit orbit `b_0=1`.

For `a<=K`, all additions with indices `r>K` contribute an affine function
of `a` to `(MPU3)`.  Hence the full local freedom on the protected range is
only an affine correction to the four values in
`mobius-orbital-pbk-filter.md`; it is not an arbitrary conductor filter.

## 3. Global level cost

The exact local Mobius filter uses level `p^2`.  Applying it at every
`p<=B` produces a finite test of level

`N_B=product_(p<=B)p^2`,                            `(MPU10)`

so

`log N_B=2 theta(B)=(2+o(1))B`.                    `(MPU11)`

The geometric side is perfect on `c<=B`, but an absolute spectral large
sieve whose family size depends polynomially on `N_B` is exponentially too
large for a target requiring a fixed power of `B`.

The higher-level preconditioning freedom is even more expensive.  If the
largest invisible local projector has index

`R_p=floor(log_p B)+1`,                             `(MPU12)`

then `p^(R_p)>B`.  Using such a projector at every prime gives a level at
least

`product_(p<=B)p^(R_p)>B^(pi(B))=exp((1+o(1))B)`.  `(MPU13)`

The local lower bound `(MPU9)` shows that this exponential conductor cannot
be offset by an arbitrarily strong local operator contraction.

## 4. The truncation tradeoff

Filtering only primes `p<=z` keeps the level at

`N_z=product_(p<=z)p^2=exp((2+o(1))z)`.             `(MPU14)`

To keep `N_z<=B^A` for fixed `A`, one must take `z=O(log B)`.  A remaining
`z`-rough integer `n<=B` can still contain as many as

`floor(log B/log z)`                                `(MPU15)`

prime factors.  This tends to infinity for `z=O(log B)`.  Conversely, a
bounded-depth factorization of the rough part requires `z>=B^delta`, which
makes `(MPU14)` superpolynomial.

Therefore the exact PBK filter exposes, but does not solve, a parity/conductor
tradeoff:

- one global test preserves all Mobius signs but has exponential level;
- a polynomial-level truncation leaves an unbounded-depth rough Mobius leg;
- summing ordinary level formulas separately avoids the primorial level but
  returns to the `l1` level average already identified in Pascadi's theorem.

The remaining viable input is still a signed level covariance or a double
relative trace that uses cancellation before either the primorial family
size or the `l1` norm is paid.

## 5. Verification

`verify_mobius_pbk_uncertainty.py` checks both inverse transforms, arbitrary
range-null spectral preconditioners, the curvature invariant `(MPU8)`, the
lower bound `(MPU9)`, and the finite level inequalities behind
`(MPU10)--(MPU15)`.
