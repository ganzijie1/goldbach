# Hyperuniform Multiscale Target Interface

## 1. Dyadic interval-energy theorem

Let `r_1,...,r_R` be a complex target residual and pad it by zeros to a
dyadic length `M`, `R<=M<2R`. For every dyadic length `L<=M`, define

`E_L(r)=sum_(I in D_L)|sum_(q in I)r_q|^2`,            `(1.1)`

where `D_L` is the partition of `[1,M]` into intervals of length `L`.

Every prefix `[1,Q]` has a canonical disjoint binary decomposition. An
interval of length `L` occurs in at most `L` such prefix decompositions. For
arbitrary positive weights `w_L`, weighted Cauchy--Schwarz gives

`sum_(Q<M)|sum_(q<=Q)r_q|^2
 <=(sum_L 1/w_L)(sum_L w_L L E_L(r))`.                 `(1.2)`

Optimizing with `w_L` proportional to `(L E_L)^(-1/2)` proves

`[sum_(Q<M)|sum_(q<=Q)r_q|^2]^(1/2)
 <=sum_(L dyadic<=M)sqrt(L E_L(r))`.                  `(MSH)`

Zero terms are omitted from the optimized sum. This is a deterministic
multiscale Carleson bound. It converts the target part of P2H into disjoint
short-interval square sums at every dyadic scale.

If only the same variational estimate `E_L<=V_2(r)` is known at every scale,
then `(MSH)` recovers an order-`R V_2(r)` energy bound. This is the sharp
factor-`R` obstruction from `variational-bdh-to-p2h-audit.md`; the
multiscale form shows exactly where improved long-interval cancellation can
beat it.

## 2. Required arithmetic theorem

For the exact model-subtracted Goldbach row masses `r_q` in one period block,
the target half of P2H follows from

`sum_(L dyadic)sqrt(L E_L(r))=o(S(N))`                 `(MS-G)`

after restoring the block weights and summing the finite-window blocks.
The split half has the same form with `r_q` replaced by the endpoint-cell
residual along each row and with the outer target sum retained.

`(MS-G)` is a scale-resolved version of `(TGL)` and `(BNS-BDH)`. It can in
principle combine different inputs:

1. Li--Liu's fourth moment at `L=1`;
2. short-interval Goldbach mean squares at intermediate `L`;
3. a zero-resolvent or Ratios estimate at the longest wavelengths.

No audited theorem currently supplies the required bound uniformly for each
fixed modulus `N`, with exact Toeplitz--Hankel centering.

## 3. Hyperuniformity interpretation

For a stationary model of the target residual, let `F(theta)` denote its
structure factor. Ordinary square-root fluctuations have `F(0)>0`; then
prefix energy grows quadratically in the number of target rows, reproducing
the `X/N^2` warning in the graph bridge.

A sequence is hyperuniform when `F(theta)` vanishes as `theta->0`. The target
Green energy has the spectral density

`F(theta)/[4sin^2(theta/2)]`.                          `(3.1)`

If `F(theta) asymp |theta|^alpha`, local integrability at zero requires

`alpha>1`.                                             `(HU-1)`

Thus P2H asks for more than generic decorrelation and more than weak
hyperuniformity: it asks for one-dimensional class-I, or `H^-1`,
hyperuniformity of the jointly centered Goldbach target residual, at the
relevant normalization. The condition is an arithmetic covariance theorem,
not a probabilistic consequence of GRH.

The later critical Cauchy bridge weakens this threshold.  Its exact chordal
multiplier is `R^2/[2k(R-k)]`, hence `asymp R/k` at low frequency.  The
corresponding structure-factor integral is `int F(theta)dtheta/theta`, which
is finite as soon as `F(theta)=O(|theta|^alpha)` for some `alpha>0`; white
noise gives only a logarithm.  Thus `(C2H)` needs weak hyperuniformity rather
than the class-I condition `alpha>1`, at the cost of logarithmic Hardy-feature
energy.  See `critical-cauchy-transport-bridge.md`.

Primary background references for the terminology and the equivalence
between long-wavelength structure factors and window variance:

- S. Torquato and F. H. Stillinger, *Local Density Fluctuations,
  Hyperuniformity, and Order Metrics*,
  https://arxiv.org/abs/cond-mat/0311532
- D. Hawat, G. Gautier, R. Bardenet and R. Lachièze-Rey, *On estimating the
  structure factor of a point process, with applications to hyperuniformity*,
  https://arxiv.org/abs/2203.08749

## 4. What this route changes

The hyperuniform language does not add an unproved randomness assumption.
It supplies two concrete diagnostics for any future number-theoretic input:

1. direct space: prove scale-dependent bounds for `E_L(r)` and insert them
   into `(MSH)`;
2. frequency space: prove sufficient vanishing of the exact structure factor
   near the trivial target character and insert it into `(TGL)`.

These are rigorously connected by the polynomial Green identity. Either one
would close the target-low-frequency part; neither addresses the split
prefix automatically.

## 5. Audit of short-interval Goldbach results

Matomaki--Radziwill--Tao prove the expected Goldbach asymptotic for all but
`O(H(log X)^(-A))` targets in a consecutive interval of length `H`, when

`X^(8/33+epsilon)<=H<=X^(1-epsilon)`.                  `(5.1)`

This is not an estimate for `(1.1)` on the sampled targets `qN`. There are
only about `H/N` such targets, while the permitted exceptional set has size
`H(log X)^(-A)`. For a modulus `N` growing faster than every fixed power of
`log X`, the theorem allows every sampled multiple of `N` to be exceptional.
It also gives almost-all pointwise asymptotics rather than squared sums of
model-subtracted interval masses.

Grimmelt proves an almost-all Goldbach representation result in intervals
`H>X^(7/120+epsilon)` by a nonnegative-model/minorant method. This improves
the interval length for existence, but the output is again an exceptional-set
statement, not the exact signed covariance `E_L(r)`.

Consequently these theorems do not supply any scale in `(MS-G)` uniformly for
fixed `N`. A usable short-interval import would need either a progression-
restricted exceptional estimate stronger than `o(H/N)`, or directly the
fixed-progression square energy `E_L(r)` with the exact model.

Primary sources:

- K. Matomaki, M. Radziwill and T. Tao, *Correlations of the von Mangoldt and
  higher divisor functions I. Long shift ranges*,
  https://arxiv.org/abs/1707.01315
- L. Grimmelt, *Goldbach Numbers in Short Intervals -- A Nonnegative Model
  Approach*, https://arxiv.org/abs/1910.05187
