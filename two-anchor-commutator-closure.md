# Two-Anchor Closure of the Terminal Channel

## 1. Why the deterministic two-channel split is not the last arithmetic split

For an arbitrary reflection-symmetric signed measure, the lower-half
Volterra commutator is unchanged by a constant shift of its symbol.  This is
why `(VC7)` has two deterministic channels, `(VC-G)` and `(TW-G)`.

The Goldbach discrepancy is not an arbitrary measure.  Its normalized
weighted variation cannot concentrate a fixed mass in a shrinking endpoint
or midpoint layer.  Those two tightness facts fix the missing constant.

Retain the notation `(TG1)--(TG3)`:

`tau_N=T_N/[N^2S(N)]`, `h_N=f_N-tau_N/2`,

`c_N=mean_(s_N)h_N`, `V_N=Var_(s_N)h_N`              `(TA1)`

on `I=(0,1/2)`.  Skew symmetrization gives

`pi s0_N sqrt(V_N)<=||B_N||/S(N)`.                   `(TA2)`

Hence `(VC-G)` implies `V_N->0`.

## 2. The endpoint anchor

For `J_0=[epsilon,2epsilon]`, put
`q_0=int_(J_0)s_N`.  The endpoint variation estimate `(TG7)` gives

`sup_(u in J_0)|f_N(u)|
 <=C epsilon^(3/2)+o_N(1)`.                           `(TA3)`

Weighted Cauchy--Schwarz therefore yields

`|c_N+tau_N/2|
 <=sqrt(s0_NV_N/q_0)+C epsilon^(3/2)+o_N(1)`.         `(TA4)`

Since `q_0>=c epsilon`, this anchor identifies the quotient constant as
`-tau_N/2`.

## 3. The midpoint anchor

Let `J_c=[1/2-2epsilon,1/2-epsilon]`. Reflection symmetry gives, for
`u in J_c`,

`|f_N(u)-tau_N/2|
 <=1/2 |dnu_N|((u,N-u))/[N^2S(N)]`.                  `(TA5)`

The same local binary Selberg upper bound, now on a central interval of
length at most `4epsilon N`, gives

`|dnu_N|((N/2-2epsilon N,N/2+2epsilon N))
 /[N^2S(N)] <=C epsilon+o_N(1)`.                     `(TA6)`

Thus `sup_(u in J_c)|h_N(u)|<=C epsilon+o_N(1)`.  If
`q_c=int_(J_c)s_N`, another weighted Cauchy--Schwarz estimate gives

`|c_N|
 <=sqrt(s0_NV_N/q_c)+C epsilon+o_N(1)`,              `(TA7)`

with `q_c>=c epsilon`.

## 4. Collapse to one operator channel

For each fixed `epsilon`, let `N->infinity` under `(VC-G)`.  Equations
`(TA4)` and `(TA7)` give

`limsup_N|tau_N|<=C(epsilon+epsilon^(3/2))`.           `(TA8)`

Letting `epsilon->0` proves

`tau_N->0`, `c_N->0`.                                 `(TA9)`

The exact trace formula `(TG6)` now gives `(TW-G)`.  Inserting it into the
two-channel norm equivalence `(VC7)` proves the arithmetic closure theorem

`||H_N^G||=o(S(N)) <=> ||B_N||=o(S(N))`.              `(TA10)`

The forward implication is compression.  The reverse implication uses only
reflection, the skew rank-two identity, and the two local Selberg tightness
bounds.  Thus the shortest exact projected frontier is the single
cross-half commutator law `(VC-G)`.

Combining with the reverse Campanato norm theorem gives the fully scalar
equivalence

`(FSM-G) <=> projected slow S`.                        `(TA11)`

In particular the terminal positive Goldbach law need not be assumed
separately: it is forced by the fixed-scale, fixed-mode family through commutator decay
and the two anchors.  This does not lower the arithmetic strength below
Goldbach.  The `m=1` sine profile on any fixed central annulus is itself a
positive fixed-target test after its model is restored.

## 5. Both anchors are necessary

Two abstract stress families explain the exact role of arithmetic tightness.

1. Put a fixed symmetric mass in shrinking endpoint layers.  The cumulative
   path is constant on almost all of the lower half, so its commutator tends
   to zero while `tau_N` stays nonzero.  Endpoint tightness fails.
2. Put a fixed atom at the midpoint.  Then `h_N=-tau_N/2` on the whole lower
   half and the commutator is exactly zero, while the trace is nonzero.
   Midpoint tightness fails.

The Goldbach weighted measure excludes both: the endpoint price is
`O(epsilon^(3/2))`, the central price is `O(epsilon)`, and the literal
midpoint atom is only `O((log N)^2/N)` after normalization.

## 6. Verification

`verify_two_anchor_commutator_closure.py` checks:

- both finite weighted anchor inequalities `(TA4)` and `(TA7)`;
- the resulting terminal-mass bound `(TA8)`;
- the trace/mean identity and variance determinant;
- endpoint-atom and midpoint-atom stress families, each defeating exactly
  one missing anchor;
- tight families at the `epsilon^(3/2)` and `epsilon` arithmetic scales.
