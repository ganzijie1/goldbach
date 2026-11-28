# Scaled Fixed-Weight Commutator Limit

## 1. Exact dilation

Put `x=Nu` on the lower half and define

`rhat_N(u)=N^3 r(Nu)`,

`shat_N(u)=rhat_N(1-u)`.

Since `alpha_N=1/log N` and `beta=1/8`, the two densities are exactly

`rhat_N(u)=exp(-2)u^(-3-2/log N)
             +N^(-1/4)u^(-13/4)`,                    `(SC1)`

`shat_N(u)=rhat_N(1-u)`.                              `(SC2)`

Thus `r(x)dx=N^(-2)rhat_N(u)du` and similarly for `s`. The unitary dilation

`f(x) -> N^(-1)f(Nu)`

from `L2(s)` to `L2(shat_N)` and from `L2(r)` to `L2(rhat_N)` turns `(VC1)`
into

`B_N equivalent 2pi T_N`,

`(T_N f)(u)=int_0^u [G_N(u)-G_N(v)]f(v)shat_N(v)dv`,  `(SC3)`

where

`G_N(u)=g(Nu)/N^2`.                                   `(SC4)`

There is no asymptotic error in `(SC1)--(SC4)`. In particular,

`||B_N||/S(N)=2pi||T_N[G_N/S(N)]||`.                  `(SC5)`

## 2. Moving endpoint removal

Choose

`eta_N=exp(-sqrt(log N))`, `M_N=N eta_N`.

The endpoint-block estimate `(3.2)` from
`projected-rg-endpoint-block-lemma.md` gives

`||E_(N,M_N)||<<eta_N log N=o(S(N))`,                 `(SC6)`

using the uniform positive lower bound for the even singular series. Hence
the full projected operator, and therefore its cross block, may be replaced
at `o(S(N))` cost by the split measure restricted to
`[M_N,N-M_N]`.

For this central measure the cumulative path is constant on `(0,M_N)`, so
the commutator kernel vanishes when both lower variables are below `eta_N`.
All occurrences of the singular output density may therefore be restricted
to `u>=eta_N`.

## 3. Uniform convergence to fixed weights

On `eta_N<=u<=1/2`,

`1<=u^(-2/log N)<=exp(2/sqrt(log N))=1+o(1)`,         `(SC7)`

and the ratio of the beta term in `(SC1)` to
`exp(-2)u^(-3)` is at most

`exp(2)N^(-1/4)eta_N^(-1/4)=o(1)`.                   `(SC8)`

Therefore, uniformly on the active output range,

`rhat_N(u)=(1+o(1))r_infty(u)`,

`r_infty(u)=exp(-2)u^(-3)`.                           `(SC9)`

The input range has `1-u>=1/2`, so uniformly on all `0<=u<=1/2`,

`shat_N(u)=(1+o(1))s_infty(u)`,

`s_infty(u)=exp(-2)(1-u)^(-3)`.                       `(SC10)`

Uniform equivalence of input and output norms now gives

`||T_N^central||=(1+o(1))||T_infty[G_N^central]||`,  `(SC11)`

where `T_infty` uses the fixed pair `(r_infty,s_infty)` on `(0,1/2)`.

## 4. Final fixed analytic target

Combining `(SC5)--(SC11)`, the cross channel `(VC-G)` is equivalent to

`||T_infty[G_N^central/S(N)]||=o(1)`.                 `(SC-G)`

The normalized Hardy form uses the fixed prefix mass

`S_infty(u)=int_0^u s_infty(v)dv`

`=exp(-2)/2[(1-u)^(-2)-1]`.                           `(SC12)`

Thus the analytic geometry no longer moves with `N`: `(SC-G)` is decay of
the normalized central Goldbach path in one fixed two-weight
Hardy-commutator norm. All unresolved `N`-dependence is in the arithmetic
symbol `G_N^central/S(N)`.

This does not prove `(SC-G)`. It rules out the possibility that a changing
Hardy weight, the beta regularizer, or the small endpoint layer is the
remaining obstruction.

## 5. Verification

`verify_scaled_fixed_weight_commutator.py` checks:

- the exact density dilation `(SC1)--(SC4)`;
- relative convergence `(SC7)--(SC10)` on the moving active range;
- the endpoint rate in `(SC6)`;
- equality of original and scaled discrete commutator singular norms;
- the closed fixed prefix mass `(SC12)`.
