# Twisted Steinberg Ihara--Bass Reduction

## 1. Hermitian bipartite lift

Let `n=q+1`, `R=k^x\{-1}`, and `d=|R|=q-2`.  On two copies of
`P^1(k)`, put one labelled edge

`s_R --(r)--> (G_r s)_L`

for every `(r,s) in R x P^1(k)`.  Give the forward orientation the unit
weight `delta(r)` and the reverse orientation `bar(delta(r))`.  The
Hermitian adjacency matrix is

`A_delta=[[0,U_delta],[U_delta^*,0]]`,                  `(TSIB1)`

where `U_delta=sum_r delta(r)rho(G_r)`.  This is a `d`-regular bipartite
multigraph with a unitary rank-one local system.  Parallel edges are
retained; replacing the graph by a simple support graph would change the
operator.

Every projective permutation fixes the constant line, so `U_delta`
preserves both the constant line and its orthogonal complement.  On
`1^perp_L plus 1^perp_R`, the eigenvalues of `(TSIB1)` are

`+/- sigma_j(P U_delta P)`.                             `(TSIB2)`

Thus the desired Steinberg norm is exactly the largest absolute
nonconstant adjacency eigenvalue.

## 2. Weighted nonbacktracking operator

Let `B_delta` act on directed labelled edges.  If `e` may follow `f`, set

`(B_delta)_(e,f)=w(e)`

when `t(f)=o(e)` and `e!=bar(f)`, and set it to zero otherwise.  Since
`w(e)w(bar(e))=1`, the usual elimination proof of the Bass identity works
without positivity:

`det(I-uB_delta)`

` =(1-u^2)^(M-N) det(I-uA_delta+(d-1)u^2 I)`,          `(TSIB3)`

where `N=2(q+1)` and `M=(q+1)(q-2)` are the vertex and unoriented-edge
counts.  Formula `(TSIB3)` is valid for the labelled multigraph; no
injectivity assumption on `r -> G_r s` is used.

After deleting the constant two-dimensional adjacency block and the
topological `+/-1` factors, an adjacency eigenvalue `lambda` and its two
nonbacktracking roots satisfy

`mu^2-lambda mu+(q-3)=0`.                              `(TSIB4)`

## 3. The exact near-Ramanujan endpoint conversion

Because the reduced adjacency matrix is Hermitian, `(TSIB4)` gives the
equivalence

`||P U_delta P|| <= 2sqrt(q)`

if and only if every root belonging to the reduced Bass factor satisfies

`|mu| <= sqrt(q)+sqrt(3)`.                             `(TSIB-R)`

Indeed, at the endpoint

`mu_+=sqrt(q)+sqrt(3)`, `mu_-=sqrt(q)-sqrt(3)`,

and `mu_+mu_-=q-3`.  This is the precise nonbacktracking form of the
formerly proposed `(TPSR-R)` endpoint.

It is important not to replace `(TSIB-R)` by the stronger standard
Ramanujan circle `|mu|=sqrt(q-3)`, which would imply
`|lambda|<=2sqrt(q-3)`.  That stronger statement is false for this
family: for the untwisted operator over `F_41`,

`||P U_1 P|| = 12.669056... > 2sqrt(38)`,

while it remains below `2sqrt(41)`.  More importantly, the near-Ramanujan
bound `(TSIB-R)` itself fails at `q=113`, `delta=1`, by the exact integer
certificate in `twisted-bfw-ramanujan-counterexample.md`.  Formula
`(TSIB3)` remains valid and now explains the location of the offending
nonbacktracking root.

## 4. Consequence for the tensor route

The replica words in the contractive Strassen spectrum contain immediate
reversals `G_rG_r^(-1)`.  Passing from `A_delta` to `B_delta` removes
exactly these universal backtracking pairs before taking long traces.
This identifies the correct growing diagram family:

`Tr(B_delta^m)` = weighted closed nonbacktracking words of length `m`.

For any corrected adjacency bound `||PU_delta P||<=C sqrt(q)`, `(TSIB4)`
still gives its exact nonbacktracking-root equivalent.  Ihara--Bass thus
remains the right renormalization for growing moments, but the radius must
be derived from a true constant-loss theorem or from the complete shell
operator rather than imposed at the false endpoint.

## 5. Verification

`verify_twisted_steinberg_ihara_bass_reduction.py` constructs the labelled
weighted multigraph, checks `(TSIB3)` numerically for every multiplicative
twist over small prime fields, verifies the constant/Steinberg splitting
and the root conversion `(TSIB4)`, and records the `q=41` counterexample
to the stronger standard Ramanujan bound.
