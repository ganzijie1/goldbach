# Translated GL3 x GL2 Rankin--Selberg Sample Energy

## 1. Setup and normalization

Let `F` be a non-Archimedean local field with residue cardinality `p`, and
let `pi_3,pi_2` be tempered unramified representations of `GL_3(F)` and
`GL_2(F)`.  Write their unitary Satake parameters as

`alpha=(alpha_1,alpha_2,alpha_3)`, `beta=(beta_1,beta_2)`,

and put `omega_2=beta_1 beta_2`.  Let `W_3,W_2` be the normalized spherical
Whittaker functions used in the local Rankin--Selberg integral.  Right
translation is used, so `W_(pi(t)f)(g)=W_f(gt)`.

For nonnegative integers `V,J,K`, set

`t_3=diag(varpi^(V+J),varpi^J,1)`,

`t_2=diag(varpi^K,1)`,                                    `(RTW1)`

and let

`Z_p(V,J,K)=Z(1/2,W_(pi_3(t_3)f_3),W_(pi_2(t_2)f_2))`.   `(RTW2)`

These are exactly the local samples attached to
`t_3(v,qj)=diag(vqj,qj,1)` and `t_2(k)=diag(k,1)`.

## 2. Exact two-quadrant series

In Iwasawa coordinates put

`g=diag(varpi^mu_1,varpi^mu_2)k`.

The quotient measure contributes `p^(mu_1-mu_2)`.  Casselman--Shalika
support for the two translated Whittaker functions is

`mu_1+V+J >= mu_2+J >= 0`,

`mu_1+K >= mu_2`.                                       `(RTW3)`

Make the bijective change of variables

`x=mu_2+J`,

`y=mu_1+V+J-mu_2-J`.                                   `(RTW4)`

Then `x,y>=0`, the second support inequality becomes

`d=y+K-V>=0`,                                           `(RTW5)`

and the half-density together with the quotient measure is

`p^(-x-y/2-(V+K)/2)`.                                  `(RTW6)`

Consequently, with the fixed factors `W_3(1)W_2(1)` suppressed,

`Z_p(V,J,K)`

` =p^(-(V+K)/2) omega_2^(-J)`

`  *sum_(x>=0)sum_(y>=max(0,V-K)) p^(-x-y/2)`

`    s_(x+y,x,0)(alpha) omega_2^x h_(y+K-V)(beta)`.    `(RTW7)`

For `V=J=K=0`, the Cauchy identity turns `(RTW7)` into

`prod_(i=1)^3 prod_(r=1)^2(1-p^(-1/2)alpha_i beta_r)^(-1)`, `(RTW8)`

which is the usual unramified `L(1/2,pi_3 x pi_2)` factor.  Thus `(RTW7)`
has the same normalization as the spherical test-vector formula.

The key point is exact: `J` occurs only through the unit-modulus scalar
`omega_2^(-J)`.  The external-prime/common-second-cocharacter register has
no effect on the absolute local sample at the central point.  A naive bound
using the `PGL_3` Cartan length of
`diag(p^(V+J-K),p^J,1)` misses this central reindexing.

## 3. Uniform local bound

On the unitary Satake torus, the character bounds are

`|s_(x+y,x,0)(alpha)|`

` <=(x+1)(y+1)(x+y+2)/2`,

`|h_d(beta)|<=d+1`.                                     `(RTW9)`

Put `y_0=max(0,V-K)`.  Summing the polynomially weighted geometric series
in `(RTW7)` gives an absolute constant `C` such that, uniformly for every
`p>=2` and all unitary Satake parameters,

`|Z_p(V,J,K)/(W_3(1)W_2(1))|`

` <=C(1+V+K)^4 p^(-sigma(V,K))`,                       `(RTW10)`

where

`sigma(V,K)=(V+K+y_0)/2`

` = V                 if V>=K,`

` = (V+K)/2           if K>V.`                         `(RTW11)`

The factors converting the open-orbit functional to `(RTW2)`, and the
division by the base spherical value, are products of a fixed number of
local zeta factors at `1/2` and `1`.  On the unitary parameter torus they
are bounded above and below uniformly for `p>=2`.  They therefore change
only the absolute constant in `(RTW10)`.

In particular,

`|Omega_p(V,J,K)|`

` <=C(1+V+K)^4 p^(-(V+K)/2)`,                          `(RTW12)`

for the normalized local Rankin--Selberg sample `Omega_p`, independently
of `J`.

## 4. Global sample energy

Multiply `(RTW12)` over all finite places.  A fixed constant and a fixed
valuation polynomial per prime are absorbed by the divisor bound.  For
every `epsilon>0`,

`|Omega(v,j,k)| <=C_epsilon (v k)^(-1/2)(vjk)^epsilon`. `(RTW13)`

The external prime contained in `qj` contributes only unit phases and
bounded local normalization factors.  Hence on dyadic boxes

`v asymp X`, `j,k asymp H`,

`sum_(v,j,k)|Omega(v,j,k)|^2`

` <<_epsilon H (XH)^epsilon`.                           `(RTW14)`

Indeed, `sum_(v asymp X)1/v` and `sum_(k asymp H)1/k` are bounded, while
there are `O(H)` choices of `j`.

Combining `(RTW14)` with the torus Riesz lower frame bound gives

`kappa b^*G_std^dagger b <=H^(1+o(1))`.                `(RTW15)`

Thus the generic Rankin--Selberg part of the wrapper has

`c=1/2`,                                                `(RTW16)`

far inside the required `c<=14` budget.  With the proved local incidence
gain, the surviving exponent is

`omega_(1/2)=1/4-(3/2)9/554=125/554>0`.                `(RTW17)`

If the actual `j` coefficients are `ell^2`-normalized, the same argument
improves `(RTW14)` by the corresponding coefficient norm; this improvement
is not needed for the endpoint budget.

## 5. What is and is not closed

This proves the generic shifted Rankin--Selberg sample-energy statement
left open in `rank-one-rankin-selberg-period-reduction.md` and
`torus-riesz-frame-from-fourier-positivity.md`.  It also corrects the
earlier suggestion in `rankin-selberg-relative-cartan-coordinate.md` that
the absolute sample must pay for `J`: the quotient coordinate is correct,
but the central Rankin--Selberg integral has the exact reindexing `(RTW4)`.

It does not yet prove the full Motohashi/Jacquet wrapper.  The remaining
global obligations are:

1. identify the regular adelic test with the local BFW incidence block,
   including the determinant register and every ramified boundary channel;
2. match the singular, dual, degenerate and continuous-residue terms with
   the direct, zero and swapped Ratios projections;
3. verify that no non-generic term reintroduces a loss larger than `H^14`.

Therefore projected Li--Liu `R_G` and the requested spectral hypothesis are
not yet claimed.

## 6. Sources and verification

- Jacquet--Piatetski-Shapiro--Shalika, the local unramified
  `GL_n x GL_(n-1)` Rankin--Selberg test-vector formula.
- Casselman--Shalika, the spherical Whittaker character formula.
- Bjoerklund--Liu--Yu--Zhang, *Fourier Positivity for Spherical Functions
  I*, Section 2.3 and Theorem 3.2, arXiv:2606.07286, for the exact
  normalization and arbitrary-vector open-orbit factorization.

`verify_rankin_selberg_translated_whittaker_energy.py` checks the support
bijection, half-density exponent, exact finite truncations of `(RTW7)`,
the disappearance of `J`, Schur dimension bounds, the Cauchy coefficient
identity, the piecewise decay exponent and the global energy ledger.
