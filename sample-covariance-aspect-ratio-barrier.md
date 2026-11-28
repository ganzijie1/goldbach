# Sample-Covariance Aspect-Ratio Barrier

## 1. Character covariance as an empirical covariance

The projected zero representation has the exact form

`A_N=(2/phi(N))sum_(chi odd) w_chi tensor w_chi`.      `(1.1)`

There are `M=phi(N)/2` odd-character samples. On a period block at endpoint
scale `X`, there are approximately

`R=X/N`                                                `(1.2)`

target rows. If the vectors `w_chi` behaved like independent isotropic
samples in an `R`-dimensional target space, `(1.1)` would be a standard
sample covariance with aspect ratio

`gamma=R/M asymp X/[N phi(N)]`,                        `(1.3)`

which is `X/N^2` up to the totient factor.

## 2. Exact Gaussian benchmark

Let `x_1,...,x_M` be independent standard complex Gaussian vectors in
`C^R`, and put

`Sigma_hat=M^(-1)sum_i x_i x_i^*`.

Wick's second moment gives exactly

`E Tr(Sigma_hat^2)=R+R^2/M`,

`E||Sigma_hat-I||_HS^2=R^2/M`.                        `(2.1)`

Marchenko--Pastur/Bai--Yin behavior gives the operator scale

`||Sigma_hat-I|| asymp 2sqrt(gamma)+gamma`             `(2.2)`

for fixed nonzero `gamma`. More generally, sharp covariance concentration
uses the effective rank

`r_eff(Sigma)=Tr(Sigma)/||Sigma||`

and has error scale

`||Sigma||[sqrt(r_eff/M) vee r_eff/M]`.                `(2.3)`

Thus generic covariance concentration vanishes only when
`r_eff=o(M)`.

Primary reference for `(2.3)`:

- V. Koltchinskii and K. Lounici, *Concentration Inequalities and Moment
  Bounds for Sample Covariance Operators*,
  https://arxiv.org/abs/1405.2468

## 3. A deterministic rank obstruction above the quadratic scale

If `R>M`, every empirical covariance in `(2.1)` has rank at most `M`, hence
has at least `R-M` zero eigenvalues. For isotropic population covariance,

`||Sigma_hat-I||>=1`.                                  `(3.1)`

By `(1.2)--(1.3)`, the crossover `R=M` occurs at
`X asymp N phi(N)`, essentially `N^2`. This is the same quadratic scale at
which the independent-target P2H energy `X/N^2` stops decaying.

The agreement is not accidental: the graph warning, the random-matrix
aspect ratio and the character sample count are three forms of the same
dimension-versus-averaging obstruction.

## 4. Consequence for spectral tools

Ordinary random-matrix concentration, asymptotic freeness, matrix Bernstein,
or Gaussian covariance heuristics cannot prove the full finite-window
estimate if the relevant effective rank is comparable to `R`. They predict
a nonvanishing error at `X=N^2` and a rank defect beyond it.

This does not prove P2H or slow S false. The actual vectors are neither
independent nor isotropic in a generic `R`-space. There are two valid escape
routes:

1. prove that the Hardy/Toeplitz--Hankel population covariance on every block
   has `r_eff=o(phi(N))`, uniformly through the finite window;
2. exploit arithmetic dependence among characters/targets to obtain ramp
   cancellation stronger than independent sampling.

The graph `H^-1` factorization is an attempt at the first route: smooth
features have dimension-free Dirichlet energy even when the raw cell count
is large. The remaining `(TGL)/(MS-G)` estimate is what prevents low target
frequencies from restoring the full aspect ratio.

There is a stronger deterministic warning. The odd characters form an exact
Fourier basis, not independent samples. Hence Wishart concentration supplies a
scale benchmark only. In the exact Hilbert--Schmidt expansion the double
character sum produces a product of two reflection-odd projectors, not an
independent-sample variance. Any actual `1/phi(N)` gain must be proved for that
cross-character projector kernel; see `character-fourier-design-vs-cue.md`.

## 5. A new effective-rank target

Let `Sigma_(N,b)` be the exact population/model covariance of the normalized
Hardy feature field on block `b`. A sample-covariance proof would require

`sum_b ||Sigma_(N,b)||[
 sqrt(r_eff(Sigma_(N,b))/phi(N))
 +r_eff(Sigma_(N,b))/phi(N)]=o(S(N))`,                `(ERC)`

together with a deterministic arithmetic replacement for independence and
the exact `D_N+K_N` bias subtraction.

`(ERC)` is not known. It is a quantitatively testable alternative to strong
target hyperuniformity and clarifies what a random-matrix/free-probability
route would actually have to establish.
