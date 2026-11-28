# Low-Band Sliding Goldbach Variance

## 1. Cyclic sliding windows

Let `r=(r_q)_(q mod R)` have total mass `m=sum_qr_q` and use the unitary
Fourier transform

`r_hat(k)=R^(-1/2)sum_q r_q e(-kq/R)`.                 `(1.1)`

For `1<=H<=R`, define the cyclic sliding sum

`B_Hr(q)=sum_(h=0)^(H-1)r_(q+h)`.                      `(1.2)`

Its Fourier multiplier is the Dirichlet kernel

`D_H(k)=sum_(h=0)^(H-1)e(kh/R)`,

so Parseval gives

`1/H sum_q|B_Hr(q)|^2
 =H|m|^2/R
  +sum_(k=1)^(R-1)|D_H(k)|^2/H |r_hat(k)|^2`.          `(SV1)`

Put `r^0=r-m/R`. The two terms in `(SV1)` are orthogonal. In particular,

`H^(-1)||B_Hr^0||_2^2<=H^(-1)||B_Hr||_2^2`.           `(SV0)`

Thus raw sliding variance controls both the oscillatory source and its block
mass; the zero mode need not be assumed separately.

## 2. Every window variance is below the Cauchy energy

Put `m(k)=min(k,R-k)` and

`w_k=R^2/[2k(R-k)]`.

The chordal Cauchy energy is

`E_C(r)=sum_(k=1)^(R-1)w_k|r_hat(k)|^2`.               `(2.1)`

The elementary Dirichlet-kernel bounds give

`|D_H(k)|<=min(H,R/[2m(k)])`.                          `(2.2)`

Hence

`|D_H(k)|^2/H
 <=min(H,R^2/[4Hm(k)^2])
 <=R/[2m(k)]<=w_k`.                                    `(2.3)`

Therefore, for every window length,

`1/H sum_q|B_Hr^0(q)|^2<=E_C(r^0)`.                    `(SV2)`

This is a direct-space diagnostic for `(HLSA)`: a small Cauchy source has
small normalized number variance in every sliding target window.

## 3. Dyadic window control of the low band

Assume `1<=K<=R/16`. For every dyadic `s=1,2,4,...<K`, put

`H_s=floor(R/(8s))`.                                   `(3.1)`

On the shell `s<=m(k)<min(2s,K)`, one has
`H_sm(k)/R<=1/4`, `H_s>=R/(16s)`, and therefore

`|D_(H_s)(k)|>=2H_s/pi`.                               `(3.2)`

Since `w_k<=R/m(k)<=R/s`, `(SV1)` gives

`sum_(s<=m(k)<min(2s,K))w_k|r_hat(k)|^2
 <=4pi^2/H_s sum_q|B_(H_s)r(q)|^2`.                   `(SV3)`

Summing the dyadic shells and using `(SV0)` proves

`E_<K(r)
 <=4pi^2 sum_(s dyadic<K)
       [1/H_s sum_q|B_(H_s)r(q)|^2]`.                 `(SLV)`

For the first shell, `H_1=floor(R/8)>=R/16` when `R>=16`. The zero-mode term
in `(SV1)` also gives

`|m|^2<=16/H_1 sum_q|B_(H_1)r(q)|^2`.                 `(SV-M)`

Consequently the same raw window family controls the combined source:

`|m|^2+E_<K(r^0)
 <=16 V_(H_1)(r)+4pi^2 sum_(s dyadic<K)V_(H_s)(r)`,   `(SLV0)`

where `V_H(r)=H^(-1)||B_Hr||_2^2`.

Thus the low Cauchy band is equivalent, up to the number of dyadic scales,
to sliding-window variances. This is sharper for the frequency-hybrid route
than the earlier path-prefix multiscale estimate: only windows longer than
`R/K` occur, and the Cauchy order uses `1/H` rather than the path factor `H`.

## 4. Arithmetic normalization

On a factor-two endpoint block of scale `X`, let

`r_q=X^(-1)E_X(qN)`, `R asymp X/N`,                    `(4.1)`

after exact `D_N+K_N` centering. A sufficient local-multiple variance theorem
for the raw residual is

`sum_q |sum_(h=0)^(H-1)E_X((q+h)N)|^2`

` <<H X^2(log X)^A/N`                                 `(LMV)`

