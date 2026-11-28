# Sobolev Sampling Interface for Goldbach Target Energy

## 1. The sampling problem

Summatory Goldbach and Riesz-mean papers control a function of a continuous
endpoint.  The periodized Li--Liu block samples only the arithmetic lattice

`N,2N,...,QN`.

An integral estimate does not automatically control those samples.  The
exact missing price is a Sobolev trace term.

Let `F` be absolutely continuous on `[0,Qh]`.  On
`I_q=[(q-1)h,qh]`, for every `t in I_q`,

`F(qh)=F(t)+int_t^(qh) F'(u)du`.

Cauchy--Schwarz and `|a+b|^2<=2|a|^2+2|b|^2` give, after averaging over
`t`,

`|F(qh)|^2
 <=2/h int_(I_q)|F(t)|^2dt
   +2h int_(I_q)|F'(t)|^2dt`.                         `(ST)`

Summing the disjoint cells gives

`sum_(q=1)^Q |F(qh)|^2
 <=2/h int_0^(Qh)|F|^2+2h int_0^(Qh)|F'|^2`.         `(SGS)`

More generally, for every `eta>0`, the constants are
`(1+eta)/h` and `(1+1/eta)h`.  The powers of `h` are forced by scaling.

## 2. Exact discrete interpolation

Let `e_1,...,e_(Qh)` be a complex residual sequence and

`S_m=sum_(n<=m)e_n`, `S_0=0`.

Interpolate linearly between the integers.  Then

`int_0^(Qh)|F'|^2=sum_n |e_n|^2`,                    `(2.1)`

and on `[m,m+1]`,

`int_m^(m+1)|F|^2
 =( |S_m|^2+Re(S_m conjugate(S_(m+1)))+|S_(m+1)|^2 )/3`. `(2.2)`

Thus `(SGS)` is an entirely discrete inequality bounding the sampled prefix
energy `sum_q|S_(qh)|^2` by a continuous prefix mean square plus the raw
increment square energy.

## 3. Goldbach interpretation

Take `e_n` to be the jointly centered Goldbach representation residual at
target `n`, with the singular-series/model terms subtracted before forming
prefixes.  Put `h=N`.  Then:

1. `int|F|^2` is a continuous/summatory Goldbach variance;
2. `int|F'|^2=sum|e_n|^2` is a pointwise Goldbach residual second moment,
   which is a fourth-order prime correlation after expansion;
3. `sum_q|F(qN)|^2` is the sampled target-prefix energy entering the target
   component of `(2D-cum)/(P2H)`.

Therefore a genuine route from average literature to slow S is the paired
input

`1/N int_0^X |F(t)|^2dt + N int_0^X |F'(t)|^2dt
 =o(P2H target budget)`.                              `(SGS-G)`

This is sufficient after the existing graph Beckmann and feature-energy
estimates.  Neither summand may simply be dropped.

## 4. What current average results provide

Nguyen's GRH formula controls the summatory function at one endpoint with an
error of order `X` times logarithms.  Using its supremum in `(SGS)` gives
only the trivial factor `Q`: it does not create an `L^2` gain over the
sampled targets.

Cesaro/Riesz formulas smooth the target variable, but a single smoothed
functional is not the full integral `int|F|^2`.  Variational BDH estimates
are closer to the first term but average over moduli, so they can leave the
particular modulus `N` exceptional.

Even a future continuous mean-square theorem would still leave the second
term.  For piecewise-linear interpolation it is exactly the square sum of
the individual centered Goldbach coefficients.  Bounding it at the scale
needed by `(SGS-G)` is a fixed-modulus fourth-order theorem of the same type
as `(BNS-BDH)/(LC4)`.  The sampling argument does not prove that theorem; it
shows why some control of high target frequencies is unavoidable.

## 5. Aliasing formulation

In signal-processing language, `int|F|^2` controls average energy, while
`int|F'|^2` penalizes frequencies above the sampling rate `1/N`.  Without
the derivative term, a narrow spike can sit at every `qN` while having small
integral energy.  Equivalently, high-frequency target modes can alias into
the sampled lattice.

A band-limited theorem at frequency `<<1/N` would absorb the derivative term
into the first.  The Goldbach residual is not band-limited at that scale.
Proving that its high-frequency component is small is another equivalent
form of the missing fixed-modulus covariance estimate.

This rules out a common shortcut: continuous Riesz smoothing cannot be
sampled at `qN` without either a Sobolev derivative bound, a band-limit, or
an arithmetic anti-aliasing theorem.

## 6. Interaction with reflection

The split coordinate has a double zero from reflection and zero row mass,
so its Green singularity can be moved to a second primitive.  The target
coordinate has only one forced zero.  Consequently `(SGS)` is principally a
target-direction interface; reflection does not remove its derivative term.

The most economical new arithmetic theorem would jointly prove:

1. a continuous mean square for the centered summatory Goldbach residual at
   each fixed modulus `N`;
2. a high-target-frequency estimate strong enough to replace the raw
   derivative term;
3. uniformity for the sampled multiples through the finite Li--Liu window.

That theorem would feed `(P2H)` directly and would avoid the full
operator-valued Hardy unit ball.

## 7. Verification

`verify_sobolev_sampling_interface.py` checks `(ST)/(SGS)` for real and
complex piecewise-linear paths, verifies the exact integral formulas, and
tests constant and endpoint-ramp examples that force the reciprocal and
direct powers of the sampling interval.
