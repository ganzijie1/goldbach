# Cauchy Sparse-Exception Capacity Audit

## 1. Exact logarithmic Green kernel

On the chordal Cauchy cycle of length `R`, remove the constant mode and
write

`E_C(x)=sum_(k=1)^(R-1) R^2/[2k(R-k)] |x_hat(k)|^2`, `(1.1)`

where the Fourier transform is unitary. Since

`R^2/[2k(R-k)]=R/2[1/k+1/(R-k)]`,                  `(1.2)`

Fourier inversion gives the exact physical-space kernel

`E_C(x)=sum_(u,v in Z/RZ)x_u conjugate(x_v) G_R(u-v)`, `(CG1)`

`G_R(d)=sum_(k=1)^(R-1) cos(2 pi k d/R)/k`.          `(CG2)`

Only the nonconstant part of `x` enters `(CG1)`. Thus the same formula
holds after replacing a sparse vector by `x-(sum x/R)1`. The kernel is the
finite-circle version of the logarithmic Green potential for a one-half
Laplacian. In particular,

`G_R(0)=H_(R-1)`,                                     `(CG3)`

and a single point mass of amplitude `A` has energy exactly

`E_C(A delta_0)=|A|^2 H_(R-1)`.                       `(CG4)`

This improves the spectral-gap envelope `R||x||_2^2` by a factor of order
`R/log R` for one isolated exceptional target.

The fractional-discrete-Laplacian interpretation is consistent with the
explicit kernels studied by Ciaurri--Roncal--Stinga--Torrea--Varona,
*Fractional discrete Laplacian versus discretized fractional Laplacian*,
https://arxiv.org/abs/1507.04986. Equations `(CG1)--(CG4)` here are finite
identities and do not rely on an asymptotic imported from that paper.

## 2. General sparse upper bound

If `x` is supported on at most `B` vertices, then `|G_R(d)|<=H_(R-1)` and

`E_C(x)<=H_(R-1)||x||_1^2`

`       <=B H_(R-1)||x||_2^2`.                       `(CG-SU)`

For `|x_u|<=A`, this is at most

`A^2 B^2 H_(R-1)`.                                   `(2.1)`

The estimate is much sharper than the global gap bound when `B<<R`, but it
is quadratic in the exceptional mass. Cardinality alone supplies no
orthogonality between the exceptional targets.

## 3. A coherent cluster nearly saturates the quadratic loss

Let

`x_u=A 1_(0<=u<B)`, `2<=B<=R/4`.                     `(3.1)`

Its nonzero Fourier modes are unchanged by centering, and

`|x_hat(k)|^2=|A|^2/R *
 |sin(pi kB/R)/sin(pi k/R)|^2`.                       `(3.2)`

For `1<=k<=K=floor(R/(4B))`, the sine inequalities give

`|x_hat(k)|^2>=4|A|^2B^2/(pi^2 R)`.                  `(3.3)`

Adding the conjugate modes `k` and `R-k` in `(1.1)` yields the rigorous
lower bound

`E_C(x)>=4|A|^2B^2/pi^2 * H_K`.                       `(CG-CL)`

Conversely, splitting `(3.2)` at `k asymp R/B` gives

`E_C(x)<<|A|^2B^2[1+log(R/B)]`.                       `(3.4)`

Hence a same-sign interval of exceptional targets has the sharp order

`E_C(x) asymp |A|^2B^2[1+log(R/B)]`.                 `(CG-CAP)`

The obstruction is not the cost of an isolated spike. It is logarithmic
capacity together with coherent low-frequency clustering.

## 4. Insert the GRH exceptional-set exponent

Pintz--Althofer prove under the zero-location bound `Re rho<=theta` that

`E(X)<<X^(g(theta)+epsilon)`,

`g(theta)=theta(5-4theta)/[2(2-theta)]`.              `(4.1)`

Under Dirichlet GRH this is `E(X)<<X^(1/2+epsilon)`.
Their `E(X)` counts even integers which are not sums of two primes; it does
not itself bound the model-centered Goldbach residual at the remaining
targets. Primary source:

https://arxiv.org/abs/2610.15559

Even grant the substantially stronger surrogate that every good target has
the required model estimate and every bad normalized residual has size at
most `A_X`. On a block of endpoint size `X` sampled at multiples of `N`,

`R asymp X/N`,

`B<=min(R,X^(1/2+epsilon))`.                          `(4.2)`

The exceptional-set theorem does not restrict the positions or phases of
these `B` entries. It is therefore compatible with `(3.1)` and with the
Cauchy source price

`sqrt(E_C)>=c A_X B sqrt(log(R/B))`                  `(4.3)`

when `B<=R/4`. At `X=N^j`, the cardinality information begins to be sparse
only for `j>2`:

`B/R <= N^(1-j/2+epsilon j)`.                         `(4.4)`

But `(4.3)` still grows like `N^(j/2+epsilon j)` before the harmless
logarithmic Hardy-feature factor is included. For `j<=2`, `(4.2)` permits
a positive proportion of all sampled rows to be exceptional. Thus the
improved one-spike price does not turn the known exceptional-set estimate
into `(C2H)` or `(LSA4)`.

## 5. The exact missing upgrade

An exceptional-set route would need more than a smaller exponent. One
usable statement is a capacity estimate for the actual centered residual:

`sum_b sqrt(D_C(K_b)) sqrt(E_C(r_bad,b))=o(S(N))`,    `(CEX)`

including the split-cell analogue and the anchored zero mode. Sufficient
ways to prove `(CEX)` include:

1. cancellation of the exceptional phases on every logarithmic frequency
   band;
2. a nonclustering/capacity theorem strong enough to replace the `B^2`
   term by a summable quantity;
3. direct control of the coherent shifted-arc statistic `(RU-PT)`.

The first and third are phase-sensitive fixed-modulus statements. The
second would be a new geometric theorem about the arithmetic exceptional
set, not a consequence of its cardinality.

## 6. Verdict

Fractional potential theory improves the earlier audit but does not close
slow S. It proves exactly where sparsity helps: one bad target costs only
`log R`. It also gives a sharp counterconfiguration showing why the known
GRH count is insufficient: `B` coherent neighboring targets cost
`B^2 log(R/B)`. The remaining arithmetic theorem must control logarithmic
capacity or parity phase, not merely the number of exceptions.

`verify_cauchy_sparse_exception_capacity.py` checks the Green-kernel
identity, the one-spike formula, the sparse upper bound, the coherent-cluster
lower bound, and the scale crossover at `X=N^2`.
