# Homometric Prime Phase-Retrieval Barrier

## 1. Why phase retrieval is the right comparison

For a finitely supported nonnegative sequence `a_n`, put

`S_a(alpha)=sum_n a_n e(n alpha)`.                    `(1.1)`

Every pointwise magnitude statistic of `S_a` is determined by the
autocorrelation

`a star a_tilde(h)=sum_n a_n a_(n-h)`,                `(1.2)`

because `|S_a|^2` is its Fourier transform. The Goldbach coefficient instead
belongs to the sum convolution

`a*a(t)=sum_(m+n=t)a_m a_n`,                          `(1.3)`

whose transform is `S_a(alpha)^2`. Recovering `(1.3)` from `|S_a|` is a
crystallographic phase-retrieval problem, not a positive-moment estimate.

Two finite sets are homometric when they have the same difference multiset,
hence the same autocorrelation and Fourier magnitude. This terminology and
its relation to diffraction/autocorrelation are standard; see Baake--Grimm,
*Homometric model sets and window covariograms*,
https://arxiv.org/abs/math/0610411, and Bendory--Edidin,
*Toward a mathematical theory of the crystallographic phase retrieval
problem*, https://arxiv.org/abs/2002.10081.

## 2. An exact nonnegative homometric pair

Take

`A={0,1,4,6}`, `B={0,2,5,6}`.                        `(2.1)`

Direct enumeration gives identical ordered difference multisets:

`#{(a,a') in A^2:a-a'=h}=#{(b,b') in B^2:b-b'=h}`   `(HOM)`

for every integer `h`. Consequently

`|sum_(a in A)e(a alpha)|=|sum_(b in B)e(b alpha)|`  `(2.2)`

for every real `alpha`. The equality is pointwise, so all positive moments,
all power spectra, every tensor power of the magnitude data and the complete
Toeplitz autocorrelation agree.

The sum multisets differ. At target `t=4`,

`#{(a,a') in A^2:a+a'=4}=2`,

`#{(b,b') in B^2:b+b'=4}=1`.                          `(HOM-SUM)`

Thus nonnegativity, sparsity and complete noiseless magnitude data still do
not determine the Goldbach-oriented square phase.

## 3. The ambiguity can live on actual primes

Affine maps preserve homometry. With `c=1225087` and `L=6`, all six numbers

`c+Lj`, `j in {0,1,2,4,5,6}`,                        `(3.1)`

are prime. Hence the two prime sets

`P_A={1225087,1225093,1225111,1225123}`,

`P_B={1225087,1225099,1225117,1225123}`               `(3.2)`

have exactly equal unweighted Fourier magnitudes for every frequency. Their
prime-indicator Goldbach coefficients at

`T=2c+4L=2450198`                                    `(3.3)`

are respectively `2` and `1`.

This is a finite structural counterexample, not an assertion that either
set models the global primes. Its point is narrower: prime support and
positive coefficients do not remove homometric phase ambiguity.

## 4. Von Mangoldt weights remain nearly indistinguishable

Let

`W_A(alpha)=sum_(p in P_A)(log p)e(p alpha)`,

and define `W_B` similarly. Replace every `log(c+Lj)` by `log c`. The two
resulting magnitudes agree exactly by `(2.2)`. Since

`0<=log(c+Lj)-log c<=Lj/c`,                           `(4.1)`

the triangle inequality gives uniformly in `alpha`

`||W_A(alpha)|-|W_B(alpha)||`

` <=L/c [sum_(a in A)a+sum_(b in B)b]=144/c`

` <1.18*10^(-4)`.                                    `(HOM-LAM)`

Nevertheless the weighted sum-convolution coefficients at `(3.3)` differ
by

`2 log(c)log(c+4L)-log(c+2L)^2`

` =196.519245...=(1.0000013...)log(c)^2`.             `(HOM-G)`

Thus an arbitrarily accurate-looking phase-blind comparison can coexist
with a main-sized discrepancy in one Goldbach coefficient. The numerical
closeness here is certified by the elementary bound `(4.1)`, not inferred
from sampled plots.

## 5. Consequence for the Cauchy/Strassen route

The earlier aligned/balanced shifted-arc example showed an abstract phase
gap. The homometric pair shows that the gap persists under three additional
constraints often proposed as repairs:

1. the coefficient sequence is nonnegative;
2. it is a sparse indicator supported entirely on primes;
3. the full Fourier magnitude is known, not merely one fourth moment.

Therefore a proof of `(RU-PT)` or `(HLSA)` cannot be replaced by
autocorrelation, singular values, ordinary Strassen spectral points, or any
collection of positive moments. A successful argument must use information
special to the actual von Mangoldt sequence that distinguishes sum phase
from difference data: the parity-twisted character covariance, a signed
Ratios theorem, or an equivalent arithmetic phase law.

This barrier does not prove slow S false and does not say that the actual
von Mangoldt sequence has a homometric competitor. It rules out a proof
principle: positivity plus magnitude data is not injective on the relevant
class, even at prime-supported examples.

`verify_homometric_prime_phase_retrieval.py` checks exact difference and sum
multisets, primality, pointwise Fourier-magnitude equality, the uniform
von-Mangoldt perturbation bound and the target coefficient gap.
