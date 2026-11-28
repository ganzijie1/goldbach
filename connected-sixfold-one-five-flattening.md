# Connected Sixfold One--Five Flattening

## 1. Why this flattening is different

Let

`A=U_qP_I`, `U_q(t,h)=K_q(th)/q`, `H=|I|`,

and form the six-linear moment tensor

`Gamma(h_1,h_2,h_3;k_1,k_2,k_3)`
` =sum_(t in F_q^*) prod_(i=1)^3 A(t,h_i)`
`                         prod_(j=1)^3 conjugate(A(t,k_j)).` `(OF1)`

Delete the invariant/Wick entries, namely the tuples for which every label
among the six positions occurs with even multiplicity.  Write the resulting
tensor as `C`.  The deleted form is already

`O(q^(-2+epsilon)) prod_(r=1)^6 ||a_r||_2`,            `(OF2)`

by the exact rank-two invariant calculation and the pairing budget.  The
remaining task is therefore to bound the injective norm of `C` at the same
scale.

Previous modules flatten `C` as three legs against three legs and then take
a fourth Schatten moment.  Here put one leg against the other five:

`M_1(h_1;(h_2,h_3,k_1,k_2,k_3))=C(h_1,h_2,h_3;k_1,k_2,k_3).` `(OF3)`

This is a genuinely different sufficient condition.  Neither the existing
three--three fourth-Schatten target nor the principal-angle target formally
implies `(OF4)` below, and no converse is used.

## 2. A sufficient local theorem

Call the following the **one--five connected flattening theorem** `(OCF6)`:

`||M_1||_(2->2) << H^(5/2)q^(-5/2+epsilon)`             `(OF4)`

uniformly for `H<=q^(1/5+o(1))` and multiplicative dilations of `I`.
At the endpoint its right side is `q^(-2+epsilon)`.

For six vectors of norm one, the fivefold product vector also has Hilbert
norm one.  Hence Cauchy--Schwarz in `(OF3)` gives

`|C(a_1,a_2,a_3;b_1,b_2,b_3)|<=||M_1||_(2->2)`
`                                  *prod_i||a_i||_2 prod_j||b_j||_2.` `(OF5)`

Combining `(OF2)--(OF5)` and taking all six vectors equal proves

`(OCF6) => (CSCF3) => (K26)=(KSR6)=(WSK6) => (TIF6).`  `(OF6)`

Thus `(OCF6)` would close the remaining third-order local analytic gate.  It
would not by itself prove slow Hypothesis S, because the six global assembly
gates in `local-tensor-to-slow-s-interface.md` would still remain.

## 3. Exact exponent ledger

Fixed-tuple Deligne cancellation gives

`max |C| << q^(-5/2).`                                  `(OF7)`

The Frobenius estimate for the `H` by `H^5` matrix is

`||M_1||op<=||M_1||HS<<H^3q^(-5/2).`                   `(OF8)`

At `H=q^(1/5)`, this is `q^(-19/10)`, the old deficit.  The target `(OF4)`
asks only for a factor `H^(-1/2)` beyond Frobenius:

`H^(5/2)q^(-5/2)=q^(-2)` at `H=q^(1/5)`.               `(OF9)`

This is the random rectangular-matrix scale for `H` rows and `H^5`
columns with entries of size `q^(-5/2)`.  The phrase "random scale" is a
normalization guide, not a probabilistic proof.

## 4. The row-Gram theorem actually needed

Let

`R=M_1M_1^*`,
`R(h,h')=sum_z C(h,z)conjugate(C(h',z)),  z in I^5.`    `(OF10)`

The diagonal estimate follows immediately from `(OF7)`:

`R(h,h)<<H^5q^(-5+epsilon).`                           `(OF11)`

A sufficient off-diagonal statement is

`|R(h,h')|<<H^4q^(-5+epsilon),  h!=h'.`                `(OFC5)`

Indeed the Schur/Gershgorin row bound gives

`||R||op<<H^5q^(-5+epsilon)`,
`||M_1||op<<H^(5/2)q^(-5/2+epsilon).`                  `(OF12)`

Thus the new arithmetic content is sharply localized: the five-short-axis
correlation in `(OF10)` must save one factor `H` over absolute summation
when the two exposed labels differ.  Entrywise Deligne alone gives only
`H^5q^(-5)` for every off-diagonal entry and loses that factor after the
row sum.

There is now a more structured sufficient target.  The exact five-axis
additive Fourier transform of the raw row factors through
`S(xi)=sum_j xi_j^(-1)`.  After restricting the five physical labels to be
pairwise distinct, the resulting punctured reciprocal-fibre estimate
`(PRF5)` implies `(OCF6)`.  The complementary collision columns number only
`O(H^4)` per row and are already at the target Frobenius scale by fixed-tuple
Deligne.  See `kloosterman-fivefold-reciprocal-sum-normal-form.md`.

## 5. Why the current FKMS theorem does not prove `(OFC5)`

Fouvry--Kowalski--Michel--Sawin, arXiv:2511.09459v4,
Proposition `multicorrelation`, treats complete two-variable correlations

`sum_(r,s) prod_i K(s(r+v_i)) conjugate(K(s(r+v_(i+l))))` `(OF13)`

and stratifies the additive shift tuple `v`.  After expanding `(OF10)`, the
shared short labels instead occur through multiplicative dilations

`K_q(tz)conjugate(K_q(sz)),  z in I`.                    `(OF14)`

No change of variables preserving the five independent interval sums turns
`(OF14)` into `(OF13)`.  In particular, the numerical coincidence
`H^5=q` at the endpoint does not activate the published additive-shift
theorem.  A usable extension would be a coefficient-sensitive
multiplicative-dilation stratification or a direct proof of `(OFC5)`.

## 6. Finite diagnostics and status

For initial intervals with `H=round(q^(1/5))`, direct computation gives:

| `q` | `H` | `q^2||M_1||op` | `q^2||M_1||HS` |
|---:|---:|---:|---:|
| 101 | 3 | 4.8316 | 5.9684 |
| 251 | 3 | 2.1030 | 2.6484 |
| 1009 | 4 | 2.3103 | 3.6401 |
| 5003 | 5 | 2.5931 | 4.1186 |
| 20011 | 7 | 2.1652 | 4.5833 |

These values are compatible with `(OF4)` and show that the proposed
sufficient condition is not immediately falsified.  They do not prove
uniformity or `(OFC5)`.

`verify_connected_sixfold_one_five_flattening.py` checks the tensor
flattening inequality, row-Gram identity, Schur implication, exponent
ledger and the first four finite diagnostics.  `(OCF6)`, `(OFC5)`, K26 and
the surviving Li--Liu hypothesis remain unproved.  The independent
reciprocal-sum verifier checks the exact Fourier normal form but does not
prove `(PRF5)`.
