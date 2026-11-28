# Positive-Component Tail Localization under GRH

## 1. Purpose

This note upgrades the residue-by-residue estimate in
`grh-opposite-residue-tail.md` to an operator statement for the complete
positive character covariance `P_N`.  It also gives the corresponding result
for the exact diagonal `D_N` and uses a wider Hardy strip to treat the analytic
model `K_N`.

The result is a genuine reduction for the surviving slow form of Hypothesis
S, but it is not a proof of S: a centered covariance estimate in the
remaining finite window is still required.

Throughout, assume Dirichlet GRH, put

`alpha_N=1/log N`, `beta=1/8`,

and work in `L2((0,infinity),dmu_N)` with

`dmu_N(X)=[X^(-2alpha_N)+X^(-2beta)]dX/X`.

## 2. Exact positive residue decomposition

For each reduced residue `r mod N`, define

`C_r(X)=sqrt(2pi)/X sum_(n<=X,n=r mod N) Lambda(n)sqrt(n)`

formally, and use only the square-integrable difference

`E_r=C_r-C_(-r)`.

The individual `C_r` need not lie in the Hardy `L2` space because it contains
the progression main term.  Under GRH the main terms cancel in `E_r`, and
`grh-opposite-residue-tail.md` proves that `E_r` does lie in the space.

Odd-character orthogonality gives the exact trace-norm identity

`P_N=(1/2) sum_(r mod N,(r,N)=1) E_r tensor E_r`.         `(2.1)`

Indeed, expanding the right side and relabeling `r` as `-r` gives

`sum_r C_r tensor C_r-sum_r C_r tensor C_(-r)`,

whose kernel is exactly the difference of the two congruence indicators in
the Fourier--Laplace kernel of `P_N`.  Formula (2.1) also follows directly by
Fourier inversion from

`P_N=(2/phi(N))sum_(chi odd) Q_chi tensor Q_chi`.

## 3. Aggregate tail trace

Let `Q=1_(X>=X0)`.  Since (2.1) is a positive rank-one decomposition,

`tr(QP_NQ)=(1/2)sum_r ||QE_r||^2`.                       `(3.1)`

Choose

`X0=exp(A(log N)^2)=N^(A log N)`.

The uniform GRH bound (3.2) of the residue-tail note yields

`sup_r ||QE_r||
 <<N^(-A)(log N)^(9/2)+exp(-c(log N)^2)`.                `(3.2)`

Here `log(2NX0)=O_A((log N)^2)`.  Since `phi(N)<=N`, (3.1)
and (3.2) imply

`t_P(N):=tr(QP_NQ)
 <<N^(1-2A)(log N)^9+N exp(-c(log N)^2)`.                `(3.3)`

Thus `t_P(N)=o(1)` for every fixed `A>1/2`.

This trace estimate also controls both cross blocks.  If `R=I-Q`, positivity
and Cauchy--Schwarz for `P_N^(1/2)` give

`||QP_NR|| <= sqrt(||QP_NQ|| ||RP_NR||)
            <=sqrt(t_P(N) tr(P_N))`.                    `(3.4)`

Li--Liu Proposition 6.5 proves `tr(P_N)<<(log N)^2` for their choice
`alpha_N=1/log N`.  Therefore

`||P_N-RP_NR||
 <=t_P(N)+2sqrt(t_P(N)tr(P_N))
 <<N^(1/2-A)(log N)^(11/2)+o(1)`.                       `(3.5)`

For every fixed `A>1/2`, the complete positive covariance is consequently
localized, in operator norm, to

`0<X<exp(A(log N)^2)`.

There is a stronger collective estimate.  Section 6 of
`grh-opposite-residue-tail.md` uses finite Fourier Parseval before applying
GRH and proves, at

`X0=N^(A log log N)`,

`t_P(N)=tr(QP_NQ)
 <<(log N)^(5-2A)(log log N)^4+o(1)`.                   `(3.6)`

Together with `tr(P_N)<<(log N)^2`, the same positive cross-block argument
gives

`||P_N-RP_NR||
 <<(log N)^(7/2-A)(log log N)^2+o(1)`.                  `(3.7)`

Hence the complete positive covariance is already localized to this smaller
window for every fixed `A>7/2`.

## 4. Exact diagonal tail

The transformed diagonal has the positive rank-one series

`D_N=sum_((n,N)=1) [Lambda(n)^2/n] q_n tensor q_n`,

