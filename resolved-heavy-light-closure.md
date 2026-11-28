# Resolved Heavy--Light Cycle Closure

## 1. Setting

Let a shared resolved label `q` determine injectively a physical endpoint
`x_q in [X,2X]` and its reflection `N-x_q in [Y,2Y]`. Let the physical edge
weight satisfy

`|w_q|<=W`.                                             `(1.1)`

The injectivity is the full-`P`-part factorization proved in
`resolved-rough-label-complete-contraction.md`. The label is routed between
trace edges by the copy isometry

`Delta e_q=e_q tensor e_q`.                            `(1.2)`

This note proves the quantitative heavy/light split that was previously
left qualitative for this resolved component.

## 2. Heavy support

Let `xi` be a unit vector in the label space and fix `0<tau<=1`. Define

`H_tau={q:|xi_q|^2>tau}`.                              `(2.1)`

Then `|H_tau|<=tau^(-1)`. The restricted Hardy synthesis estimate gives

`||sum_(q in H_tau)w_q a_(x_q) tensor a_(N-x_q)||
 <<W sqrt(min(1,1/(tau X))min(1,1/(tau Y)))`.           `(2.2)`

In the sparse range `tau X,tau Y>=1`, this is

`<<W/(tau sqrt(XY))`.                                  `(2.3)`

No distribution property of the labels is used.

## 3. Light copy contraction

Put `xi_L=1_(q notin H_tau)xi`. For every unit vector `eta`,

`||Delta^*(xi_L tensor eta)||_2^2
 =sum_q |xi_L(q)|^2|eta(q)|^2
 <=tau`.                                                `(3.1)`

Thus a light occurrence meeting any second occurrence of the same resolved
label contributes a contraction factor at most `sqrt(tau)`. Equality tensors
of higher degree only add norm-one copies before the same estimate is used.

After all other trace legs are conditioned as contractions, a branch that
contains this resolved edge and copy node is therefore bounded by

`C W[tau^(-1)(XY)^(-1/2)+tau^(1/2)]`.                  `(3.2)`

The first term is the heavy branch (2.3), and the second is the light branch
(3.1). This is an operator estimate, not a probability heuristic.

## 4. Optimized saving

Choose

`tau=(XY)^(-1/3)`.                                     `(4.1)`

When `X,Y` tend to infinity, the sparse-range conditions hold, and (3.2)
becomes

`<<W(XY)^(-1/6)`.                                      `(RHLC)`

For central endpoints `X,Y asymp N`, this is `W N^(-1/3)`. Both the pure
rough weight `W<=a_P^2(log N)^2` and the recombined endpoint bound
`W<=(log N)^2` are absorbed by this power saving.

Consequently every concentrated alternating cycle whose shared prime is a
resolved full-`P`-free endpoint label is closed uniformly: no qualitative
nonconcentration assumption and no prime-tuple estimate remain in that
branch.

## 5. Exact limitation

The proof requires an injective label-to-endpoint map. A stopped success
coefficient initially records only an extracted subproduct `a` of the
endpoint's full `P`-part, so the same endpoint can have several divisor
representations. `priority-mobius-collapse.md` now supplies the required
bounded frame: after pointwise Mobius cancellation, a priority state contains
zero or one additional prime label.

The remaining transfer problem is therefore narrower:

1. keep the mixed `R_P,D_P` model cancellation inside the new priority-state
   synthesis; or
2. extract a scalar/commutative RE connector from the zero-label state.

`(RHLC)` proves the resolved one-label branch. It does not prove the remaining
zero-label failure/mixed model cancellation.
