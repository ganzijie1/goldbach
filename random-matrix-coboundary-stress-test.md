# Random-Matrix and Coboundary Stress Test

## 1. The sine-kernel benchmark is only critical

For the unit-density sine determinantal process,

`K(x)=sin(pi x)/(pi x)`.

Its total correlation is `h(x)=-K(x)^2`. With Fourier convention
`hat(f)(k)=int f(x)e^(-2pi i kx)dx`,

`hat(K^2)(k)=(1-|k|)_+`,

so the structure factor is exactly

`S_sine(k)=1-hat(K^2)(k)=min(|k|,1)`.                 `(1.1)`

Thus the random-matrix ramp has exponent `alpha=1`. Inserting it into the
one-dimensional Green density gives

`S_sine(k)/k^2 asymp 1/|k|`,                          `(1.2)`

which diverges logarithmically at zero. On a finite cycle/path of length
`R`, the corresponding spectral sum has order `R log R`, not `O(R)`.

Consequently GRH plus ordinary GUE/sine-kernel pair statistics would not by
itself prove a scale-free P2H estimate. This is a stress test, not a
counterexample: the Goldbach row residual is a parity-twisted quadratic
character covariance, not the raw zero-counting field. Its exact model
subtraction or character average may cancel the linear ramp.

Relevant background:

- H. Kosters, *The Riemann Zeta-Function and the Sine Kernel*,
  https://arxiv.org/abs/0803.1141
- M. M. Lugar, M. B. Milinovich and E. Quesada-Herrera, *On the number
  variance of zeta zeros and a conjecture of Berry*,
  https://arxiv.org/abs/2211.14918

## 2. Exact finite coboundary equivalence

Let `r_1,...,r_R` have total zero and put `u_0=u_R=0`,

`u_q=sum_(a<=q)r_a`, `1<=q<R`.

Then

`r_q=u_q-u_(q-1)`                                     `(2.1)`

and exactly

`||r||_(H^-1(path))^2=sum_(q=1)^(R-1)|u_q|^2`.        `(2.2)`

Therefore the target P2H condition is equivalent to constructing a discrete
primitive, or coboundary transfer function, with the required block-summed
`L2` norm. The graph flow in `periodized-discrete-hminusone-bridge.md` is the
two-dimensional version of this statement.

For a stationary process with shift `U`, an `L2` coboundary

`r=(I-U)u`                                             `(2.3)`

has structure factor

`F_r(theta)=|1-e^(i theta)|^2 F_u(theta)`.             `(2.4)`

Conversely, finiteness of

`int F_r(theta)/|1-e^(i theta)|^2 d theta`             `(2.5)`

constructs the `L2` transfer function by spectral division. Equations
`(2.3)--(2.5)` are exactly the stationary form of `(TGK)`.

## 3. What a successful zero theorem must add

The sine ramp fails `(2.5)` by one logarithm. There are three ways the actual
arithmetic covariance could still pass:

1. **ramp cancellation:** the exact `D_N+K_N` subtraction cancels the
   coefficient of `|theta|` in the parity-twisted four-zero statistic;
2. **family-amplitude decay:** averaging odd characters leaves a linear ramp
   whose coefficient tends to zero fast enough for the finite-window block
   sum;
3. **arithmetic coboundary:** the centered binary-prime residual admits an
   explicit transfer sequence `u_q` with small `L2` energy.

A standard pair-correlation or unweighted fourth-moment theorem does not
decide among these. A `4/4` Ratios calculation relevant to P2H must retain the
target shift down to `theta asymp1/R`, subtract the exact model, and compute
whether the linear ramp survives. Merely identifying GUE local statistics is
insufficient.

## 4. Relation to martingale/coboundary methods

Martingale--coboundary decompositions in ergodic theory separate a stationary
sequence into a martingale difference and a discrete derivative. The
martingale component has nonzero low-frequency density and produces the
quadratic prefix scale; only the coboundary component has bounded primitive
energy. Hence importing a central limit theorem, mixing estimate, or
martingale approximation would move in the wrong direction unless its
martingale term vanishes after the exact Goldbach centering.

Background reference:

- M. Gordin and M. Peligrad, *On the functional central limit theorem via
  martingale approximation*, https://arxiv.org/abs/0910.3448

## 5. Verdict

Random-matrix universality alone does not prove P2H. The precise new question
is whether the parity-twisted, model-subtracted four-zero form factor has its
linear sine-kernel ramp canceled. If it does, the residual becomes an
`H^-1` coboundary candidate; if it does not, P2H may be stronger than slow S
and the more flexible `(PCB-RE)` route must remain primary.

