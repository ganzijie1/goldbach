# Tail Rank-Two Mean--Variance Connector

## 1. Exact rank two on every upper tail

Let `H` be the reflected Goldbach--Volterra operator in `(CV3)` and fix
`Y>=N/2`.  On `[Y,N]^2` the triangular mask is identically one.  Put

`v(X)=1/X`, `u(X)=g(X)/X`.

The orthogonal compression `H_Y=P_[Y,N]HP_[Y,N]` is exactly

`H_Y=2pi(u tensor v+v tensor u)`.                       `(TM1)`

Hence `rank(H_Y)<=2`; this is an identity, not a low-rank approximation.
With

`M_j(Y)=int_Y^N rho_N(X)g(X)^j dX`, `j=0,1,2`,

the Gram determinant of `u,v` is

`D(Y)=M_0(Y)M_2(Y)-M_1(Y)^2>=0`.                      `(TM2)`

The two nonzero eigenvalues of `(TM1)` have product
`-(2pi)^2D(Y)`.  Therefore

`||wedge^2 H_Y||_HS^2=(2pi)^4D(Y)^2`.                 `(TM3)`

Exterior powers commute with orthogonal compression, so

`D(Y)<=(2pi)^(-2)||wedge^2H||_HS`                     `(TM4)`

uniformly for every `Y>=N/2`.

Thus `(ZAE4)` is exactly a uniform tail-variance estimate, not merely a
generic four-residual diagnostic.

## 2. Normalize the tail moments

When `M_0(Y)>0`, define

`mu(Y)=M_1(Y)/M_0(Y)`,

`v_tail(Y)=M_2(Y)/M_0(Y)-mu(Y)^2
           =D(Y)/M_0(Y)^2`.                           `(TM5)`

The two products in `(FC10)` factor as

`[gM_0+M_1][gM_1+M_2]`

`=M_0^2{mu(g+mu)^2+v_tail(g+mu)}`,                    `(TM6)`

`[gM_0-M_1][gM_1-M_2]`

`=M_0^2{mu(g-mu)^2-v_tail(g-mu)}`.                    `(TM7)`

Substitution into `(FC10)` gives the exact mean--variance split

`Tr(H^3)/[6(2pi)^3]=Mean_3+Var_3`,                    `(TM8)`

where

`Mean_3=int_(N/2)^N mu M_0^2
 {rho_Y(g+mu)^2+rho_(N-Y)(g-mu)^2}dY`,                `(TM9)`

`Var_3=int_(N/2)^N D
 {rho_Y(g+mu)-rho_(N-Y)(g-mu)}dY`.                    `(TM10)`

The bracket in `(TM9)` is nonnegative.  All indefinite sign in the
rank-one sector is now concentrated in the scalar tail mean `mu(Y)`.

The tail mean satisfies the exact differential equation

`mu'(Y)=rho_Y[mu(Y)-g(Y)]/M_0(Y)`.                    `(TM11)`

Write `p=rho_Y`, `q=rho_(N-Y)` and `M=M_0(Y)`.  Substituting
`g=mu-M mu'/p` into `(TM9)` gives

`mu M^2{p(g+mu)^2+q(g-mu)^2}`

`=-(4/3)(M^3mu^3)'
  +M^4 (p+q)/p^2 mu(mu')^2`.                          `(TM12)`

Since `M(N)=0`, integration yields

`Mean_3=(4/3)M_1(N/2)^3+E_mu`,                        `(TM13)`

`E_mu=int_(N/2)^N
 M_0^4 [rho_Y+rho_(N-Y)]/rho_Y^2
 mu(Y)(mu'(Y))^2 dY`.                                 `(TM14)`

Combining `(TM8)` and `(TM13)` gives the terminal identity

`Tr(H^3)/[6(2pi)^3]
 =(4/3)M_1(N/2)^3+E_mu+Var_3`.                        `(TM15)`

The first term is one scalar linear statistic cubed.  The second is a
signed one-dimensional Dirichlet energy, and the third is the exterior-
controlled tail variance.  A constant nonzero tail mean has `E_mu=0` and
retains exactly the boundary cube, matching the rank-one escape.

The variance determinant itself obeys

`D'(Y)=-rho_Y M_0(Y)
 [(g(Y)-mu(Y))^2+v_tail(Y)]<=0`.                       `(TM15A)`

Fix `eta>0` and restrict first to
`N/2<=Y<=(1-eta)N`.  On this interval
`rho_(N-Y)/rho_Y<=C_eta`.  Since

