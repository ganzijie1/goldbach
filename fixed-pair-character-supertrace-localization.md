# Fixed-Pair Character Supertrace and Polylogarithmic Zero Localization

## 1. The exact fixed-pair weight

Fix an annulus index `k>=0` and a sine index `m>=1`. Put

`w_(k,m)(u)=1_(J_k)(u) sin(pi m x_k(u))sqrt(u(1-u))`. `(FP1)`

For fixed `k`, the moving endpoint cutoff is eventually below `J_k`, so the
central and full discrepancy measures agree on this support. Equation
`(GS12)` becomes

`Z_(N,k)(m)=R_N(w_(k,m))/[N S(N)]-int_0^1w_(k,m)(u)du+o(1)`, `(FP2)`

where

`R_N(w)=sum_(n+l=N)Lambda(n)Lambda(l)w(n/N)`.         `(FP3)`

Terms with `(nl,N)>1` contribute `N^o(1)log^2N=o(N S(N))`: if
`Lambda(n)not=0` and `(n,N)>1`, then `n` is a power of a prime divisor of
`N`, and there are only `N^o(1)` such possibilities. Thus the unit-restricted
sum may be used in `(FP2)`.

## 2. Exact parity-twisted character supertrace

Choose once and for all `v_k in C_c^infinity((0,1))` with
`v_k(1-u)=1` on `J_k`. Define

`A_chi(w)=sum_n Lambda(n)chi(n)w(n/N)`,

`B_(bar chi)(v_k)=sum_l Lambda(l)bar(chi(l))v_k(l/N)`. `(FP4)`

Character orthogonality gives the exact identity

`1/phi(N) sum_(chi mod N)chi(-1)A_chi(w)B_(bar chi)(v_k)`

`=sum_(n+l=N,(nl,N)=1)Lambda(n)Lambda(l)w(n/N)`.      `(FP5)`

Indeed the character average is the indicator of `n=-l (mod N)`. The two
fixed supports lie in `(0,N)`, so the congruence is exactly `n+l=N`.
Consequently `(FSM-G)` is a countable family of centered, fixed-conductor
parity supertrace asymptotics. No character average over varying conductors
or target average occurs.

## 3. Smooth replacement is lossless

The function in `(FP1)` is continuous and vanishes at both endpoints of
`J_k`, but its zero extension need not be `C^infinity`. For every
`epsilon>0`, choose `w_epsilon in C_c^infinity(J_k)` with

`||w_epsilon-w_(k,m)||_infinity<epsilon`.              `(FP6)`

The fixed-scale Selberg bound gives uniformly in `N`

`1/[N S(N)] sum_(n+l=N)Lambda(n)Lambda(l)1_(n/N in J_k)<<_k1`. `(FP7)`

The model integral has the same bound. Hence the difference between the two
normalized centered sums is `O_k(epsilon)`. It is therefore enough, and is
equivalent after `epsilon->0`, to prove `(FP2)` for fixed smooth weights.
This smoothing step is why no endpoint differentiability is lost in the
explicit formula.

## 4. GRH explicit formula at polylogarithmic height

For `w in C_c^infinity((0,1))`, write

`w_tilde(s)=int_0^1 w(u)u^(s-1)du`.                  `(FP8)`

For every `A>0`, repeated integration by parts gives

`w_tilde(s)<<_(w,A)(1+|Im s|)^(-A)`                  `(FP9)`

on any fixed vertical strip. Let `chi^*` induce `chi`, and let
`rho_chi=1/2+i gamma_chi` range over the nontrivial zeros of
`L(s,chi^*)`. Under the assumed Dirichlet GRH, define

`X_chi^T(w)=sum_(|gamma_chi|<=T)
 N^(i gamma_chi)w_tilde(1/2+i gamma_chi)`.            `(FP10)`

Contour shifting, with pole, Gamma-factor, trivial-zero and missing Euler
factor terms retained explicitly in `P_chi(w;N)`, gives uniformly for
characters modulo `N`

`A_chi(w)=P_chi(w;N)-N^(1/2)X_chi^T(w)+E_chi^T(w;N)`, `(FP11)`

`E_chi^T(w;N)<<_(w,A)
 N^(1/2)log(NT)(1+T)^(1-A)+log^2(2N)`.               `(FP12)`

The same formula holds for `B_(bar chi)(v_k)`. The standard GRH bound for
the full smooth prime sum is `O_w(N^(1/2)log^2N)` after its pole term is
removed. Inserting `(FP11)` twice into `(FP5)` therefore shows that, for
any fixed `B>0`, taking

`T_N=(log N)^B`                                      `(FP13)`

and then choosing `A>1+4/B` makes every zero-tail contribution `o(N)`.
The single principal pole cross terms are also `o(N)` after the
`1/phi(N)` character average. All pole and local Euler terms remain in the
exact deterministic centering; none is silently discarded.

## 5. The new minimal spectral statement

Let `C_(N,k,m)(T)` be the parity-twisted character average obtained from
`(FP5)` after replacing both prime sums by the truncated expressions in
`(FP11)` and subtracting the exact singular-series model

`N S(N)int_0^1w_(k,m)(u)du`.                         `(FP14)`

Sections 3--4 prove, under Dirichlet GRH,

`Z_(N,k)(m)=C_(N,k,m)(T_N)/[N S(N)]+o(1)`            `(FP15)`

for every fixed pair `(k,m)`, after the harmless smooth approximation.
Thus projected slow S is equivalent to

`C_(N,k,m)((log N)^B)=o(N S(N))`

`for every fixed (k,m)`.                              `(PFZ-G)`

This is a polylogarithmic-height, fixed-conductor, parity-twisted zero
covariance. It is strictly more targeted than a full Ratios Conjecture, but
it is not a consequence of GRH: GRH places the zeros on the critical line
and makes the phases unitary, while `(PFZ-G)` requires cancellation between
the even and odd character sectors at one prescribed conductor.

Ordinary one-level density and the known scalar pair-correlation theorems
average the wrong variable or use different character weights. The closest
current conditional input remains the parity-projected differentiated
Dirichlet Ratios formula of Gou--Wang--Xu; its power-saving version supplies
the smooth weighted Goldbach asymptotic and hence `(PFZ-G)`.

Primary sources:

- Gou--Wang--Xu, *Landau's problems through ratios of L-functions*:
  https://arxiv.org/abs/2611.18825
- Kandhil--Languasco--Moree, *Pair Correlation of zeros of Dirichlet
  L-Functions*:
  https://arxiv.org/abs/2411.19762

## 6. Verification

`verify_fixed_pair_character_supertrace.py` checks:

- the parity-twisted filter on even moduli `N=2p`;
- conversion of the reflected congruence to the fixed total `n+l=N`;
- arbitrary weighted supertrace identities on the unit group;
- the polylogarithmic tail exponent in `(FP12)--(FP13)`;
- deterministic covariance perturbation bounds for truncated zero waves.
