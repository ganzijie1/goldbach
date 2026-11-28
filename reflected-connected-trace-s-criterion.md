# A Reflected Connected-Trace Criterion for Slow S

## 1. Why logarithmic cancellation can suffice

The projected-R target needs a square-root-conductor saving.  The surviving
slow Hypothesis S is much weaker:

`||T_N||=o(S(N))`.

By `positive-tail-localization.md`, it is enough to work below

`X0=N^(A log log N)`, `A>4`.

The `N`-adic partition in `slow-s-finite-window-frontier.md` has only

`J_N=O_A(log log N)`

blocks.  Consequently any fixed power-of-logarithm saving on every block is
more than enough after summing the block rows.  The square-root threshold
recorded for projected R must not be imposed on this weaker target.

## 2. Block operators and connected trace prices

Let

`B_jk=Q_j T_N Q_k`

for the finite-window projections.  For `m>=1`, define

`tau_jk(m)=Tr[(B_jk B_jk^*)^m]^(1/(2m))`.               `(2.1)`

This is the contractive Schatten `2m` price of the rectangular block, and

`||B_jk||=inf_m tau_jk(m)`.                              `(2.2)`

The trace in (2.1) is a closed alternating network of `2m` centered residual
kernels.  The `D_N+K_N` model must be subtracted before absolute values are
taken; otherwise it is not a connected trace.

## 3. Sufficient reflected connected-trace theorem

The following quantitative statement would prove slow S.

There exist constants `c>0`, `C>=0`, and integers `m_N>=1` such that

`m_N<=(log log N)^C`                                    `(3.1)`

and, uniformly for all finite-window blocks,

`tau_jk(m_N)
 <=S(N)(log N)^(-c)(1+m_N)^C`.                          `(RCTS)`

Indeed, (2.2) and `(RCTS)` give

`||B_jk||/S(N)
 <=(log N)^(-c)(1+log log N)^(C^2)`.                    `(3.2)`

There are `O(log log N)` terms in each block row, so

`max_j sum_k ||B_jk||=o(S(N))`.                         `(3.3)`

The operator-valued Schur test proves the finite-window statement `(FWS)`,
and the tail localization then proves

`||T_N||=o(S(N))`.

Thus `(RCTS)` is a complete sufficient theorem for the surviving original
Hypothesis S.  It asks only for a power-log saving with polylogarithmic trace
complexity, not a square-root saving.

## 4. Tensor-network interpretation

Place the input and output legs of every block at unit distance.  The
Crofton--Schatten energy satisfies

`H_(2m)(B_jk)/(2m)=log tau_jk(m)`.                       `(4.1)`

Hence `(RCTS)` is equivalent to the Euclidean-energy estimate

`H_(2m_N)(B_jk)/(2m_N)
 <=log S(N)-c log log N+C log(1+m_N)`.                   `(4.2)`

The high trace expands into a network with repeated labels for:

- the `2m` cyclic Hardy variables;
- odd characters or residue classes modulo `N`;
- local prime-supply bits;
- the reflected partners `n` and `N-n`;
- diagonal/model contractions from `D_N+K_N`.

OpenAI's Euclidean mean-width rule prices the routing of these shared labels.
The Crofton--Schatten extension retains their amplitudes.  What remains to be
proved is that, after connected centering, the sum of local node energies and
the entropy of the surviving network patterns contains the negative term
`-c log log N` in (4.2).

## 5. Proven small-prime part

For a prime supply with product `Q` acting on an interval of length `L`, the
connected CRT tensor in `crt-connected-residue-tensor.md` satisfies

`||Delta^ref||_2<=Q/(2L)`.                              `(5.1)`

If `Q<=L^(1-epsilon)`, every contractive output of this tensor has norm at
most `L^(-epsilon)/2`.  Its Crofton--Schatten energy therefore has a negative
term of order `-epsilon log L`, much stronger than (4.2).  This verifies the
local-residue component of `(RCTS)` below the period threshold.

The positive tensor product cannot replace the connected tensor: after
whitening its norm grows at least like `log z`, as proved in
`crt-contractive-spectrum-audit.md`.

## 6. Exact large-prime theorem still missing

Past `Q approximately L`, total-variation comparison with the CRT product
stops saving.  A completion of `(RCTS)` needs a reflected large-prime trace
theorem with the following features:

