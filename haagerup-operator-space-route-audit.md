# Haagerup Operator-Space Route Audit

## 1. Why this norm is a natural candidate

The Haagerup tensor product aggregates a factorization by noncommutative row
and column square functions.  For a matrix written

`A=sum_k x_k y_k`,

with column vectors `x_k` and row vectors `y_k`, its defining estimate is

`||A||_op
 <=||sum_k x_k x_k^*||_op^(1/2)
   ||sum_k y_k^* y_k||_op^(1/2)`.                     `(H1)`

This looks suited to the Goldbach--Hankel decomposition into weighted Hardy
rank-one atoms: it groups atoms quadratically and avoids an entrywise `l1`
sum.

## 2. The column--row norm is exactly the target norm

Taking the infimum of the right side of `(H1)` over all factorizations is
the Haagerup norm on `C_n tensor_h R_m`.  It satisfies the complete
isometry

`C_n tensor_h R_m = M_(n,m)` with `||.||_h=||.||_op`. `(H2)`

The lower bound is `(H1)`.  For the reverse bound, take an SVD

`A=sum_j s_j u_j v_j^*`

and set `x_j=sqrt(s_j)u_j`, `y_j=sqrt(s_j)v_j^*`.  Both square-function
norms equal `sqrt(s_1)`, so their product is `s_1=||A||_op`.

Thus an optimized Haagerup estimate for the final two-leg Goldbach operator
is not a new sufficient condition: proving its smallness is exactly proving
the desired operator bound.

The opposite row--column orientation gives the trace-class side rather than
an intermediate cancellation norm.  It reproduces the same operator/trace
duality already present in the injective/projective tensor audit.

## 3. The canonical arithmetic factorization is sign-blind

For

`E=sum_t r_t u_t v_t^*`,

the natural Haagerup factorization is

`x_t=sqrt(|r_t|)u_t`,
`y_t=sgn(r_t)sqrt(|r_t|)v_t^*`.

Its upper bound is

`||sum_t |r_t|u_tu_t^*||^(1/2)
 ||sum_t |r_t|v_tv_t^*||^(1/2)`.                     `(H3)`

All signs and phases have disappeared.  This is the operator-space version
of the pointer-gauge theorem.  It can exploit endpoint-frame geometry, but
not cancellation between the arithmetic and model coefficients.

Optimizing over all noncanonical factorizations can recover that
cancellation, but by `(H2)` the optimum is precisely `||E||_op`.  There is
no separately estimable Haagerup quantity between `(H3)` and the original
target unless one proves new arithmetic structure for the optimizing
factorization.

## 4. Schur-multiplier orientation loses the dimension

Aleksandrov--Peller identify Haagerup products of `L^infinity` spaces with
Schur multipliers.  In finite dimensions, let

`M_a(X)=a circle X`.

Applying this map to the all-ones matrix `J_n` gives

`a=M_a(J_n)`,

so

`||a||_op<=n||M_a||_(cb)`.                            `(H4)`

The factor `n` is sharp: for `a=J_n`, `M_a` is the identity Schur map and
has completely bounded norm one, while `||J_n||_op=n`.  Hence a small Schur
multiplier norm does not imply the needed operator bound at the growing
Hardy-section dimension.

Weighting `J_n` by a Hardy Gram square root changes the displayed factor to
the norm of that witness.  Removing the large witness norm is exactly a
feature-frame or arithmetic covariance estimate, not a formal property of
the Haagerup product.

## 5. Relation to Strassen and OpenAI prices

The column--row Haagerup norm is multiplicative under Kronecker products and
contractive under completely contractive local maps.  On block direct sums,
however,

`||A direct_sum B||_h=max(||A||_h,||B||_h)`,          `(H5)`

not the additive law of a positive Strassen spectral point.  It is the
tropical injective boundary, already represented by the operator norm in the
order-two contractive spectrum.

OpenAI Euclidean placement can organize a network of completely contractive
factorizations, but it cannot change `(H2)`.  Before pointer contraction the
canonical square functions are phase-blind; after contraction the optimized
Haagerup norm is the Goldbach operator norm itself.

Extended Haagerup products on more parties can encode multilinear Schur
multipliers and cycle data.  If an orthogonal endpoint pointer remains, the
diagonal-unitary gauge still removes coefficient phases.  If the pointer is
first eliminated, the required completely bounded estimate is the existing
post-centered operator-valued target `(PCB-RE)/(HIN)`, not a consequence of
the tensor-norm axioms.

## 6. Verdict

Haagerup factorization is useful notation and may be the right language for
a future operator-valued arithmetic theorem.  It does not presently close
slow S:

1. the optimized column--row norm equals the desired operator norm;
2. the canonical prime-atom factorization discards all centered signs;
3. the Schur-multiplier realization loses a sharp growing dimension factor;
4. its block law is tropical rather than Strassen-additive.

The surviving use is conditional: prove a fixed-target completely bounded
factorization for the already centered, pointer-free Goldbach cycle tensor.
That is a sharper formulation of the missing arithmetic theorem, not a
formal deduction from operator-space geometry.

## 7. Primary sources

- A. Chavez-Dominguez, V. Dimant, D. Galicer, *Operator space tensor norms*,
  arXiv:2302.03696.
- A. B. Aleksandrov, V. V. Peller, *Haagerup tensor products and Schur
  multipliers*, arXiv:2410.22523.

## 8. Verification

`verify_haagerup_operator_space.py` checks the SVD equality in `(H2)`, the
square-function inequality for redundant factorizations, sign-blindness of
the canonical arithmetic factorization, sharp Schur dimension loss, block
max-additivity and Kronecker multiplicativity.