`q_n(X)=sqrt(2pi)(n/X)1_(n<=X)`.

For `gamma>0`, direct integration gives

`||Qq_n||_(gamma)^2
 =2pi n^2 max(n,X0)^(-2-2gamma)/(2+2gamma)`.             `(4.1)`

Using the elementary estimate

`sum_(n<=x) Lambda(n)^2 <<x log(2x)`

and partial summation in the ranges `n<=X0` and `n>X0`, one obtains

`tr(QD_NQ)
 <<sum_(gamma in {alpha_N,beta}) X0^(-2gamma)
   [log(2X0)/gamma+gamma^(-2)]`.                         `(4.2)`

At `X0=exp(A(log N)^2)`, this is

`t_D(N)<<N^(-2A)(log N)^3+exp(-c(log N)^2)`.             `(4.3)`

Li--Liu Proposition 6.5 also gives `tr(D_N)<<alpha_N^(-2)`.
The positive-block argument used in (3.4)--(3.5) therefore proves

`||D_N-RD_NR||<<N^(-A)(log N)^(5/2)+o(1)`.              `(4.4)`

At the smaller cutoff `X0=N^(A log log N)`, (4.2) gives

`t_D(N)<<(log N)^(2-2A)log log N+o(1)`,                 `(4.5)`

and therefore

`||D_N-RD_NR||
 <<(log N)^(2-A)(log log N)^(1/2)+o(1)`.                `(4.6)`

This tends to zero for every fixed `A>2`.

## 5. Analytic-model tail by widening the strip

The kernel `K_N(s,z)` is independent of the auxiliary left boundary used to
define the Hardy norm.  Li--Liu Proposition 6.5 applies uniformly to every
`0<alpha<=beta` and gives

`||K_N||_(HS,H_(alpha,beta)) <<alpha^(-2)`,              `(5.1)`

with an absolute implied constant.  Apply this at the wider strip whose left
boundary is `alpha_N/2`.

Let `dmu_alpha` denote the Fourier--Laplace measure with left exponent
`alpha`.  For `X>=X0>=1`,

`dmu_(alpha_N)(X) <=2X0^(-alpha_N)dmu_(alpha_N/2)(X)`,   `(5.2)`

whereas on all `X>0`,

`dmu_(alpha_N)(X)<=2dmu_(alpha_N/2)(X)`.                `(5.3)`

The second inequality follows separately on `X>=1` and `X<1`, using the
common `X^(-2beta)` term in the latter range.  The transformed kernel of
`K_N` is the same in the two weighted spaces.  Therefore (5.1)--(5.3) give

`||QK_N||_(HS,H_(alpha_N,beta))^2
 <=4X0^(-alpha_N)
   ||K_N||_(HS,H_(alpha_N/2,beta))^2`,                  `(5.4)`

and hence

`||QK_N||_HS <<alpha_N^(-2)X0^(-alpha_N/2)`.            `(5.5)`

The kernel is self-adjoint.  With `R=I-Q`,

`K_N-RK_NR=QK_N+RK_NQ`,

so (5.5) also bounds the full compression error.  At
`X0=exp(A(log N)^2)`,

`||K_N-RK_NR|| <<N^(-A/2)(log N)^2=o(1)`               `(5.6)`

for every fixed `A>0`.

At the smaller cutoff `X0=N^(A log log N)`, (5.5) gives

`||K_N-RK_NR||
 <<(log N)^(2-A/2)`.                                    `(5.7)`

This tends to zero for every fixed `A>4`.

## 6. Exact consequence for Hypothesis S

Combining (3.7), (4.6), and (5.7), for every fixed `A>4` all three
components `P_N`, `D_N`, and `K_N` may be compressed to

`0<X<N^(A log log N)`

with an `o(1)` operator-norm error.  Since `S(N)` is bounded below by a
positive absolute constant for even `N`, this error is also `o(S(N))`.

Consequently, with `R=1_(X<X0)`,

`||T_N-RT_NR||=o(1)=o(S(N))`.                            `(6.1)`

The last equality uses
`S(N)>=2 product_(p>2)(1-1/(p-1)^2)>0` for even `N`.
Thus full slow-S reduces to the single finite-window estimate

`||RT_NR||=o(S(N))`,                                     `(6.2)`

inside `0<X<N^(A log log N)`.  This remains the arithmetic,
every-modulus, Hardy-unit-ball problem and is not supplied by GRH alone in
the arguments above.
