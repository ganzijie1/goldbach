# Pascadi Kloosterman Spectrum and the Prime-Leg Barrier

## 1. The 25 November 2026 spectral improvement

For arbitrary complex sequences supported on `[1,N]`, Pascadi proves,
uniformly for `0<|a|<<N^(4/3)`,

`sum_((m,n)=1) alpha_m beta_n e(a bar(m)/n)`

` <<||alpha||_2||beta||_2 N^(11/12+o(1)).`              `(PKS1)`

The proof converts Kloosterman fractions to Kloosterman sums and applies
the automorphic spectrum, including a new level-averaged large sieve for
the exceptional Maass spectrum.  This improves the balanced fixed-numerator
savings from `N^(1/20)` (Bettin--Chandee) and `N^(1/16)`
(Dong--Robles--Zeindler) to `N^(1/12)`.

Primary source:

- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917v1, Theorems 1.1, 1.2 and 5.3,
  `https://arxiv.org/abs/2611.34917`.

## 2. Exact determinant application

For smooth fixed `f,g` supported in `(1,2)` and arbitrary sequences
`alpha,beta` on `n_1,n_2 asymp N`, define

`S_Delta(N)=sum_(m_1n_2-m_2n_1=Delta)`

` alpha_(n_1)beta_(n_2)f(m_1/N)g(m_2/N).`              `(PKS2)`

Pascadi's Theorem 5.3 subtracts an explicit zero-frequency main term and
bounds the remainder by

`||alpha||_2||beta||_2 N^(o(1))`

` *min{N^(19/20), N^(11/12)+N^(7/8)|Delta|^(1/32)`

`                         +|Delta|^(1/2)}.`             `(PKS3)`

For `|Delta|<<N^(4/3)`, the second entry is `N^(11/12+o(1))`.
At the balanced replica scale `|Delta|asymp N^2`, however,

`N^(7/8)|Delta|^(1/32)=N^(15/16)`

and `|Delta|^(1/2)=N`, so the minimum in `(PKS3)` selects
`N^(19/20)`.  The new `N^(11/12)` spectral saving therefore does not by
itself improve the critical determinant exponent.

If `alpha` and `beta` are prime indicators, then
`||alpha||_2||beta||_2 asymp N/log N`.  In an interior two-prime box,
`(PKS3)` consequently has critical error

`N^(39/20+o(1))/log N`,

against a main scale `N^2/(log N)^2`: relative
`N^(-1/20+o(1))log N`.  This agrees with the independently audited Guria
endpoint benchmark, but still weights only two of the four determinant
coordinates by primes.

## 3. Where smoothness enters

Write `d=(n_1,n_2)`, `n_1=du`, `n_2=dv`.  The determinant equation forces
`d|Delta` and

`m_2=-(Delta/d)bar(u) (mod v).`                         `(PKS4)`

Poisson summation in the smooth `m_2` weight produces frequencies `h` and
the Kloosterman fraction

`e(-(h Delta/d)bar(u)/v).`                              `(PKS5)`

The transformed smooth weight satisfies, for every `B`,

`partial_s^i partial_t^j K_(d,h)(s,t)
 <<d(1+|h|d)^(-B).`                                    `(PKS6)`

This rapid decay makes the `h`-sum summable and allows `(PKS1)` to be
inserted.  If the `m_2` weight is replaced by a prime indicator, finite
Fourier inversion remains exact, but `(PKS6)` is replaced by a prime
exponential sum with no rapid frequency decay.  Applying Vaughan or
Heath--Brown identities then creates Type-I/II bilinear prime sums; it does
not recreate the smooth transform for free.

Thus the missing four-prime theorem is not obtained by choosing all four
sequences arbitrarily in `(PKS3)`: only the `n_1,n_2` legs are arbitrary.
The `m_1,m_2` legs are the smooth variables on which the Poisson step and
frequency truncation depend.

## 4. Exact upgraded target

For the four-prime wraparound, the new spectral input suggests the following
route.

1. Put linked prime coefficients on `n_1,n_2`; `(PKS1)` already accepts
   these with their exact `l2` norms.
2. Expand the prime weight on `m_2` by a parity-sensitive Vaughan or
   Heath--Brown identity before Fourier transformation.
3. Prove a prime-frequency analogue of `(PKS6)` after Type-I/II
   decomposition, retaining the numerator `h Delta/d` and the linked local
   factors.
4. Remove the `|Delta|^(1/2)` loss in `(PKS3)` at
   `|Delta|asymp N^2`, or bypass it using the older uniform
   `N^(19/20)` branch.
5. Identify the zero-frequency and local terms with the diagonal/swapped
   Ratios projections before taking absolute values.

The new paper supplies the required arbitrary-coefficient Kloosterman
operator on two legs.  What remains is a parity-sensitive prime Fourier
theorem on the other two legs and the signed main-term matching.  This is a
strictly smaller target than an unspecified four-variable relative trace
formula, but it is not proved in the cited work.

## 5. Verification

`verify_pascadi_kloosterman_spectrum_barrier.py` checks the exponent ranges,
the critical minimum in `(PKS3)`, the prime-indicator norm conversion, exact
determinant congruence reduction, and finite Fourier inversion on small
moduli.
