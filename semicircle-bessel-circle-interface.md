# Semicircle--Bessel Circle-Method Interface

## 1. The terminal weight is exactly a semicircle zero mode

The two-anchor theorem removes the terminal law as an independent
assumption, but its natural weight remains useful for auditing possible
arithmetic proofs.  Put

`q(u)=sqrt(u(1-u))`, `0<=u<=1`.                       `(SB1)`

With `x=2u-1`,

`q(u)du=1/4 sqrt(1-x^2)dx`.                          `(SB2)`

Thus `q` is the affine Wigner semicircle density, without normalization.
Its Fourier transform is exactly

`qhat(xi)=int_0^1q(u)exp(-2pi i xi u)du`

`=exp(-pi i xi)J_1(pi xi)/(4xi)`,                    `(SB3)`

with the continuous value `qhat(0)=pi/8`.  In particular
`qhat(xi)=O((1+|xi|)^(-3/2))` and is integrable.

For the Chebyshev polynomials `U_m`,

`int_0^1q(u)U_m(2u-1)U_n(2u-1)du=pi/8 delta_(mn)`,  `(SB4)`

and

`int_0^1q(u)U_m(2u-1)exp(-2pi i xi u)du`

`=pi/4 exp(-pi i xi)(-i)^m(m+1)
 J_(m+1)(pi xi)/(pi xi)`.                            `(SB5)`

This is the exact Chebyshev--Bessel spectral package; no asymptotic
approximation is involved.

## 2. Exact square-coefficient representation

Let

`phi(u)=[u(1-u)]^(1/4)`, so `phi(u)phi(1-u)=q(u)`,   `(SB6)`

and define the target-dependent prime polynomial

`A_N(alpha)=sum_(1<=n<N,(n,N)=1)
 Lambda(n)phi(n/N)exp(2pi i n alpha)`.                `(SB7)`

Then the `N`-th additive coefficient of `A_N^2` is exactly

`[e(N alpha)]A_N(alpha)^2`

`=sum_(n<N,(n(N-n),N)=1)
 Lambda(n)Lambda(N-n)q(n/N)`.                        `(SB8)`

Consequently `(TM0-G)` is the fixed-target coefficient asymptotic

`1/N [e(N alpha)]A_N^2=S(N)pi/8+o(S(N))`.            `(SB9)`

The symmetric fourth root in `(SB6)` avoids a hard endpoint jump in either
factor.  It does not turn the coefficient of `A_N^2` into an energy:
the relevant phase is the complex square, not `|A_N|^2`.

## 3. What Bessel decay does and does not buy

Formula `(SB3)` permits an absolutely convergent superposition of additive
twists.  It is useful for truncating a smooth-weight calculation and for
matching major arcs.  It does not average the target `N`; every twisted term
still extracts the same prescribed additive coefficient.

Parseval gives only

`int_0^1|A_N(alpha)|^2dalpha
 =sum_(n<N)Lambda(n)^2phi(n/N)^2 <<N log N`.          `(SB10)`

The resulting coefficient bound is larger than the expected `asymp N`
main term by a logarithm.  More importantly, inserting the 2026
Li--Liu minor-arc theorem

`int_minor|A_N(alpha)|^4dalpha
 <<N^(5/2)(log N)^100`                               `(SB11)`

and applying Cauchy--Schwarz gives only

`|int_minor A_N(alpha)^2e(-Nalpha)dalpha|
 <<N^(5/4)(log N)^50`.                               `(SB12)`

This exceeds the main term by `N^(1/4)` up to logarithms.  The semicircle
endpoint smoothing changes constants and transform tails, not the target
exponent in the published fourth-moment estimate.

## 4. Chebyshev interpretation of the fixed-mode route

The annular sine coordinates and the global Chebyshev coordinates are two
different diagonalizations:

- Brownian-bridge sines diagonalize cumulative variance locally;
- Chebyshev `U_m` diagonalize the semicircle global weight.

A finite Chebyshev expansion can organize fixed smooth central tests, and
`(SB5)` supplies explicit Bessel transforms for their major arcs.  But a
fixed-target estimate for any positive central profile already has binary
Goldbach strength.  Orthogonality cannot manufacture the missing sign-
sensitive minor-arc cancellation.

The precise useful new arithmetic input would be either

`int_minor A_N(alpha)^2e(-Nalpha)dalpha=o(N S(N))`    `(SB13)`

for every even `N`, or a parity-sensitive fourth-moment theorem that bounds
this selected coefficient rather than its target average.  Current
Dirichlet GRH and `(SB11)` do not provide `(SB13)`.

## 5. Literature placement

- Pintz, *A new explicit formula in the additive theory of primes with
  applications I* (arXiv:1804.05561), supplies a high-level major-arc
  formula, not a pointwise minor-arc closure.
- Li--Liu, *Fourth moments of prime exponential sums and exceptional sets
  for sums and differences of primes* (arXiv:2610.26756), proves `(SB11)`
  under quasi RH and leaves a square-root-size exceptional set.

## 6. Verification

`verify_semicircle_bessel_interface.py` checks:

- the beta integral `int q=pi/8`;
- the Fourier--Bessel formula `(SB3)`;
- Chebyshev orthogonality and the transform `(SB4)--(SB5)`;
- the exact discrete square-coefficient identity `(SB8)`;
- the persistent `N^(1/4)` individual-target gap in `(SB12)`.
