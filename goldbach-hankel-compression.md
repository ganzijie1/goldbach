# Exact Goldbach-Hankel Compression

## 1. Critical-scale projection

Work in the Fourier-Laplace realization

`H_N=L2((0,infinity),dmu_N)`,

`dmu_N(X)=[X^(-2 alpha_N)+X^(-2 beta)] dX/X`,

with `alpha_N=1/log N` and `beta=1/8`. Let `Q_<N` be multiplication by
`1_(0,N)(X)`.

For `X,Y<N`, the channels in the exact residual kernel simplify as follows:

- `n=m (mod N)` forces `n=m`, and this literal diagonal is canceled by
  `D_N`;
- `m=n+kN` and `n=m+kN` are impossible for every `k>=1`;
- `n+m=kN` is impossible for `k>=2` and leaves only `n+m=N`;
- the same support statements hold for the three continuous model families.

Therefore the compression of the full Li-Liu operator is exactly one
Goldbach channel:

`Q_<N T_N Q_<N = -H_N^G`.

This is an operator identity, not an asymptotic reduction.

### The Goldbach Riesz vector lies in this compression

This compression is not only a necessary test for full R.  It contains the
entire Li--Liu arithmetic quadratic form.  With

`Phi(u)=sqrt(u)phi(u)`, `V(u)=Phi(u)-u Phi'(u)`,

Li--Liu Proposition 7.4 identifies the inverse Fourier--Laplace transform of
the Riesz vector as

`(U_H^(-1)v_N)(tau)
 =(1/sqrt(2pi)) V(exp(-tau)/N)/w_N(tau)`.

Since `phi`, hence `V`, is supported in `[1/3,2/3]`, the `X=exp(-tau)` support
of this vector lies in `[N/3,2N/3]`.  Thus `Q_<N U_H^(-1)v_N=U_H^(-1)v_N`
and

`<T_N v_N,v_N>=-<H_N^G U_H^(-1)v_N,U_H^(-1)v_N>`.

Consequently `||H_N^G||=o(S(N))` is sufficient for the weighted Goldbach
asymptotic, and `||H_N^G||<=delta_N` is sufficient for Li--Liu's sharper
R-level error.  Neither bound controls the unused blocks of the full `T_N`.

## 2. Centered Goldbach measure

Define the symmetric signed measure on `(0,N)`

`d sigma_N(t)
 =sum_(1<=n<N, (n(N-n),N)=1)
    Lambda(n)Lambda(N-n) delta_n(dt)
  -S(N) dt`.

The square-root density is placed in the feature vector

`a_t(X)=sqrt(2pi t)/X 1_(t<=X<N)`.

Then

`H_N^G=int_(0,N) a_t tensor a_(N-t) d sigma_N(t)`.

Equivalently, its integral kernel relative to `dmu_N` is

`H_N^G(X,Y)
 =2pi/(XY) [
    sum_(n<=X,N-n<=Y,(n(N-n),N)=1)
      Lambda(n)Lambda(N-n)sqrt(n(N-n))
    -S(N) int_(max(0,N-Y))^(min(X,N)) sqrt(t(N-t)) dt
  ]`.

The measure and the feature pairing are invariant under `t -> N-t`, so the
operator is self-adjoint.

## 3. Exact feature Gram kernel

For `0<s,t<N`, put `M=max(s,t)`. Direct integration gives

`<a_s,a_t>
 =2pi sqrt(st) [
   (M^(-2-2alpha_N)-N^(-2-2alpha_N))/(2+2alpha_N)
  +(M^(-2-2beta)-N^(-2-2beta))/(2+2beta)
 ]`.

Thus the atomic Goldbach part has a completely explicit Cauchy-Volterra Gram
matrix. The continuous singular-series subtraction uses the same feature
kernel and can be integrated without changing coordinates. This gives a
canonical finite-section scheme: include the prime-power atoms exactly and
apply verified quadrature only to the continuous term.

## 4. Reflected frame factorization

Let `|sigma_N|` be the total-variation measure and let
`epsilon_N=d sigma_N/d|sigma_N|`. The raw family `a_t` is endpoint-unbalanced,
so introduce the reciprocal weights

`b_t=(t/(N-t))^(1/4) a_t`,

for which `b_t tensor b_(N-t)=a_t tensor a_(N-t)`. Define

`(V_N f)(X)=int_(0,N) b_t(X) f(t) d|sigma_N|(t)`,

`(J_N f)(t)=f(N-t)`.

Symmetry of `sigma_N` gives the factorization

`H_N^G=V_N M_(epsilon_N) J_N V_N^*`.

