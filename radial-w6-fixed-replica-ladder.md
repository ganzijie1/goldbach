# Radial `W_6` Fixed-Replica Ladder

## 1. Fixed replica orders already suffice for `(TSF6)`

For every integer `k>=2`, put

`F_k(I)=1/(q-1) sum_(lambda!=0)`
` Tr((M_(lambda,I)M_(lambda,I)^*)^k)`.                `(FRL1)`

Consider the fixed-order moment ladder

`(FRL): F_k(I)<<_(k,epsilon)q^(-4k+epsilon)`          `(FRL2)`

for every fixed `k>=2`, uniformly for `|I|<=q^(1/5+o(1))` and all
nonzero twists.  Then, for each `lambda`,

`||M_(lambda,I)||_op^(2k)`
` <=Tr((M_(lambda,I)M_(lambda,I)^*)^k)`
` <=(q-1)F_k(I)`.                                    `(FRL3)`

Hence

`||M_(lambda,I)||_op`
` <<_(k,epsilon)q^(-2+1/(2k)+epsilon/(2k))`.          `(FRL4)`

Given any `delta>0`, first choose a fixed `k>1/(2delta)` and then choose
the epsilon in `(FRL2)` sufficiently small.  This proves

`max_(lambda!=0)||M_(lambda,I)||_op<<_delta q^(-2+delta)`, `(FRL5)`

which is `(TSF6)`.  Thus the stronger growing-order condition `(RDSM)` is
not necessary for the usual `q^epsilon` formulation.  One may prove each
fixed order separately, with constants and geometric complexity depending
arbitrarily on `k`.

This is a sufficient route, not an equivalence.  `(TSF6)` alone does not
remove the trace-rank factor needed to recover `(FRL2)`.

## 2. The generic `2k`-ray monodromy is already known

Let `X_0,...,X_(2k-1)` be disjoint ordered triples and, with cyclic
indices, define the edge directions

`a_i=X_i union X_(i+1)`.                              `(FRL6)`

On the common-ray family `G_m,x times B_(6k)`, let

`F_i:(x,X_0,...,X_(2k-1)) mapsto (x a_i)^*W_6`.      `(FRL7)`

Every two distinct cycle edges have different supports and each has a
coordinate absent from the other.  The same private-coordinate inertia
argument used for four edges therefore rules out

`F_i isomorphic to F_j tensor L`,
`F_i isomorphic to F_j^vee tensor L`                  `(FRL8)`

for every rank-one lisse `L`.  Robust Goursat--Kolchin--Ribet gives the
global connected group

`G_geom^0(direct_sum_i F_i)=SL_44^(2k)`.              `(FRL9)`

On the geometric generic radial fibre, Ebadi's normality lemma makes the
connected group a normal subgroup of `(FRL9)`.  Every projection is
`SL_44` by his geometric-generic-ray theorem.  A connected normal subgroup
of a product of simple groups with all projections nontrivial is the full
product.  Consequently

`G_rad,eta^0=SL_44^(2k)`                              `(GP_(2k))`

for every fixed `k`.  This proves generic square-root cancellation in the
single radial variable at every fixed replica order.  It does not give a
uniform statement at every finite-field label specialization.

## 3. The exact high-replica exponent boundary

A generic `2k`-cycle has `6k` short labels.  Each top-weight edge supplies
`q^(-5/2)`, so the `2k` edges supply `q^(-5k)`.  Deligne on the one radial
variable supplies only one factor `q^(-1/2)`, independently of `k`.
At `H=q^(1/5)`, the generic contribution obtained from `(GP_(2k))` alone is

`H^(6k)q^(-5k)q^(-1/2)`
` =q^(-19k/5-1/2)`.                                  `(FRL10)`

The fixed-order target `(FRL2)` is `q^(-4k+epsilon)`.  Their exponent
difference is

`(-19k/5-1/2)-(-4k)=k/5-1/2`.                        `(FRL11)`

Thus:

- `k=2` has the reserve `q^(-1/10)` used by the fourth-average route;
- `k=3` already misses by `q^(1/10)`;
- every additional replica order adds another `q^(1/5)` deficit.

