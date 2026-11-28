# Discrepancy, Grothendieck, Communication, and Information Audit

## 1. Weighted fixed-total matrix

Let `I` be a finite index set, let `jmath:I->I` be an involutive
permutation, and let `w=(w_i)_(i in I)` be real weights.  The scalar
fixed-total channel is the weighted matching matrix

`A_w(i,j)=w_i 1_(j=jmath(i))`.                          `(1.1)`

For Goldbach, `jmath(i)=N-i` and `w_i` is the centered prime-pair weight
after the chosen scalar Hardy test.  Formula (1.1) isolates the combinatorial
part before the Hardy feature synthesis.

Put

`P(w)=sum_(w_i>0)w_i`, `M(w)=sum_(w_i<0)(-w_i)`.

## 2. Exact discrepancy and factorization norms

**Theorem 2.1.** The weighted matching satisfies

`gamma_2(A_w)=herdisc(A_w)=max_i|w_i|`,                 `(2.1)`

`||A_w||_cut=max(P(w),M(w))`,                          `(2.2)`

`||A_w||_(infinity->1)=SDP_G(A_w)=P(w)+M(w)`.          `(2.3)`

Here `SDP_G` is the Grothendieck vector relaxation

`sup_(||u_i||,||v_j||<=1)|sum_(i,j)A_w(i,j)<u_i,v_j>|`.

**Proof of (2.1).** Every factorization `A_w=BC` gives
`|A_w(i,j)|<=||row_i(B)||_2||col_j(C)||_2`, so
`gamma_2(A_w)>=max_i|w_i|`.  Conversely use one orthogonal middle vector
per matching edge and split `w_i` into two square roots.  Both maximum
factor norms are `sqrt(max_i|w_i|)`.  For discrepancy, every row has one
nonzero entry, so every column coloring has row discrepancy `|w_i|`; the
largest entry is both the lower and upper bound, and remains available in a
one-column restriction. `□`

**Proof of (2.2).** A rectangle `S times T` selects the arbitrary subset
`{i in S:jmath(i) in T}` of matching edges.  Conversely every edge subset
is selected by taking `S` to be that subset and `T=jmath(S)`.  The largest
absolute subset sum is `max(P(w),M(w))`. `□`

**Proof of (2.3).** Triangle inequality gives the upper bound
`sum_i|w_i|`.  It is attained for signs by choosing the row sign to equal
`sign(w_i)` and the matching column sign to be one.  The same one-dimensional
vectors attain the Grothendieck SDP upper bound. `□`

If the scalar channel is exactly centered, `sum_iw_i=0`, then

`||A_w||_cut=(1/2)sum_i|w_i|`.                          `(2.4)`

Thus cut discrepancy and its Grothendieck relaxation explicitly discard the
global centered cancellation and recover half or all of the total variation.
They cannot prove a small fixed-target total from centering alone.

The `gamma_2` conclusion is different but equally limiting.  It certifies
that the matching incidence pattern is geometrically simple; it says nothing
about cancellation among its `|I|` coherent edges.  After Hardy synthesis
`H=V A_w V^*`, the ideal property yields only

`gamma_2(H)<=||V||_(2->infinity) gamma_2(A_w)
                 ||V^*||_(1->2)`                       `(2.5)`

in a compatible finite discretization.  This is a maximum-entry/frame bound,
not the signed covariance estimate `(PSC)/(FFM)`.

## 3. Communication complexity gives the same separation

For the unweighted reversal matrix `J_d`,

`gamma_2(J_d)=||J_d||_op=1`, but

`1^T J_d 1=d`.                                         `(3.1)`

The relation `j=jmath(i)` has a short description and its communication
matrix is only a relabeled equality matrix.  Low factorization norm or low
protocol complexity expresses that Bob can identify the unique matching
partner.  It does not make the coherent sum over all valid pairs small.

Approximate factorization norms are therefore pointed in the wrong
direction for this problem: they quantify how economically the support/sign
matrix can be represented, while the arithmetic task is cancellation of
weights on a support that is already a trivial matching.

## 4. Maximal correlation and spectral independence

Let `X` have any probability law `p_i>0` on `I`, and set

`Y=jmath(X)` deterministically.                                 `(4.1)`

The conditional expectation operator

`K:L2_0(Y)->L2_0(X)`, `(Kg)(i)=g(jmath(i))`,             `(4.2)`

is unitary after transporting the marginal measure.  Hence the
Hirschfeld--Gebelein--Renyi maximal correlation is exactly

`rho_max(X,Y)=1`                                       `(4.3)`

whenever the law is nondegenerate.  Every strong data-processing contraction
coefficient that dominates squared maximal correlation is consequently one.
The two-site total-variation influence matrix is

`[[0,1],[1,0]]`,                                       `(4.4)`

whose spectral radius is one.  Tensoring independent copies does not reduce
that radius.

Spectral independence is powerful when all conditioned influence matrices
have a useful uniform bound relative to a large number of still-free sites.
The fixed-total constraint is the opposite extreme: conditioning one
endpoint determines the other exactly.  In addition, the centered Goldbach
measure is signed and is not a Gibbs probability measure.  Passing to its
positive prime-pair part would require normalizing by the very representation
mass whose asymptotic is sought.

Thus neither maximal-correlation contraction nor spectral independence can
be invoked before the Goldbach estimate.  The required decay would have to
enter as a new approximate-independence theorem for prime endpoints, which
is another form of `(PSC)`.

## 5. Consequence and remaining possible use

These theories still have a legitimate downstream role.

1. `gamma_2` can control geometric amplification after a signed arithmetic
   connector has been isolated.
2. Grothendieck rounding can turn a proved uniform vector-state bound into
   rectangle tests up to an absolute constant.
3. Communication factorization can compress the bookkeeping of target and
   residue labels.
4. Spectral-independence machinery can propagate a contraction if an
   arithmetic conditional-influence bound below one is first established.

None supplies the initial contraction.  On the exact matching core, their
sharp values are respectively maximum entry, total variation, low support
complexity, and deterministic dependence.

## 6. Primary references and verification

- Matousek--Nikolov--Talwar, *Factorization Norms and Hereditary
  Discrepancy*: https://arxiv.org/abs/1408.1376
- Alon--Naor, *Approximating the Cut-Norm via Grothendieck's Inequality*:
  https://web.math.princeton.edu/~naor/homepage%20files/cutnorm.pdf
- Linial--Shraibman, *Lower Bounds in Communication Complexity Based on
  Factorization Norms*:
  https://www2.mta.ac.il/~adish/Pubs/Papers/ccfn.pdf
- Anari--Liu--Oveis Gharan, *Spectral Independence in High-Dimensional
  Expanders and Applications to the Hardcore Model*:
  https://arxiv.org/abs/2001.00303

`verify_discrepancy_information_routes.py` exhaustively checks the cut,
sign, scalar-SDP and discrepancy formulas on small integer weighted
matchings, and checks the deterministic-coupling correlation and influence
spectra numerically for arbitrary positive laws.
