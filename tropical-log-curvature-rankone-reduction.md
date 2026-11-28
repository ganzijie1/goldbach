# Tropical Log-Curvature Reduction of the Rank-One Branch

## 1. Additive curvature of log amplitudes

Let `rho_(ij)>0` and put `x_(ij)=log rho_(ij)`.  Define the rectangular
mixed difference

`Delta_(i,a;j,b)x=x_(ij)+x_(ab)-x_(ib)-x_(aj)`.       `(1.1)`

The additive rank-one potentials are matrices `u_i+v_j`.  If `r_i`, `c_j`
and `mu` are the row mean, column mean and grand mean of `x`, respectively,
then

`h_(ij)=x_(ij)-r_i-c_j+mu`                           `(1.2)`

is orthogonal to every row-plus-column potential.  Therefore

`d_add(x)=inf_(u,v)(mn)^(-1)sum_(i,j)|x_(ij)-u_i-v_j|^2
          =(mn)^(-1)sum_(i,j)|h_(ij)|^2`.            `(1.3)`

All row and column potentials cancel from `(1.1)`.  Expanding the square and
using the zero row and column means of `h` gives the exact ANOVA identity

`(m^2n^2)^(-1)sum_(i,a,j,b)|Delta_(i,a;j,b)x|^2
 =4d_add(x)`.                                        `(TLCS)`

Thus log-amplitude four-cycle curvature is not merely comparable to distance
from multiplicative rank one: it is exactly four times the optimal squared
distance, independently of dimension.

The anchored approximation

`x^(a,b)_(ij)=x_(ib)+x_(aj)-x_(ab)`

has pointwise residual `Delta_(i,a;j,b)x`.  Its mean error over all anchors
is the left side of `(TLCS)`.  The two-way ANOVA projection improves this
average anchor by the exact factor four.

## 2. Polar curvature formula for every minor

Write

`A_(ij)=exp(x_(ij)+i theta_(ij))`.

For one rectangle put

`delta_x=Delta x`, `delta_theta=Delta theta`,
`P=rho_(ij)rho_(ab)`, `Q=rho_(ib)rho_(aj)`.

Because `P/Q=exp(delta_x)`, the phase--amplitude decomposition becomes

`|A_(ij)A_(ab)-A_(ib)A_(aj)|^2
 =4PQ[sinh^2(delta_x/2)+sin^2(delta_theta/2)]`.       `(POLAR)`

The real and angular curvatures are therefore the two orthogonal coordinates
of the determinantal defect.  In particular, if all amplitudes satisfy
`rho_(ij)>=rho_min>0`, then

`|minor|^2>=rho_min^4|delta_x|^2`.                   `(2.1)`

Summed exterior energy would then control the complete log-amplitude
interaction through `(TLCS)`.  The hypothesis is unavailable for the
centered Goldbach--Hardy matrix: exact zeros and arbitrarily small entries
make `rho_min` vanish.

## 3. Tropical interpretation

For a valued family

`A_(ij)(t)=c_(ij)t^(v_(ij))`,

the two terms of a minor have valuations

`p=v_(ij)+v_(ab)`, `q=v_(ib)+v_(aj)`.

If `p!=q`, the term with smaller valuation is unique and cannot cancel.  If
`p=q`, cancellation is decided by the initial coefficients

`c_(ij)c_(ab)-c_(ib)c_(aj)`.

Consequently the tropical rank-one condition is

`v_(ij)+v_(ab)=v_(ib)+v_(aj)` for every rectangle,   `(TR1)`

equivalently `v_(ij)=u_i+w_j`.  Actual rank one additionally requires the
initial-coefficient holonomies to vanish.  Tropicalization separates scale
from phase, but it cannot supply the missing coefficient cancellation.

This is the rank-one determinantal instance of the tropical-variety program
of Speyer--Sturmfels and of signed/positive tropical determinantal geometry.
Useful references are D. Speyer and B. Sturmfels, *The Tropical
Grassmannian*, arXiv:math/0304218, and M.-C. Brandenburg, G. Loho and
R. Sinn, *Tropical Positivity and Determinantal Varieties*, arXiv:2205.14972.

## 4. Placement in the Goldbach route

The new reduction closes the abstract amplitude geometry on every dense
nonvanishing core:

1. angular curvature is controlled by the `U(1)` gauge theorem;
2. log-amplitude curvature is exactly the ANOVA interaction `(TLCS)`;
3. both enter the exterior minor through `(POLAR)`.

What is still missing is an arithmetic weighted Poincare theorem that can
survive zeros: either find a sufficiently massive core with a quantitative
lower amplitude bound, or prove a weighted version directly with weights
`PQ`.  Trimming small entries by absolute value is not free, because their
number and coherent operator contribution are not controlled by GRH.

The tropical route therefore sharpens the remaining theorem but does not
prove slow S.  Its next valid interface is a fixed-target weighted
log-curvature estimate for the post-Hardy matrix, followed by the already
isolated rank-one/mesoscopic branch.

## 5. Verification

`verify_tropical_log_curvature.py` checks `(TLCS)`, the anchored identities,
`(POLAR)`, the lower-amplitude implication, tropical leading-term logic and
the equivalence between vanishing rectangular differences and additive
row--column potentials.
