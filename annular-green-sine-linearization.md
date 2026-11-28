# Annular Green--Sine Linearization

## 1. Probability-coordinate flattening

Fix one annulus `J_k` and let `M_k` be the probability measure in `(AC1)`.
Its distribution coordinate

`x_k(u)=M_k([left(J_k),u])`                            `(GS1)`

maps `J_k` increasingly onto `[0,1]` and pushes `M_k` to Lebesgue measure.
For the normalized central path `G_N`, push the Stieltjes measure `dG_N`
forward by `x_k` and call the resulting signed measure `zeta_(N,k)`.

Up to an irrelevant additive constant,

`G_N(u(x))=zeta_(N,k)([0,x])`.                        `(GS2)`

## 2. Brownian-bridge Green identity

For every finite signed measure `zeta` on `[0,1]`, let

`P_zeta(x)=zeta([0,x])`.

Fubini gives

`Var_(x in [0,1])P_zeta(x)
 =int_0^1 int_0^1 K_BB(t,s)dzeta(t)dzeta(s)`,          `(GS3)`

where

`K_BB(t,s)=min(t,s)-ts`.                              `(GS4)`

This is the Green kernel of the Dirichlet Laplacian. Its sine expansion is

`K_BB(t,s)=2/pi^2 sum_(m>=1)
 sin(pi m t)sin(pi m s)/m^2`.                         `(GS5)`

Therefore

`Var_(M_k)G_N
 =2/pi^2 sum_(m>=1)|Z_(N,k)(m)|^2/m^2`,              `(GS6)`

`Z_(N,k)(m)=int_0^1 sin(pi m x)dzeta_(N,k)(x)`.       `(GS7)`

The positive four-prime variance has thus been exactly linearized into
squares of two-prime sine coefficients.

## 3. Scale-sensitive high-frequency tail

The critical factor `2^k` in `(AC-G)` requires more than a global variation
bound. Put `a_k=2^(-k)`. On the active range
`N a_k>=N exp(-sqrt(log N))/4`, the standard two-linear-form Selberg
upper-bound sieve is uniform on intervals of length comparable with
`N a_k` and gives

`sum_(n in N J_k)Lambda(n)Lambda(N-n)<<N a_k S(N)`.   `(GS8)`

Here `log(Na_k)~log N`, so passing between prime indicators and von
Mangoldt weights costs only an absolute factor; prime-power terms are
smaller. Since `sqrt(n(N-n))<<N sqrt(a_k)`, and the continuous model has
the same integral size, the normalized local variation satisfies

`V_(N,k):=||zeta_(N,k)||_TV<<a_k^(3/2)=2^(-3k/2)`     `(GS9)`

uniformly over all active annuli. This scale decay is essential. The
earlier global estimate `V_(N,k)<<1` alone would not absorb the `2^k`
factor in `(AC-G)`.

Since `|Z_(N,k)(m)|<=V_(N,k)`, the correctly scaled tail is

`2^k sum_(m>L)|Z_(N,k)(m)|^2/m^2
 <<2^(-2k)/L`.                                      `(GS10)`

## 4. Linear two-prime theorem

The scale-sensitive estimate `(GS9)` permits two compactness limits. First
choose a fixed `K`; on `k>K`, the complete scaled energy is
`O(2^(-2K))`. On the finitely many scales `k<=K`, choose a fixed mode
cutoff `L`; `(GS10)` removes `m>L`. Consequently it is enough that

`Z_(N,k)(m)->0 for every fixed pair (k,m)`.            `(FSM-G)`

Conversely `(AC-G)` immediately implies `(FSM-G)` by `(GS6)`. Thus

`(AC-G) <=> (FSM-G)`.                                `(GS11)`

No uniform arithmetic estimate in a growing annulus or frequency range is
required. The two growing windows may be chosen afterwards by diagonal
compactness.

In original arithmetic variables,

`Z_(N,k)(m)=1/[N^2S(N)] int_(NJ_k)
 sin(pi m x_k(t/N))sqrt(t(N-t))d sigma_N^central(t)`. `(GS12)`

Thus `(FSM-G)` is a family of **linear**, fixed-even-target, weighted binary
Goldbach asymptotics. The phase is explicit, supported on one factor-four
endpoint annulus, and has zero boundary values in probability coordinates.

Together, `(TW-G)` and `(FSM-G)` imply projected slow S. The first controls
the constant harmonic mode; the sine family controls every nonconstant
commutator mode. Neither is supplied by ordinary Strassen points, but once
the linear coefficients are small, contractive Schatten prices, Euclidean
routing and the Campanato assembly prove the operator theorem.

## 5. Consequence for proof strategy

This removes the apparent need for a new four-von-Mangoldt theorem. A future
circle-method, Ratios, dispersion or zero-spectral argument may work directly
with the two-von-Mangoldt transforms `(GS12)`. The arithmetic statement is
only pointwise in every fixed annulus index `k` and fixed sine index `m`,
while still holding along every sufficiently large even target `N`.
Uniformity over active annuli and a slowly growing frequency window are
deterministic consequences of `(GS9)` and diagonal compactness.

The high local frequencies, distant scale pairs, exterior powers and odd
traces are already paid deterministically.

## 6. Verification

`verify_annular_green_sine.py` checks:

- the cumulative variance and Brownian-bridge kernel identity `(GS3)`;
- the sine expansion `(GS5)--(GS6)` for signed atomic measures;
- the scale-sensitive variation and tail bounds `(GS9)--(GS10)`;
- constant, one-atom, sign-paired and random atomic stress measures.
