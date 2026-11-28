# Parameter Ceiling in the Determinant Transfer Operator

## 1. Audited operator estimates

In Lichtman's determinant transfer operator, write `L=log X`.  The proof
uses

`R=ceil(L^varrho/2)`, `varrho=1/2`,                  `(DTC1)`

and decomposes each edge into unlinked minor, linked raw, and linked major
parts.  The stated estimates include

`||E_j^(unlink,min)|| << L^(beta-A_0)+Y^(-1/10)log Y`, `(DTC2)`

`||E_j^(link,raw)|| << L^(1-jmath k/2)+O_A(L^(-A))`, `(DTC3)`

while the linked major term has arbitrary fixed logarithmic saving.  After
choosing fixed `A_0,k`, the paper obtains `||E_j||<=L^(-E_1)` and then

`T_R/(DYMN) << L^(-2RE_0)`.                          `(DTC4)`

All statements here are an audit of the displayed proof architecture, not
an assertion that its inequalities are sharp lower bounds.

## 2. Available prime scales versus the required `k`

The inspected primes lie in consecutive intervals `(y,y^2]` between
`exp(L^alpha)` and `exp(L^beta)`.  Their number is

`B=((beta-alpha)/log 2)log L+O(1)`.                  `(DTC5)`

The pattern construction needs `3k` successful intervals, so

`k=O(log L)`.                                        `(DTC6)`

Even suppressing constants and granting all `B` intervals to `k`, the
linked-raw certificate `(DTC3)` can therefore reach only

`exp[-O((log L)^2)]`.                                `(DTC7)`

The centered amplitude needed by the purity interface is

`X^(-1/2+epsilon)=exp[-(1/2-epsilon)L]`.             `(DTC8)`

To force `(DTC3)` down to `(DTC8)` would require

`k >= (1-2epsilon)L/[jmath log L]+O(1)`,             `(DTC9)`

which exceeds `(DTC6)` by order `L/(log L)^2`.  Thus the displayed linked
step estimate cannot certify the required polynomial contraction within
the current finite prime-scale architecture.

## 3. Why variable precision does not repair the proof

The final moment root turns `(DTC4)` into `L^(-E_0)`.  Matching
`X^(-1/2+epsilon)` requires

`E_0 >= (1/2-epsilon)L/log L`.                       `(DTC10)`

But the proof chooses `E_0`, then `A_0,k`, as fixed constants.  More
importantly, its collision-rank cutoff is

`l_0 asymp C_0 2R log L/lambda_1`, `C_0>2(E_0+...)`, `(DTC11)`

and needs `l_0 log L=o(R)`.  Since the largest inspected logarithmic prime
scale satisfies `lambda_1<=L^beta` with `beta<1/2`, inserting `(DTC10)`
gives, even optimistically,

`l_0 log L/R >= L^(1-beta)log L` up to constants.    `(DTC12)`

This diverges instead of tending to zero.  The collision-rank argument is
therefore intrinsically a fixed-precision theorem; one cannot obtain a
power of `X` by silently allowing its log-saving parameter to grow.

## 4. Consequence for other spectral tools

Nonbacktracking walks, high-dimensional expanders, quantum expanders and
Strassen tensor powers can amplify a local contraction only after an
arithmetic transition with the required spectral base has been proved.
Within the present operator, the bottleneck is specifically the linked raw
sector and its reuse of only `O(log L)` prime-scale categories, together
with collision-rank control at growing precision.

A viable redesign must change at least one of these facts:

1. replace the `L^(1-jmath k/2)` linked estimate by a one-step power saving
   in `X`;
2. create `Omega(L/log L)` effectively independent prime registers without
   exhausting the integer's factorization budget; or
3. prove a signed high-rank collision estimate that does not pay the current
   birth-atom inclusion--exclusion cutoff.

This is a narrower target than importing an abstract expander theorem: it
asks for power-scale cancellation in the linked determinant-return sector.

## 5. Source and verification

Primary source:

- J. D. Lichtman, *Improved bounds for the binary Chowla conjecture*,
  arXiv:2611.28392, especially the fixed-prime-interval Type II estimate,
  operator interpolation, and prime-lifetime moment sections,
  `https://arxiv.org/abs/2611.28392`.

`verify_determinant_transfer_ceiling.py` checks the exponent conversions,
the prime-scale deficit and the failure of the variable-precision collision
condition on exact dyadic model scales.
