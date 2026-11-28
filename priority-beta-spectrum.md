# Priority Beta Spectrum of the Zero-Label Multiplier

## 1. Exact Beta representation

For a successful product `a`, put

`r=omega(a)`, `s=|R|`, `h=h_D(a)`.

The closed priority formulas contain the two denominators

`1/(r+s)=int_0^1 t^(r+s-1)dt`,                         `(1.1)`

`1/[(r+s)(r+s-1)]
 =int_0^1 t^(r+s-2)(1-t)dt`                            `(1.2)`

when `s>=1`. Consequently

`B_a(M_P)=h int_0^1 t^(r-1)t^s dt`,                   `(1.3)`

and

`C_a(M_P)=h log(a)int_0^1 t^(r-1)t^s dt`

` -h sum_(q in R)log(q)
    int_0^1 t^(r-1)t^(s-1)(1-t)dt`.                   `(1.4)`

These are exact identities, not asymptotic smoothing.

## 2. Tensorization over the supply

Since

`t^s=product_(q in P, q|M_P, q not|a)t`,               `(2.1)`

every fixed `t` is a multiplicative local mode. Thus the nonmultiplicative
priority denominator is a continuous mixture of rank-one prime-supply
tensors. This is the appropriate spectral coordinate for the zero-label
successful state.

In the independent divisibility model, the local bit at a supply prime `q`
is one with probability `1/q`. Hence

`E(t^s)=product_(q in P\A)[1-(1-t)/q]
 <=exp(-(1-t)V_A)`,                                    `(2.2)`

where

`V_A=sum_(q in P\A)1/q=V+O(r/Y)`.                     `(2.3)`

Since `r<=R_0` is fixed and `t^(r-1)<=1`, (1.3) gives

`E(B_a)<=h int_0^1 exp(-(1-t)V_A)dt
 <=R_0/V_A`.                                           `(2.4)`

The same calculation with (1.4) controls the logarithmic state after its
explicit `log N` multiplier is retained in the local edge normalization.

## 3. High-trace price

For `k` independent zero-label successful fibers, the product model gives

`E product_(i=1)^k B_(a_i)<=(R_0/V_A)^k`.              `(3.1)`

Because `V=log log N-log log log N+O(1)`, choosing trace order growing with
`log log N` turns (3.1) into a power-log price. In Crofton--Schatten energy,
each independent zero-label successful edge contributes

`-log V+O(1)=-log log log N+O(1)`.                     `(3.2)`

More explicitly, for any fixed `c>0`, take

`k=ceil(c log log N/log(V/R_0))`.                       `(3.3)`

Then `k=O(log log N/log log log N)`, within the allowed trace range, and

`(R_0/V)^k<=(log N)^(-c)`.                             `(3.4)`

Dependencies between fibers are not discarded. If they arise from shared
supply labels, they return to the equality-pattern/rank/CRT classification;
if no such dependency occurs, (3.1) is the exact product-model payment.

This closes the product-law contribution of the successful zero-label mode.
To prove the integer trace one still needs the already isolated connected
CRT/rank comparison for its dependent patterns. The point is that no new
arbitrary divisor coefficient remains.

## 4. Boundary not covered

Failure `a=1` is not represented by (1.3): it has no successful crossing and

`A_1(M)=-Lambda(M_0)`.

The pure failure--failure term therefore contains the centered rough
Goldbach kernel. It is the zero-label boundary at which the successful Beta
spectrum stops. Algebraically recombining it with all successful and mixed
states restores the original `Lambda` channel.

Hence the current frontier is not the successful priority denominator. It
is the connected arithmetic comparison for the pure failure/mixed rough
kernel with the continuous `D_N+K_N` model kept inside the same trace.
