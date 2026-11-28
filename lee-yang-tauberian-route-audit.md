# Lee--Yang, Stable-Polynomial, and Tauberian Audit

## 1. Goldbach as a coefficient problem

For a cutoff `X`, put

`P_X(z)=sum_(n<=X)Lambda(n)z^n`.                       `(1.1)`

For `N<=X`, the log-weighted Goldbach count is exactly

`R(N)=[z^N]P_X(z)^2`.                                  `(1.2)`

This invites three methods from statistical mechanics and analytic
combinatorics: Lee--Yang zero geometry, real-stable/strongly Rayleigh
polynomials, and Tauberian transfer from a generating-function singularity.

## 2. Real stability is incompatible with the prime coefficients

A univariate real-stable polynomial with nonnegative coefficients has only
real nonpositive zeros. After removing a possible power of `z`, it has the
form

`c product_j(z+a_j)`, `a_j>0`.                          `(2.1)`

Every coefficient between its lowest and highest nonzero degrees is then a
positive elementary symmetric function of the `a_j`. Hence its coefficient
sequence has no internal zeros. This is also the univariate shadow of the
no-internal-zero and ultra-log-concavity properties in strongly Rayleigh
theory.

The von Mangoldt coefficients violate this at the first ordinary composite
between primes:

`Lambda(5)>0`, `Lambda(6)=0`, `Lambda(7)>0`.            `(2.2)`

Therefore `P_X` is not real stable for any `X>=7`. Nor can it be the diagonal
specialization of a stable multivariate lift: setting all upper-half-plane
variables equal preserves stability and would make the diagonal polynomial
stable, contradicting (2.2).

This rules out a direct strongly Rayleigh, determinantal-measure, or stable-
polynomial proof of coefficient positivity for the raw prime polynomial.

## 3. Lee--Yang circle location alone does not force support

For every `M>=2`,

`Q_M(z)=1+z^M`                                         `(3.1)`

has all its zeros on the unit circle, since `z^M=-1`. But

`Q_M(z)^2=1+2z^M+z^(2M)`                               `(3.2)`

has zero coefficients at every other degree. Thus even perfect Lee--Yang
circle localization does not imply that a self-convolution has full support.
One would need additional angular amplitude information strong enough to
control the named Cauchy coefficient; that is the square-phase information
already isolated in `(PSC)`.

## 4. Hayman admissibility returns to the minor arcs

Hayman's method can give positive coefficient asymptotics when a generating
function has a dominant saddle and is uniformly smaller away from a shrinking
major arc. Applied to `P_X(z)^2`, the necessary decay is a bound of the form

`|P_X(r exp(i theta))|^2 << P_X(r)^2`                  `(4.1)`

off all relevant rational arcs, with enough uniformity to extract the
coefficient `N`.

For primes there are multiple rational saddles whose main terms assemble the
Goldbach singular series. Establishing (4.1) after subtracting those saddles
is precisely the binary circle-method minor-arc square-phase problem. Calling
it Hayman admissibility changes the analytic language but does not weaken the
required arithmetic estimate.

## 5. Tauberian averages cannot give every-target positivity

Under RH, Languasco--Zaccagnini obtain a zero-explicit asymptotic for the
summatory Goldbach function. Tauberian theorems naturally recover such
partial-sum information from a boundary singularity, but a partial-sum
asymptotic does not control every coefficient.

The elementary sequence

`b_n=0` if `n` is a power of two, and `b_n=1` otherwise  `(5.1)`

is nonnegative and satisfies

`sum_(n<=x)b_n=x+O(log x)`,                            `(5.2)`

yet has infinitely many zero coefficients. Equivalently, its ordinary
generating function has the same leading positive-axis singularity as
`1/(1-z)` while retaining infinitely many holes.

Therefore neither a leading Tauberian term nor the known RH summatory
Goldbach explicit formula can prove the every-even-`N` statement. A local
Tauberian hypothesis strong enough to exclude the holes would itself be a
new short-scale/fixed-target regularity theorem.

## 6. Verdict

The three routes split cleanly:

1. real stability is false for the raw von Mangoldt polynomial;
2. Lee--Yang circle localization is too weak to force convolution support;
3. Tauberian singularity information controls averages, not every target;
4. Hayman-type coefficient asymptotics would work only after proving the
   same phase-sensitive minor-arc estimate required by `(PTZR)/(PSC)`.

These methods remain useful organizational languages, but they do not supply
the missing zero-label connector from GRH alone.

Primary sources:

- Borcea--Branden--Liggett, *Negative dependence and the geometry of
  polynomials*: https://arxiv.org/abs/0707.2340
- Pierce--Turnage-Butterbaugh--Zaman, *A guide to Tauberian theorems for
  arithmetic applications*: https://arxiv.org/abs/2504.16233
- Languasco--Zaccagnini, *The number of Goldbach representations of an
  integer*: https://arxiv.org/abs/1011.3198

## 7. Verification

`verify_lee_yang_tauberian_barriers.py` checks the internal-zero obstruction,
the unit-circle sparse-square family, and the exact logarithmic number of
holes in the Tauberian counterexample.
