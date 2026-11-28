# Mellin Spectrum of the Smooth-Dilation Channel

## 1. Harmonic smooth law

Let

`P={p:Y<p<=Z, p does not divide N}`,                   `(1.1)`

and let `S(P)` be the semigroup it generates. Put

`c_P=product_(p in P)(1-1/p)^(-1)`,
`mu_P(r)=1/(c_P r)`, `r in S(P)`.                      `(1.2)`

Then `mu_P` is a probability measure. On logarithmic coordinates the
averaging operator

`(S_P f)(x)=sum_(r in S(P))mu_P(r)f(x-log r)`           `(1.3)`

is a contraction on `L2(R)`. Its Fourier--Mellin multiplier is exactly

`M_P(tau)=sum_r mu_P(r)r^(-i tau)
 =product_(p in P)(1-1/p)/(1-p^(-1-i tau))`.           `(1.4)`

Thus `||S_P||=1`, and on a measurable frequency set `Omega` its norm is
`ess sup_(tau in Omega)|M_P(tau)|`.

## 2. Exact logarithmic loss

Expanding the Euler product absolutely gives

`log |M_P(tau)|
 =-sum_(p in P)(1-cos(tau log p))/p+O(sum_(p>Y)1/p^2)`. `(2.1)`

The error is `O(1/(Y log Y))`. Set

`a=log Y`, `b=log Z`.                                  `(2.2)`

Under RH for `zeta` (included in the assumed Dirichlet GRH), partial
summation from

`theta(x)=x+O(x^(1/2)log^2 x)`                         `(2.3)`

gives, uniformly for `|tau|<=Y^(1/3)`,

`sum_(Y<p<=Z)(1-cos(tau log p))/p
 =int_a^b (1-cos(tau u))/u du+o(1)`.                   `(2.4)`

Deleting the primes dividing `N` changes the left side by at most

`sum_(p|N,p>Y)1/p<=log N/(Y log Y)=o(1)`               `(2.5)`

whenever the fixed cutoff exponent `K` in `Y=(log N)^K` is larger than one.

The elementary integral in (2.4) has three regimes:

`int_a^b (1-cos(tau u))/u du
 asymp tau^2(b^2-a^2)`, if `|tau|b<=1`;                `(2.6)`

`=log(|tau|b)+O(1)`, if `1/b<=|tau|<=1/a`;             `(2.7)`

`=log(b/a)+O(1/(|tau|a))`, if `|tau|a>=1`.             `(2.8)`

Combining (2.1)--(2.8) proves the uniform multiplier bounds

`|M_P(tau)|<=exp(-c tau^2 b^2)`, `|tau|<=1/b`;         `(2.9)`

`|M_P(tau)|<=C/(|tau|b)`, `1/b<=|tau|<=1/a`;           `(2.10)`

`|M_P(tau)|<=C a/b`, `1/a<=|tau|<=Y^(1/3)`.            `(2.11)`

Only the upper bounds are used; constants may be enlarged at the two regime
boundaries.

## 3. Compensation of the stopping normalization

For the stopped supply in the proof package,

`Y=(log N)^K`, `Z=sqrt(N)/(log N)^A`,                  `(3.1)`

so

`a/b=(2K+o(1))log log N/log N`                         `(3.2)`

has the same order as the finite-scale normalization

`a_P=exp(gamma)/c_P asymp log log N/log N`.             `(3.3)`

The normalized stopping multiplier in
`dickman-stopping-mode.md` costs `a_P^(-1/2)`. On the high Mellin band

`1/log Y<=|tau|<=Y^(1/3)`,                             `(3.4)`

the adjacent ideal smooth-dilation operator supplies `O(a_P)` by (2.11).
Their product is therefore

`O(a_P^(1/2))=(log N)^(-1/2+o(1))`.                    `(3.5)`

This proves the desired power-log compensation for the translation-invariant
Mellin model of every mixed trace edge in the band (3.4).

## 4. Low-frequency obstruction

The multiplier does not tend to zero uniformly near the origin. At the
natural finite-window resolution `|tau|asymp1/log N`, one has
`|tau|log Zasymp1`, and (2.9) gives only a fixed contraction. This is not an
artifact of the estimate. The finite-scale Dickman law conditioned on
`log r/log Z<=1` is asymptotically uniform on `[0,1]`, whose Fourier
transform is

`exp(i xi/2) sin(xi/2)/(xi/2)`.                        `(4.1)`

It also has only a fixed gap when `xi` is a fixed nonzero constant.

Therefore multiplicative smoothing alone cannot prove slow S. It separates
the problem into

1. a high Mellin band, where the stopping normalization is now paid for by
   the proved multiplier decay;
2. an intermediate band `1/log Z<<|tau|<1/log Y`, with the quantitative
   decay (2.10);
3. the genuinely low band `|tau|=O(1/log Z)`, which still contains smooth
   fixed-total Goldbach tests.

The last band is the spectral form of the binary parity obstruction.

## 5. Boundary commutator still required

The actual Goldbach block is restricted to `0<t<N`, the smooth sum is
truncated by `r q<N`, and reflection replaces `t` by `N-t`. Hence its
dilation operator is a compression and a variable truncation of (1.3), not
the full translation-invariant convolution.

Let `P_hi` be the Mellin projection onto (3.4). A formally sufficient
boundary estimate would be

`||P_hi(U_N^(P)-S_P)P_hi||=o(a_P)`                     `(BMC)`

after the exact local model subtraction and finite Hardy block cutoffs. If
`(BMC)` holds, (3.5) proves `(DRC)` on the high band. However,
`mellin-boundary-commutator-audit.md` shows that high frequency alone cannot
supply the little-oh: a boundary-localized wave packet has leakage of the
same order as the ideal multiplier. A viable replacement must first impose
a spatial interior margin, and route the large dilations crossing that
margin through the arithmetic connector/leaf alternatives. The low band
must still be routed to a balanced connector or treated by a new smooth
weighted Goldbach estimate.

This note proves the spectral contraction of the ideal dilation channel; it
does not assert `(BMC)` or the low-frequency arithmetic estimate.
