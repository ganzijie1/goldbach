# Harmonic Cubic Fourth-Schatten Frontier

## 1. Remove the unique positive outlier sector

Keep

`Q=V_3(U_qP_I)^*V_3(U_qP_I)`,

`R=Q-q^(-2)W_H`,                                      `(HS1)`

and let `P_harm=1-P_+`, where `P_+` is the
`H`-dimensional `lambda_+(H)` eigenspace of the exact Temperley--Lieb cubic
kernel.  Put

`R_harm=P_harm R P_harm`.                              `(HS2)`

The chaos-spectrum audit proves that the nonzero twist already controls
`P_+MP_+` and `P_+M P_harm` at the target scale.  On `P_harm`, the model
kernel satisfies

`||P_harm W_HP_harm||<=6`.                             `(HS3)`

Therefore `(HCF3)` follows from

`||R_harm||_op<<q^(-2+epsilon)`.                       `(HS4)`

## 2. The fourth contractive spectral point is sufficient

Since `R_harm` is Hermitian,

`||R_harm||_op<=Tr(R_harm^4)^(1/4)`.                  `(HS5)`

This gives the smaller sufficient theorem

**Harmonic cubic fourth-Schatten theorem `(HCS4)`.**

`Tr(R_harm^4)<<q^(-8+epsilon)`                         `(HS6)`

uniformly for `H<=q^(1/5+o(1))` and every multiplicative dilation of the
interval.  The proved implication chain is

`(HCS4) => (HCF3) => (WGH) => (TSF6) => (TIF6)`.       `(HS7)`

Unlike full `(TLCS4)`, `(HCS4)` does not spend fourth-moment budget on the
known `H` positive outliers.

## 3. Schatten two still fails after outlier removal

The Hilbert--Schmidt shortcut would ask

`Tr(R_harm^2)<<q^(-4+epsilon)`.                        `(HS8)`

Finite sections do not support a dimension-free version.  For
`H=4,5,6,7`, the normalized values `q^4Tr(R_harm^2)` are approximately

`4.99, 5.54, 8.18, 10.26`,

while `q^2||R_harm||_HS` grows from `2.23` to `3.20`.  The growth is
consistent with a residual multiplicity cost.  Thus removing the outlier
does not make `p=2` sufficient.

At `p=4`, the same sections give:

| `q` | `H` | `q^2||R_harm||op` | `q^2||R_harm||S4` | `q^8Tr(R_harm^4)` |
|---:|---:|---:|---:|---:|
| 1009 | 4 | 1.06763 | 1.39402 | 3.77638 |
| 5003 | 5 | 1.10165 | 1.33062 | 3.13484 |
| 10007 | 6 | 0.95442 | 1.41752 | 4.03756 |
| 20011 | 7 | 0.95648 | 1.40046 | 3.84668 |

These data isolate `p=4` as the first stable contractive spectral point.
They are diagnostics, not a proof of `(HS6)`.

## 4. Remaining arithmetic diagram

Expanding `(HS6)` gives a four-cycle of centered sixfold Kloosterman
correlations with the linear-chaos outlier removed at every edge.  A
termwise fixed-tuple bound still gives

`H^12q^(-10)=q^(-38/5)=q^(2/5)q^(-8)`.                `(HS9)`

Thus the fourth trace needs `q^(2/5)` collective cancellation, equivalent
after the fourth root to the original `q^(1/10)` gap.  The advantage over
`(TLCS4)` is not a changed exponent but a canonical removal of every known
large pairing mode before the geometric correlation is summed.

The required sheaf-theoretic theorem can now be stated narrowly:

1. expand the four harmonic projectors using the singleton-chaos blocks;
2. classify the surviving connected `24`-factor monodromy invariants;
3. prove that no weight-zero constant summand survives the cyclic harmonic
   projection except target-size diagonal strata;
4. sum the remaining strata with interval `ell^2` weights.

Items 1 and the one-edge invariant classification are exact in the chaos
audit.  Items 2--4 remain the arithmetic-geometry gap.

## 5. OpenAI/Strassen interpretation

`P_harm` is a canonical Euclidean placement projector, not an ad hoc
numerical truncation.  The fourth Schatten price retains the absolute
`q^(-2)` scale and is multiplicative under tensor products.  Ordinary
Strassen roots would erase the scale; higher replicas cannot improve the
one-copy price unless the connected harmonic four-cycle is first bounded.

The new target is therefore the smallest currently identified positive
contractive spectral theorem that still implies the signed local block.

## 6. Verification and status

`verify_harmonic_cubic_fourth_schatten.py` checks the exact projector,
`(HS3)--(HS5)`, the exponent ledger `(HS9)`, and sampled harmonic Schatten
diagnostics.  `diagnose_twisted_schur_principal_angle.py
--harmonic-schatten` reproduces the larger table.

Neither program proves `(HCS4)`, `(HCF3)`, `(TSF6)` or the Li--Liu spectral
hypothesis.
