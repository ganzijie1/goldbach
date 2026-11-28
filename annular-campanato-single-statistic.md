# Annular Campanato Single-Statistic Reduction

## 1. One probability measure per scale

Let `I_k` be the fixed dyadic shells and put

`J_k=I_k union I_(k+1)=(2^(-k-3),2^(-k-1)]`.

Let `M_k` be the probability measure obtained by normalizing
`s(u)du` on `J_k`, and define

`z_k(G)^2=Var_(M_k)G`,

`Gamma(G)=sup_k 2^(k/2)z_k(G)`.                       `(AC1)`

Thus `Gamma` contains exactly one scalar variance at each logarithmic
endpoint scale.

## 2. Uniform comparison with shell measures

Write `P_k=r1_(I_k)/R_k` and `Q_k=s1_(I_k)/S_k` as in `(NS1)`. On
`0<u<=1/2`,

`exp(-2)<=s(u)<=8exp(-2)`.

If `I_k=(a,2a]`, then `|J_k|=3a/2` and direct use of `(DC1)` gives the
measure dominations

`P_k<=32M_k`, `Q_k<=(3/2)M_k`, `Q_(k+1)<=12M_k`.     `(AC2)`

Choosing the `M_k` mean as a common center therefore yields

`Omega_(k,k)<=sqrt(160)z_k`,

`Omega_(k,k+1)<=sqrt(152)z_k`.                        `(AC3)`

In particular,

`delta(G)<=sqrt(160)Gamma(G)`.                        `(AC4)`

Conversely, `M_k` is a convex mixture of `Q_k` and `Q_(k+1)`. The variance
formula for a mixture, together with

`|b_k-b_(k+1)|
 <=|b_k-a_k|+|a_k-b_(k+1)|`,                          `(AC5)`

gives

`Gamma(G)<=2delta(G)`.                                `(AC6)`

The constant `2` is a convenient uniform bound; no optimization is needed.
Thus `Gamma` and the nearest-shell seminorm are equivalent up to absolute
constants.

## 3. Single-statistic commutator theorem

Combining `(AC4)` with `(NS9)` proves

`||T_G||<=C_AC Gamma(G)`,                              `(AC7)`

where

`C_AC=C_DC C_NS sqrt(160)`

is absolute and independent of the endpoint cutoff or number of shells.

For the normalized central Goldbach path, the scalar theorem

`sup_k 2^k Var_(M_k)(G_N)=o(1)`                       `(AC-G)`

therefore implies `(SC-G)` and `(VC-G)`. Along with `(TW-G)`, it proves
projected slow S.

## 4. Arithmetic interpretation

`G_N(u)-G_N(v)` is the centered weighted Goldbach mass of `(Nv,Nu]` divided
by `N^2S(N)`. The variance identity

`Var_(M_k)G_N
 =1/2 int_(J_k)int_(J_k)|G_N(u)-G_N(v)|^2
   dM_k(u)dM_k(v)`                                    `(AC8)`

shows that `(AC-G)` is one local interval-discrepancy square per factor-four
annulus. Expanding `(AC8)` produces a fixed-target four-von-Mangoldt
correlation with an explicit positive kernel. No distant-scale correlation
needs to be estimated arithmetically.

This is the shortest scalar form currently known for the nonconstant
operator channel. It is stronger than merely testing the trace, but much
weaker and more local than the full Hilbert--Schmidt exterior law.

## 5. Verification

`verify_annular_campanato_single_statistic.py` checks:

- the density dominations `(AC2)`;
- the variance and mean bounds `(AC3)--(AC6)`;
- the pairwise identity `(AC8)`;
- random weighted step paths and constant, alternating, ramp, jump and
  scale-critical stress families.