The reason is structural: a curve correlation can give at most one
square-root factor, while the number of short label triples grows with
`k`.

## 4. Pairings predict the correct codimension

On a locus where the `2k` ray sheaves pair into `k` standard/dual pairs,
there is no radial saving.  If the pairing locus has codimension `k` in
the `6k`-label base, its contribution is

`H^(6k-k)q^(-5k)=H^(5k)q^(-5k)=q^(-4k)`.             `(FRL12)`

This is exactly the fixed-order target.  The critical-value invariant

`J(a)=(sum_i a_i)^2-sum_i a_i^2`                     `(FRL13)`

supplies one necessary equation for each proposed pair.  At order four,
the two equations were proved independent on every matching component.
For general `k`, independence and the exclusion of non-pairing constant
components of codimension less than `k` remain to be proved.

Define the specialization condition

`(USS_k): codim Z_const^(2k)>=k`,                     `(FRL14)`

apart from explicitly classified pairing components, with bounded
complexity for each fixed `k`.  The earlier `(USS2)/(NPD1)` is precisely
the first member of this hierarchy.

## 5. The additional short-box theorem needed for `k>=3`

Even `(USS_k)` does not close the generic part once `k>=3`.  In addition
to radial square-root cancellation, the remaining `6k`-label interval sum
must save

`q^(-(k/5-1/2)+epsilon)`                              `(RSB_k)`

relative to the absolute label count.  Equivalently, the combined radial
and short-box saving must be `q^(-k/5+epsilon)`.

For each fixed `k`, the sufficient geometric-analytic ladder is therefore

`(GP_(2k))+(USS_k)+(RSB_k)=>(FRL_k)`.                 `(FRL15)`

Together for arbitrarily large fixed `k`, `(FRL15)` implies `(TSF6)` by
Section 1.  The generic product theorem proves `(GP_(2k))`.  The first
member `(USS2)/(NPD1)` is proved by the uniform-ray irreducibility module.
At `k=3`, the pairing, self-duality, tensor-decomposition and one-point
tame-cover modules prove `(PUSS3)+(NPD3)=>(USS3)`.  Thus the only remaining
third-order gate is `(RSB3)`.  For `k>=4`, both `(USS_k)` and `(RSB_k)`
remain open.

## 6. Why Strassen tensorization of the fourth average does not help

Let

`a_lambda=Tr((M_lambda M_lambda^*)^2)>=0`,
`X=direct_sum_(lambda!=0)M_lambda`.                   `(FRL16)`

For `n` tensor copies, restricting the independent twist labels to the
diagonal gives

`D_n=direct_sum_(lambda!=0)M_lambda^(tensor n)`       `(FRL17)`

as a local contraction of `X^(tensor n)`.  The Schatten-four prices are

`||D_n||_(S_4)^4=sum_lambda a_lambda^n`,
`||X^(tensor n)||_(S_4)^4=(sum_lambda a_lambda)^n`.   `(FRL18)`

Contractive/Strassen monotonicity therefore gives only

`sum_lambda a_lambda^n<=(sum_lambda a_lambda)^n`.     `(FRL19)`

Taking `n`-th roots recovers `max a_lambda<=sum a_lambda`, with no new
power of `q`.  From the fourth average `F_2<<q^(-8+epsilon)` this remains

`max_lambda||M_lambda||_op<<q^(-7/4+epsilon)`.        `(FRL20)`

The shared diagonal label has Strassen price `q`, not a negative price
that could cancel the maximum-over-twists loss.  New arithmetic moments,
not tensor powers of the known fourth moment, are required.

## 7. Verification boundary

`verify_radial_w6_fixed_replica.py` checks:

1. pairwise private coordinates for all cycle edges through replica order
   twelve;
2. the fixed-order quantifier conversion `(FRL3)--(FRL5)`;
3. the generic, target and pairing exponents `(FRL10)--(FRL12)`;
4. the diagonal tensorization identities `(FRL18)--(FRL20)` on exact
   rational samples.

The verifier does not prove the cited sheaf theorems, `(RSB3)`,
`(USS_k)/(RSB_k)` for `k>=4`, `(FRL_k)`, `(TSF6)`, `(TIF6)` or slow
Hypothesis S.
