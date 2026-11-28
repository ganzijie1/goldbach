# Projective/injective tensor norms and the multicopy spectral route

## 1. A genuinely scale-sensitive higher-order spectral point

Let `T` be an `r`-party tensor over finite-dimensional complex Hilbert
spaces. Its projective (tensor nuclear) norm is

`||T||_* = inf sum_a |c_a|`,

where the infimum is over decompositions

`T=sum_a c_a x_(1,a) tensor ... tensor x_(r,a)`

with every `x_(j,a)` a unit vector. For `r>1`, published tensor-norm
theorems give

`||T direct_sum U||_* = ||T||_*+||U||_*`,             `(PN1)`

`||T box_tensor U||_* = ||T||_* ||U||_*`.             `(PN2)`

Moreover, local Hilbert contractions decrease `||.||_*`, and

`||Delta_r(q)||_*=q`.                                 `(PN3)`

Thus the projective norm is a normalized, nonnegative, scale-sensitive
spectral point for the **contractive** tensor semiring. It is not covered by
the ordinary scalar-invariant quantum functionals, and it closes the logical
gap left by the order-two classification: genuine higher-order contractive
spectral points do exist.

Its dual is the injective tensor norm

`||T||_sigma=max_(||x_j||=1)|<T,x_1 tensor ... tensor x_r>|`. `(IN1)`

It is tensor multiplicative, contraction-monotone, and max-additive on block
direct sums. For a two-party tensor (a matrix), `||T||_sigma` is exactly the
operator norm and `||T||_*` is exactly the trace norm.

## 2. Why the nuclear point does not by itself prove slow S

Suppose a high-order tensor `T_N` is proposed as a lift of the Goldbach error
matrix `E_N`, and contractive local maps recover `E_N`. Then

`||E_N||_op <= ||E_N||_* <= ||T_N||_*`.                `(PN4)`

Consequently a nuclear-norm proof must establish the trace-norm-strength
bound `||T_N||_*=o(S(N))`. This is much stronger than the desired operator
bound. The gap is sharp: for the `n` by `n` identity,

`||I_n||_*=n`, while `||I_n||_op=1`.                   `(PN5)`

Tensor regularization does not reduce this loss because both norms are
multiplicative; the per-copy ratio remains `n`.

The natural higher-order labelings are no better. For the copied tensor

`D_r(a)=sum_s a_s e_s^(tensor r)`,

duality with the phase witness gives

`||D_r(a)||_*=sum_s |a_s|`.                            `(PN6)`

For the coefficient-orthogonal lift

`L(E)=sum_(i,j) E_(ij) e_i tensor e_j tensor e_(ij)`,

flattening duality and the displayed decomposition give

`||L(E)||_*=sum_(i,j)|E_(ij)|`.                        `(PN7)`

For the row-copy lift

`L_row(E)=sum_(i,j)E_(ij)e_i tensor e_j tensor e_i`,

the exact value is

`||L_row(E)||_*=sum_i ||E_(i,.)||_2`.                  `(PN8)`

All three values discard coherent cancellation. They are `l1` or mixed
`l2,1` prices, not a new route to the small fixed-target operator norm.

## 3. The useful dual candidate: a multicopy injective hierarchy

The injective norm is the correct tropical boundary. It is phase-sensitive
for genuine higher-order tensors and equals the desired matrix operator norm
at two parties. A 2026 quantum-information construction makes it accessible
through Euclidean norms of multicopy tensors.

For `k>=1`, group `T^(tensor k)` by party and let `Pi_(j,k)` be the
orthogonal projector onto the symmetric subspace of `H_j^(tensor k)`. Put

`F_k(T)=(tensor_(j=1)^r Pi_(j,k)) T^(tensor k)`.        `(MC1)`

Every product vector `x_1^(tensor k) tensor ... tensor x_r^(tensor k)` lies
in those symmetric subspaces. Cauchy--Schwarz therefore gives the rigorous
upper bound

`||T||_sigma^2 <= ||F_k(T)||_2^(2/k)`.                 `(MC2)`

If `d_j=dim H_j`, the Haar resolution of the symmetric projector also gives

`[prod_j binom(k+d_j-1,k)]^(-1/k) ||F_k(T)||_2^(2/k)
 <= ||T||_sigma^2`.                                   `(MC3)`

For fixed dimensions, the factor in `(MC3)` tends to one. Hence this is a
complete hierarchy. For dimensions growing with `N`, only the upper bound
`(MC2)` is automatically uniform; convergence cannot be invoked without
tracking the binomial factor.

