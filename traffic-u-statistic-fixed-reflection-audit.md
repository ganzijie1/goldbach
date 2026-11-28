# Traffic probability and U-statistic decoupling at a fixed reflection

## 1. Why these theories look relevant

The surviving Goldbach term is a connected quadratic statistic with a fixed
matching `n <-> N-n`.  Two mature theories are designed for related objects:

1. traffic probability records graph-indexed matrix moments finer than free
   `*`-moments;
2. decoupling inequalities replace a canonical U-statistic by one built from
   independent copies.

Both are useful languages for the four-zero expansion.  This note determines
the exact additional input they would need in the fixed-target problem.

## 2. Weighted reflection is already the Goldbach statistic

Let `I` be a finite set of even size `d`, let `r:I->I` be a fixed-point-free
involution, and let `R e_i=e_(r(i))`.  For weights `w_i`, put

`A=D_w R`.

Then

`AA^*=D_(|w|^2)`,                                    `(TR1)`

so all singular-value moments are marginal:

`d^(-1)Tr[(AA^*)^k]=d^(-1)sum_i |w_i|^(2k)`.          `(TR2)`

But the non-starred reflection moment is

`A^2=D_(w_i w_(r(i)))`,

`d^(-1)Tr(A^2)=d^(-1)sum_i w_i w_(r(i))`.             `(TR3)`

For `r(i)=N-i` and prime weights, `(TR3)` is exactly the normalized
fixed-total binary correlation.  Traffic notation therefore represents the
target faithfully, but does not reduce it: the first reflection test graph
is the Goldbach sum itself.

More generally,

`d^(-1)Tr(A^(2k))=d^(-1)sum_i [w_i w_(r(i))]^k`.      `(TR4)`

Because every reflection orbit has size two, these moments never mix
different split pairs.  High traffic moments amplify the largest paired
product unless a separate centered arithmetic estimate is inserted.

## 3. Marginal law cannot determine the reflection traffic

Take `d=2m` and write the reflection pairs as `(1,2),(3,4),...`.  Let the
multiset of weights contain `m` copies of `+1` and `m` copies of `-1`.

- Pair equal signs. Then `d^(-1)Tr(A^2)=+1`.
- Pair opposite signs. Then `d^(-1)Tr(A^2)=-1`.

The two diagonal weight matrices have identical empirical distributions and
identical marginal `*`-moments of every order. Their fixed-reflection traffic
moments differ by two. Thus neither free probability nor any theorem using
only the individual traffic laws of `D_w` and `R` can determine `(TR3)`.
One needs their **joint** traffic law, whose two-cycle coefficient is already
the desired arithmetic correlation.

Male's traffic-independence theorem applies to independent random-matrix
families with permutation-invariance and a factorization hypothesis. Here
`D_w` is deterministic arithmetic data and `R` is the distinguished affine
reflection. Conjugating `R` by a uniform permutation changes the question.
It replaces the fixed-total partner by a random partner.

For a uniform random fixed-point-free matching `M`,

`E[d^(-1)sum_i w_i w_(M(i))]
 =[(sum_i w_i)^2-sum_i w_i^2]/[d(d-1)]`.              `(TR5)`

Formula `(TR5)` is a global sampling-without-replacement mean.  It contains
no information that the particular affine matching `i<->N-i` is typical.
A concentration theorem around `(TR5)` would still require randomness in the
chosen matching; asserting it for the fixed affine matching is a new
arithmetic discrepancy theorem.

## 4. Why classical U-statistic decoupling does not supply it

The de la Pena--Montgomery-Smith decoupling theorem starts with independent
random variables `X_1,...,X_d` and compares the tail of

`sum_(i!=j) f_(ij)(X_i,X_j)`

with the same kernel evaluated on independent copies.  Gine--Latala--Zinn
obtain sharper moment and exponential inequalities when the kernel is
canonical.  Neither hypothesis is present in `(TR3)`: the weights and the
affine matching are fixed, not sampled.

Artificial randomization changes the norm being estimated.  For deterministic
coefficients `c_i`, independent Rademacher signs satisfy

`E|sum_i epsilon_i c_i|^2=sum_i |c_i|^2`,             `(UD1)`

whereas the required coherent specialization is

`|sum_i c_i|^2`,                                      `(UD2)`

which can be `d` times larger than `(UD1)`.  Removing the random signs is
exactly the missing fixed-target phase estimate.

There is an exact character-family probability space in `(Z4_N)`: choosing
`chi,psi` uniformly makes them independent.  This does not create sampling
error, because the formula already averages over the complete character
family.  Hoeffding projection merely rewrites the squared difference between
the true covariance and its model.  Proving that the remaining canonical
kernel is small is the same connected four-zero theorem, not a consequence of
decoupling.

## 5. The valid conditional connector

Traffic theory suggests a precise sufficient input.  Let `A_N` be the
model-centered weighted reflection after Hardy compression.  If every
connected injective test graph `G` of at most `2m` edges containing a
reflection two-cycle obeys

`|tau_N^0(G)| <= exp(Cm log m)(log N)^(-kappa m)`,     `(TFC)`

uniformly for `m=O(log log N)`, then the usual partition relation between
traffic traces and injective traffic traces, followed by the existing
OpenAI diagram budget, gives `(RRP)` and hence slow S.

Condition `(TFC)` is not vacuous: it organizes exactly which connected
arithmetic graphs require savings and automatically separates tree-like CRT
leaves from cyclic zero-label leaves.  Its smallest nontrivial reflection
graph is `(TR3)`, however.  Therefore it is equivalent in arithmetic depth
to the fixed-modulus parity-twisted connected covariance already isolated as
`(PTZR)/(LC4)`.

## 6. Verdict

Traffic probability is a useful bookkeeping upgrade for the high-trace
network, and U-statistic decoupling explains what an independent-copy theorem
would buy.  Neither manufactures the missing independence:

- marginal spectral data loses the affine pairing by the `+1/-1` example;
- random conjugation replaces the fixed reflection by the global mean
  `(TR5)`;
- random-sign decoupling replaces coherent phase by the square sum `(UD1)`;
- the first joint reflection traffic coefficient is the Goldbach statistic
  itself.

The viable research target is consequently the arithmetic traffic
factorization `(TFC)`, beginning with its connected four-zero coefficient.
It can feed directly into the OpenAI Euclidean diagram machinery once proved,
but it is not implied by abstract traffic independence or classical
U-statistic decoupling.

## 7. Primary sources

- C. Male, *Traffic distributions and independence: permutation invariant
  random matrices and the three notions of independence*, arXiv:1111.4662.
- V. H. de la Pena and S. J. Montgomery-Smith, *Decoupling inequalities for
  the tail probabilities of multivariate U-statistics*, arXiv:math/9309211.
- E. Gine, R. Latala and J. Zinn, *Exponential and moment inequalities for
  U-statistics*, arXiv:math/0003228.