For sufficiently large `N`, `max(alpha_N,beta)<1/4`. The squared norm of
`a_t` is then of order at most `t^(-1-2max(alpha_N,beta))` near zero, while
that of `a_(N-t)` is of order `t`. Multiplication by the reciprocal
fourth-root weights changes the first exponent to
`-1/2-2max(alpha_N,beta)>-1` and the second to `1/2`. Hence the continuous
frame integral is finite at both endpoints. Thus `V_N` is a well-defined
Hilbert-Schmidt synthesis operator for all sufficiently large `N` (the
atomic part is finite).

This identifies the relevant spectrum as that of a signed reflected frame
operator. It is Hankel-like because the reflection couples `t` to `N-t`, but
no classical Nehari theorem is asserted without first matching the weighted
space and the continuous subtraction.

## 5. Reflected Gram spectrum

Let

`G_N=V_N^* V_N`

on `L2((0,N),|sigma_N|)`. It is the positive integral operator with the fully
explicit kernel

`G_N(s,t)=((s/(N-s)) (t/(N-t)))^(1/4) <a_s,a_t>`,

where `<a_s,a_t>` is the formula in Section 3. Since `sigma_N` is reflection
symmetric, `U_N=M_(epsilon_N)J_N` is a self-adjoint unitary. Polar
decomposition of `V_N` shows that `H_N^G` has the same nonzero spectrum,
including multiplicities, as the self-adjoint compact operator

`K_N^G=G_N^(1/2) U_N G_N^(1/2)`

on the closure of the range of `G_N`. In particular,

`||H_N^G||=||K_N^G||`.

Call the eigenvalue multiset of `K_N^G` the **Goldbach reflected Gram
spectrum**. This is a norm-sensitive spectrum: unlike the ordinary Strassen
spectrum, multiplying the centered measure by a scalar multiplies every
eigenvalue by that scalar.

It also gives exact moment formulas. For example,

`Tr((H_N^G)^2)
 =int int <a_u,a_(N-t)> <a_t,a_(N-u)>
    d sigma_N(t) d sigma_N(u)`.

Higher even moments are closed alternating walks through the explicit Gram
kernel and the reflection `t -> N-t`.

## 6. Exact two-weight Hardy commutator

The kernel has a second useful form. Define the weighted cumulative Goldbach
discrepancy

`F_N(u)=int_(0,u] sqrt(t(N-t)) d sigma_N(t)`.

For `X,Y<N`, the interval condition in Section 2 gives

`H_N^G(X,Y)
 =2pi/(XY) [F_N(X)-F_N(N-Y)] 1_(N-Y<=X)`.

Let `check_mu_N` be the pushforward of `mu_N|_(0,N)` under reflection
`Y -> N-Y`, and let

`R_N : L2(mu_N|_(0,N)) -> L2(check_mu_N)`

be the corresponding unitary reflection. Define the two-weight Hardy-Volterra
operator

`(A_N g)(X)=int_0^X 2pi/[X(N-y)] g(y) d check_mu_N(y)`.

Multiplication by `F_N` acts on the source or target space as appropriate.
A change of variables `y=N-Y` gives the exact identity

`H_N^G=(M_(F_N) A_N-A_N M_(F_N)) R_N`.

Consequently,

`||H_N^G||=||M_(F_N) A_N-A_N M_(F_N)||`.

This is a two-weight Hardy-operator commutator whose symbol is the cumulative
centered Goldbach error. Classical Hardy commutator theorems relate
boundedness or compactness to central BMO/VMO norms of the symbol. They do not
apply verbatim here: both weights depend on `N`, the source and target weights
differ by reflection, the kernel contains `(N-y)^(-1)`, and R requires an
explicit norm tending at the much smaller scale `delta_N`.

The identity nevertheless gives a precise new route. A quantitative
two-weight testing theorem for this `A_N` would convert the spectral target
into a weighted mean-oscillation estimate for `F_N`. Proving that estimate is
still arithmetic; commutator theory does not supply the cancellation in
`F_N` for free.

### Exact Besov-type sufficient condition

The commutator kernel from `L2(check_mu_N)` to `L2(mu_N)` is

`C_N(X,y)=2pi [F_N(X)-F_N(y)]/[X(N-y)] 1_(y<=X)`.

Therefore its Hilbert-Schmidt norm is exactly

`||H_N^G||_HS^2
 =(2pi)^2 int_(0<y<=X<N)
   |F_N(X)-F_N(y)|^2/[X^2(N-y)^2]
   dmu_N(X) dcheck_mu_N(y)`.

Call the integral without `(2pi)^2` the two-weight Goldbach Besov energy
`E_N(F_N)`. Since operator norm is at most Hilbert-Schmidt norm, the explicit
arithmetic estimate

