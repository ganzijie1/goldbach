# Cauchy Frequency-Hybrid Criterion

## 1. Exact low/high split

For a target row vector `r` of length `R`, put

`m(k)=min(k,R-k)`, `1<=k<R`,

and use the chordal Cauchy energy

`E_C(r)=sum_(k=1)^(R-1) w_k |r_hat(k)|^2`,

`w_k=R^2/[2k(R-k)]`.                                 `(1.1)`

Because `R/2<=R-m(k)<=R`,

`R/[2m(k)]<=w_k<=R/m(k)`.                            `(1.2)`

For `1<=K<=R/2`, define `E_<K` and `E_>=K` by restricting `(1.1)` to
`m(k)<K` and `m(k)>=K`. Parseval gives the exact deterministic estimate

`E_>=K(r)<=R/K ||r||_2^2`.                           `(CFH1)`

Thus a positive coefficient-energy theorem is useful away from the first
`K` target frequencies even though, by itself, it cannot recover the
coherent low modes.

## 2. A general progression-energy exponent

Let `E_X(qN)` denote the complete model-centered coefficient on one
factor-two endpoint block, before the Hardy pair normalization. To expose
only the scale arithmetic, assume optimistically that model matching and
the split-cell lift have already been made and that

`sum_(q asymp X/N)|E_X(qN)|^2
 <<X^p L^C/N`, `L=log(2X)`.                           `(PE_p)`

The normalized row is `r_q=X^(-1)E_X(qN)`, so

`||r||_2^2<<X^(p-2)L^C/N`.                           `(2.1)`

Since `R asymp X/N`, `(CFH1)` yields

`E_>=K(r)<<X^(p-1)L^C/(N^2 K)`.                      `(CFH2)`

The normalized Hardy feature has Cauchy energy `D_C(K_X)<<L`. Hence the
high-frequency operator price is

`price_>=K<<[X^(p-1)L^(C+1)/(N^2K)]^(1/2)`.          `(CFH3)`

Choose

`K=X^(p-1)L^(C+1) omega_N^(-2)/N^2`,                 `(2.2)`

with `omega_N->0` slowly. Then `(CFH3)=O(omega_N)`. Such a cutoff leaves a
nonempty high-frequency region precisely when

`K=o(R)`, equivalently `X^(p-2)L^(C+1)omega_N^(-2)=o(N)`. `(CFH4)`

## 3. Published versus diagonal-scale energy

Li--Liu's published minor-arc fourth moment has `p=5/2` before granting the
unproved `1/N` progression saving. In that case `(CFH4)` requires

`sqrt(X) L^(C+1)omega_N^(-2)=o(N)`.                  `(3.1)`

Ignoring logs, the boundary is exactly `X=N^2`. At and above the quadratic
scale, no cutoff below `R` makes the positive high-frequency input small.
This recovers the obstruction in the earlier range audit in a sharper
frequency-resolved form.

The diagonal floor of a fourth moment is of size `X^2` up to logarithms.
Suppose the model-matched progression theorem reached that scale:

`sum_q|E_X(qN)|^2<<X^2L^C/N`.                        `(OPT-L2)`

Then `p=2`, so `(CFH4)` is feasible uniformly in `X` whenever a fixed
polylogarithm is `o(N)`. One may take

`K asymp X L^(C+1)omega_N^(-2)/N^2`,

`K/R asymp L^(C+1)omega_N^(-2)/N`.                   `(CFH5)`

Thus an optimal positive theorem would remove all but a `1/N` polylogarithmic
fraction of the target frequencies throughout the finite window.

## 4. Shifted-arc meaning of the remaining band

The roots-of-unity identity in
`cauchy-root-of-unity-shifted-arc-bridge.md` associates mode `k` with

`beta_k=k/X`.                                         `(4.1)`

Under `(OPT-L2)` and `(CFH5)`, the unresolved band is therefore

`0<|beta|<=L^(C+1)omega_N^(-2)/N^2`.                 `(CFH-BETA)`

The original Cauchy statistic ranged to `|beta|asymp1/N`. The hybrid reduces
the phase-sensitive part by a factor essentially `N`. It does not make it a
fixed-height problem: the scaled oscillation `X beta=k` can still be as
large as `X/N^2`, so the published logarithmic-height Ratios hypothesis does
not automatically cover `(CFH-BETA)`.

## 5. Sufficient hybrid condition

For every target and split block `b`, choose `K_b` as in `(CFH5)`. Define
`(HLSA)` by

`sum_b sqrt(D_C(K_b^Hardy)) sqrt(E_<K_b(r_b))=o(S(N))`, `(HLSA)`

together with the corresponding split-coordinate band and all anchored
block masses. Then the proved Cauchy--Beckmann bridge gives

`(OPT-L2)+(HLSA) => (C2H) => slow S`.                 `(CFH6)`

Here `(OPT-L2)` must be the exact jointly `D_N+K_N`-centered,
endpoint-cutoff version, not merely the full-convolution minor-arc theorem.
The zero mode is absent from `(CFH1)` and remains an every-target binary
Goldbach condition. For the projected central block it is conditionally
handled by `(PTZR)` or Gou--Wang--Xu `RC_D`; the periodized anchored masses
remain open.

## 6. Consequence

This hybrid does not prove slow S, but it separates two genuinely different
new theorems at their natural strengths:

1. a phase-blind, diagonal-scale fixed-progression fourth moment for most
   frequencies;
2. a phase-sensitive parity/zero-resolvent estimate only in the narrow band
   `(CFH-BETA)` plus the anchored masses.

The positive shifted-arc counterexample still applies to the second item.
The gain is quantitative localization: full `(RU-PT)` on `1/X<=|beta|<=1/N`
is no longer necessary if `(OPT-L2)` is first proved.

Primary positive-energy source:

- H. Li and Z. Liu, *Fourth moments of prime exponential sums and exceptional
  sets for sums and differences of primes*, https://arxiv.org/abs/2610.26756

`verify_cauchy_frequency_hybrid.py` checks `(1.2)`, `(CFH1)`, the exponent
algebra, the quadratic boundary for `p=5/2`, and the `1/N` low-band fraction
for `p=2`.
