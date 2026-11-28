# Local Tensor-to-Slow-S Interface Audit

## 1. Verdict

The new local tensor hypotheses are not equivalent to the surviving
Li--Liu slow spectral hypothesis.  The proved implication chain is

`(KJ-RLS) => (DTE4) => (TSF6) => (TIF6)`.             `(LSI1)`

There is also a weaker sufficient branch which avoids arbitrary entangled
three-tensors:

`(K26) => (TIF6)`,                                    `(LSI1b)`

where `(K26)` is the sharp short-interval Kloosterman
`ell^2 -> ell^6` restriction estimate.  This arrow is an exact Holder
reduction; `(K26)` is the previously defined `(KSR6)/(WSK6)` statement and
remains unproved.

A new rectangular sufficient chain sits immediately above this branch:

`(PRF5) => (OCF6) => (K26) => (TIF6)`.               `(LSI1c)`

Here `(OCF6)` bounds the connected sixth-moment tensor after a one-leg
against five-leg flattening.  It would follow from the row-correlation
estimate `(OFC5)`, which asks for one factor `H` of cancellation in five
short variables.  Independently, `(PRF5)` is the punctured short-box
restriction estimate obtained from the exact fivefold reciprocal-sum
Fourier normal form.  None of these statements is proved, and none removes
any of the global gates below.

At the balanced prime-field scale, `(TIF6)` also supplies the numerical
strength requested by the local constrained-Kloosterman estimate
`(LCG-A)`, provided a separate arithmetic bridge has first produced the
same common-parameter block.  No theorem in the package promotes this
single local block estimate to the full finite-window Li--Liu operator.

The old surviving assertion is global:

`||R_A T_N R_A||=o(S(N))`                             `(LSI2)`

under Dirichlet GRH and inside the audited finite window.  Its critical
compression contains

`Q_<N T_N Q_<N=-H_N^G`,                              `(LSI3)`

so it already implies an every-even-target weighted binary Goldbach
asymptotic.  The local hypotheses in `(LSI1)` concern one prime-field,
nonzero-twist, balanced six-variable block.  The two statements therefore
have different domains and quantifiers.

## 2. Exact normalization bridge

Let

`U_q(t,h)=K_q(th)/q`

and let `a_1,...,a_6` be coefficient vectors.  The signed common-parameter
form is

`T_lambda(a_1,...,a_6)`
` =sum_t e_q(lambda t)prod_(i=1)^6(U_qa_i)(t)`.       `(LSI4)`

For Ebadi's constrained family,

`Sigma_6(h)=q^(-1)sum_t e_q(lambda t)prod_iK_q(h_it)`,
`S_6(h)=q^(-5/2)Sigma_6(h)`.                          `(LSI5)`

Consequently the separated weighted sum satisfies the exact identity

`sum_h prod_i a_i(h_i)S_6(h)`
` =q^(5/2)T_lambda(a_1,...,a_6)`.                     `(LSI6)`

Polarization turns `(TIF6)` into

`|T_lambda(a_1,...,a_6)|`
` <<q^(-2+epsilon)prod_i||a_i||_2`.                   `(LSI7)`

Thus

`|sum_h prod_i a_i(h_i)S_6(h)|`
` <<q^(1/2+epsilon)prod_i||a_i||_2`.                  `(LSI8)`

On six balanced axes of length `H=q^(1/5+o(1))`, `(LCG-A)` asks for

`q^(-omega)H^3 prod_i||a_i||_2`
` =q^(3/5-omega+o(1))prod_i||a_i||_2`.                `(LSI9)`

Hence `(LSI8)` has the required local strength for every fixed
`omega<1/10`, after choosing `epsilon<1/10-omega`.  This calculation proves
only the analytic exponent comparison.  It does not construct the
common-parameter block from the original integer problem.

## 3. What each new hypothesis does

`(KJ-RLS)` is a positive row-correlation large-sieve estimate for the two
open opposite-intersection strata of the weighted Kneser four-cycle.

`(DTE4)` is the signed fourth-Schatten estimate on disjoint triples:

`Tr((E_far E_far^*)^2)<<q^(-8+epsilon)`.              `(LSI10)`

The already bounded intersecting-triple part and Schatten domination then
give `(TSF6)`, the full `3+3` flattening operator estimate.  Restricting the
flattening to symmetric rank-one Veronese vectors gives `(TIF6)`.  These
arrows are one-way.  No reverse implication has been proved.

In particular, `(KJ-RLS)` is not a reformulation of slow S.  It is a
sufficient local arithmetic theorem for one route to `(TIF6)`.

The alternative `(K26)` route tests only rank-one/Veronese cubic tensors.
If `||U_qP_I||_(2->6)<<q^(-1/3+epsilon)`, applying Holder to the six
transformed coefficient vectors gives `(LSI7)` directly.  It is therefore
strictly weaker in quantifiers than the principal-angle target `(DPA3)`,
which controls the whole distinct cubic-chaos subspace.  See
`kloosterman-l2-l6-restriction-route.md`.

