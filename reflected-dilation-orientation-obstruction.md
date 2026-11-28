# Reflected Dilation Orientation Obstruction

## 1. The reciprocal-fiber rows rotate in the inverse direction

Keep the exact factorization from
`twisted-schur-principal-angle-spectrum.md`,

`M_(lambda,I)=q^(-2)L_I^T J_lambda L_I`,
`(J_lambda f)(s)=f(lambda-s)`.                         `(RDO1)`

Write `ell_s^I` for the `s`-th row of `L_I`.  With the negative unitary
Fourier convention, a direct expansion is

`ell_s^I(h)`
` =q^(-3/2)sum_(x_1+x_2+x_3=s; x_i!=0)`
`   e_q(-sum_i h_i/x_i)`.                             `(RDO2)`

For `s!=0`, substitute `x_i=s y_i`.  This gives the exact covariance

`ell_s^I(h_1,h_2,h_3)`
` =ell_1^(s^(-1)I)(s^(-1)h_1,s^(-1)h_2,s^(-1)h_3)`. `(RDO3)`

Thus the physical interval attached to the fiber label `s` is
`s^(-1)I`, not `sI`.  This inverse orientation is forced by the reciprocal
phase in `(RDO2)`.

## 2. The actual reflected projector overlap is additive and large

Let

`Pi_s=P_(s^(-1)I)^(tensor 3)`, `s!=0`,               `(RDO4)`

as a coordinate projector on `ell^2((F_q^*)^3)`.  For a fixed nonzero
twist `lambda`, the two fiber rows paired by `J_lambda` carry the
projectors `Pi_s` and `Pi_(lambda-s)`.  Since these projectors are diagonal,

`||q^(-1)sum_(s!=0,lambda)Pi_s Pi_(lambda-s)||`
` =q^(-1) max_(x in (F_q^*)^3)`
`   #{s: sx_j in I and (lambda-s)x_j in I for all j}.` `(RDO5)`

Already on the diagonal `x_1=x_2=x_3=x`, the count is

`#{s: sx in I, (lambda-s)x in I}`
` =#{(i,j) in I^2: i+j=lambda x}`.                    `(RDO6)`

The map is `i=sx`, `j=(lambda-s)x`.  Conversely it recovers
`s=i/x`, so `(RDO6)` is a bijection.  For an interval of length `H<q/2`,
the maximum nonzero additive representation count lies between `H-1` and
`H`; for the standard positive interval at the balanced scale it is `H`.
Consequently

`q^(-1)(H-1) <=`
` ||sum_s Pi_sPi_(lambda-s)/q|| <=q^(-1)H`.           `(RDO7)`

The reflected orbit therefore retains the same `H/q` exponent as the
ordinary shared-dilation fusion frame.  It does not gain the desired
factor `1/H`.

## 3. Why the tempting modular-hyperbola estimate has the wrong orientation

If one replaces `(RDO4)` by the oppositely oriented projectors

`tilde Pi_s=P_(sI)^(tensor 3)`,                       `(RDO8)`

then a one-coordinate overlap is counted by

`x in sI`, `x in (lambda-s)I`
` <=> lambda/x=i^(-1)+j^(-1)`, `i,j in I`.            `(RDO9)`

Putting `a=x/lambda`, this is exactly

`(i-a)(j-a)=a^2`.                                     `(RDO10)`

Cilleruelo--Garaev's modular-hyperbola concentration theorem therefore
gives `H^(o(1))` solutions uniformly when `H<q^(1/4)`.  In particular it
would give a `q^(-1)H^(o(1))` normalized overlap at `H=q^(1/5)`.

But `(RDO8)` is not the orbit in `(RDO3)`.  Reindexing `r=s^(-1)` and
`u=(lambda-s)^(-1)` restores the correct projectors and changes the
reflection law to

`r^(-1)+u^(-1)=lambda`.                               `(RDO11)`

With `x=ri=uj`, equation `(RDO11)` becomes `i+j=lambda x`, exactly the
large additive convolution in `(RDO6)`.  Hence inversion does not transfer
the modular-hyperbola saving to the actual reflected orbit.

The primary result used for the comparison is J. Cilleruelo and
M. Z. Garaev, *Concentration points on two and three dimensional modular
hyperbolas and applications*, Geom. Funct. Anal. 21 (2011), 892--904,
[arXiv:1007.1526](https://arxiv.org/abs/1007.1526).  Their theorem states,
in particular, that a nonzero modular hyperbola has `M^(o(1))` points in
two intervals of length `M<p^(1/4)`.

## 4. Projector overlap still cannot price the Gauss--Hankel kernel

There is a second, independent obstruction.  Formula `(RDO1)` expands as

`q^2 M_(lambda,I)=sum_s (ell_s^I)^T ell_(lambda-s)^I`. `(RDO12)`

After transporting every row to the fixed fiber `s=1`, the summands are
cross-compressions

`E_s^* A E_(lambda-s)`,                               `(RDO13)`

where `range(E_s)=ell^2((s^(-1)I)^3)` and `A` is the fixed dense
reciprocal-fiber/Gauss--Hankel kernel.  A bound for `Pi_sPi_(lambda-s)`
does not bound `(RDO13)`: even when two coordinate subspaces are disjoint,
a norm-one partial isometry can map one onto the other, giving

`Pi_sPi_t=0` but `||Pi_s A Pi_t||=1`.                 `(RDO14)`

Thus even the wrong-orientation `H^(o(1))` overlap would not, by itself,
prove `(TSF6)`.  One needs an entry-sensitive cancellation theorem for the
actual kernel.  In the current normal forms this is precisely `(RFI4)`, or
equivalently the generic connected part of `(NTS4)` after the degenerate
Weyl channels are removed.

## 5. Consequence for the proof search

The short modular-hyperbola theorem is valid and sharp enough at
`H=q^(1/5)`, but it prices the wrong Euclidean placement.  The correct
reflected placement has maximal overlap `H+O(1)`, and arbitrary kernel
cross-compressions are not controlled by support overlap anyway.

Therefore the proposed reflected-dilation shortcut does not improve
`(AKC_theta)`, `(RFI4)`, `(NTS4)` or `(TSF6)`.  The minimum surviving local
theorem remains the signed, dense Dirichlet-kernel four-cycle `(RFI4)`, not
an unweighted modular-hyperbola incidence count.

## 6. Verification boundary

`verify_reflected_dilation_orientation.py` checks over sampled prime
fields:

1. the exact row covariance `(RDO3)` as a phase-distribution identity;
2. the bijection `(RDO6)` and the projector norm formula `(RDO5)`;
3. the opposite-orientation reciprocal and hyperbola identities
   `(RDO9)--(RDO10)`;
4. the Mobius reindexing `(RDO11)`;
5. a disjoint-subspace partial-isometry witness for `(RDO14)`.

The verifier proves the finite algebra and the orientation obstruction.  It
does not prove `(RFI4)`, `(NTS4)`, `(TSF6)`, `(TIF6)` or slow Hypothesis S.
