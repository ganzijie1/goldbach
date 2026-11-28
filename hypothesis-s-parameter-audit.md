# Parameter Audit for Li--Liu Hypothesis S

## 1. S is a parameterized family

Li--Liu first fix a positive function `h(N)->infinity` satisfying eventually

`eta_N=h(N)^2 (log N)^3/[N S(N)]<=1/4`.

Their Hypothesis `S(N;h)` excludes zeros in `Re(q)>1-eta_N`.  The exact
zero--norm dictionary gives

`S(N;h) <=> ||T_N||
 <=S(N)/[2h(N)sqrt(1-eta_N)]`.                           `(1.1)`

Thus there is no single unparameterized assertion S.  Different admissible
growth rates of `h` impose genuinely different norm bounds.

## 2. Fast-h versions are already false

The audited full-R counterexample gives, for every fixed `D>0`, many `N` with

`sqrt(N)||T_N||>(log N)^D`.                              `(2.1)`

Fix `K>2` and take, for example,

`h_K(N)=sqrt(N)/(log N)^K`.

This tends to infinity and is admissible because

`eta_N=(log N)^(3-2K)/S(N)=o(1)`.

If `S(N;h_K)` held, (1.1) and `S(N)<<log log N` would give

`sqrt(N)||T_N||
 <<S(N)(log N)^K
 <<(log N)^K log log N`,                                 `(2.2)`

contradicting (2.1) after choosing `D>K+1`.  Hence the counterexample refutes
every such near-maximal polynomial `h_K` version of S, not only R.

This does not refute S for slowly growing `h`, such as an iterated logarithm,
because the lower bound in (2.1) still tends to zero after division by
`sqrt(N)`.

## 3. The surviving qualitative target

There exists some admissible `h(N)->infinity` for which (1.1) holds if and
only if

`||T_N||/S(N)->0`.                                      `(S_slow)`

For the forward implication use `sqrt(1-eta_N)>=sqrt(3/4)`.  For the reverse
implication, choose a sufficiently slow function tending to infinity and
bounded by both a small reciprocal square root of `||T_N||/S(N)` and the
admissibility ceiling.

Accordingly, `(S_slow)` is the precise remaining full-operator hypothesis
which has not been falsified.  It is enough for the relative weighted
Goldbach asymptotic after choosing a corresponding slow `h`.

## 4. Relation to the projected work

Compression gives the necessary condition

`||H_N^G||<=||T_N||=o(S(N))`.                            `(4.1)`

The previously studied projected critical bound

`||H_N^G||<=delta_N`

is much stronger than (4.1).  It is useful as a sufficient research target
and has favorable numerical evidence, but proving it would not by itself
prove `(S_slow)` for the full operator, because the difference channels, the
sum channels `n+m=kN` for `k>=2`, and cross-scale blocks remain.

## 5. Exact remaining task

To prove the surviving S statement one must establish

`||P_N-D_N-K_N||=o(S(N))`                               `(5.1)`

on the full Li--Liu Hardy strip.  Since `S(N)` is bounded below by a positive
absolute constant for even `N`, the stronger estimate `||T_N||=o(1)` would
suffice.  GRH alone currently gives only `O((log N)^2)` by bounding the three
components separately.

Any valid proof must retain their cancellation.  A scalar Goldbach theorem
controls one quadratic form; even the projected operator controls only one
physical block.  Neither is equal to the full norm in (5.1).
