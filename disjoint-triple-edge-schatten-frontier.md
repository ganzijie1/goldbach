# Signed Disjoint-Triple Edge Fourth-Schatten Frontier

## 1. Correct signed Kneser coordinates

Let `M_lambda=V_I^T D_lambda V_I`, `lambda!=0`, be the complex-symmetric
nonzero-twist flattening, and use the distinct-triple basis `d_S` indexed
by three-element subsets of the interval.  Put

`K_lambda(S,T)=<bar(d_S),M_lambda d_T>`.               `(DE1)`

The bilinear convention makes `K_lambda` complex symmetric.  The
fixed-tuple nonzero-twist estimate gives

`K_lambda=-6q^(-3)I+E_lambda`,

`max_(S,T)|E_lambda(S,T)|<<q^(-5/2)`.                 `(DE2)`

The diagonal model is already below target.  Split the residual entries
by

`E_lambda=E_near+E_far`,                              `(DE3)`

where `E_near(S,T)` is retained when `S intersect T` is nonempty and
`E_far(S,T)` when `S` and `T` are disjoint.  The support of `E_far` is the
Kneser graph `KG(H,3)`.

This signed definition is essential.  The earlier positive Gram residual
`Q-q^(-2)W_H` has zero additive twist and is not Ebadi's nonzero-constraint
family.  It remains a separate positive relaxation route with a stronger
earlier-stage target, but no direct implication between its `(DTS4)` bound
and the signed theorem below has been proved.

## 2. Every overlap edge is already small

For fixed `S`, the number of three-subsets meeting `S` is

`D_near=binom(H,3)-binom(H-3,3)=O(H^2)`.              `(DE4)`

The row and column Schur bound for a complex symmetric matrix gives

`||E_near||op<<H^2q^(-5/2)`.                          `(DE5)`

At `H=q^(1/5)`, this is `q^(-21/10)`.  Adding the diagonal model
`O(q^(-3))` does not change the conclusion.  Thus no signed edge with a
collision between its left and right triples belongs to the remaining
arithmetic theorem.

## 3. Smallest current signed target

It is sufficient to prove

**Signed disjoint-edge fourth-Schatten theorem `(DTE4)`.**

`Tr((E_far E_far^*)^2)<<q^(-8+epsilon)`               `(DTE4)`

uniformly for nonzero `lambda`, `H<=q^(1/5+o(1))`, and multiplicative
interval dilations.  Schatten domination and `(DE5)` then give

`(DTE4) => ||M_lambda||op<<q^(-2+epsilon)`
`       => (TSF6) => (TIF6)`.                         `(DE6)`

The fourth trace is the conjugated weighted cycle

`sum_(S_1,...,S_4) E(S_1,S_2) bar(E(S_3,S_2))`
`                      E(S_3,S_4) bar(E(S_1,S_4))`.   `(DE7)`

Every surviving edge contains six pairwise-distinct interval labels.

## 4. Exact `W_6` edge and the zero row

If `K_q` is the unnormalized Kloosterman sum, additive orthogonality gives

`sum_(t in F_q)psi(lambda t)prod_(i=1)^6K_q(th_i)`
` =q Sigma_6(h)`.                                     `(DE8)`

The defining matrix `M_lambda` includes `t=0`, exactly as the original
`(TIF6)` polynomial does.  A normalized ordered edge is therefore
`q^(-5)Sigma_6(h)`.  Since a distinct-triple basis vector is the normalized
sum of its six permutations, a symmetrized disjoint edge is exactly

`E_far(S,T)=6q^(-5)Sigma_6(S,T)`.                     `(DE9)`

This is up to the harmless convention for the sign of `lambda`.  If one
artificially deletes the zero row, then `K_q(0)=-1` gives the smaller
rank-one correction `-6q^(-6)`; it is absent from the full target.  Hence
the load-bearing edge is precisely the normalized trace of Ebadi's rank-44
sheaf `W_6`.

## 5. Verification and status

`verify_disjoint_triple_edge_schatten.py` checks the exact Kneser degree,
the overlap row count, the complex-symmetric near/far split, Schur and
Schatten bounds, the exponent ledger, and sampled signed finite-field
diagnostics.

It does not prove `(DTE4)`, `(TSF6)` or the surviving Li--Liu hypothesis.
