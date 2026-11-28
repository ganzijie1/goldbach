# Exploratory Goldbach-Hankel Finite Sections

## Status

These calculations are non-rigorous Nystrom approximations to the compressed
operator `H_N^G`. They are intended to find obvious counterexamples and catch
normalization errors. They do not prove an upper bound, because quadrature and
truncation errors have not been enclosed and the step discontinuities from
the arithmetic atoms slow convergence.

The implementation is `explore_hankel_compression.py`. It includes all
von-Mangoldt prime-power atoms up to `N`, the coprimality restriction, the
Goldbach singular series, and the exact incomplete-beta antiderivative of the
continuous density. Only the final weighted integral operator is discretized.

## Initial scale check

Using 480 Gauss-Legendre nodes in the logit interval `[-20,20]` gave:

| N | approximate norm | delta_N | ratio |
|---:|---:|---:|---:|
| 1,000 | 0.10045 | 0.76175 | 0.13186 |
| 10,000 | 0.08125 | 0.37087 | 0.21908 |
| 100,000 | 0.01912 | 0.16390 | 0.11664 |

The ratio was also below `0.25` in the tested 160-, 240-, and 320-node
sections for `N=100`, `1,000`, and `10,000`.

## Extended scale and factor-structure checks

The same non-rigorous calculation was extended on 25 November 2026:

| N | nodes | approximate norm | delta_N | ratio |
|---:|---:|---:|---:|---:|
| 250,000 | 320 | 0.009937 | 0.116280 | 0.08546 |
| 500,000 | 320 | 0.011862 | 0.089195 | 0.13299 |
| 510,510 | 400 | 0.010515 | 0.155866 | 0.06746 |
| 720,720 | 400 | 0.009657 | 0.132046 | 0.07313 |
| 999,960 | 400 | 0.010047 | 0.100720 | 0.09975 |
| 999,998 | 400 | 0.008078 | 0.060254 | 0.13406 |
| 1,000,000 | 320 | 0.003643 | 0.068133 | 0.05347 |
| 1,000,000 | 480 | 0.003353 | 0.068133 | 0.04922 |
| 1,000,000 | 640 | 0.003393 | 0.068133 | 0.04980 |
| 2,000,000 | 400 | 0.002513 | 0.051848 | 0.04847 |
| 5,000,000 | 400 | 0.002278 | 0.035947 | 0.06338 |
| 10,000,000 | 400 | 0.000919 | 0.027151 | 0.03384 |

This includes highly composite targets and a target with very different local
factor structure.  The projected search was subsequently extended to ten
million. No sampled ratio exceeded the earlier `0.25` ceiling. The
480/640-node values at `N=1,000,000` are close, but this is convergence
evidence only; Gaussian quadrature still does not enclose the discontinuous
atomic kernel.

## Hilbert--Schmidt scale check

The finite-section code now also reports the Euclidean norm of all sampled
eigenvalues, which is the section's Hilbert--Schmidt norm. With 400 nodes and
logit cutoff 18:

| N | approximate operator norm | approximate HS norm | delta_N | HS/delta_N |
|---:|---:|---:|---:|---:|
| 10,000 | 0.081179 | 0.100498 | 0.370871 | 0.27098 |
| 100,000 | 0.019332 | 0.026572 | 0.163903 | 0.16212 |
| 1,000,000 | 0.003362 | 0.006989 | 0.068133 | 0.10257 |

Thus the stronger sufficient condition `||H_N^G||_HS<=delta_N` has ample
room in these sections and becomes relatively smaller over this range. This
motivates the exact four-prime energy target in
`projected-rg-high-trace-target.md`. It remains non-rigorous: a finite
section can underestimate the full Hilbert--Schmidt norm, and no uniform tail
enclosure has been proved.

## Interpretation

No tested section produced an eigenvalue above `delta_N`. This supports only
two limited conclusions:

1. the exact compression and its normalization do not exhibit an immediate
   numerical contradiction at these moduli;
2. the `n+m=N` block by itself may have room below the R threshold.

It does **not** support Hypothesis R as a theorem. At `N=1,000`, changing the
node count and logit cutoff moved the reported norm by roughly ten percent.
Moreover, the full `T_N` includes every scale above `N` and cross-block
couplings that this calculation omits.

This limitation is now concrete.  The counterexample audited in
`hypothesis-r-counterexample-audit.md` uses a matrix entry between a short
scale `m<<N` and a scale near `N`, producing
`Lambda(N-m)-Lambda(N+m)`.  That opposite-shift entry is absent from
`Q_<N T_N Q_<N`.  Hence these small compressed norms do not conflict with
the claimed failure of R for the full operator.

A rigorous falsification test would replace Nystrom sampling by a Galerkin
compression with interval arithmetic. A rigorous proof would additionally
need a certified tail bound uniform in `N`, which is currently unavailable.

## Multicopy and component diagnostics

The program now accepts `--components` and `--hierarchy k ...`.  The first
reports the arithmetic and model operator norms before subtraction; the
second reports the exact matrix symmetric-projector upper value
`h_k(s_i^2)^(1/(2k))`.  At 120 nodes and cutoff 18, orthogonally labeling the
two branches costs factors 11.91, 9.71, and 37.01 over the centered residual
at `N=1000,10000,100000`.  By contrast, the 20-copy centered hierarchy is
within factors 1.0444, 1.0078, and 1.0124 of the corresponding sampled norm.

The algebraic interpretation and full table are in
`goldbach-hankel-multicopy-finite-section.md`.  These diagnostics validate a
normalization and eliminate the uncentered branch lift; they do not supply
the every-target high-order prime-correlation estimate needed for a proof.
