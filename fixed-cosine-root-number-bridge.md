# Fixed Cosine Modes and the Even Root-Number Bridge

## 1. Reflection removes the nonsymmetric part

For a continuous weight `w` on `[0,1]`, put

`w^#(u)=[w(u)+w(1-u)]/2`.                             `(CR1)`

The fixed-total measure is reflection invariant, so exactly

`sum_(n+l=N)Lambda(n)Lambda(l)w(n/N)
 =sum_(n+l=N)Lambda(n)Lambda(l)w^#(n/N)`.             `(CR2)`

The continuous singular-series model has the same identity. Thus every
fixed-pair annular test may be replaced by a continuous symmetric weight.

## 2. Cosine polynomials are dense in symmetric weights

The map

`u in [0,1/2] -> x=cos(2pi u) in [-1,1]`              `(CR3)`

is a homeomorphism. Hence every continuous symmetric weight has the unique
form

`w^#(u)=F(cos(2pi u))`, `F in C([-1,1])`.             `(CR4)`

By Weierstrass approximation, `F` is uniformly approximable by ordinary
polynomials. Since `T_r(cos theta)=cos(r theta)`, this is precisely uniform
approximation by finite cosine sums

`P_R(u)=sum_(r=0)^R a_r cos(2pi r u)`.                `(CR5)`

The global binary Selberg upper bound gives a uniform total-variation bound
for the normalized Goldbach measures. Therefore the approximation error in
the normalized arithmetic and model integrals is `O(||w^#-P_R||_infinity)`.

## 3. Fixed-cosine arithmetic law

Define

`C_N(r)=1/[N S(N)] sum_(n+l=N)Lambda(n)Lambda(l)
 cos(2pi r n/N)-1_(r=0)`.                             `(CR6)`

Consider

`C_N(r)->0 for every fixed integer r>=0`.              `(FC-G)`

Equations `(CR1)--(CR5)` show that `(FC-G)` implies the weighted
Hardy--Littlewood asymptotic for every fixed continuous symmetric weight,
and therefore every `(FSM-G)` annular profile.

Conversely, let

`dmu_N=1/[N S(N)]sum_(n+l=N)Lambda(n)Lambda(l)delta_(n/N)-du` `(CR6a)`

and `dnu_N=sqrt(u(1-u))dmu_N`. The implication `(FSM-G)=>(AC-G)`, the
reverse commutator theorem and the two anchors give both zero commutator
variance and zero terminal mass for `dnu_N`. Hence its normalized cumulative
function tends to zero in `L2` on every fixed central interval. Stieltjes
integration by parts first gives

`int psi(u)dnu_N(u)->0`                               `(CR6b)`

for every fixed smooth test supported away from `0,1`. Replacing `psi` by
`phi(u)/sqrt(u(1-u))` is harmless on that support, so `(CR6b)` also holds
with `dmu_N` and every smooth central `phi`.

Finally the local binary Selberg bound gives

`|mu_N|([0,epsilon] union [1-epsilon,1])<<epsilon+o_N(1)`. `(CR6c)`

A smooth cutoff, followed first by `N->infinity` and then
`epsilon->0`, therefore yields weak convergence against every continuous
test on `[0,1]`, in particular `(CR6)` for every fixed `r`.
Consequently

`projected slow S <=> (FSM-G) <=> (FC-G)`.             `(CR7)`

This does not reduce the arithmetic strength: `r=0` is the ordinary
weighted von-Mangoldt Goldbach asymptotic. It does replace all annular and
nonlinear test coordinates by the standard additive Fourier basis.

## 4. Exact even-character transform

For a character modulo `N`, define the generalized Gauss coefficient

`c_r(chi;N)=sum_(a in U_N)e(ra/N)bar(chi(a))`.         `(CR8)`

Because `c_(-r)(chi)=chi(-1)c_r(chi)`, Fourier inversion on `U_N` gives

`cos(2pi r n/N)
 =1/phi(N) sum_(chi even)c_r(chi;N)chi(n)`             `(CR9)`

for every unit `n`. The nonunit correction in `(CR6)` is `o(1)`. Thus each
fixed cosine mode is exactly an even-character Gauss-weighted average of
twisted binary correlations. More precisely, put

`R_N(psi)=sum_(n+l=N,(nl,N)=1)Lambda(n)Lambda(l)psi(n)`. `(CR9a)`

Then

`sum_(n+l=N,(nl,N)=1)Lambda(n)Lambda(l)cos(2pi r n/N)`

`=1/phi(N)sum_(psi even)c_r(psi;N)R_N(psi)`.         `(CR9b)`

This is not yet an ordinary positive moment. A second use of character
orthogonality gives the exact double supertrace

`R_N(psi)=1/phi(N)sum_(chi mod N)chi(-1)
 A_(chi psi)(1)B_(bar chi)(1)`,                       `(CR9c)`

with smooth endpoint cutoffs inserted as in
`fixed-pair-character-supertrace-localization.md`. The unknown quantity is
therefore a root-number-weighted **double** character covariance, not one
untwisted character moment.

For an odd prime conductor `q`, every even nonprincipal primitive character
satisfies

`c_r(chi;q)=sqrt(q)chi(r)epsilon(bar chi)`,            `(CR10)`

when `(r,q)=1`, where `epsilon(chi)=tau(chi)/sqrt(q)` is the functional-
equation root number. This prime-conductor identity describes one primitive
layer; an actual Goldbach target `N` is even and is not being replaced by an
odd prime target. The principal coefficient is explicit and carries the
`r=0` terminal channel. At composite even `N`, the Hasse--Joris formula
decomposes `(CR8)` into the primitive conductor layers already recorded in
`composite-conductor-gauss-layer-decomposition.md`.

Therefore `(FC-G)` is equivalently a countable family of fixed-mode,
even-root-number weighted double character covariances. Combining this with
`fixed-pair-character-supertrace-localization.md` shows that only
polylogarithmic zero height is needed under Dirichlet GRH. No uniformity in
a growing additive mode remains.

## 5. What current spectral moments miss

Fixed-modulus moment theorems estimate positive averages such as
`sum_chi|A_chi|^2`. The law `(FC-G)` requires the centered double functional
in `(CR9b)--(CR9c)`, with the complex coefficient `c_r(psi;N)`, including
its root-number phase, and exact subtraction of the singular-series model.
Separate upper bounds for the even and odd sectors or an unweighted
pair-correlation asymptotic do not determine this quantity.

The revised spectral target is therefore a fixed-`r`, fixed-conductor
root-number covariance, not an operator-valued theorem and not a growing
mode family. Gou--Wang--Xu's differentiated parity-projected Ratios
hypothesis supplies it conditionally; no audited theorem derives it from
GRH alone.

## 6. Verification

`verify_fixed_cosine_root_number_bridge.py` checks:

- exact reflection symmetrization on fixed-total sums;
- Chebyshev/cosine synthesis of symmetric polynomial weights;
- even-character Fourier reconstruction and the Gauss/root-number formula
  at prime conductors;
- the root-number-weighted twisted correlation and double-supertrace
  identities on tested unit groups.