## 4. Exact connection to replica diagrams

The symmetric projector has the permutation expansion

`Pi_(j,k)=(1/k!) sum_(tau in S_k) P_tau`.

Because it is an orthogonal projector,

`||F_k(T)||_2^2
 =(k!)^(-r) sum_(tau_1,...,tau_r in S_k)
   <T^(tensor k),(P_(tau_1) tensor ... tensor P_(tau_r))T^(tensor k)>`.
                                                               `(MC4)`

The summands in `(MC4)` are exactly the replica contractions audited in
`higher-order-replica-spectrum-audit.md`. Their individual complex phases
are not discarded; the full permutation average is nonnegative because it
is the squared norm of a projection.

This is the missing positive container for the signed higher-order diagrams.
It also explains the role of OpenAI's Euclidean geometry: Euclidean
projectors and `2`-norms turn a factorial family of phase-sensitive
contractions into one positive upper certificate.

## 5. Order two reduces to the known effective-rank barrier

Let a matrix `A` have squared singular values `lambda_1,...,lambda_n`. Direct
Schmidt expansion gives

`||F_k(A)||_2^2=h_k(lambda_1,...,lambda_n)`,            `(MC5)`

where `h_k` is the complete homogeneous symmetric polynomial. Therefore

`||A||_op^2 <= h_k(lambda)^(1/k)`.

For `A=I_n`, this is

`1 <= binom(n+k-1,k)^(1/k)`.                           `(MC6)`

When `k` is only `O(log log N)` and `n` is polynomial in `N`, `(MC6)` is far
from one. Thus the multicopy construction does not beat the existing
Schatten/effective-rank obstruction on the original two-party matrix. A
useful application must exploit a genuine higher-order arithmetic encoding,
not append a trivial tensor leg.

## 6. A precise sufficient condition

Let `E_N` denote the surviving centered Goldbach error operator. A viable
high-order route now has an exact target:

1. construct an `r`-party tensor `T_N` and contractive local maps whose
   output is `E_N`;
2. choose `k=k(N)` and prove

`||F_k(T_N)||_2^(1/k)=o(S(N))`;                        `(HIN)`

3. apply `(MC2)` and contraction monotonicity to obtain

`||E_N||_op <= ||T_N||_sigma
              <= ||F_k(T_N)||_2^(1/k)=o(S(N))`.

Expanding `(HIN)` by `(MC4)` turns it into a phase-sensitive, averaged
replica estimate. Unlike a positive termwise Schatten bound, cancellation
between permutation diagrams is allowed before the final Euclidean norm is
taken. This is strictly more faithful to the Goldbach square phase.

The unproved arithmetic step is still substantial: one must show that the
separately symmetrized multiple copies of the centered addition/reflection
tensor have small Hilbert norm. Neither GRH nor the current OpenAI manuscript
supplies that estimate. The earlier condition `(RRP)` is a sufficient
termwise way to prove `(HIN)`, but `(HIN)` is weaker because it permits
cancellation in the full permutation average.

## 7. Verdict

The high-order norm route is not empty, but its two halves have different
statuses.

- The projective/nuclear norm is an exact new contractive spectral point;
  on natural arithmetic lifts it degenerates to `l1`, `l2,1`, or trace-norm
  control and is too strong.
- The injective norm is the correct operator-norm boundary. The multicopy
  symmetric hierarchy supplies a positive, phase-sensitive Euclidean
  certificate and connects exactly to replica diagrams.
- At two parties the hierarchy reproduces the already known effective-rank
  loss. The only genuine opening is a nontrivial high-order encoding proving
  `(HIN)`.

This narrows the next research question to a concrete one: can the centered
Goldbach addition/reflection network be encoded so that separate-party
symmetrization produces an arithmetic cancellation in `(MC4)` that is absent
from every matrix flattening moment?

## 8. Primary sources

- R. Cochrane, *Nuclear Norm Under Tensor Kronecker Products*, arXiv:2001.07202.
- S. Friedland and L.-H. Lim, *Nuclear Norm of Higher-Order Tensors*,
  arXiv:1410.6072.
- L. T. Weinbrenner, A. Rico, K. Goodenough, X.-D. Yu and O. Guehne,
  *Complete Hierarchies for the Geometric Measure of Entanglement*,
  arXiv:2601.23243.
- M. Christandl, P. Vrana and J. Zuiddam, *Universal points in the
  asymptotic spectrum of tensors*, arXiv:1709.07851.

