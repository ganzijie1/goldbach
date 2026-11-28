# Fejer--Carleson PFBDH Interface

## 1. Sliding variance as shifted-total dispersion

Let `e=(e_q)_(q mod R)` take values in a complex Hilbert space and define

`C_e(d)=sum_(q mod R)<e_(q+d),e_q>`.                  `(FC1)`

For `B_He(q)=sum_(h=0)^(H-1)e_(q+h)`, direct expansion gives

`sum_q||B_He(q)||^2
 =sum_(|d|<H)(H-|d|)C_e(d)`.                          `(FC2)`

The right side is real and nonnegative although the individual nonzero-shift
correlations may be complex. If `e_q=E_X(qN)` is the exact Goldbach residual,
opening `C_e(d)` gives the centered four-prime condition

`u+v-u'-v'=dN`.                                      `(FC3)`

Thus `(PFBDH)` is a Fejer-weighted shifted-*total* four-prime theorem. The
term `d=0` is `(OPT-L2*)` and contributes `H C_e(0)`, exactly the desired
scale. The aggregate `d!=0` contribution must remain of that order; bounding
every shift by the diagonal scale and taking absolute values loses a factor
`H`.

For the target/split lift, every scalar product in `(FC1)` is taken in the
joint Toeplitz--Hankel cell Hilbert space after exact model subtraction.

## 2. Exact Fejer spectral form

Use the unitary cyclic Fourier transform

`e_hat(k)=R^(-1/2)sum_qe_q e(-kq/R)`,

and put `mu_k=||e_hat(k)||^2`. Then

`C_e(d)=sum_k mu_k e(kd/R)`                           `(FC4)`

and

`V_H(e):=1/H sum_q||B_He(q)||^2
 =sum_k K_H(k)mu_k`,                                  `(FC5)`

where

`K_H(k)=1/H |sum_(h=0)^(H-1)e(kh/R)|^2`.             `(FC6)`

This is a positive spectral statement. Cancellation among the direct-space
correlations in `(FC2)` is exactly concentration control for the positive
measure `mu` near frequency zero.

## 3. A finite Carleson density condition

Let `m(k)=min(k,R-k)` and

`M_e(u)=sum_(m(k)<=uR)mu_k`, `0<u<=1/2`.              `(FC7)`

The Dirichlet-kernel bounds imply

`K_H(k)<=min(H,1/[4H(m(k)/R)^2])`                     `(FC8)`

for `k!=0`, while `K_H(0)=H`. Hence the scale-local condition

`M_e(u)<=A B u` for every `1/H<=u<=1/2`,              `(FC-CAR)`

together with `M_e(1/H)<=AB/H`, gives by dyadic shells

`V_H(e)<=2AB`.                                        `(FC9)`

Conversely, for `m(k)/R<=1/(2H)` one has

`K_H(k)>=4H/pi^2`,

and therefore

`M_e(1/(2H))<=pi^2 V_H(e)/(4H)`.                      `(FC10)`

Across a dyadic family of `H`, `(FC9)--(FC10)` say that uniform raw sliding
variance is equivalent up to constants to linear growth of the residual
spectral measure near zero. The zero atom is included: `(FC10)` controls
`mu_0=|sum_qe_q|^2/R`, which is the long-block anchor.

For the arithmetic normalization

`B=X^2(log X)^A/N`,                                   `(FC11)`

`(PFBDH)` is therefore equivalent to the Hilbert-valued spectral-density
target

`M_(E_X)(u)<<[X^2(log X)^A/N]u`                       `(PF-CAR)`

at the frequency scales corresponding to the retained windows. This is the
precise spectral hypothesis left after the OpenAI/Strassen and Cauchy
geometry have been exhausted.

## 4. Relation to the earlier high/low split

`(OPT-L2*)` controls the total spectral mass `sum_kmu_k`; it removes the high
Cauchy frequencies after the hybrid cutoff. It does not imply `(PF-CAR)`,
because the same mass may be concentrated in the first Fourier mode.

Raw `(LMV)` supplies `(PF-CAR)` at the dyadic low frequencies and controls
the zero atom simultaneously. Thus the two earlier arithmetic obligations
can be restated as:

1. total centered target/split spectral mass at scale `X^2/N`;
2. linear Carleson density of that mass near zero;
3. separate fixed-target/small-shift laws when `R<16`.

This formulation is compatible with spectral geometry, stationary-process
structure factors and harmonic-analysis Carleson embeddings. None of those
abstract theories proves `(PF-CAR)` for von Mangoldt data; they identify the
exact positive measure that an arithmetic dispersion or zero-correlation
argument must bound.

## 5. Verification

`verify_fejer_carleson_pfbdh.py` checks `(FC1)--(FC6)` for random complex
cyclic rows, verifies the lower local-mass inequality `(FC10)`, and checks the
dyadic-shell Carleson upper bound with explicit constants. Pure first-mode
rows demonstrate that total `L2` mass alone does not control low spectral
density.
