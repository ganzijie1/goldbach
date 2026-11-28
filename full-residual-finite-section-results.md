# Exploratory Full-Residual Finite Sections

## 1. Scope

`explore_full_residual.py` discretizes the complete Fourier--Laplace kernel

`T_N=P_N-D_N-K_N`

on a finite physical-scale interval.  Unlike the earlier Goldbach-Hankel
experiment, it includes

- the positive congruence `n=m mod N`;
- the negative congruence `n=-m mod N`;
- the exact von-Mangoldt diagonal;
- both continuous difference channels;
- the continuous fixed-total channel;
- cross-scale couplings with one coordinate above `N`.

It is a non-rigorous Nystrom calculation.  It is used only for falsification,
normalization, and identification of promising scales.

## 2. Formula checks

The continuous difference primitive used by the code is

`int_0^x sqrt(t(t+h))dt
 =(1/2)[u sqrt(u^2-a^2)-a^2 arcosh(u/a)]`,

where `u=x+h/2`, `a=h/2`.  The fixed-total primitive is the standard
semicircle antiderivative after `u=x-h/2`.

Both were compared against adaptive numerical integration at multiple scales
`h=10,100`.  The largest absolute discrepancy in the tested values was
`1.5e-11` for an integral of size about `2e4`; the smaller cases agreed to
near machine precision.

The Python bytecode compilation passed.

## 3. Fixed-window results

With 320 Gauss--Legendre nodes in `log X`, lower cutoff `exp(-8)`, and upper
cutoff `4N`, the calculations gave:

| N | approximate norm | approximate HS norm | S(N) | norm/S(N) | norm/delta_N |
|---:|---:|---:|---:|---:|---:|
| 1,000 | 0.49364 | 0.88200 | 1.76043 | 0.28041 | 0.64804 |
| 2,000 | 0.48513 | 0.82371 | 1.76043 | 0.27558 | 0.78032 |
| 5,000 | 0.33181 | 0.50516 | 1.76043 | 0.18848 | 0.71141 |
| 10,000 | 0.29376 | 0.45919 | 1.76043 | 0.16687 | 0.79208 |
| 20,000 | 0.21388 | 0.33421 | 1.76043 | 0.12149 | 0.73147 |
| 30,030 | 0.24702 | 0.36300 | 5.12126 | 0.04823 | 0.57139 |
| 60,060 | 0.19228 | 0.30637 | 5.12126 | 0.03755 | 0.57052 |
| 100,000 | 0.09890 | 0.16890 | 1.76043 | 0.05618 | 0.60343 |

No listed section gives a constant-scale violation of slow S.  The ratios
`norm/S(N)` decrease over these samples, including targets with very
different prime-factor structure.

## 4. Node and window sensitivity

For `N=1000`, upper cutoff `4N`, the approximate norms at 160, 320, and 400
nodes were respectively

`0.49990, 0.49364, 0.49457`.

This is reasonable fixed-window convergence.  The upper-window dependence is
not yet stable:

| N | upper cutoff | nodes | approximate norm | norm/S(N) |
|---:|---:|---:|---:|---:|
| 1,000 | `2N` | 160 | 0.42470 | 0.24125 |
| 1,000 | `4N` | 240 | 0.48325 | 0.27450 |
| 1,000 | `6N` | 320 | 0.51109 | 0.29032 |
| 2,000 | `2N` | 160 | 0.34149 | 0.19398 |
| 2,000 | `4N` | 240 | 0.48513 | 0.27558 |
| 2,000 | `6N` | 320 | 0.61427 | 0.34893 |

The increase is expected because additional congruence channels enter.  It
means these calculations do not approximate the infinite full-operator norm.

## 5. Interpretation and limitations

The full residual sections are substantially larger than the central
Goldbach-Hankel sections.  This confirms that the cross-scale modes cannot be
discarded when studying original Hypothesis S.

The code structurally includes the `N-m/N+m` opposite-shift channel used by
the known R counterexample, but a smooth log-quadrature may fail to resolve
its polylogarithmically narrow support.  The calculation therefore cannot
certify the counterexample or exclude a narrower slow-S obstruction.

Other limitations are:

1. no interval enclosure of quadrature or prime-sum rounding error;
2. a finite upper physical-scale cutoff;
3. no adaptive nodes around Maier-type short intervals;
4. no certified comparison between the finite matrix and the compact
   infinite operator.

The data are consistent with slow S on the tested fixed windows, but they are
not evidence strong enough to assert the hypothesis.
