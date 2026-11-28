# Endpoint-Block Lemma for Projected Hypothesis R_G

## 1. Purpose

The counterexample to full Li--Liu Hypothesis R uses a test scale
`m=polylog(N)` and couples `N-m` to `N+m`.  Only the `N-m` half survives in
the projected Goldbach operator `H_N^G`.  This note proves that such a small
endpoint block is deterministically too small to violate projected R_G.

The result does not prove R_G.  It localizes its unresolved content to the
central reflected range, where both `t` and `N-t` are larger than about
`sqrt(N)`.

## 2. Exact feature norm

For `0<s<N`, the Goldbach feature is

`a_s(X)=sqrt(2pi s)/X 1_(s<=X<N)`

in

`L2((0,N),dmu_N)`,

`dmu_N(X)=[X^(-2alpha_N)+X^(-2beta)]dX/X`,

with `alpha_N=1/log N` and `beta=1/8`.  Direct integration gives

`||a_s||^2=2pi s sum_(gamma in {alpha_N,beta})
 [(s^(-2-2gamma)-N^(-2-2gamma))/(2+2gamma)]`.        `(2.1)`

Fix `1<=t<=N/2`.  Formula (2.1) and monotonicity give

`||a_t||^2 <= C t^(-1-2alpha_N)`.                     `(2.2)`

For the reflected feature, the mean-value theorem gives, uniformly for
`gamma in {alpha_N,beta}`,

`(N-t)^(-2-2gamma)-N^(-2-2gamma)
 <=C t N^(-3-2gamma)`.

Hence

`||a_(N-t)||^2 <= C t N^(-2-2alpha_N)`.               `(2.3)`

Multiplying (2.2) and (2.3), and using `t>=1`, yields the uniform endpoint
pair estimate

`||a_t|| ||a_(N-t)|| <= C N^(-1-alpha_N)t^(-alpha_N)
 <= C/N`.                                             `(2.4)`

The same calculation for `0<t<1` gives the integrable bound
`C N^(-1)t^(-beta)`, sufficient for the continuous term below.

## 3. Endpoint compression

Recall

`H_N^G=int_(0,N) a_t tensor a_(N-t) d sigma_N(t)`,

where

`d sigma_N(t)=sum Lambda(n)Lambda(N-n)delta_n(dt)-S(N)dt`

with the coprimality restriction from the exact definition.  Let
`E_(N,M)` be the part of this integral supported on

`(0,M] union [N-M,N)`,

where `1<=M<=N/2`.  The triangle inequality for rank-one operators and
reflection symmetry give

`||E_(N,M)||
 <=(C/N)[sum_(n<=M)Lambda(n)Lambda(N-n)+S(N)M]`.       `(3.1)`

The coprimality restriction can only decrease the positive atomic majorant.
Chebyshev's bound `sum_(n<=M)Lambda(n)<<M` and
`Lambda(N-n)<=log N` imply

`||E_(N,M)|| << M[log N+S(N)]/N << M log N/N`.         `(3.2)`

This estimate is unconditional and uses no cancellation between the atomic
and continuous terms.

## 4. Comparison with the R_G threshold

Take `M=sqrt(N)`.  Then

`||E_(N,sqrt(N))|| << log N/sqrt(N)`.                  `(4.1)`

The projected-R threshold is

`delta_N=sqrt(S(N)/N)(log N)^(3/2)`.

Therefore

`||E_(N,sqrt(N))||/delta_N
 <<1/[sqrt(S(N))sqrt(log N)] ->0`,                     `(4.2)`

using the uniform positive lower bound for the even Goldbach singular
series.  In particular, for all sufficiently large `N`, the full endpoint
block through `sqrt(N)` occupies only `o(delta_N)` of the allowed norm.

The Maier--Buchstab counterexample to full R has `M=polylog(N)`, so it lies
far inside this harmless endpoint range after projection.  Its large full
operator matrix entry depends essentially on coupling the below-`N` feature
to the above-`N` channel `N+m`; deleting that channel removes the mechanism.

## 5. Exact remaining target

Let `H_(N,central)^G` be the same signed feature integral restricted to

`sqrt(N)<t<N-sqrt(N)`.

Then

`H_N^G=H_(N,central)^G+E_(N,sqrt(N))`,

and (4.2) shows that a bound

`||H_(N,central)^G|| <=(1-o(1))delta_N`                `(5.1)`

would prove projected R_G.  Conversely, no argument confined to
`t=polylog(N)` can disprove R_G at its stated scale.

The unresolved estimate (5.1) is a genuinely central binary-prime
correlation problem.  Both reflected variables are at least `sqrt(N)`, and
the endpoint norm decay used above no longer supplies a power saving.  GRH
for individual Dirichlet L-functions does not currently provide this
fixed-total operator bound.

## 6. Numerical consistency check

The non-rigorous Nystrom search was extended to `N=10000000` with 400 nodes.
It found

`||H_N^G|| approx 0.000918818434`,

`delta_N approx 0.027150646`,

with ratio approximately `0.0338415`.  This is consistent with the endpoint
lemma and finds no projected violation, but it is not a proof of (5.1).