uniformly for the dyadic window lengths in `(SLV)`. Then

`E_<K(r^0)<< (log K)(log X)^A/N`.                      `(4.2)`

Equation `(SV-M)` also gives

`|sum_qr_q|<<sqrt((log X)^A/N)`.                       `(4.3)`

The normalized Hardy anchor feature is uniformly bounded on each factor-two
block, up to the already allowed logarithms. Hence `(4.3)` supplies the
anchored target block mass in `(C2H)`. After multiplying the oscillatory part
by the logarithmic Cauchy feature energy and summing the
`O(log log N)` finite-window endpoint blocks, `(4.2)` is `o(1)` for every
fixed power of `log X`. Hence, on every long block `R>=16`,
`(OPT-L2)+(LMV)` supplies the target part of `(HLSA)`, including its anchor.
The Hilbert-valued version of `(LMV)` supplies the split-coordinate part; its
row-mass decomposition retains the same raw outer target window and therefore
the same global block anchor.

At `H=1`, `(LMV)` is `(OPT-L2)`. The new point is that after `(OPT-L2)` has
removed the high frequencies, `(LMV)` is needed only for long target
windows.

This consolidation does **not** prove away the short blocks. If `R<16`, and
especially for the critical single-target block `R=1`, the construction of
`H_1` and `(SV-M)` is unavailable. Those finitely many rows remain fixed-
target/small-shift arithmetic laws with exact `D_N+K_N` matching. The
projected `q=1` member is conditionally covered by the Ratios input `RC_D`,
but the complete joint target/split short-block package has not been derived
from that one scalar statement.

## 5. The physical shortest window

The frequency hybrid chooses

`K/R asymp (log X)^B omega_N^(-2)/N`.                  `(5.1)`

Therefore the shortest window in `(SLV)` has

`H_min asymp R/K asymp N omega_N^2/(log X)^B`.         `(5.2)`

Consecutive target indices differ by `N` on the original integer axis, so
the shortest physical target interval has length

`Delta_min=N H_min
          asymp N^2 omega_N^2/(log X)^B`.              `(SV-PHYS)`

Remarkably, this lower scale is independent of the remote endpoint `X` up to
logs. The low-band theorem is therefore a fixed-modulus Goldbach variance in
sliding intervals of length at least essentially `N^2`, not a pointwise
theorem at every target.

## 6. Why known first moments still do not apply

The Goldston--Suriajaya/Ikeda--Suriajaya theorem controls one cumulative
prefix relative to `G(X)/phi(N)`, with error tied to the large endpoint `X`.
Differencing two endpoints a distance `Delta` apart retains an
`O(Xlog^3X)` error, not an error proportional to `Delta`; it also has the
centering mismatch in `(CMA)`. It does not imply the mean square over all
sliding starts in `(LMV)`.

A zero-mass sinusoid gives the deterministic warning. It has perfect global
anchor, but a window with length comparable to its wavelength has large
variance and large low Cauchy energy. Endpoint anchoring alone therefore
cannot replace `(LMV)`.

Existing almost-all short-interval Goldbach theorems concern consecutive
targets and permit all multiples of a growing `N` to be exceptional. They do
not give the fixed-progression, model-centered square sum in `(LMV)`.

## 7. New precise low-band target

The residual phase theorem may now be stated in direct space:

1. prove raw `(LMV)` for target rows and Hilbert-valued split rows down to
   `Delta_min` in `(SV-PHYS)`;
2. match the exact Toeplitz--Hankel `D_N+K_N` model before taking squares;
3. use `(SV-M)` rather than introducing a separate block-mean conjecture on
   every long block;
4. prove the finite family of `R<16` fixed-target/small-shift target and split
   laws separately.

For `R>=16` this is equivalent to the useful part of `(HLSA)` up to dyadic
logarithms. It exposes a possible dispersion/short-interval route without
claiming that current BDH or Goldbach exceptional-set theorems reach it, and
without replacing the critical binary Goldbach block by a sliding average.

## 8. Verification

`verify_low_band_sliding_goldbach_variance.py` checks `(SV0)--(SV3)`, `(SLV)`
and `(SV-M)` on random complex arrays with and without a zero mode, verifies
the physical-scale algebra, and tests pure low-frequency waves showing that
zero block mass alone does not control sliding variance.
