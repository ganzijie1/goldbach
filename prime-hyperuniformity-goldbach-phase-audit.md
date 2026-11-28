# Prime hyperuniformity is critical and phase-blind for Goldbach

## 1. The closest existing physics--number-theory theorem

Torquato--Zhang--de Courcy-Ireland study primes in intervals
`[M,M+L]` with `L/M->beta>0`. Conditional on the Hardy--Littlewood prime-pair
conjecture, their limiting structure factor has dense rational Bragg peaks and
the primes are class-II hyperuniform. In cumulative form the low-frequency
intensity satisfies

`Z(K) asymp K^2`,

corresponding effectively to

`S(k) asymp |k|` near zero.                             `(PHU)`

The paper also states two important limitations:

1. the structure-factor formula is equivalent to Hardy--Littlewood prime-pair
   asymptotics, not an unconditional theorem about binary primes;
2. a required minor-arc domination is not proved in the derivation presented.

Thus this is a rigorous conditional model and an exact conceptual neighbor,
not an available new input under GRH alone.

## 2. Class II is exactly Green-critical

For a one-dimensional source with low-frequency structure factor
`S(k) asymp |k|^alpha`, the path/target Green energy has model integral

`int_(1/R)^1 S(k)/k^2 dk`.

It is bounded only for `alpha>1`. At the class-II exponent `alpha=1`,

`int_(1/R)^1 dk/k = log R`.                           `(PHG)`

Therefore even the full conditional scalar hyperuniformity statement is one
power short of the strong-hyperuniform input required by `(TGL)/(P2H)`. This
matches the earlier sine-kernel/GUE ramp stress test: a linear ramp suppresses
Poisson fluctuations but remains logarithmically divergent after applying the
inverse Laplacian.

The connected second-chaos proposal remains relevant precisely because its
quadratic ramp has `alpha=2`.

## 3. Difference pairs are not fixed-total Goldbach pairs

Let

`F(theta)=sum_n a_n exp(2 pi i n theta)`.

The prime structure factor is based on

`|F(theta)|^2`,

whose Fourier coefficients are difference correlations
`sum_n a_n a_(n+r)`. Goldbach at a named target is instead

`[z^N]F(z)^2 = int F(theta)^2 exp(-2 pi i N theta)dtheta`, `(PHASE)`

which depends on the complex square phase.

No estimate of `|F|^2`, even exact knowledge of it at every frequency, recovers
that phase. On a cyclic group, choose conjugate-symmetric Fourier data

`hat f_+(1)=hat f_+(-1)=1`,
`hat f_-(1)=i`, `hat f_-(-1)=-i`,

with every other mode zero. Both inverse transforms are real and have exactly
the same structure factor. Their fixed-total cyclic convolutions at target
zero are respectively `2/q` and `-2/q`.

Thus prime-pair scattering cannot be substituted for a Goldbach coefficient;
the missing phase is exactly the obstruction already isolated in `(PSC)`.

## 4. Dense Bragg peaks add another mismatch

For the primes, `S(k)->0` is asserted in a cumulative sense because the
limiting spectrum contains dense rational atoms. A pointwise power law is not
available. Green energy weights the closest peaks most strongly by `k^-2`, so
cumulative class-II control must be strengthened before it can even serve as
a scalar `(TGL)` bound.

In addition, the paper's asymptotic takes `M->infinity` with an interval of
length comparable to `M`. Slow S requires a fixed growing modulus, a named
target, Hardy-valued endpoint weights and uniform control over the moving
frequency `1/R`. Those quantifiers are absent.

## 5. What can be reused

The paper suggests a useful decomposition rather than a proof:

1. subtract the rational Bragg/major-arc atoms explicitly as part of `B_N`;
2. analyze the diffuse connected remainder;
3. seek an `alpha=2` matrix-valued structure factor for that remainder after
   the `D_N+K_N` subtraction;
4. retain the complex square phase through the parity-twisted covariance.

This is the same target as `(C4RC)/(MEI)`, now motivated simultaneously by
prime scattering and random-matrix second chaos. The major advance needed is
not ordinary prime hyperuniformity but **phase-sensitive, connected,
matrix-valued strong hyperuniformity at fixed modulus**.

## 6. Verdict

The prime-hyperuniformity literature is highly relevant, but it does not prove
the surviving spectral hypothesis:

- its arithmetic input is essentially the prime-pair conjecture;
- its linear low-frequency ramp is Green-critical, not integrable;
- it controls `|F|^2`, while Goldbach needs `F^2` at a named coefficient;
- its limit and uniformity do not match the every-`N` growing-modulus target.

It strengthens the case for the connected quadratic-ramp route and identifies
exactly why a scalar class-II statement is insufficient.

## 7. Primary source

- S. Torquato, G. Zhang and M. de Courcy-Ireland, *Hidden multiscale order in
  the primes*, arXiv:1804.06279.

