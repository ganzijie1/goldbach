# Temperley--Lieb Cubic Chaos Spectrum and Outlier Removal

## 1. Exact spectrum of the sixth-moment kernel

Let `W_H` be the cubic `SU_2` moment kernel on ordered triples from an
`H`-element label set:

`W_H(h,k)=E prod_(i=1)^3 X_(h_i)prod_(j=1)^3 X_(k_j)`, `(CC1)`

where the `X_h` are independent semicircular trace variables with moments
`1,2,5` in degrees `2,4,6`.  For `H>=2`, the nonzero spectrum of `W_H` is

`lambda_+(H)` with multiplicity `H`,

`6` with multiplicity `binom(H,3)`,

`3` with multiplicity `H(H-2)`,

`lambda_-(H)` with multiplicity `H`,                    `(CC2)`

where `lambda_+/-` are the roots of

`x^2-(3H+5)x+(3H+12)=0`.                               `(CC3)`

In particular,

`lambda_+(H)=3H+O(1)`, `lambda_-(H)=1+O(H^(-1))`,      `(CC4)`

and every non-outlier eigenvalue is at most six.  The rank is
`binom(H+2,3)`, the dimension of the symmetric cube; the remaining ordered-
triple directions are permutation-kernel zeros.

## 2. Orthogonal-polynomial proof

For the semicircle law, the first orthonormal polynomials are

`p_1=X`, `p_2=X^2-1`, `p_3=X^3-2X`.                   `(CC5)`

Triples with three distinct labels give six identical copies of
`p_1(X_i)p_1(X_j)p_1(X_k)`, yielding eigenvalue six.

Fix a singleton label `j`.  The repeated triples with repeated label
`i!=j` give three copies of

`X_i^2X_j=p_2(X_i)p_1(X_j)+p_1(X_j)`,                 `(CC6)`

while the all-equal triple gives

`X_j^3=p_3(X_j)+2p_1(X_j)`.                            `(CC7)`

After the three repeated permutations are collapsed, the Gram matrix is

`[[5, 2sqrt(3) 1^T],`
` [2sqrt(3)1, 3I+3J]]`.                                `(CC8)`

The sum-zero part of the repeated sector has eigenvalue three and
dimension `H-2`; the remaining `2x2` block has characteristic polynomial
`(CC3)`.  There is one such orthogonal block for every `j`, proving
`(CC2)`.

Let `P_+` denote the `lambda_+` projector.  Each normalized basis vector of
`range(P_+)` is supported on at most `3H-2` ordered triples, so it has
`ell^1` norm at most `sqrt(3H-2)`.                     `(CC9)`

## 3. The nonzero twist controls the outlier blocks

For `lambda!=0`, fixed-tuple Kloosterman correlation gives the signed
flattening in the form

`M_(lambda,I)=-q^(-3)W_H+E_lambda`,                    `(CC10)`

up to the explicit `t=0` correction, with

`max_(h,k)|E_lambda(h,k)|<<q^(-5/2)`.                  `(CC11)`

The sign in `(CC10)` is the nonzero additive sum
`sum_(t!=0)e_q(lambda t)=-1`.  Using `(CC9)` and the Hilbert--Schmidt bound
on the `H`-dimensional outlier space gives

`||P_+E_lambda P_+||<<H^2q^(-5/2)`,                   `(CC12)`

and, using the ordered-triple coordinate basis on the other side,

`||P_+E_lambda(1-P_+)||<<H^(5/2)q^(-5/2)`.            `(CC13)`

At `H=q^(1/5)`, `(CC12)` is `q^(-21/10)` and `(CC13)` is
exactly `q^(-2)`.  The invariant main term on `P_+` is only
`O(Hq^(-3))=O(q^(-14/5))`, and it has no cross block.  Therefore the large
positive-energy outliers and all their cross interactions already satisfy
the signed target scale.

## 4. A smaller remaining theorem

Put `P_harm=1-P_+` on the symmetric-cube range.  Since

`M=V_I^TD_lambda V_I`,

`||P_harm M P_harm||`
` <=||V_IP_harm||^2`
` =||P_harm(V_I^*V_I)P_harm||`.                        `(CC14)`

Consequently the following positive theorem is sufficient for `(TSF6)`
after `(CC12)--(CC13)`:

**Harmonic cubic frame theorem `(HCF3)`.**

`||P_harm(V_I^*V_I)P_harm||<<q^(-2+epsilon)`          `(CC15)`

uniformly for `H<=q^(1/5+o(1))` and all interval dilations.

This is strictly smaller than the full Schur-cube design theorem: it allows
the `H` positive outliers of size `Hq^(-2)` and uses the nonzero twist to
dispose of them.  It also makes `(WGH)` canonical: the only high singular-
weight bin is `P_+`, whose blocks are already controlled; the remaining
weighted holonomy follows from `(HCF3)` and the contraction of the bare
angle.

The unresolved `q^(1/10)` collective saving now lies entirely in the
harmonic cubic frame.  Entrywise Deligne gives only
`H^3q^(-5/2)=q^(-19/10)` on its largest sector.

## 5. Relation to OpenAI/Strassen geometry

The decomposition `(CC2)` is the exact Euclidean placement of the
Temperley--Lieb pairing modes.  Ordinary asymptotic spectra identify the
partial-isometry rank but erase the `q^(-2)` scale.  The contractive
spectrum retains both the singular weights and the projection `P_harm`.

Thus tensor geometry has now completed the non-arithmetic part:

`(HCF3) + fixed-tuple Deligne on P_+`
`  => (WGH) => (TSF6) => (TIF6)`.                      `(CC16)`

What remains is a coefficient-uniform arithmetic frame estimate on the
canonical harmonic sector, not an unidentified tensor invariant.

## 6. Verification and status

`verify_temperley_lieb_cubic_chaos.py` checks the complete spectrum and
multiplicities in `(CC2)--(CC3)`, the singleton-block decomposition
`(CC8)`, the support bound `(CC9)`, the critical exponent ledger in
`(CC12)--(CC13)`, and the compression inequality `(CC14)` on sampled
finite-field matrices.

The verifier does not prove `(HCF3)`, `(WGH)`, `(TSF6)` or the Li--Liu
spectral hypothesis.
