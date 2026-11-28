# A Mobius Orbital Filter in the PBK Hecke Algebra

## 1. Purpose

The rectangular relative-trace target contains an outer modulus weight
`mu(v)`.  This note gives an exact non-elementary realization of that weight
inside the finite-place test function of a Petersson--Bruggeman--Kuznetsov
formula.  It converts the previously external modulus sign into a signed
Euler product of level projectors.

The construction is exact, but it treats only the outer `mu(v)` leg.  It
does not by itself estimate the remaining Mobius inverse-variable leg.

## 2. A local second-difference filter

Fix a prime `p`.  In the notation of Hu--Petrow--Young, let

`f_(<=r)=nu(p^r) 1_(Z K_0(p^r))`,                    `(MOF1)`

where

`nu(p^0)=1`, `nu(p)=p+1`, `nu(p^2)=p(p+1)`.         `(MOF2)`

Their local generalized Kloosterman orbital integral is

`H_(<=r)(m,n;p^k)=nu(p^r) S(m,n;p^k) 1_(k>=r)`.    `(MOF3)`

Define the signed local Hecke function

`g_p=f_(<=0)-2/(p+1) f_(<=1)`

`              +1/(p(p+1)) f_(<=2)`.               `(MOF4)`

By `(MOF2)--(MOF3)`, its orbital multiplier is

`1-2 1_(k>=1)+1_(k>=2)`

` =1, -1, 0` for `k=0, k=1, k>=2`, respectively.   `(MOF5)`

Consequently

`H_(g_p)(m,n;p^k)=mu(p^k)S(m,n;p^k)`.              `(MOF6)`

This is a finite-difference identity in the local PBK Hecke algebra, not a
heuristic use of Mobius randomness.

## 3. Exact global modulus weight on a bounded range

For `B>=2`, take the finite restricted tensor product

`g_B=(tensor_(p<=B) g_p) tensor (tensor_(p>B) f_(<=0)).` `(MOF7)`

The relative trace formula is linear in its finite-place test function, so
the geometric orbital integral factors prime by prime.  For every
`c<=B`, all prime divisors of `c` occur in `(MOF7)`, and `(MOF6)` gives

`H_(g_B)(m,n;c)=mu(c)S(m,n;c)`.                     `(MOF8)`

Thus an archimedean PBK test supported on `c asymp X`, together with
`B>=2X`, realizes the complete outer Mobius modulus weight exactly.  No
prime-modulus reduction or largest-prime-factor exception is needed.

The same construction also removes the identity orbit.  Since

`g_p(1)=1-2+1=0`,                                     `(MOF9)`

the diagonal Plancherel mass of the signed tensor is zero.  This is the
spectral counterpart of using a centered, signed modulus filter.

## 4. The exact local spectral weights

Each normalized `f_(<=r)` acts as the orthogonal projection onto the
`K_0(p^r)`-fixed subspace.  If an irreducible generic representation `pi_p`
has conductor exponent `a`, Casselman newform theory gives

`dim pi_p^(K_0(p^r))=max(r-a+1,0)`.                 `(MOF10)`

Therefore the trace of `pi_p(g_p)` is

`w_p(a)=d_0(a)-2/(p+1)d_1(a)+1/(p(p+1))d_2(a)`,    `(MOF11)`

and hence

`w_p(0)=(p^2-3p+3)/(p(p+1))`,

`w_p(1)=-2(p-1)/(p(p+1))`,

`w_p(2)=1/(p(p+1))`, `w_p(a)=0` for `a>=3`.         `(MOF12)`

The global cuspidal weight is the signed Euler product

`W_B(pi)=product_(p<=B) w_p(a(pi_p))`,              `(MOF13)`

with the usual spherical restriction at `p>B`.  In particular, even the
unramified local weight is only

`w_p(0)=1-4/p+O(p^(-2))`.                           `(MOF14)`

Thus its product over `p<=B` has logarithmic, not power, decay.  Positivity
is also lost because `w_p(1)<0`.  Existing positive spectral large sieves
cannot simply be applied to `(MOF13)` while retaining the cancellation in
`(MOF9)`.

## 5. What this does and does not solve

For the completed inverse-phase identity

`e_v(a bar(u))=v^(-1) sum_(m mod v) S(-m,a;v)e_v(mu)`, `(MOF15)`

the filter `(MOF7)` handles the factor `mu(v)` in the varying Kloosterman
modulus exactly.  The other Mobius factor remains inside

`hat(alpha)_v(m)=sum_u mu(u)u^(-s)W(u/X)e_v(mu)`.   `(MOF16)`

It depends on the modulus `v`, so after PBK it is not the ordinary Hecke
polynomial `sum_u mu(u)lambda_pi(u)u^(-s)`.  In particular, the inverse
automorphic-L factorization from `automorphic-inverse-l-relative-trace-route.md`
does not follow from `(MOF8)` alone.

The surviving theorem is now more concrete than a generic double-Kuznetsov
request.  It is a **signed Mobius-orbital PBK covariance**: estimate the
PBK spectral side with the explicit weight `(MOF13)` while retaining the
modulus-dependent Fourier vector `(MOF16)`, the rectangular product
frequency, and the direct/dual Ratios centering before absolute values.  A
power saving there would supply the principal-angle estimate `(THCC)`.

## 6. Primary source and verification

- Y. Hu, I. Petrow and M. P. Young, *A generalized PGL(2)
  Petersson/Bruggeman--Kuznetsov formula for analytic applications*,
  arXiv:2411.05672v3, especially equations (7.1), (7.2), (7.4), and (7.5),
  `https://arxiv.org/abs/2411.05672`.

`verify_mobius_orbital_pbk_filter.py` checks the local orbital multiplier,
the local spectral traces, the zero identity mass, and the global equality
with `mu(c)` on exhaustive finite ranges.
