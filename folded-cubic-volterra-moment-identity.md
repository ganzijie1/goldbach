# Folded Cubic Volterra Moment Identity

## 1. Starting point

Use the notation of `cubic-volterra-simplex-low-mode-reduction.md`.  Put

`rho_N(X)dX=dmu_N(X)/X^2`,

`g(X)=F(X)-F(N-)/2`.

Then `g(N-X)=-g(X)` almost everywhere and

`Tr(H^3)=(2pi)^3 int_(Delta_N)
 (g_X+g_Y)(g_Y+g_Z)(g_Z+g_X)
 rho_X rho_Y rho_Z dX dY dZ`,                         `(FC1)`

where `Delta_N` is given by the three pair-sum inequalities.

The integrand and product measure are symmetric in `X,Y,Z`.  Diagonals have
zero measure.  On the ordered chamber `X<=Y<=Z`, the three inequalities are
equivalent to the single condition `X+Y>=N`.  Hence

`Tr(H^3)/(2pi)^3
 =6 int_(N/2<=Y<=Z<N) int_(N-Y<=X<=Y)
   P(g_X,g_Y,g_Z) rho_X rho_Y rho_Z dX dY dZ`,         `(FC2)`

with

`P(a,b,c)=(a+b)(b+c)(c+a)`.

## 2. Reflection fold of the inner variable

For `X in [N-Y,N/2]`, write `X'=N-X`.  Reflection oddness gives
`g(X')=-g(X)`.  Direct expansion proves

`rho_X P(a,b,c)+rho_(N-X)P(-a,b,c)`

`=(b+c){[rho_X+rho_(N-X)](a^2+bc)
        +[rho_X-rho_(N-X)]a(b+c)}`.                   `(FC3)`

Define, for `N/2<=Y<N`,

`A(Y)=int_(N-Y)^(N/2)
       [rho_X+rho_(N-X)]g(X)^2 dX`,

`B(Y)=int_(N-Y)^(N/2)
       [rho_X+rho_(N-X)]dX`,

`C(Y)=int_(N-Y)^(N/2)
       [rho_X-rho_(N-X)]g(X)dX`.                      `(FC4)`

Then the complete inner integral in `(FC2)` is

`(g_Y+g_Z)[A(Y)+g_Y g_Z B(Y)+(g_Y+g_Z)C(Y)]`.         `(FC5)`

The only contribution caused by reflection asymmetry of the Hardy trace
measure is `C(Y)`.  If `rho_X=rho_(N-X)`, this defect vanishes exactly.

## 3. One-dimensional formula

Introduce the upper-tail moments

`M_j(Y)=int_Y^N rho_Z g(Z)^j dZ`, `j=0,1,2`.          `(FC6)`

Integrating `(FC5)` in `Z` gives the exact one-dimensional identity

`Tr(H^3)/(2pi)^3=6 int_(N/2)^N rho_Y J(Y)dY`,         `(FC7)`

where

`J(Y)=A(Y)[g_Y M_0(Y)+M_1(Y)]`

`     +B(Y)[g_Y^2 M_1(Y)+g_Y M_2(Y)]`

`     +C(Y)[g_Y^2 M_0(Y)+2g_Y M_1(Y)+M_2(Y)]`.       `(FC8)`

Thus the cubic terminal statistic is not an irreducible three-variable
object.  It is determined by one reflected path and six one-dimensional
prefix/tail moments: `A,B,C,M_0,M_1,M_2`.

There is a shorter equivalent form.  Almost everywhere,

`A'=[rho_Y+rho_(N-Y)]g_Y^2`,

`B'=rho_Y+rho_(N-Y)`,

`C'=[rho_Y-rho_(N-Y)]g_Y`,

`M_j'=-rho_Y g_Y^j`.                                  `(FC9)`

Use `(FC9)` to integrate `(FC8)` by parts.  All boundary terms vanish:
`A=B=C=0` at `Y=N/2`, while `M_0=M_1=M_2=0` at `Y=N`.
After factorization one obtains

`Tr(H^3)/[6(2pi)^3]`

`=int_(N/2)^N {`

` rho_Y [g_Y M_0+M_1][g_Y M_1+M_2]`

`+rho_(N-Y)[g_Y M_0-M_1][g_Y M_1-M_2] }dY`.          `(FC10)`

Formula `(FC10)` uses only the path value and its three upper-tail moments.
The prefix quantities in `(FC4)` have disappeared completely.

## 4. Consequences and limitation

Formula `(FC8)` separates three mechanisms.

1. `A` is the reflected even weight applied to the quadratic path energy.
2. `B` multiplies the pairwise cubic term `g_Y g_Z(g_Y+g_Z)`.
3. `C` is a deterministic two-weight asymmetry defect.  It carries every
   genuinely three-distinct path interaction left after reflection folding.

The first and third quantities are not new prime correlations: once `g` is
known they are deterministic Volterra transforms.  The arithmetic content is
therefore one-dimensional cumulative-path control, not a free six-prime
incidence system.

The two products in `(FC10)` are not sign-definite.  Even with a strictly
decreasing positive trace density, reflection-odd finite paths give both
signs.  Thus monotonicity of the Hardy weight cannot replace the missing
signed arithmetic estimate.

This does not prove `(ZAT3)`.  A crude absolute bound for `(FC8)` returns the
same terminal and negative-Sobolev energy required by `(LC4)`.  In
particular, `C` is not small merely because it is an asymmetry term: for the
actual density

`rho_N(X)=X^(-3-2alpha_N)+X^(-3-2beta)`,

reflection asymmetry is order one on a fixed central block away from the
midpoint.  Any gain must come from signed path moments, not from pretending
that the Hardy measure is reflection invariant.

The identity nevertheless improves the analytic target.  A proof may now
attack the scalar Volterra moment law `(FC8)` directly, or estimate its first
`K=polylog(N)` path modes, without controlling a generic trilinear kernel.

## 5. Verification

`verify_folded_cubic_volterra.py` checks with exact rational arithmetic:

- the pointwise fold `(FC3)`;
- the ordered-simplex reduction away from measure-zero boundaries;
- the finite prefix/tail analogue of `(FC4)--(FC8)` for arbitrary positive
  trace weights and reflection-odd paths;
- the integration-by-parts and tail-product factorization `(FC9)--(FC10)`;
- vanishing of the asymmetry moment for reflection-symmetric weights.
