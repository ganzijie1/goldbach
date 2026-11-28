# Quantitative Four-Cycle Gauge Stability

## 1. Curvature on the complete bipartite support

Let `z=(z_(ij))` be an `m by n` phase matrix, so every `z_(ij)` lies in
`U(1)`.  Its four-cycle curvature is

`kappa_(i,a;j,b)=z_(ij)z_(ab)conjugate(z_(ib))conjugate(z_(aj))`. `(1.1)`

This is unchanged by every row--column gauge

`z_(ij) -> alpha_i beta_j z_(ij)`.

Define the normalized curvature energy

`K(z)=(m^2n^2)^(-1) sum_(i,a,j,b)|kappa_(i,a;j,b)-1|^2` `(1.2)`

and the distance to a pure gauge

`d_g(z)=inf_(alpha_i,beta_j in U(1))
          (mn)^(-1)sum_(i,j)|z_(ij)-alpha_i beta_j|^2`. `(1.3)`

## 2. Dimension-free stability theorem

For every anchor `(a,b)`, set

`alpha_i=z_(ib)`, `beta_j=z_(aj)/z_(ab)`.

Then the following identity is exact:

`|z_(ij)-alpha_i beta_j|=|kappa_(i,a;j,b)-1|`.        `(2.1)`

Averaging `(2.1)` first in `(i,j)` and then in the anchor gives an anchor
whose pure gauge approximation obeys

`d_g(z)<=K(z)`.                                      `(FGS1)`

Conversely, for any pure gauge `alpha_i beta_j`, put
`e_(ij)=z_(ij)conjugate(alpha_i beta_j)`.  Telescoping a product of four
unit phases and applying Cauchy--Schwarz gives

`|e_(ij)e_(ab)conjugate(e_(ib)e_(aj))-1|^2
 <=4(|e_(ij)-1|^2+|e_(ab)-1|^2
       +|e_(ib)-1|^2+|e_(aj)-1|^2)`.

After averaging,

`K(z)<=16 d_g(z)`.                                  `(FGS2)`

Thus four-cycle curvature and distance from a row-phase times column-phase
matrix are quantitatively equivalent with constants independent of `m,n`.
This is the complete-bipartite `U(1)` cocycle-stability theorem needed by the
cycle-holonomy reduction.

For signs `z_(ij) in {+1,-1}`, each squared defect is either zero or four.
Consequently there is a switching gauge for which the fraction of negative
edges is at most the fraction of frustrated ordered four-cycles.  This is a
dense bipartite form of signed-graph balance and frustration stability.

## 3. Exact phase--amplitude decomposition of a minor

Write a nonzero matrix entry as

`A_(ij)=rho_(ij)z_(ij)`, `rho_(ij)>0`.

For rows `i,a` and columns `j,b`, let

`P=rho_(ij)rho_(ab)`, `Q=rho_(ib)rho_(aj)`.

The minor has the exact orthogonal decomposition

`|A_(ij)A_(ab)-A_(ib)A_(aj)|^2
 =(P-Q)^2+PQ|kappa_(i,a;j,b)-1|^2`.                 `(PADC)`

The first term is multiplicative amplitude curvature.  The second is phase
curvature weighted by the two matching amplitudes.  There is no cancellation
between the two obstructions.

This identity also explains a limitation.  Unweighted phase stability does
not follow from small exterior energy when `PQ` can be arbitrarily small.
The centered Goldbach--Hardy matrix has zeros and highly nonuniform entries,
so a lower frame bound for the weights would itself be a new arithmetic
statement.

## 4. Anchored determinantal stability

For an arbitrary complex matrix and a nonzero pivot `A_(ab)`, define the
rank-one matrix

`B^(a,b)_(ij)=A_(ib)A_(aj)/A_(ab)`.

Then

`||A-B^(a,b)||_F^2
 =|A_(ab)|^(-2)sum_(i,j)
   |A_(ij)A_(ab)-A_(ib)A_(aj)|^2`.                 `(ADS)`

Summing squared minors over all ordered row and column pairs gives exactly
four times the exterior-square energy.  Independently, if
`s_1>=s_2>=...` are the singular values, then

`||wedge^2 A||_HS^2=sum_(p<q)s_p^2s_q^2
 >=s_1^2 sum_(q>=2)s_q^2`.                          `(4.1)`

Hence small exterior energy gives dimension-free Frobenius closeness to the
best rank-one matrix once `s_1` is fixed.  It cannot bound `s_1` itself.

## 5. Consequence for the spectral route

The post-Hardy four-cycle branch now separates into three exact tasks:

1. control the weighted gauge curvature in `(PADC)`;
2. control the multiplicative amplitude curvature `(P-Q)^2`;
3. bound the surviving rank-one component.

Tasks 1 and 2 are a fixed-target four-prime statement.  Task 3 is the
Volterra/mesoscopic low-rank branch already reduced to `(BFM)` plus `(PLHF)`.
OpenAI Euclidean routing can amortize either local gap after it is proved,
but the dimension-free gauge theorem does not create the arithmetic gap.

The October 2026 Li--Liu fourth-moment theorem controls an average over
Goldbach targets and an exceptional set.  It does not rule out the selected
fixed `N` being exceptional, so it does not supply any of the three tasks.

## 6. Related language

The phase theorem is the complete-bipartite instance of `U(1)` lattice gauge
curvature, first cohomology and signed-graph switching balance.  Recent work
on frustration indices and balanced even cycles studies the corresponding
sparse signed-graph questions.  Here no external theorem is required: the
anchor identity `(2.1)` proves the sharp dimension-free dense statement.

Conceptual references are M. Gadouleau and H. Zeng, *On the maximum and
negative frustration indices of graphs*, arXiv:2606.11108, and L. Wang and
X. Yu, *Balanced even cycles in signed graphs: Turan bounds, double covers,
and parity obstructions*, arXiv:2609.10975. Neither paper is used as an
analytic input to `(FGS1)--(FGS2)`.

## 7. Verification

`verify_four_cycle_gauge_stability.py` checks the anchored identity,
`(FGS1)`, `(FGS2)`, the signed frustration bound, `(PADC)`, `(ADS)`, the
ordered-minor factor four and the singular-value exterior inequality.