`E_mu=int M_0^2 mu[rho_Y+rho_(N-Y)](g-mu)^2 dY`,

formula `(TM15A)` gives

`|E_mu|<= (1+C_eta) sup_Y|M_1(Y)| D(N/2)`             `(TM15B)`

on the fixed central interval.  The Selberg total-variation bound gives
`sup|M_1|=O(S(N))` after the standard critical-block normalization, while
`(TM4)+(ZAE4)` give `D(N/2)=o(S(N)^2)`.  Hence the central contribution to
`E_mu` is `o(S(N)^3)`.

The endpoint-tightness theorem is applied before `eta` tends to zero.  Its
operator tail is inserted into the cubic Schatten perturbation `(CV7)`, so
the omitted endpoint contributes `o_eta(S(N)^3)` uniformly and then tends
to zero.  The same argument, using `(TM10)`, gives
`Var_3=o(S(N)^3)`.

Therefore, under `(ZAE4)`, `(TM15)` sharpens to

`Tr(H^3)=8(2pi)^3 M_1(N/2)^3+o(S(N)^3)`.              `(TM15C)`

In particular the former six-von-Mangoldt target `(ZAT3)` is equivalent to
the single linear statistic

`M_1(N/2)=int_(N/2)^N rho_N(X)g(X)dX=o(S(N))`.        `(TM-SCALAR)`

This scalar has two exact interpretations.  First, `(TM1)` gives

`Tr(H_(N/2))=4pi M_1(N/2)`.                            `(TM17)`

Thus it is the ordinary trace of the upper-half Hardy compression.  Second,
let

`R_N(t)=int_t^N rho_N(X)dX`

`=sum_(a in {alpha_N,beta})
  [t^(-2-2a)-N^(-2-2a)]/(2+2a)`.                      `(TM18)`

Fubini and reflection symmetry give

`M_1(N/2)
 =int_(N/2)^N R_N(t)sqrt(t(N-t))d sigma_N(t)`         `(TM19)`

`=1/2 int_0^N R_N(max(t,N-t))
       sqrt(t(N-t))d sigma_N(t)`.                      `(TM20)`

Therefore the terminal input is a single explicit two-von-Mangoldt weighted
Goldbach discrepancy.  The cubic six-von-Mangoldt diagram is no longer an
independent arithmetic hypothesis once `(ZAE4)` is assumed.

## 3. Joint consequence of the cubic and exterior targets

By `(TM4)`, `(ZAE4)` makes `D(Y)=o(S(N)^2)` uniformly in `Y`.  The preceding
central bound and endpoint argument give, at the normalization of the
critical block,

`Var_3=o(S(N)^3)`.                                     `(TM16)`

Consequently the joint pair `(ZAT3)/(ZAE4)` is equivalent to `(ZAE4)` plus
the one-dimensional linear law

`M_1(N/2)=o(S(N))`.                                    `(TM3-MEAN)`

This is the shortest terminal formulation currently obtained.  Exterior
geometry pays every tail fluctuation; the only surviving amplitude is a
weighted average of the tail mean.

## 4. What remains arithmetic

Neither reflection oddness nor positivity of the bracket in `(TM9)` makes
`Mean_3` small.  The function `mu(Y)` may change sign, and a nearly constant
nonzero upper-tail path has `D(Y)` close to zero while retaining a cubic
mean of order one.  This is the rank-one terminal escape in exact Volterra
coordinates.

The remaining theorem is therefore not a six-prime correlation in free
variables.  It is a fixed-target statement for the smoothed scalar path

`mu(Y)=M_0(Y)^(-1) int_Y^N rho_N(X)g(X)dX`,            `(TM12)`

tested against the explicit nonnegative weight in `(TM9)`.  Under the
path/character lift, `(TM12)` is a structured combination of the terminal
mode and the even cosine-minus-one modes.  Dirichlet GRH locates the zeros
entering those modes but does not prove `(TM3-MEAN)`.

## 5. Verification

`verify_tail_rank_two_connector.py` checks with exact rational arithmetic:

- rank at most two for `u tensor v+v tensor u`;
- `||wedge^2H_Y||_HS^2=D^2` after suppressing the scalar `2pi`;
- `Tr(H_Y)=2M_1` after the same scalar suppression;
- contraction of exterior Hilbert--Schmidt energy under compression;
- the factorizations `(TM6)--(TM7)` and split `(TM8)--(TM10)`.
- the tail-mean differential reduction `(TM11)--(TM15)`.
- the determinant derivative `(TM15A)` and the scalar reduction `(TM15C)`.
