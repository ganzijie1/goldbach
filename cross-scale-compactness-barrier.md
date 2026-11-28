# Cross-Scale Total-Variation Barrier

## 1. Purpose

The weak Hardy--Littlewood compactness bridge works for the projected
Goldbach block because its normalized centered measure has uniformly bounded
total variation. This note proves that the same argument cannot be copied to
the higher difference blocks of the full Li--Liu operator.

This is a barrier to one proof mechanism, not a counterexample to slow S.
Cancellation between the arithmetic and model operators may still make their
difference small in operator norm.

## 2. One high-scale difference family

Assume `N` is even, let `j>=2`, and put `X=N^j`. Work in the physical Hardy
block

`B_j=[X,NX)`.

For

`1<=k<=K=floor(X/(4N))`, `h=kN`,

retain the positive-difference model line

`m=t+h`, `X<=t<=2X`.

Since `h<=X/4`, both endpoints lie in `[X,9X/4] subset B_j` for `N>=4`.
In the rank-one Fourier--Laplace representation the continuous model measure
on this line is

`d nu_(N,j,k)(t,m)
 =S(kN) dt/sqrt(t(t+kN)) delta_(t+kN)(dm)`.             `(2.1)`

The universal even singular-series lower bound gives `S(kN)>=c_0>0`.
Moreover

`int_X^(2X) dt/sqrt(t(t+kN)) >=1/sqrt(9/2)`.            `(2.2)`

The `K` line supports are disjoint. Hence their total-variation masses add:

`||nu_(N,j)^+||_(TV)
 >=c_0 K/sqrt(9/2)
 >>X/N=N^(j-1)`.                                       `(2.3)`

The discrete prime measure on each line is atomic while (2.1) is absolutely
continuous in `t`. They are mutually singular. Therefore centering the model
against the prime atoms does not reduce total variation: on this restricted
family the variation of `nu_arith-nu_model` is the sum of the two variations,
and is in particular bounded below by (2.3).

## 3. The Hardy features do not remove the growth

Recall

`q_t(Z)=sqrt(2pi)(t/Z)1_(t<=Z)`

and let `Q_j` restrict `Z` to `B_j`. For `X<=t<=2X`, use only the
`Z^(-2alpha_N)dZ/Z` part of the Hardy measure and integrate over
`9X/4<=Z<=3X`. This common interval lies above both `t` and `t+kN`.
Since `alpha_N=1/log N`,

`||Q_j q_t||^2
 >=2pi t^2 int_(2X)^(3X) Z^(-3-2alpha_N)dZ
 >=c_1 X^(-2alpha_N)=c_1 e^(-2j)`.                    `(3.1)`

The same estimate holds for `t+kN`. Since the trace norm of a rank-one
operator is the product of its vector norms, the trace-norm variation of the
model's rank-one integral satisfies

`int ||Q_j q_t tensor Q_j q_(t+kN)||_1 d|nu_(N,j)^+|
 >>e^(-2j) X/N`.                                      `(3.2)`

For every fixed `j>=2`, this grows like `N^(j-1)`. Equivalently, after the
natural normalization `c_(N,j,t)=e^j Q_j q_t`, the feature vectors have
norm bounded below while the coefficient measure still has variation
`>>X/N`.

## 4. Failure of the projected compactness proof

Suppose a normalized rank-one family has a `1/2`-Holder modulus. A partition
of mesh `delta` leaves a standard compactness remainder bounded by

`O(||nu||_(TV) delta^(1/2))`.                           `(4.1)`

In the present block, (2.3) forces

`delta=o((N/X)^2)=o(N^(-2j+2))`                        `(4.2)`

even before summing the `O(log log N)` finite-window blocks. Thus the number
of scalar tests must grow polynomially with `N`. Convergence against each
fixed continuous test, which was sufficient in the Goldbach block, gives no
control of this moving mesh.

Consequently a full-S extension needs at least one of the following genuinely
stronger inputs:

1. scalar congruence asymptotics uniform for test functions at the moving
   resolution (4.2), with summable errors;
2. cancellation in a negative Sobolev or Besov norm before total variation
   is taken;
3. character-space positivity/orthogonality that estimates the centered
   operator jointly rather than separating its singular measures;
4. a scale-dependent Ratios estimate whose saving compensates for `X/N`.

The fixed positive conductor saving used for projected slow S does not, by
itself, provide any of these uniform high-scale clauses.

## 5. Why fixed-shift Ratios estimates still do not close the block

Gou--Wang--Xu Theorem 4.2, under the zeta Ratios hypothesis, gives for each
**fixed** `h` a smoothed prime-pair error `O(X^(1-omega_Z+epsilon))`.
The difference block here requires `h=kN` uniformly for

`1<=k<=K asymp X/N`,

so even the theorem's quantifiers do not cover it.

There is also a quantitative obstruction to merely postulating the same
pointwise error uniformly in these growing shifts. The coefficient
`1/sqrt(n(n+h))` costs `asymp1/X`, so a single-shift error contributes
`O(X^(-omega_Z+epsilon))` before the Hardy feature norms. The exact feature
integral gives the matching estimate
`||Q_jq_n||||Q_jq_(n+h)||asymp e^(-2j)` on this restricted box. Absolute
summation over `K` shifts would therefore give only

`O(e^(-2j) X^(1-omega_Z+epsilon)/N)`.                  `(5.1)`

At the conjectural square-root value `omega_Z=1/2` and `X=N^j`, the power of
`N` in (5.1) is

`N^(j/2-1+epsilon)`.                                   `(5.2)`

It does not tend to zero at `j=2` and grows for `j>2`. Thus uniformity of the
fixed-shift formula is insufficient if the errors are aggregated absolutely.
One needs cancellation across `k`, or a direct fixed-modulus covariance
estimate that never separates the shifts.

## 6. Consequence

The compactness result and this barrier together give a sharp division:

- the fixed-total Goldbach compression reduces to every-target scalar weak
  convergence;
- the cross-scale difference channels do not admit the same bounded-
  variation reduction and remain an operator/collective-cancellation problem.

This explains, without appealing to numerical evidence, why

`GRH+RC_D(omega_D) => projected slow S`

does not currently imply full slow S.
