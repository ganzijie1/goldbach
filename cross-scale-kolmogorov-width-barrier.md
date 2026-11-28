# Kolmogorov-width optimality of the cross-scale Hardy barrier

## 1. Question

The cross-scale compactness audit showed that a `1/2`-Holder partition of the
Hardy threshold features needs mesh

`delta=o((N/X)^2)`

on a block of endpoint scale `X`, because the centered line measure has total
variation `M_X asymp X/N`. A possible escape is to replace pointwise
partitioning by the best global rank-`r` approximation. This note proves that
the moving-mesh exponent is optimal: the threshold family has Kolmogorov
width exactly of order `r^(-1/2)`.

## 2. Model threshold curve

In `L2([0,1])`, put

`s_t(x)=1_(t<=x)`, `0<=t<=1`.

Let

`d_r=sup_t inf_(v in V_r)||s_t-v||_2`

minimized over all subspaces `V_r` of dimension at most `r`.

### Upper bound

Use the span of the threshold functions at the grid `j/r`. Replacing `t` by
the next grid point changes `s_t` on an interval of length at most `1/r`, so

`d_r<=r^(-1/2)`.                                      `(KW1)`

### Lower bound

Set `m=2r` and `t_j=j/m`. The normalized increments

`e_j=sqrt(m)(s_(t_j)-s_(t_(j+1)))`, `0<=j<m`,

are orthonormal. For every rank-`r` orthogonal projection `P`,

`sum_j ||Pe_j||^2<=r`.

Hence at least one `e_j` has

`||(I-P)e_j||>=sqrt(1-r/m)=1/sqrt(2)`.                `(KW2)`

If all threshold functions were within `epsilon` of `V_r`, their consecutive
differences would be within `2epsilon`, so `(KW2)` would imply

`2epsilon sqrt(m)>=1/sqrt(2)`.

With `m=2r`,

`d_r>=1/(4sqrt(r))`.                                  `(KW3)`

Thus

`1/(4sqrt(r))<=d_r<=1/sqrt(r)`.                       `(KW4)`

No nonlinear choice of basis changes the exponent.

## 3. Transfer to the Hardy--Volterra features

On a fixed-ratio block `X<=t<=2X`, restrict the physical coordinate to
`2X<=Z<=3X`. After scaling `Z=Xx`, the normalized Li--Liu feature is

`g_t(Z)=Z^(-1)1_(t<=Z)`

up to a scalar depending on `t/X`. The Hardy density on this restricted
block and the multiplier `Z^(-1)` are bounded above and below after the
standard `X`-dependent normalization. Multiplication by such a bounded
invertible weight changes Kolmogorov widths only by absolute constants.
Therefore the normalized feature family obeys

`d_r({g_t:X<=t<=2X}) asymp r^(-1/2)`.                 `(KW5)`

The same lower bound passes to the reflected rank-one family. Fix a vector
`h` supported above every second endpoint in a restricted line segment. The
contraction

`u tensor v -> <v,h>u`

has bounded norm, while `<g_(t+kN),h>` is bounded below on that segment.
Any rank-`r` approximation of the rank-one operators would therefore give a
rank-`r` approximation of the first threshold factors. Hence

`d_r({g_t tensor g_(t+kN)})>>r^(-1/2)`.               `(KW6)`

This is a statement about approximation of the raw feature set. It does not
preclude cancellation after the signed arithmetic and model measures have
already been combined.

## 4. Consequence for cross-scale collective compactness

Exact mass and reflection centering do not improve the exponent. Let
`M_sym` be the signed measures `mu` on `[0,1]` satisfying

`||mu||_(TV)<=1`, `R_*mu=mu`, `mu([0,1])=0`.

Reflection and zero mass also force `int t dmu(t)=0`. Their threshold
synthesis is the cumulative function

`(Smu)(x)=int 1_(t<=x)dmu(t)=mu([0,x])`.              `(KW7)`

For `m=2r`, partition `(0,1/2)` into `m` intervals
`I_j=[a_j,b_j)` of length `1/(4r)`. Put

`mu_j=(1/4)[delta_(a_j)-delta_(b_j)
             +delta_(1-a_j)-delta_(1-b_j)]`.          `(KW8)`

Every `mu_j` belongs to `M_sym`, and

`Smu_j=(1/4)[1_(I_j)-1_(1-I_j)]`.                    `(KW9)`

These `m` functions are mutually orthogonal and each has squared norm
`1/(32r)`. The same rank-trace argument as in Section 2 shows that, for every
rank-`r` subspace, at least one has approximation error at least

`1/(8sqrt(r))`.                                      `(KW10)`

Conversely the feature approximation `(KW1)` and Bochner integration give

`dist(Smu,V_r)<=||mu||_(TV)sup_t dist(s_t,V_r)
 <=1/sqrt(r)`.                                       `(KW11)`

Thus the centered reflection-symmetric TV ball still has widths

`1/(8sqrt(r))<=d_r(S M_sym)<=1/sqrt(r)`.              `(KW12)`

Even the two exact vanishing moments used by the reflection-biharmonic split
bridge do not create collective compactness at the TV level. They change the
low-frequency algebra of an individual row, but localized symmetric pulses
retain the sharp threshold-width exponent.

## 5. Consequence for cross-scale collective compactness

The positive-difference line family on scale `X` has normalized total
variation

`M_X>>X/N`.

A proof that first approximates every feature by one common rank-`r` space
and then controls the remainder by total variation has worst-case error at
least at the scale

`M_X d_r >> (X/N)/sqrt(r)`.                            `(KW13)`

To make `(KW13)=o(1)` requires

`r>>(X/N)^2`.                                         `(KW14)`

For `X=N^j`, this is `r>>N^(2j-2)`. Thus the low-rank route has exactly the
same polynomial complexity as the Holder mesh
`delta=o((N/X)^2)`. The earlier partition argument was not losing an
exponential or logarithmic improvement hidden in the feature geometry.

## 6. What remains possible

The theorem rules out **feature-first** collective compactness with a
total-variation remainder. It does not rule out:

1. cancellation of the arithmetic and continuous measures in a negative
   Sobolev norm before approximation;
2. a jointly centered operator whose singular values decay faster than those
   of the raw threshold synthesis;
3. character-space orthogonality across all shifts;
4. an arithmetic finite-rank formula for the connected residual itself.

Every surviving route must therefore center before taking widths. Merely
replacing a threshold grid by SVD, AAK, random features, Nyström sampling or
another optimal linear basis cannot extend the projected compactness proof
to full slow S.

Section 4 adds a further qualification: algebraic centering alone is not
enough. One needs quantitative smallness of the cumulative source, such as
the `H^-1` energy in `(P2H)`, before a spectral approximation can gain. The
unit ball of that cumulative `L2` energy is itself noncompact, so any actual
singular-value decay must come from stronger arithmetic smoothness or
cross-scale covariance, not from the two forced moments alone.
