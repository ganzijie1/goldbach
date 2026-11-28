# High-Trace Target for Projected Hypothesis R_G

## 1. Exact cyclic formula

Write

`H=H_N^G=int_(0,N) a_t tensor a_(N-t) d sigma_N(t)`.

For every integer `m>=1`, `H^(2m)` is trace class.  The rank-one product rule
and cyclicity of the trace give the exact identity

`Tr(H^(2m))
 =int_(0,N)^(2m) prod_(j=1)^(2m)
   <a_(t_(j+1)),a_(N-t_j)> prod_(j=1)^(2m)d sigma_N(t_j)`, `(1.1)`

where `t_(2m+1)=t_1`.  The Gram factors in (1.1) are elementary:

`<a_s,a_t>=2pi sqrt(st) sum_(gamma in {alpha_N,beta})
 [(max(s,t)^(-2-2gamma)-N^(-2-2gamma))/(2+2gamma)]`.     `(1.2)`

No discretization or random model enters (1.1).

## 2. Exact norm recovery

Since `H` is compact and self-adjoint,

`||H||=lim_(m->infinity) Tr(H^(2m))^(1/(2m))`.          `(2.1)`

Consequently projected R is equivalent to

`lim_(m->infinity) Tr(H^(2m))^(1/(2m))<=delta_N`.       `(2.2)`

A sufficient uniform theorem would be: for every sufficiently large even
`N`, there are numbers `epsilon_m ->0` such that

`Tr(H^(2m)) <= exp(o(m))[(1-epsilon_m)delta_N]^(2m)`

for arbitrarily large `m`.  More generally, any bound whose `2m`-th root has
limsup at most `delta_N` proves (2.2).

## 3. Why high traces are structurally different

Expanding every copy of

`d sigma_N=d nu_N-S(N)dt`

turns (1.1) into a centered `2m`-variable prime correlation.  At `m=1` this
is a four-prime energy.  For larger `m` it is a closed alternating walk of
Goldbach edges with the smooth positive couplings (1.2).  This creates enough
variables for circle-method, dispersion, or trace-expander tools that are not
available in the original two-prime coefficient.

The centering must be retained until after all `2m` variables are grouped.
Bounding the atomic and continuous pieces separately replaces `sigma_N` by
its total variation and loses the required factor `N^(-1/2)`.

## 4. A stronger second-moment route

The case `m=1` is the exact Hilbert--Schmidt identity

`||H||_HS^2=Tr(H^2)
 =int int <a_u,a_(N-t)><a_t,a_(N-u)>
   d sigma_N(t)d sigma_N(u)`.                           `(4.1)`

Therefore

`Tr(H^2)<=delta_N^2`                                   `(4.2)`

would prove `R_G` immediately.  This is stronger than necessary because it
controls all eigenvalues in square mean, not only the largest one.  It is,
however, a concrete four-prime centered estimate and is the first target to
test numerically and analytically.

## 5. Arithmetic theorem still required

GRH puts the individual Dirichlet zeros on the critical line but gives no
estimate for (1.1) after centering.  A proof by high traces must establish an
operator-uniform multi-point correlation theorem with total loss no larger
than the `delta_N` scale.  Existing scalar pair-correlation and Ratios results
do not state this theorem, and ordinary two-point Chowla has neither the
growing reflected shift nor von-Mangoldt weights needed here.

Thus (1.1) is a genuine route, but at present it is a reduction to a new
multi-prime theorem rather than a completed proof.
