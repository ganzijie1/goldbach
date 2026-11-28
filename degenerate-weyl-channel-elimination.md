# Degenerate Weyl-Channel Elimination

## 1. Result

Let `q` be an odd prime, let `I=[H,2H) subset F_q^*`, assume
`I intersect (-I)=empty`, and put

`U(t,h)=K_q(th)/q`, `P_t=u_tu_t^T`,
`A_nu=U_I^T D_nu U_I=sum_t e_q(nu t)P_t`.             `(DW1)`

For three matrix-valued sequences define the normalized convolution

`C_lambda(X,Y,Z)=q^(-2)sum_(nu_1+nu_2+nu_3=lambda)`
`                         X_(nu_1) tensor Y_(nu_2) tensor Z_(nu_3)`. `(DW2)`

Thus the phase-split `3+3` flattening is

`M_lambda^ord=C_lambda(A,A,A)`.                        `(DW3)`

The zero Weyl boundary, the phase label `nu=0`, and the exceptional conic
points `1+nu^2xi^2=0` can all be removed at the target fourth-Schatten
scale.  More precisely, after deleting these pieces one obtains a sequence
`G_nu`, supported on `nu!=0`, whose Weyl symbol contains only the generic
branches

`r^2=1+nu^2xi^2`, `1+nu^2xi^2!=0`.                   `(DW4)`

Uniformly for `lambda!=0` and `H<=q^(1/5)`,

`||C_lambda(A,A,A)-C_lambda(G,G,G)||_(S_4)^4`
` <<q^(-8+epsilon)`.                                  `(DW5)`

The harmless `q^epsilon` absorbs fixed sheaf-conductor constants.  Hence
the open fourth-Schatten theorem `(NTS4)` is target-scale equivalent to

`||C_lambda(G,G,G)||_(S_4)^4<<q^(-8+epsilon)`.        `(GCB4)`

This is a genuine reduction: no mixed zero or exceptional branch remains.
It does not prove `(GCB4)`, `(NTS4)` or `(TSF6)`.

## 2. Published fourfold input

The only arithmetic estimate used below is the standard nonzero-additive-
twist correlation bound.  For `mu!=0`,

`max_(h_1,...,h_4 in I)`
` |sum_t e_q(mu t)prod_(j=1)^4 U(t,h_j)|<<q^(-3/2)`.  `(DW6)`

Indeed `sqrt(q)U(t,h)` is the normalized rank-two Kloosterman trace
function.  Corollary 1.6 of Fouvry--Kowalski--Michel gives square-root
cancellation for any fixed product when the additive twist is nonzero,
including tuples with repeated labels.  Dividing the product of four
normalized trace functions by `q^2` gives `(DW6)`.

