# Weighted addition tensors: exact injective norm and a cancellation obstruction

## 1. General weighted addition tensor

On `G=Z/qZ`, let

`T_c=sum_(x,y in G)c_(x,y)e_x tensor e_y tensor e_(x+y)`. `(WA1)`

For a unit vector `z` on the target leg, define the cyclic Hankel matrix

`M_c(z)_(x,y)=c_(x,y) z_(x+y)`.                       `(WA2)`

Optimizing the first two product vectors after fixing `z` gives the exact
identity

`||T_c||_sigma=sup_(||z||_2=1)||M_c(z)||_op`.          `(WA3)`

If `c_(x,y)=a_x b_y`, then

`M_c(z)=D_a H_z D_b`, `H_z(x,y)=z_(x+y)`.              `(WA4)`

Thus the natural high-order norm is the supremum of a complete family of
weighted cyclic Hankel operators. It is not a norm of one fixed Goldbach
target.

## 2. Fixed-target slices and addressable spikes

Contracting the target leg against `e_t` gives

`S_t(x,y)=c_(x,y)1_(x+y=t)`.                           `(WA5)`

This is a weighted permutation matrix, so

`||S_t||_op=max_x |c_(x,t-x)|`.                        `(WA6)`

Consequently

`||T_c||_sigma>=max_(x,y)|c_(x,y)|`.                  `(WA7)`

Every individually addressable coefficient survives as a product-state
test. Sparse prime spikes therefore cannot be hidden by the injective norm.

Let `h=q^(-1/2)(1,...,1)`. The coherent fixed-total coefficient is

`C_t=sum_x c_(x,t-x)=q <T_c,h tensor h tensor e_t>`,   `(WA8)`

and hence

`|C_t|<=q||T_c||_sigma`.                               `(WA9)`

Small injective norm implies every target bound, but the converse is false
even when **all** target sums vanish.

## 3. Exact all-target cancellation counterexample

Assume `q` is even and set

`c_(x,y)=(-1)^x`.                                     `(WA10)`

For every `t`,

`C_t=sum_x(-1)^x=0`.                                  `(WA11)`

Nevertheless `(WA10)` is obtained from the unweighted addition tensor by a
diagonal unitary on the first leg. Since the unweighted addition tensor is
locally Fourier-equivalent to `sqrt(q)Delta_3(q)`,

`||T_c||_sigma=sqrt(q)`.                               `(WA12)`

Thus all fixed-target coherent sums can vanish perfectly while the global
high-order injective norm remains at its maximal natural scale.

This is not merely a first-level failure. Let

`F_k(T)=(tensor_j Pi_(j,k))T^(tensor k)`

be the multicopy symmetric projection. Each `Pi_(j,k)` commutes with
`U_j^(tensor k)` for local unitaries `U_j`, so

`||F_k(T_c)||_2=||F_k(A_G)||_2` for every `k`.          `(WA13)`

The entire complete hierarchy is blind to the target cancellation in
`(WA11)`.

## 4. Explicit multicopy value for the copy-equivalent tensor

For `A_G~=sqrt(q)Delta_3(q)`, group a `k`-tuple of copied labels by its
occupancy vector `(n_1,...,n_q)`, with `sum n_j=k`. Its permutation orbit has
size

`R(n)=k!/prod_j n_j!`.

Direct projection gives

`||F_k(A_G)||_2^2
 =q^k sum_(n_1+...+n_q=k) 1/R(n)
 =q^k/k! sum_(n_1+...+n_q=k) prod_j n_j!`.             `(WA14)`

In particular `||F_k(A_G)||_2^(1/k)>=sqrt(q)`, as required by the complete
hierarchy. Formula `(WA14)` is identical for the phase-modulated tensor
`(WA10)`, despite its zero fixed-target sums.

## 5. Consequence for the Goldbach route

The global weighted addition tensor asks for a uniform bilinear convolution
multiplier estimate `(WA3)`. It is strictly stronger than cancellation in a
named fixed-total coefficient and can remain large after every such
coefficient cancels.

Therefore a useful `(HIN)` tensor cannot keep the integer coefficients on
independently addressable orthogonal product basis states. It must first
compress them through overlapping analytic features. The actual
Goldbach--Hankel tensor does this with the nonorthogonal Hardy vectors
`a_t tensor a_(N-t)`.

That observation narrows, rather than solves, the problem. Once the
orthogonal addition labels are removed, the needed multicopy norm is exactly
a centered reflected-frame correlation. Its two-copy instance is `(Z4_N)`;
higher copies are the connected fixed-total diagrams in `(RRP)`. Proving
their smallness remains the arithmetic step.

## 6. Verdict

The weighted addition tensor has an exact and tractable injective norm
description, but it is the wrong strengthening for Goldbach:

- it dominates every coefficient spike;
- it takes a supremum over all target superpositions;
- perfect coherent cancellation at every target need not reduce it;
- multicopy symmetric projection preserves the obstruction exactly.

The remaining high-order route must operate after Hardy-feature compression
and coefficient-level centering, not on the raw addition incidence tensor.

