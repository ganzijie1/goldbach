# Pure Cubic-Chaos Fourth-Schatten Frontier

## 1. Remove both singleton-chaos eigenfamilies

The cubic Temperley--Lieb kernel has nonzero spectrum

`lambda_+^H, 6^binom(H,3), 3^(H(H-2)), lambda_-^H`.   `(PCS1)`

The harmonic projector used previously removes only `lambda_+`.  The
`lambda_-` eigenvector in each singleton block has the same support of
size `3H-2`.  Let

`P_sing=P_++P_-`,

`P_pure=P_3+P_6`.                                     `(PCS2)`

Then `rank(P_sing)=2H`, while

`rank(P_pure)=H(H-2)+binom(H,3)`.                     `(PCS3)`

The permutation-kernel sector is killed identically by both the cubic
frame Gram and `W_H`, so `(PCS2)` exhausts the relevant symmetric-cube
range.

## 2. The signed twist closes the singleton sector

For a nonzero additive twist, write

`M_lambda=-q^(-3)W_H+E_lambda`,

`max_(a,b)|E_lambda(a,b)|<<q^(-5/2)`.                 `(PCS4)`

Choose the two normalized `lambda_+/-` vectors in every singleton block.
Each has `ell^1` norm at most `sqrt(3H-2)`.  The Frobenius bound on the
`2H` by `2H` singleton matrix gives

`||P_sing E_lambda P_sing||<<H^2q^(-5/2)`.            `(PCS5)`

Against the full ordered-triple coordinate basis, the `2H` by `H^3`
cross matrix gives

`||P_sing E_lambda P_pure||`
` <=||P_sing E_lambda P_pure||_HS`
` <<H^(5/2)q^(-5/2)`.                                 `(PCS6)`

The model kernel has no cross block and

`||q^(-3)P_sing W_HP_sing||<<Hq^(-3)`.                `(PCS7)`

At `H<=q^(1/5+o(1))`, `(PCS5)--(PCS7)` are respectively
`q^(-21/10+o(1))`, `q^(-2+o(1))` and `q^(-14/5+o(1))`.
Thus both singleton eigenfamilies, not only the positive outlier, are
already controlled at the signed target scale.

## 3. A strictly smaller positive theorem

Keep

`Q=V_3(U_qP_I)^*V_3(U_qP_I)`,

`R=Q-q^(-2)W_H`,                                      `(PCS8)`

and put `R_pure=P_pure R P_pure`.  Since

`||P_pure W_HP_pure||<=6`,                            `(PCS9)`

it is sufficient to prove

**Pure-chaos fourth-Schatten theorem `(PCS4)`.**

`Tr(R_pure^4)<<q^(-8+epsilon)`                        `(PCS10)`

uniformly for `H<=q^(1/5+o(1))` and all multiplicative interval
dilations.  Schatten domination gives the positive pure-frame bound;
`(PCS5)--(PCS7)` then restore the singleton blocks and imply `(TSF6)`.
The implication chain is

`(PCS4) => pure frame + signed singleton bounds`
`       => (TSF6) => (TIF6)`.                         `(PCS11)`

`(PCS4)` is strictly weaker than `(HCS4)`: it deletes the bounded
`lambda_-` family as well as the large `lambda_+` family.  The exponent
deficit remains `q^(2/5)` before the fourth root, but every remaining
label vector is a genuine second- or third-order semicircular chaos.

## 4. Finite diagnostics

For `I=[1,H]`, direct FFT construction gives:

| `q` | `H` | `rank(P_3)` | `rank(P_6)` | `q^2||R_pure||op` | `q^8Tr(R_pure^4)` |
|---:|---:|---:|---:|---:|---:|
| 1009 | 4 | 8 | 4 | 1.67164 | 11.75891 |
| 5003 | 5 | 15 | 10 | 0.81103 | 1.56398 |
| 10007 | 6 | 24 | 20 | 0.87872 | 2.92811 |
| 20011 | 7 | 35 | 35 | 0.78604 | 3.04739 |

The first small section is visibly pre-asymptotic; the later values remain
at the target scale.  These diagnostics do not prove `(PCS10)`.

## 5. Arithmetic-geometric meaning

The previous `24`-factor four-cycle mixed a linear singleton chaos with
the higher-chaos sectors.  Equations `(PCS5)--(PCS7)` remove that entire
piece by fixed-tuple Deligne estimates.  The remaining derived
correspondence needs only the two spectral idempotents `P_3` and `P_6`.
In the language of the arithmetic-geometry catalog, geometric Satake or a
spectral action can make those idempotents canonical, while six operations
compose the four-cycle.  The still-missing theorem is that the connected
weight-zero summand vanishes, or has only target-size diagonal support,
after the `P_3/P_6` projection with interval `ell^2` coefficients.

## 6. Verification and status

`verify_pure_chaos_fourth_schatten.py` checks the exact ranks and
projectors, singleton support and `ell^1` bounds, `(PCS5)--(PCS7)` exponent
ledger, the Schatten implication and sampled finite-field residuals.

It does not prove `(PCS4)`, `(TSF6)` or the surviving Li--Liu hypothesis.
