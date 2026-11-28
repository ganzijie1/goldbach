# Cauchy Root-of-Unity Shifted-Arc Bridge

## 1. Exact downsampling identity

Fix integers `N,R>=2` and put `M=NR`.  Let `c_m`, `m in Z/MZ`, be any
complex coefficient sequence and use the nonnormalized cyclic transform

`A_l=sum_(m=0)^(M-1)c_m exp(2pi i lm/M)`.             `(1.1)`

Sample the multiples of `N`,

`r_q=c_(qN)`, `q in Z/RZ`,                            `(1.2)`

and use the unitary target transform

`r_hat(k)=R^(-1/2)sum_(q=0)^(R-1)
 r_q exp(-2pi i kq/R)`.                               `(1.3)`

Fourier inversion followed by the roots-of-unity filter gives exactly

`r_hat(k)=1/(N sqrt(R))
 sum_(a=0)^(N-1) A_(aR-k mod M)`.                     `(RU1)`

In circle notation, `A_l=A(l/M)`, so the sampled target mode is the
coherent average

`r_hat(k)=1/(N sqrt(R))sum_(a mod N)
 A(a/N-k/(NR))`.                                      `(RU2)`

The sum over `a` is inside the absolute square.  Replacing it by the sum of
absolute squares discards precisely the fixed-modulus phase cancellation.

## 2. Exact Cauchy energy

Use the chordal Cauchy graph from
`critical-cauchy-transport-bridge.md`.  After removing the target zero mode,

`E_C(r)=sum_(k=1)^(R-1)
 R^2/[2k(R-k)] |r_hat(k)|^2`.                         `(RU3)`

Substituting `(RU2)` yields the exact shifted-arc identity

`E_C(r)=1/(2N^2)
 sum_(k=1)^(R-1) R/[k(R-k)]`

` *|sum_(a mod N)A(a/N-k/(NR))|^2`.                  `(RU-C)`

For `1<=k<=R/2`, the effective multiplier is comparable to `1/k`.  Thus
the Cauchy graph asks for a logarithmically weighted neighborhood of the
rational grid `a/N`; the path graph would place a quadratic `1/k^2`
resolvent at the same grid.

## 3. Goldbach specialization

Let

`S_X(alpha)=sum_n Lambda(n)w(n/X)e(n alpha)`           `(3.1)`

on one factor-two endpoint block, and let `C_X(alpha)` be
`S_X(alpha)^2` or `|S_X(alpha)|^2` after subtracting the exact smoothed
`D_N+K_N` major coefficient for the Hankel or Toeplitz sheet.  Its Fourier
coefficient is the corresponding model-centered Goldbach or prime-difference
target residual.  Formula `(RU-C)` then identifies the target part of the
critical Cauchy source price with a single fixed-modulus shifted-arc fourth
moment.

The shift size is

`beta_k=k/(NR)=k/X`                                   `(3.2)`

when `R asymp X/N`.  The difficult modes are exactly the small additive
shifts away from each rational point `a/N`.  Expanding
`S_X(a/N-beta_k)` by additive-to-multiplicative Fourier transform turns
`(RU-C)` into a parity-sensitive four-character covariance with the same
near-zero shift.  This is the circle-method form of the periodized
zero-resolvent law.

More explicitly, first restrict the endpoint weight `f(n)` to `(n,N)=1`
and put

`P_chi(beta)=sum_n f(n)chi(n)e(-n beta)`.              `(3.3)`

Dirichlet character orthogonality gives the exact identity

`sum_(a mod N) S_f(a/N-beta)^2`

` =N/phi(N) sum_(chi mod N)
       chi(-1)P_chi(beta)P_(bar chi)(beta)`.           `(RU-CHI)`

The terms with `(n,N)>1`, principal-character pole, imprimitive characters
and the local model must be restored exactly; they are the same explicit
corrections already present in `(PTZR)`.  After those corrections, `(RU-C)`
is a logarithmically shifted parity-twisted `2/2` character covariance:

`1/[2phi(N)^2] sum_(k=1)^(R-1) R/[k(R-k)]`

` *|sum_chi chi(-1)P_chi(beta_k)P_(bar chi)(beta_k)
      -character_model(beta_k)|^2`.                  `(RU-PT)`

Under Dirichlet GRH each `P_chi` has a critical-line zero expansion.  GRH
controls the individual waves but not the coherent parity sum in `(RU-PT)`.

## 4. New scalar sufficient condition

For every finite-window block `b`, let `C_b(alpha)` be the complete jointly
centered Toeplitz--Hankel circle function, let `R_b` be its number of
sampled target rows, and let `J_b` be the number of retained split cells.
Define `(LSA4)` to be the block-summable estimate

`sum_b sqrt(log(2+R_b)+log(2+J_b))`

`       *sqrt(E_C(r_b))=o(S(N))`,                    `(LSA4)`

together with the analogous endpoint-split Cauchy energy and the anchored
block masses.  Here `E_C(r_b)` may be evaluated either from the coefficient
vector by `(RU3)` or directly from shifted arcs by `(RU-C)`.

The feature estimate `(CT4)` and the OpenAI--Cauchy--Beckmann interface give

`(LSA4) => (C2H) => ||T_N||=o(S(N))`.                 `(4.1)`

This is not a new hypothesis in disguise at operator level: `(RU-C)` is one
explicit positive scalar fourth-order statistic with a fixed logarithmic
kernel.  It is stronger than the optimal operator estimate but weaker in
low-frequency weighting than the path-resolvent statistic `(TGL)`.

## 5. Exact relation to the published unweighted fourth moment

Cauchy--Schwarz in `(RU1)` gives

`|r_hat(k)|^2<=1/(NR)
 sum_(a mod N)|A_(aR-k)|^2`.                          `(5.1)`

This imports an unweighted circle fourth moment only after paying the
largest Cauchy multiplier, of order `R`.  It does not exploit cancellation
among the `N` rational points.  The Li--Liu theorem therefore supplies a
valid crude upper bound but not `(LSA4)` at the full finite-window scale, in
agreement with `cauchy-li-liu-fourth-moment-range-audit.md`.

A theorem capable of closing the new bridge must keep the coherent rational
sum in `(RU-C)`.  Two equivalent research targets are:

1. a fixed-modulus logarithmic shifted-arc fourth moment for `C_X`;
2. the explicit parity-twisted character covariance `(RU-PT)`, uniformly
   for `1/X<=|beta|<=1/N` and integrated with `d beta/|beta|`.

Ordinary pair correlation and an unweighted fourth moment do not state
either result.

## 6. Zero mode and phase warning

The excluded mode

`r_hat(0)=R^(-1/2)sum_q r_q`                           `(6.1)`

is the block mass.  It must be anchored or proved small separately; no
negative homogeneous Sobolev norm sees it.  On the critical `q=1` block
this retains the every-target binary Goldbach content.

Moreover, `(RU-C)` contains

`|sum_a A(a/N-beta)|^2`, not `sum_a|A(a/N-beta)|^2`.
OpenAI's positive Euclidean price can route a proved bound for this coherent
quantity, but cannot replace it by singular-value data without losing the
phase that distinguishes a fixed Goldbach target.

## 7. Verification

`verify_cauchy_root_of_unity_shifted_arc_bridge.py` checks `(RU1)--(RU-C)`
for arbitrary complex sequences, cyclic convolutions and centered target
vectors, verifies `(RU-CHI)` over finite prime fields, and checks the
Cauchy--Schwarz import and zero-mode separation.