`E_N(F_N) <= delta_N^2/(2pi)^2`

is sufficient for the critical compression bound. This condition is stronger
than necessary, but unlike a total-variation bound it retains the centered
difference `F_N(X)-F_N(y)`.

In scaled variables `X=Nu`, `y=Nv`, define

`f_N(u)=F_N(Nu)/N^2`.

The kernel becomes

`2pi [f_N(u)-f_N(v)]/[u(1-v)] 1_(v<=u)`,

while the two measures are explicit power weights. Thus the desired decay is
a dimensionless weighted fractional-oscillation estimate for `f_N`, not an
artifact of the original Hardy coordinates.

### Exact adjacent-interval necessary tests

Let `I_-=(a,c)` and `I_+=(c,b)` with `0<a<c<b<N`. Put

`d lambda_+(X)=dmu_N(X)/X`,

`d lambda_-(y)=dcheck_mu_N(y)/(N-y)`,

and let `mean_+(F_N)` and `mean_-(F_N)` be the corresponding weighted means
on `I_+` and `I_-`. Testing the commutator against the two indicator functions
gives the exact lower bound

`||H_N^G|| >= 2pi
  lambda_+(I_+) lambda_-(I_-)
  |mean_+(F_N)-mean_-(F_N)|
  /sqrt(mu_N(I_+) check_mu_N(I_-))`.

Hence R forces every such adjacent weighted mean difference to be at most

`delta_N/(2pi) *
 sqrt(mu_N(I_+) check_mu_N(I_-))
 /[lambda_+(I_+) lambda_-(I_-)]`.

For intervals whose endpoints and lengths are fixed positive proportions of
`N`, the weight ratio is of order `N^2`. Dividing by `N^2`, R therefore forces
the macroscopic adjacent-interval oscillation of `f_N` to be `O(delta_N)`.
This is a concrete fixed-`N` Goldbach discrepancy test that any proposed GRH
argument must pass.

Fubini converts each weighted mean of `F_N` into a smoothed integral against
`d sigma_N`. On a central macroscopic interval, `sqrt(t(N-t))` is comparable
to `N`. The resulting arithmetic scale is therefore

`sum_n Lambda(n)Lambda(N-n) w(n/N)
 -S(N) N int_0^1 w(u)du
 =O(N delta_N)`

for a nontrivial family of piecewise smooth weights `w`, up to constants
depending only on fixed interval proportions. Since

`N delta_N=sqrt(S(N)N) (log N)^(3/2)`,

the commutator test demands an every-`N` square-root-scale smoothed binary
Goldbach error. GRH controls the locations of individual Dirichlet zeros but
does not currently prove this fixed-total correlation estimate.

## 7. Necessary consequence of Hypothesis R

Compression cannot increase operator norm, hence

`||H_N^G|| <= ||T_N||`.

Therefore Hypothesis R necessarily implies

`||H_N^G|| <= delta_N`.

This explains exactly why the fixed-prime Hooley form factor cannot finish
the proof: it controls a difference-channel variance, while even one
compression of R already demands an operator-norm estimate for the centered
fixed-total Goldbach measure.

The converse does not hold from this identity alone. The full operator also
contains the blocks above scale `N`, all `k>=1` difference channels, all
`k>=2` sum channels, and their cross-scale interactions.

Those extra blocks are irrelevant to the specific Goldbach quadratic form,
because its Riesz vector has the exact support property proved in Section 1.
They matter only if one insists on the full operator-norm hypotheses S or R.

## 8. Research use

The compression creates several rigorous entry points:

1. **Spectral graph theory:** atoms `n` and `N-n` form reflected weighted
   edges; the continuous term is the comparison operator to be subtracted.
2. **Spectral geometry:** even trace powers are closed alternating walks in
   the explicit Gram kernel above.
3. **Frame theory:** the target is a signed reflected-frame bound, not a
   separation-free positive frame bound.
4. **Commutator/BMO theory:** the exact symbol is `F_N`; a usable theorem must
   handle the `N`-dependent two-weight Hardy kernel and retain its signed
   arithmetic cancellation.
5. **Tropical diagnostics:** maximum cycle means can identify coherent atom
   clusters, but cannot prove the required cancellation after replacing
   signed weights by magnitudes.
6. **Computer-assisted falsification:** certified finite sections can search
   for eigenvalues larger than `delta_N`; passing finite tests would not prove
   the infinite-dimensional estimate.

Any proposed new spectral method can now be tested first on `H_N^G`. Failure
to control this exact compression rules it out as a proof of R.