This precise nonzero-twist escape from the diagonal is stated in
[A study in sums of products](https://arxiv.org/abs/1405.2293), Theorem
1.5 and Corollary 1.6.  The untwisted main-term decomposition used below is
the standard fourth Kloosterman moment already recorded in
`kloosterman-link-latin-hodge-audit.md`.

## 3. The zero Weyl boundary cancels exactly

For `nu!=0` and `h,k in I`, change variables `x=hz/nu` in the Kloosterman
sum.  The explicit formula `(SF23)` becomes the rank-one expansion

`A_nu=q^(-1)sum_(z in F_q^*, z!=1)`
` |p_((z-1)/nu)><p_((z^(-1)-1)/nu)^T|`.              `(DW7)`

The omitted `z=1` term is exactly the scalar `1` removed by the `-1` in
`(SF23)`.  In Weyl coordinates this says that, at `xi=0`, the `r=1`
conic branch equals `1` and cancels `-1_(xi=0)` pointwise:

`[r=1,xi=0 branch]-1_(xi=0)=1-1=0`.                 `(DW8)`

Thus the zero Weyl boundary does not merely have a small convolution cost;
it is absent from the actual nonzero-label block after exact cancellation.
The surviving `r=-1` branch is the ordinary `z=-1` term in `(DW7)`.  This
does not yet remove the different degeneration `nu=0`.

## 4. The phase label `nu=0` reduces to degree two

Put `Q=A_0` and let `A^x_0=0`, `A^x_nu=A_nu` for `nu!=0`.  Since
`lambda!=0`, an expansion of `C_lambda(A,A,A)` contains either one or two
copies of `Q`, never three.

The exact twofold convolution is

`sum_nu A_nu tensor A_(lambda-nu)`
` =q sum_t e_q(lambda t)P_t tensor P_t`.              `(DW11)`

Removing the two endpoints in which one of the remaining labels is zero
gives the exact one-zero-label identity

`C_lambda(Q,A^x,A^x)`
` =q^(-1)Q tensor M_2(lambda)`
`  -q^(-2)Q tensor [A_0 tensor A_lambda`
`                         +A_lambda tensor A_0]`,     `(DW12)`

up to permutation of the three tensor legs, where

`M_2(lambda)=sum_t e_q(lambda t)P_t tensor P_t`.      `(DW13)`

By `(DW6)`, entrywise estimation on the `H^2` by `H^2` matrix gives

`||M_2(lambda)||_op, ||M_2(lambda)||_(S_2)`
` <<H^2q^(-3/2)`.                                     `(DW14)`

Near-unitarity gives

`||Q||_op<<1`, `||Q||_(S_2)<<H^(1/2)`.               `(DW15)`

The one-zero-label sector therefore satisfies

`||q^(-1)Q tensor M_2(lambda)||_op<<H^2q^(-5/2)`,
`||q^(-1)Q tensor M_2(lambda)||_(S_2)<<H^(5/2)q^(-5/2)`. `(DW16)`

Using `||T||_(S_4)^4<=||T||_op^2||T||_(S_2)^2`,

`||one-zero sector||_(S_4)^4<<H^9q^(-10)`
` <=q^(-41/5)`.                                       `(DW17)`

For two zero labels the remaining factor is `A_lambda`.  The explicit
nonzero-label formula and Weil's bound give

`||A_lambda||_op<<1`,
`||A_lambda||_(S_4)^4<<H^2/q`.                        `(DW18)`

Consequently

`||q^(-2)Q tensor Q tensor A_lambda||_(S_4)^4`
` <<H^4q^(-9)<=q^(-41/5)`.                            `(DW19)`

All permutations obey the same bounds.  The phase-label-zero sector is
therefore closed with a strict `q^(-1/5)` reserve.

## 5. Exceptional conic points are rank-one Fourier frames

Assume first that `-1` is a square and choose `rho^2=-1`.  The exceptional
frequency for `nu!=0` is `xi=rho/nu`.  Since `I` is disjoint from `-I`, no
matrix entry in the interval compression has midpoint zero.  Inverse Weyl
quantization of `(CW10)` is therefore exactly

`E_nu^rho=q^(-1)|p_((rho-1)/nu)><p_(-(rho+1)/nu)^T|`, `(DW20)`

where `p_a(h)=e_q(ah)`.  In particular each exceptional block has rank one.
If `q=3 mod 4`, this sector is absent.

Let

`C_t^rho=sum_(nu!=0)e_q(-t nu)E_nu^rho`.              `(DW21)`

With `a=rho-1`, `b=-(rho+1)`, so that `ab=2`, its kernel is

`C_t^rho(h,k)=q^(-1)sum_(nu!=0)`
` e_q(-t nu+(ah+bk)/nu)`.                             `(DW22)`

On the full label space define the unitary Fourier matrices

`L(h,x)=q^(-1/2)e_q(axh)`,
`R(x,k)=q^(-1/2)e_q(bxk)`.                            `(DW23)`

Then

`C_t^rho=L diag(1_(x!=0)e_q(-t/x)) R`.                `(DW24)`

This simultaneous Fourier factorization is the decisive extra structure.
For `t!=0`, Weil gives

`||P_I C_t^rho P_I||_(S_2)<<Hq^(-1/2)`.              `(DW25)`

At `t=0`, the only large entries lie on `ah+bk=0`, which contains at most
`H` points of `I^2`; hence

`||P_I C_0^rho P_I||_(S_2)<<H^(1/2)+H/q`.            `(DW26)`

## 6. One exceptional factor: the sharp mixed estimate

Parameter Fourier inversion gives

`C_lambda(E^rho,A,A)`
` =q^(-1)sum_t e_q(lambda t)C_t^rho tensor P_t tensor P_t`. `(DW27)`

Using `(DW24)`, this operator is a compression of the block diagonal matrix

`direct_sum_(x!=0) Q_(lambda-x^(-1))`,                `(DW28)`

where

`Q_mu=q^(-1)sum_t e_q(mu t)P_t tensor P_t`.           `(DW29)`

For `mu!=0`, `(DW6)` and the `H^2` row-sum bound give

`||Q_mu||_op<<H^2q^(-5/2)`.                           `(DW30)`

For `mu=0`, the fourth-moment pairing mask gives

`||Q_0||_op`
` <<Hq^(-2)+q^(-2)+H^2q^(-5/2)`.                     `(DW31)`

There is exactly one zero block, `x=lambda^(-1)`.  Its left and right
Fourier columns lose a factor `sqrt(H/q)` each under interval compression.
Combining `(DW30)--(DW31)` gives

`||C_lambda(E^rho,A,A)||_op`
` <<H^2q^(-5/2)+H^2q^(-3)+H^3q^(-7/2)`.              `(DW32)`

On the other hand, `(DW25)`, `||P_t||_(S_2)<<H/q` for
`t!=0`, and the negligible `t=0` row give

`||C_lambda(E^rho,A,A)||_(S_2)<<H^3q^(-5/2)`.        `(DW33)`

Therefore

`||C_lambda(E^rho,A,A)||_(S_4)^4`
` <<H^10q^(-10)<=q^(-8)`.                             `(DW34)`

This is the endpoint calculation that a triangle inequality misses: the
operator bound contributes `H^4q^(-5)` and the Hilbert--Schmidt bound
contributes `H^6q^(-5)`.

## 7. Two or three exceptional factors are smaller

The same parameter Fourier identity gives

`C_lambda(E^(rho_1),E^(rho_2),A)`
` =q^(-2)sum_t e_q(lambda t)`
`   C_t^(rho_1) tensor C_t^(rho_2) tensor P_t`,       `(DW35)`

and

`C_lambda(E^(rho_1),E^(rho_2),E^(rho_3))`
` =q^(-3)sum_t e_q(lambda t)`
`   C_t^(rho_1) tensor C_t^(rho_2) tensor C_t^(rho_3)`. `(DW36)`

Equations `(DW25)--(DW26)` imply directly

`||two-E sector||_(S_2)<<H^3q^(-3)`,
`||three-E sector||_(S_2)`
` <<H^3q^(-7/2)+H^(3/2)q^(-3)`.                      `(DW37)`

Their fourth-Schatten fourth powers are respectively at most

`H^12q^(-12)<=q^(-48/5)`,
`H^12q^(-14)+H^6q^(-12)<<q^(-8)`.                    `(DW38)`

There are only two choices of `rho`.  Replacing `A` by the zero-label-
subtracted family changes `(DW27)--(DW36)` only by terms containing `Q`,
already bounded in Section 4.  Thus these corrections are below `(DW34)`.

## 8. Exact remaining theorem

Define `G_0=0`.  For `nu!=0`, subtract from `A_nu`, when they exist, both
exceptional matrices `(DW20)`.  Equivalently, `(DW7)` gives the completely
explicit formula

`G_nu=q^(-1)sum_(z in F_q^*; z!=1; z^2!=-1)`
` |p_((z-1)/nu)><p_((z^(-1)-1)/nu)^T|`.              `(DW39)`

The preceding finite expansion proves `(DW5)`.  Thus the only fourth-
Schatten term not covered by published fixed-tuple correlation and exact
Fourier algebra is `(GCB4)`: the shared convolution of three generic conic
Fourier-integral branches.

Equivalently, after choosing the two roots in each block, the unresolved
objects are the eight correlated canonical-relation sign patterns subject
to

`nu_1+nu_2+nu_3=lambda`,
`r_i^2=1+nu_i^2xi_i^2`, `1+nu_i^2xi_i^2!=0`.         `(DW40)`

This is narrower than the previous statement “control all conic channels.”
It is also the precise point where an extension of finite Weyl incidence
theory or a new arithmetic Fourier-integral fourth-moment theorem is still
needed.

## 9. Verification boundary

`verify_degenerate_weyl_channel_elimination.py` checks:

1. the exact `z=1` / zero-Weyl-boundary cancellation `(DW7)--(DW8)`;
2. the phase-label-zero expansion and `(DW11)--(DW12)`;
3. the exceptional rank-one quantization `(DW20)`;
4. the simultaneous Fourier factorization `(DW24)`;
5. the parameter-convolution identities `(DW27), (DW35), (DW36)`;
6. the block diagonalization `(DW28)` and every exponent in the
   Schatten-four ledger.

The verifier does not numerically certify the uniform estimate `(DW6)`;
that input is the cited published trace-function theorem.  It does not
prove `(GCB4)`, `(NTS4)`, `(TSF6)`, `(TIF6)` or slow Hypothesis S.
