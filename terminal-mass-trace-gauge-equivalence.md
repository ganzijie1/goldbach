# Terminal Mass--Trace Gauge Equivalence

## 1. Normalized cumulative path

Let

`dnu_N(t)=sqrt(t(N-t))d sigma_N(t)`,

`F_N(x)=int_(0,x]dnu_N(t)`, `T_N=F_N(N-)`.

Normalize on `0<=u<=1` by

`tau_N=T_N/[N^2S(N)]`,

`f_N(u)=F_N(Nu)/[N^2S(N)]`,

`h_N(u)=f_N(u)-tau_N/2`.                              `(TG1)`

Reflection symmetry gives `h_N(1-u)=-h_N(u)` away from irrelevant atomic
endpoints.  On the lower half use the exact scaled input density

`s_N(u)=exp(-2)(1-u)^(-3-2/log N)
        +N^(-1/4)(1-u)^(-13/4)`.                     `(TG2)`

Put

`s0_N=int_0^(1/2)s_N(u)du`,

`c_N=s0_N^(-1)int_0^(1/2)h_N(u)s_N(u)du`,

`V_N=s0_N^(-1)int_0^(1/2)|h_N(u)-c_N|^2s_N(u)du`.    `(TG3)`

The densities are uniformly bounded above and below on the lower half and

`s0_N -> s0_infty=3exp(-2)/2`.                        `(TG4)`

## 2. The commutator kills every nonconstant representative

The skew-symmetrization identity `(VC4)--(VC6)` and exact dilation give

`pi s0_N sqrt(V_N) <= ||B_N||/S(N)`.                 `(TG5)`

Thus `(VC-G)` implies `V_N->0`.  This is the precise quotient-by-constants
statement: the cross-half commutator makes `h_N` asymptotically constant in
`L2(s_N)`, but does not by itself identify that constant.

Reflection gives the exact terminal-trace identity

`M_1(N/2)/S(N)=-int_0^(1/2)h_N(u)s_N(u)du`

`                 =-s0_N c_N`.                       `(TG6)`

## 3. Endpoint tightness fixes the gauge

For each fixed `0<epsilon<1/4`, the local Selberg upper bound and
`sqrt(t(N-t))<=N sqrt(2epsilon)` on `t<=2epsilon N` give

`|dnu_N|((0,2epsilon N])/[N^2S(N)]
 <= C epsilon^(3/2)+o_N(1)`.                         `(TG7)`

The continuous model satisfies the same estimate directly.  Let
`J_epsilon=[epsilon,2epsilon]` and
`q_(N,epsilon)=int_(J_epsilon)s_N`.  Its weighted mean obeys

`|mean_(J_epsilon)h_N-c_N|
 <=sqrt(s0_NV_N/q_(N,epsilon))`,                      `(TG8)`

while `(TG7)` gives

`|mean_(J_epsilon)h_N+tau_N/2|
 <=C epsilon^(3/2)+o_N(1)`.                          `(TG9)`

Since `q_(N,epsilon)>=c epsilon`,

`|c_N+tau_N/2|
 <=C sqrt(V_N/epsilon)+C epsilon^(3/2)+o_N(1)`.       `(TG10)`

First let `N->infinity` under `(VC-G)`, then let `epsilon->0`.  Therefore

`c_N=-tau_N/2+o(1)`.                                  `(TG11)`

Combining `(TG4)`, `(TG6)` and `(TG11)` proves

`M_1(N/2)/S(N)=(s0_N/2)tau_N+o(1)`.                  `(TG12)`

Consequently, conditional only on the already necessary nonconstant law
`(VC-G)`, the trace law `(TW-G)` is equivalent to

`tau_N=o(1)`.                                         `(TM0-G)`

Endpoint tightness is essential.  An abstract symmetric measure may place
a fixed mass arbitrarily near each endpoint; its cumulative path is
constant on almost all of the lower half, so the commutator tends to zero
while its terminal mass stays nonzero.  Estimate `(TG7)` excludes exactly
this escape for the Goldbach measure.

## 4. The simpler positive Goldbach weight

Since

`int_0^1 sqrt(u(1-u))du=pi/8`,

`(TM0-G)` is exactly

`1/N sum_(n<N,(n(N-n),N)=1)
 Lambda(n)Lambda(N-n)sqrt((n/N)(1-n/N))`

`=S(N)pi/8+o(S(N))`.                                  `(TG13)`

The weight is fixed, symmetric, continuous, positive in the interior and
zero only at the endpoints.  Hence `(TM0-G)`, like `(TW-G)`, already implies
balanced Goldbach representations for every sufficiently large admissible
even target.  The equivalence simplifies the scalar profile; it does not
make the missing arithmetic theorem follow from Dirichlet GRH.

Using only the endpoint anchor, the projected frontier may be written as

`(VC-G)+(TM0-G)`.                                     `(TG14)`

This is an intermediate one-anchor formulation.  The independent midpoint
anchor in `two-anchor-commutator-closure.md` forces `tau_N=o(1)` directly
from `(VC-G)`.  The reverse Campanato norm theorem further identifies
`(VC-G)` with `(FSM-G)`, so the final exact scalar frontier is `(FSM-G)` alone.

## 5. Verification

`verify_terminal_mass_trace_gauge.py` checks:

- the reflection/weighted-mean identity `(TG6)` on symmetric discrete paths;
- the variance determinant and commutator normalization behind `(TG5)`;
- the finite weighted anchoring inequality `(TG8)--(TG10)`;
- the limit constant `s0_infty=3exp(-2)/2` and `pi/8` beta integral;
- endpoint-spike stress families showing why `(TG7)` is necessary.
