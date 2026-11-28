# Uniform Hardy Feature Frame Bound

## 1. Explicit Gram majorant

For `1<=s,t<N`, the Goldbach--Hankel feature Gram kernel is

`<a_s,a_t>=2pi sqrt(st) sum_(gamma in {alpha_N,beta})
 [(max(s,t)^(-2-2gamma)-N^(-2-2gamma))/(2+2gamma)]`.    `(1.1)`

Here `alpha_N=1/log N>0` and `beta=1/8`.  Since the bracket is nonnegative,

`0<=<a_s,a_t>
 <<sqrt(st) max(s,t)^(-2)`.                             `(1.2)`

The implied constant is absolute for all sufficiently large `N`.

## 2. Schur row sums

Fix `s`.  For `t>=s`, (1.2) gives

`sum_(t=s)^(N-1)<a_s,a_t>
 <<sqrt(s) sum_(t>=s)t^(-3/2)<<1`.                     `(2.1)`

For `t<=s`, it gives

`sum_(t=1)^s<a_s,a_t>
 <<s^(-3/2)sum_(t<=s)sqrt(t)<<1`.                      `(2.2)`

Thus

`sup_s sum_t |<a_s,a_t>|<<1`.                          `(2.3)`

Symmetry gives the same column bound.  Schur's test proves

`||G_N||_(l2({1,...,N-1})->l2)<<1`,                   `(HFF)`

uniformly in `N`, where `G_N=(<a_s,a_t>)`.

## 3. Bounded synthesis

Let

`A_N c=sum_(1<=n<N)c_n a_n`.                           `(3.1)`

Then `A_N^*A_N=G_N`, and hence

`||A_N||^2=||G_N||<<1`.                                `(3.2)`

The same bound holds for every coordinate restriction and every dyadic
endpoint block.  Off-diagonal dyadic blocks in fact have geometric decay,
but the uniform global bound (3.2) is enough for routing contractions.

## 4. Combination with rough factorization

Together with `rough-factorization-isometry.md`, (3.2) shows that neither

1. the unique outer decomposition `x=rq^k`, nor
2. the discrete Hardy feature synthesis

creates a dimension-dependent norm loss.  Any bounded centered physical
endpoint kernel can be inserted between those maps with only an absolute
factor.

This does not bound the Goldbach residual by taking the physical kernel in
absolute value.  The atomic reflected kernel is a weighted partial
permutation whose largest point weight can be large, and the continuous
local model lives in the same Hardy feature geometry.  Their subtraction
must remain inside the kernel estimate.  `(HFF)` proves the frame bridge; it
does not supply the missing arithmetic centering.