The one--five theorem `(OCF6)` is sufficient for the full connected
six-linear injective norm and hence for `(K26)`.  Its matrix has dimensions
`H` by `H^5`; the random rectangular scale
`H^(5/2)q^(-5/2)` is exactly `q^-2` at `H=q^(1/5)`.  This condition is not
known to follow from the three--three fourth-Schatten route, and no reverse
arrow from `(K26)` is asserted.  See
`connected-sixfold-one-five-flattening.md`.  The exact factorization through
`sum_j xi_j^(-1)` supplies the additional one-way implication
`(PRF5)=>(OCF6)`; pairwise-colliding five-label columns are handled at the
target Frobenius scale.  See
`kloosterman-fivefold-reciprocal-sum-normal-form.md`.  Squaring `(PRF5)`
and expanding its row Gram gives the equivalent positive cumulant-kernel
form `(PCE5): ||A^*D_5A||<<H^5q^(-5+epsilon)`.  The full partition-Mobius
combination in `D_5` must be retained; see
`punctured-fivefold-cumulant-kernel.md`.

The full six-axis Fourier support has a complementary exact description.
Coordinate inversion sends the reciprocal hypersurface to the nonzero
zero-sum tensor, and its full extension is locally unitary-equivalent to a
GHZ tensor. The short local matrix obeys `M_IM_I^*=I-q^(-1)J`. Hence
ordinary Strassen/OpenAI Euclidean prices solve the routing geometry but
leave an exact `2log q` amplitude gap; the joint Wick mask is not a product
of local restrictions. In the original reciprocal coordinates the graph
phase is a degree-one cone with Hessian rank four. This identifies a
punctured conic decoupling plus radial connected large sieve as a possible
proof mechanism for `(PCE5)`, not as an additional proved arrow. See
`reciprocal-hypersurface-ghz-network.md`,
`openai-euclidean-reciprocal-ghz-price-audit.md` and
`analytic-transcendence-frontier-pce5-audit.md`.

Revision 24 of the arithmetic-geometry catalogue also gives a canonical
way to preserve the puncture: `j_!` from `Conf_5` packages all collision
strata into the full Mobius/Newton kernel. It does not add a new implication
arrow, because the short interval becomes a dense additive-Fourier family.
The missing coefficient-sensitive family estimate is denoted `(CSLS5)` and
is exactly the configuration-space formulation of `(PCE5)`; see
`arithmetic-geometry-configuration-space-pce5.md`.

The radial cone sum also has the exact projective-incidence form
`qN_x-n_5`, with fibres `sum y_i=0`, `sum x_i/y_i=0`. This is an equivalent
entrywise description of the same local tensor and introduces no new proved
arrow. Its missing family large sieve is still `(PCE5)`; see
`projective-reciprocal-cone-incidence.md`.

The degree-16 discriminant of this point-count family is not contained in
the collision locus, but its contribution is proved harmless. It has at
most `16H^5` points in the six-dimensional short box, and fixed-tuple
Deligne bounds each connected entry by `q^(-5/2+epsilon)`. Hence its
one--five submatrix has Frobenius norm at the exact `(PRF5)` scale. The open
local theorem can be restricted to the smooth complement; see
`projective-incidence-discriminant.md`.

A global finite-field cone restriction estimate does not add a proved
arrow. The prescribed five-dimensional box has density `q^-4`, so Holder
localization of a fixed `L^2->L^p` theorem loses `q^(8/p)` in squared
energy. The needed `(CSLS5)` estimate must be box-local and coefficient-
sensitive; see `finite-field-cone-restriction-localization-audit.md`.

## 4. Missing global gates

The following items are still required before this route can reach
`(LSI2)`.

1. **Arithmetic embedding.**  Prove `(SHIFT-HBK)`, or another exact
   identity, that produces `(LSI4)` from the actual Heath--Brown/Mobius or
   determinant block without the known partial-completion circularity.
2. **Main-term matching.**  Identify every invariant and lower-weight
   stratum with the direct/swapped local model before taking absolute
   values.
3. **Scale polytope.**  Cover the unbalanced dyadic blocks and endpoint
   regimes, not only six axes at `q^(1/5)`.
4. **Conductor assembly.**  Treat prime powers, composite even conductors,
   imprimitive characters and nonunit layers, or prove a lossless descent
   to the prime-field theorem.
5. **Finite-window operator assembly.**  Sum the conductor and scale blocks
   with their cross-interactions in operator norm and prove that the
   zero-label failure/mixed state, including `(LSI3)`, is controlled.
6. **Uniform limit.**  Retain the `o(S(N))` saving uniformly through the
   `O(log log N)` active blocks and the full quantified range of slow S.

These are mathematical obligations, not bookkeeping conventions.  The
prime-field tensor estimate can be true while one of these gates fails.

## 5. Non-equivalence certificate

There is no implication

`(TIF6) => slow S`                                    `(LSI11)`

without the six gates above.  Conversely, slow S need not imply `(TIF6)`:
slow S controls the specific integer coefficient system after global
centering, whereas `(TIF6)` is uniform over arbitrary interval `ell^2`
coefficient vectors in a finite field.  A global proof could use a
different cancellation mechanism and never establish that stronger local
uniform statement.

Thus the local hypotheses and slow S are neither known nor expected to be
logically equivalent.  The accurate conditional statement is

`(KJ-RLS) + (global gates 1--6) => slow S`,            `(LSI12)`

where even the final displayed implication is a proof program until the
six interfaces are written as exact theorems and verified.

The original full Hypothesis R is separate and is contradicted under the
assumed Dirichlet GRH.  Nothing in the local tensor route repairs R; the
only surviving Li--Liu target considered here is slow S.

## 6. Verification

`verify_local_tensor_to_slow_s_interface.py` checks the six-variable
normalization, the balanced exponent threshold `omega<1/10`, the direction
of the proved local implication graph and the absence of an ungated path
to slow S.  It does not prove any open arithmetic estimate or any global
assembly gate.
