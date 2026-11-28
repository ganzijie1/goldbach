# Temperley--Lieb Connected Fourth-Schatten Route

## 1. Objective

Let `A=U_qP_I`, where `U_q(t,h)=K_q(th)/q`, and let

`Q=V_3(A)^*V_3(A)`                                      `(TLS1)`

be the Gram matrix on ordered triples from the interval `I`.  The earlier
even-multiplicity mask removes the large entries safely, but it inserts
their observed values rather than the canonical geometric invariant.  This
note replaces that mask by the actual rank-two Tannakian moment model and
then applies a fourth Schatten point.

The resulting theorem is still open, but it is a sharper sufficient target
than entrywise `(CSCF3)`: it has the correct `SL_2` invariant coefficients,
a positive dimension-free estimate on rank-one cubes, and a single
24-factor trace moment for arithmetic geometry to bound.

## 2. The `SL_2` moment kernel

Let `(X_h)_(h in I)` be independent random variables distributed as the
trace of Haar `SU_2`.  Their moments are

`E X_h^(2r)=Catalan(r)`, `E X_h^(2r+1)=0`.              `(TLS2)`

In particular the second, fourth and sixth moments are `1,2,5`.  Define a
matrix `W_H` on ordered triples by

`W_H(h,k)=E[X_(h_1)X_(h_2)X_(h_3)`
`               X_(k_1)X_(k_2)X_(k_3)]`.              `(TLS3)`

Thus `W_H(h,k)=0` unless every label in the combined six-tuple has even
multiplicity.  For the three possible even multiplicity patterns its value
is

`2+2+2 -> 1`, `4+2 -> 2`, `6 -> 5`.                    `(TLS4)`

These are exactly the dimensions of the invariant spaces of the product
of the relevant dilation monodromy groups.  Formula `(TLS4)`, rather than
15 independent Gaussian pairings, is the Temperley--Lieb main kernel for
rank-two Kloosterman monodromy.

Define the connected residual exactly by

`R_(q,I)=Q-q^(-2)W_H`.                                  `(TLS5)`

This is an identity by definition.  The geometric content of the choice is
that the top-weight constant summand of every fixed sixfold correlation is
`q^(-2)W_H(h,k)`; after its removal, Deligne gives entry size
`O(q^(-5/2))`, including on repeated-label strata.  Lower-weight and the
omitted `t=0` corrections are absorbed in that error.

The invariant projector from the arithmetic-geometry catalog lives in the
`SL_2` representation fibers.  `W_H` is its trace on the label family.  It
is not a fixed rank-five projector on the `H^3`-dimensional label space;
the distinction prevents a category error.

## 3. Dimension-free control of the main kernel

For any complex coefficient vector `a`, put

`Z=sum_h a_h X_h`.                                      `(TLS6)`

Then the rank-one cubic quadratic form of `W_H` is exactly

`<a^(tensor 3),W_H a^(tensor 3)>=E|Z|^6`.              `(TLS7)`

For real `a`, independence and `(TLS2)` give the exact cumulant formula

`E Z^6=15 S_2^3-15 S_2 S_4+5S_6`,                    `(TLS8)`

where `S_j=sum_h a_h^j`.  Hence `E Z^6<=15||a||_2^6`.
For complex `a`, write `Z=A+iB` and use
`(A^2+B^2)^3<=4(A^6+B^6)` together with `(TLS8)` on the real and imaginary
parts.  This gives the sufficient uniform bound

`<a^3,W_Ha^3><=60||a||_2^6`.                           `(TLS9)`

Consequently the Tannakian main term in `(TLS5)` is already at the desired
scale `O(q^(-2)||a||_2^6)`.  It needs no operator-norm bound on the full
label tensor space.

## 4. Fourth Schatten sufficient theorem

Since `R_(q,I)` is Hermitian,

`||R_(q,I)||_op<=||R_(q,I)||_(S^4)`
`                 =Tr(R_(q,I)^4)^(1/4)`.               `(TLS10)`

