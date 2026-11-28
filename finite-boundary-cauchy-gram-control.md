# Finite-Boundary Cauchy Gram Control

## 1. Local input

Fix one of Yang's Type-I singular, degenerate, dagger-degenerate or
residual distributions for the minimal Eisenstein datum

`pi_nu=|.|^(nu_1) boxplus |.|^(nu_2) boxplus |.|^(nu_3)`.

At a conductor-one prime `p|U`, insert the nested BFW--Godement test.  After
the standard local `L`-factors printed by Yang are removed, its local zeta
integral has the form

`Q_p(X_1,X_2,X_3,Y)`,

`X_j=p^(-nu_j)`, `Y=p^(-s)`,                         `(FBCG1)`

where `Q_p` is a finite Laurent polynomial whose exponent support is
bounded independently of `p` and `U`.  For five of the six degenerate Weyl
channels Yang states holomorphy directly.  For the remaining `w_2` channel,
`yang-w2-nonarchimedean-holomorphy.md` obtains `(FBCG1)` from the JPSS
local zeta ideal.  The singular and residual terms are ordinary Tate or
Rankin--Selberg local zeta integrals and have the same finite Laurent
property after their standard factors are divided out.

The number of global standard factors is fixed.  In particular, Yang's
three direct degenerate channels contain five printed completed factors
each, including one inverse factor, and the three dagger channels contain
three each.  Thus their possible global Laurent pole order is independent
of `omega(U)`.

## 2. Fixed-order derivative lemma

Let

`Q_U(nu,s)=prod_(p|U) Q_p(p^(-nu_1),p^(-nu_2),p^(-nu_3),p^(-s))`. `(FBCG2)`

Assume the local natural-Gram normalization gives

`sup_C |Q_p| <= A_p`

on the shrinking collision polydisc `C`, and each Laurent exponent in
`Q_p` has absolute value at most the fixed constant `D`.  For every fixed
multi-index `alpha`, repeated Leibniz differentiation gives

`sup_C |partial^alpha Q_U|`

` <= C_(alpha,D) (sum_(p|U) log p)^|alpha| prod_(p|U) A_p`

` <= C_(alpha,D) (log U)^|alpha| prod_(p|U) A_p`.     `(FBCG3)`

No `l1` sum over conductor-prime subsets occurs.  The multinomial sum is
exactly the expansion of `(sum log p)^|alpha|`.  Equation `(FBCG3)` also
holds for vector- or operator-valued `Q_p` after replacing absolute values
by the compatible natural-Gram operator norm.

On circles of radius

`epsilon_U asymp 1/log(2U)`,                          `(FBCG4)`

a fixed total pole order `M` costs at most

`epsilon_U^(-M) (log U)^|alpha|=(log U)^(M+|alpha|)`. `(FBCG5)`

Meanwhile all parameter twists satisfy

`prod_(p|U) p^(O(epsilon_U))=O(1)`.                  `(FBCG6)`

Consequently every finite-place boundary Laurent coefficient required by
Yang's nested `nu`-regularization and central `s`-regularization changes
the natural Gram by only `U^o(1)`.

## 3. Consequence for `(YUCT)`

Together with the exact collision-independence of the regular conductor
shells, `(FBCG3)--(FBCG6)` close the complete **finite-place** part of
`(YUCT)`, including the singular, all six degenerate Weyl channels and the
four residual signs.  There is no conductor-prime accumulation of poles,
derivative orders or natural-Gram powers.

Two obligations remain and are not consequences of this lemma:

1. the fixed Archimedean nested Godement family must have uniform
   natural-Gram control on the same shrinking polydisc;
2. `(YDRT)` must identify the resulting complete boundary distribution
   with the direct/zero/swapped Mobius--Ratios projection operator before
   absolute values.

Thus this note does not prove `(YUCT)` globally, `(YDRT)`, the projected
Li--Liu hypothesis or Goldbach.

## 4. Verification

`verify_finite_boundary_cauchy_gram_control.py` checks the fixed channel
counts, the multinomial derivative majorant for exact squarefree prime
sets, the shrinking-contour and twist bounds, and explicit false guards
for the remaining Archimedean and distributional obligations.