1. work directly with the involution `n -> N-n`, so no edge of geometric
   length `N` appears;
2. retain the grouped outer divisor variables from `Lambda=-mu*log` instead
   of applying Chowla term by term;
3. keep the `D_N+K_N` subtraction inside every closed trace;
4. give a power-log saving uniformly in the `O(log log N)` Hardy blocks and
   in `m<=(log log N)^C`;
5. allow arbitrary even `N`, rather than fixing the affine constant before
   the cutoff tends to infinity.

OpenAI's ordinary two-point correlation proof contains several compatible
ingredients: residue comparison, centered prime coordinates, a forest code
independent of numerical coefficients, and high-trace estimates uniform in
padding data.  Its common-dilation step, however, uses
`qd|n,n+hqd`; for `(n,N-n)`, divisibility of the first endpoint does not imply
divisibility of the second.  A reflected proof must rebuild the graph with
two divisor families and `dm+e ell=N`, as audited in
`openai-reflected-trace-audit.md`.  No published theorem currently supplies
items 1--5 together.

## 7. Relation to the Ratios--Chowla target

The grouped congruence expansion `(UAMA)` in
`ratios-chowla-expansion.md` demands square-root-scale control because it was
designed to reach the much sharper operator-valued Ratios/R target.
For slow S, the appropriate weakened assembly target is precisely `(RCTS)`:
keep the same grouped Mobius variables and negative congruence channel, but
bound their connected high traces with any fixed logarithmic saving.

This is a materially weaker and more plausible use of the OpenAI machinery.
It is still a new theorem, not a consequence of the published fixed-affine
Chowla result.

## 8. Uniform rectangular large-prime connector

The Popoviciu--Vaaler--DFI theorem in
`mobius-kloosterman-balanced-block.md` supplies the first genuinely
large-prime operator estimate. If `mathcal E_(n,X)` is the centered
two-divisor solution-count matrix on `a,b asymp X`, `n asymp X^2`, then

`||X^(-1) mathcal E_(n,X)||
 <<_epsilon X^(-1/66+epsilon)`.                          `(8.1)`

The rectangular DFI and multiplicative-large-sieve extensions strengthen
this to

`||(AB)^(-1/2)mathcal E_(n;A,B)||
 <<_epsilon A^(-1/96+epsilon)`                          `(8.2)`

for every `A<=B` whenever `2(A+B)<=n<<AB`. Since this is an
arbitrary-coefficient `l2` estimate, it may be inserted as a contractive edge
inside a closed trace before absolute values are taken. One such marked edge
at the subpower scale gives much more negative Crofton--Schatten energy than
`(RCTS)` needs.

This changes the remaining combinatorial target: classify the bipartite
incidence patterns in each connected trace and show that every pattern either
contains the full connector governed by (8.2), lies below the CRT period,
is an explicit no-solution/model term, or has sufficient nonzero witness
rank. The unproved point is uniform connector extraction while retaining the
cofactor restrictions and exact `D_N+K_N` subtraction; aspect ratio and the
unrestricted large-divisor matrix are no longer gaps.

The truncated connector lemma further shows that fixed rectangular cofactor
boxes and dyadic Hardy endpoint cutoffs preserve (8.2): target shifts only
add one-variable phases, and the moving feasibility boundary costs a
logarithmic triangular-truncation factor. The extraction gap is therefore
confined to genuinely coupled cross-edge constraints and stopping/model
weights.

The exact norm bookkeeping for this extraction is proved in
`balanced-connector-extraction-criterion.md`. In particular, a
polylogarithmic pattern mass is absorbed as soon as every good pattern has a
connector scale at least a sufficiently large fixed power of `log N`.

Banks--Shparlinski's ternary Mobius theorem supplies a second route for
patterns without a balanced connector. Under Dirichlet GRH, an active third
Mobius range of length `H` gives a relative `H^(-1/8+o(1))` gain up to the
aspect-ratio factor. The precise four-way activation/classification target is
recorded in `ternary-mobius-activation.md`. The same note proves that the
critical Goldbach--Hankel trace does not automatically activate a third
variable: its exact rank-one Gram decomposition leaves two independent
binary fixed-total equations. That block still requires a separate binary
estimate.