Therefore the following statement implies `(KSR6)`:

**Temperley--Lieb connected Schatten theorem.**  Uniformly for prime `q`
and intervals `|I|<=q^(1/3-epsilon)`,

`Tr(R_(q,I)^4)<<q^(-8+epsilon)`.                       `(TLCS4)`

Indeed `(TLS10)` gives `||R||_op<<q^(-2+epsilon)`, while
`(TLS7)--(TLS9)` control the main kernel on `a^3`.

At the balanced length `H=q^(1/5)`, entrywise use of
`R(h,k)=O(q^(-5/2))` in the four-cycle loses

`H^12 q^(-10)=q^(-38/5)=q^(2/5)q^(-8)`.               `(TLS11)`

Thus `(TLCS4)` requires `q^(2/5)` collective cancellation in its
12-label, four-edge expansion.  This is larger than the original
`q^(1/10)` one-copy gap because the fourth power is being estimated before
taking its fourth root; after the root the requirements are equivalent in
strength.

## 5. Euclidean/Strassen interpretation

Away from the principal Mellin character, the cubic convolution map `L`
has disjoint phase rows and

`L L^*=N^2 I`, `N=q-1`.                                `(TLS12)`

Hence `N^(-2)L^*L` is an orthogonal projector of rank `N` in an ambient
space of dimension `N^3`.  The restricted Gram `Q` is its compression to
the `H^3`-dimensional tensor cube of the interval Mellin subspace, up to the
explicit principal-character correction.  The natural `H=q^(1/3)` ceiling
is therefore the dimension-crossing point `H^3=N`.

The Temperley--Lieb directions are the structured principal angles between
these two subspaces.  Removing their Tannakian moment leaves `R`; `(TLCS4)`
is the fourth contractive Schatten spectral point of this centered
principal-angle operator.  Unlike ordinary tensor-power regularization,
it retains the phase decoration and the interval compression.

## 6. Finite diagnostics

For the interval `[H,2H)`, `H=round(q^(1/5))`, direct computation gives:

| `q` | `H` | `q^2||R||op` | `q^2||R||S4` | `q^8||R||S4^4` |
|---:|---:|---:|---:|---:|
| 1009 | 4 | 1.8314 | 2.2773 | 26.8953 |
| 5003 | 5 | 2.2852 | 2.5600 | 42.9507 |
| 10007 | 6 | 1.4911 | 2.2042 | 23.6061 |

The normalized fourth moment is stable at the target scale in these
samples.  It is not at the smaller naive random-matrix scale
`H^9q^(-10)`; several target-size singular modes remain.  The data support
`(TLCS4)` but do not prove it.

## 7. Remaining geometric task

Expanding `Tr(R^4)` produces a four-cycle of centered sixfold
correlations, equivalently 24 Kloosterman factors with 12 interval labels
and four complete spectral variables.  A proof must:

1. classify every top-weight invariant of this four-cycle, including
   coincidences shared between adjacent edges;
2. show that `(TLS5)` cancels the disconnected Temperley--Lieb components;
3. stratify the remaining components by codimension;
4. sum each stratum with the separated interval or Mobius weights without
   replacing them by `ell^1` norms.

The 2026 FKMS soft stratification theorem supplies the likely geometric
engine for items 1--3.  Its published weighted theorem is one-dimensional,
so item 4 remains a multivariable extension.  `(TLCS4)` is now the precise
form that extension must take.

## 8. Verification and sources

`verify_temperley_lieb_connected_schatten.py` verifies `(TLS3)--(TLS4)`,
the exact real moment formula `(TLS8)`, the complex bound `(TLS9)`, the
Schatten identity `(TLS10)`, the exponent ledger and sampled finite-field
diagnostics.  It does not verify `(TLCS4)`.

Primary sources for the geometric input are Katz's rank-two Kloosterman
monodromy theory and the October 2026 FKMS trace-function stratification
theorem.  The Schatten implication itself is finite-dimensional linear
algebra.

