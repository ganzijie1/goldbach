# Yang Direct Type-I Rerouting Audit

## 1. Why a direct route is available

Yang's Type-I Theorem A is an identity for an arbitrary automorphic vector
`varphi` in a generic `GL(3)` representation.  Its regular side is a
`GL(3) x GL(2)` first moment and its dual side is the two-variable local
integral `(f7.4)`.  For

`pi_nu=|.|^(nu_1) boxplus |.|^(nu_2) boxplus |.|^(nu_3)`,              `(YD1)`

the limit `nu->0` has the Euler architecture

`L(s,pi_nu times sigma) -> L(s,sigma)^3`,                             `(YD2)`

and the dual product tends to a fourth `GL(1)` moment.

Consequently one can try to prove the required crossing entirely inside
Yang's identity, rather than first identifying every Yang term with the
Han--Wu/BFW Motohashi distribution.

## 2. Local inputs already available on this route

At every finite conductor place, insert the BFW matrix test into Yang's
nested minimal Godement section.  The finite local audit gives the exact
Gram-normalized block

`T_p=(p-1)^(-1)P B_(1,p)P`.                                           `(YD3)`

At good places, the two Casselman--Shalika filters produce the translated
registers `diag(vqj,qj,1)` and `diag(k,1)`.  These are the same registers
whose synthesis Gram has already been bounded.

At infinity, Yang Section 9 constructs Type-I analytic newvectors and
Theorem 9.5 proves rapid decay of their dual transforms in the character
parameter.  This is sufficient for contour convergence and a bounded
Archimedean wrapper.  It is not the exact BHKM weight and does not insert
the prescribed fifth-order endpoint zeros.

The direct route therefore retains Yang's singular, degenerate and
residual terms instead of declaring them zero.

## 3. What this route removes

If the global arithmetic test can be constructed directly in Theorem A,
the proof no longer needs:

1. the termwise Yang--Han--Wu identity `(YHCI)`;
2. the exact BHKM-to-Yang Archimedean multiplier `(AMGM)`;
3. an assertion that a bounded number of low-rank residues repairs the
   one-character diagonal after the crossing.

The third point is consistent with the post-diagonal rank barrier: Yang's
boundary distributions must remain full operators on the coefficient
register until they are matched to the Ratios main projections.

## 4. Source correction: the collision identity is already regularized

Yang does not obtain the minimal-Eisenstein specialization by a naive
pointwise limit.  In the Type-I minimal-Eisenstein subsection following
the coarse formula, he defines the degenerate and dagger-degenerate terms
at `nu=0` by the three nested Cauchy integrals

`(2 pi i)^(-3) int J(s,varphi_nu)/(nu_1 nu_2 nu_3) dnu_1 dnu_2 dnu_3`, `(YD4)`

on circles of radii `epsilon,2 epsilon,3 epsilon`.  The distinct radii
prescribe an order away from the collision hyperplanes.  The spectral,
singular and dual terms are specialized by holomorphy in their initial
domain, and the resulting identity is then continued meromorphically.
Section 8 also applies a one-variable Cauchy regularization at `s=0`.

Thus the existence of a source-level regularized Type-I identity at
`pi=1 boxplus 1 boxplus 1` is **not** an open conjecture `(YCOLL)`.  The
quantitative compatibility condition is:

`(YUCT)` Insert the exact `U`-dependent nested Godement/BFW test throughout
Yang's meromorphic family and prove that the prescribed Cauchy coefficient
extraction commutes with the squarefree direct sum, with total cost
`U^(o(1))` in the natural Grams.

The shrinking-contour lemma shows the right scale is
`epsilon_U asymp 1/log(2U)`: fixed-order collision poles then cost only a
power of `log U`, while local twists `p^(O(epsilon_U))` multiply over
`p|U` to `O(1)`.  The finite-place Laurent and pole-order requirements are
proved in `finite-boundary-cauchy-gram-control.md`.  At infinity,
`archimedean-cauchy-gram-whitening.md` proves that polynomially sized
dilations have constant condition number on the shrinking polydisc and
only polylogarithmic fixed-order derivatives; fiberwise natural-Gram
whitening removes the fixed Gamma/test multipliers.  Linearity makes the
Cauchy extraction commute exactly with the finite correlated test sum.
Therefore the analytic estimate `(YUCT-AN)` is closed.  The actual
same-test realization `(YUCT-EX)` is part of `(GATI)` and remains open;
the original combined label `(YUCT)` is therefore not marked proved.

## 5. Remaining exact distributional obligation

`(YDRT)` For the Cauchy-regularized vector, prove before absolute values that Yang's`

`dual/open-orbit expansion is the centered Mobius--Ratios determinant`

`family; then identify the full singular, degenerate and residual operator`

`with the direct/zero/swapped projection operator in the same natural`

`Grams.`

The boundary operator in `(YDRT)` is allowed, and generally required, to
have full rank.  This is an equality of distributions, not a finite-rank
error estimate.

## 6. Comparison with the same-test Han--Wu route

The two routes now have different unresolved packages:

| route | closed local block | remaining global theorem |
|---|---|---|
| Han--Wu same-test | `(YD3)` plus exact BFW dual test | `(AMGM)+(YHCI)+(GATI)` |
| Yang direct Type-I | `(YD3)+(YUCT-AN)` plus Yang's Cauchy-regularized collision identity | `(YUCT-EX)+(YDRT)`, jointly contained in `(GATI)` |

The Han--Wu package is not presently proved.  On the direct route the
varying-test uniformity is closed in natural Grams, while the same-test
realization and full distribution match remain in `(GATI)`.  This does not
prove the stronger unwhitened
multiplier identity `(AMGM)`, so the two routes must still not be combined
without a separate proof of that identity.

## 7. Quantitative consequence if the identities close

Once `(YUCT-EX)+(YDRT)` place the corrected squarefree crossing before
absolute values, the pointed fourth-price ledger applies unchanged:

`F_4(T_U)<<U^(-1+o(1))`, `||T_U||<<U^(-1/4+o(1))`.

After the `theta=7/64` completion envelope, the local conductor exponent is
`9/64` and the endpoint room remains `999/17728`; `(YUCT-AN)` proves that the
normalized collision and Archimedean synthesis introduce no additional
power loss.

## 8. Status

This audit gives a second precise proof architecture.  Its quantitative
analytic compatibility condition `(YUCT-AN)` is proved by the subsequent
finite and Archimedean Gram modules.  It does not prove the exact same-test
clause `(YUCT-EX)`, `(YDRT)`, `(CSMC-RT)`, the
projected Li--Liu hypothesis or Goldbach.

Primary source: L. Yang, *Spectral Reciprocity: A Fourier--Analytic
Approach*, Theorem A, equations `(e5.1)--(e5.3)`, `(f7.4)`, and Theorem
9.5, arXiv:2512.03305.
