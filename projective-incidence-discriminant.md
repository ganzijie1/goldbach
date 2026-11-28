# Discriminant of the Projective Reciprocal-Incidence Family

## 1. The family and its Jacobian

For `x=(x_1,...,x_6) in (G_m)^6`, consider the projective-torus fibre

`X_x={ [y] in P^5: y_i!=0, F_1(y)=0, F_(2,x)(y)=0 }`, `(PID1)`

where

`F_1=sum_i y_i`, `F_(2,x)=sum_i x_i/y_i`.              `(PID2)`

On the torus,

`dF_1=(1,...,1)`,
`dF_(2,x)=(-x_1/y_1^2,...,-x_6/y_6^2)`.               `(PID3)`

The projective fibre is singular exactly when these two rows are dependent.
Thus there must be a nonzero scalar `c` such that

`x_i=c y_i^2` for every `i`, `sum_i y_i=0`.            `(PID4)`

The second equation in `(PID1)` then vanishes automatically.  This gives a
complete geometric discriminant criterion, not merely a sufficient
condition.

## 2. The degree-16 discriminant

Over the multiquadratic cover `X_i^2=x_i`, condition `(PID4)` is

`sum_i epsilon_i X_i=0` for some signs `epsilon_i`.    `(PID5)`

Modulo simultaneous sign reversal, define

`Delta(x)=prod_(epsilon_2,...,epsilon_6 in {+1,-1})`
`             (X_1+sum_(i=2)^6 epsilon_i X_i)`.        `(PID6)`

Changing the sign of any `X_i` permutes the 32 factors, including the
`X_1` sign after negating all remaining signs.  Hence `(PID6)` belongs to
`Z[x_1,...,x_6]`.  It is homogeneous of degree 16 in the `x_i`, and

`X_x is geometrically singular iff Delta(x)=0`.        `(PID7)`

The coefficient of `x_1^16` is one, so `Delta` remains nonzero in every
characteristic. For any interval or set `I subset F_q` with odd `q`, the
combinatorial Schwartz--Zippel bound therefore gives

`#{x in I^6: Delta(x)=0} <= 16 |I|^5`,                `(PID8)`

The exact signed-root criterion gives the same statement geometrically.

## 3. Collision deletion does not remove the discriminant

The physical puncture in `(PCE5)` deletes equalities among the last five
labels.  It is not the discriminant complement.  In `F_13`, take

`y=(1,2,3,9,5,6)`, `x=y^2=(1,4,9,3,12,10)`.          `(PID9)`

All six entries of `x` are distinct, while `sum_i y_i=0`; hence `(PID4)`
holds with `c=1`.  Thus geometrically singular fibres occur inside the
fully distinct physical sector.

Consequently the discriminant is not the Wick locus. It must be removed by
an analytic bound rather than by the definition of the connected tensor.

## 4. The singular stratum is already at target scale

The standard Katz--Deligne fixed-tuple correlation theorem already gives

`|Gamma(x)| << q^(-5/2)`                               `(PID10)`

for every non-Wick six-label multiplicity pattern, including distinct
tuples on `(PID7)`.  In the point-count normalization this is

`|qN_x-n_5-q^(-1)| << q^(5/2)`.                       `(PID11)`

Therefore a generic singular fibre does not lose a square root in the
connected trace. More strongly, let `B_sing` be the one--five matrix
restricted to pairwise-distinct physical columns and `Delta(x)=0`.
Equations `(PID8)` and `(PID10)` give

`||B_sing||op <= ||B_sing||F`
` << (H^5)^(1/2)q^(-5/2+epsilon)`
` =H^(5/2)q^(-5/2+epsilon)`.                           `(PID12)`

This is exactly the `(PRF5)` target scale, for every `H` in its range. The
degree-16 singular stratum can therefore be deleted at no exponent cost.

On the full `H^6` box, termwise `(PID10)` still gives the known
`q^(-19/10)` sixth-moment bound at `H=q^(1/5)`. The missing `q^(-1/10)` is
collective cancellation on the smooth complement, not pointwise
smoothness or singular-fibre control.

## 5. Refined remaining theorem

The projective/configuration-space route now asks for:

1. restrict the centered point-count sheaf to the smooth open base
   `Delta!=0` and remove all geometrically constant/Wick constituents;
2. prove an `ell^2` family large sieve on
   `(I times Conf_5(I)) intersect {Delta!=0}` that saves `q^(1/10)` over
   termwise Deligne;
3. add back `B_sing` using the proved Frobenius estimate `(PID12)`.

Thus the smooth-family large sieve plus `(PID12)` implies
`(CSLS5)=(PCE5)`. The discriminant calculation closes the singular-fibre
gate but does not prove the smooth large sieve, K26 or slow Hypothesis S.

`verify_projective_incidence_discriminant.py` checks the signed-root norm,
sign invariance, homogeneity, Jacobian criterion and the distinct
counterexample `(PID9)` over finite fields.
