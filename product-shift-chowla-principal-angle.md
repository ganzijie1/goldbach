# Product-Shift Chowla as the Collision Part of the Principal Angle

## 1. Exact collision after character diagonalization

In the rectangular block, put

`X=q^rho`, `H=X/sqrt(q)`, `A=H^2`,                  `(PSC1)`

with `1/2<rho<1`.  The finite Mellin transform has the two vectors

`U_chi=sum_(u asymp X) alpha_u conjugate(chi(u))`,

`V_chi=sum_(j,k asymp H) H^(-1)c_jd_k chi(jk)`.     `(PSC2)`

Character orthogonality at a squarefree modulus `v asymp X` identifies
their cross collision with

`u == jk (mod v)`.                                  `(PSC3)`

On fixed dyadic intervals `u,v in [X,2X)` and for `4H^2<X`, `(PSC3)` is
equivalent to

`u=v+jk`.                                           `(PSC4)`

Indeed `jk<X`, so the congruence cannot have quotient zero because
`u>=X`, and it cannot have quotient at least two because `u<2X<=2v`.

After restoring `alpha_u=mu(u)u^(-s)` and the outer `mu(v)` weight, the
collision part of the two-leg canonical angle is therefore a smoothed
version of

`C_prod=(1/H) sum_(j,k asymp H)`

`              sum_(v asymp X) mu(v)mu(v+jk)`.      `(PSC5)`

This is a growing-shift Chowla average, but its shifts form the
multiplication table rather than an arbitrary interval.

## 2. The product coefficient and its norm

Define

`gamma_a=H^(-1)sum_(jk=a)c_jd_k`.                   `(PSC6)`

For bounded smooth coefficients, divisor energy gives

`||gamma||_2^2<<H^(-2)sum_(a<=4H^2)tau(a)^2`

`                 <<(log H)^3`.                    `(PSC7)`

Writing

`C_X(a)=sum_(v asymp X)mu(v)mu(v+a)W_a(v/X)`,       `(PSC8)`

the collision is exactly `sum_a gamma_a C_X(a)`, up to the already
separated unit and endpoint layers.

## 3. A sufficient short-shift second moment

The following mean-square statement would close this collision sector:

`sum_(a<=4H^2)|C_X(a)|^2<<H^2 X^(1+epsilon)`.       `(PSC-MS)`

Cauchy--Schwarz and `(PSC7)` then give

`|C_prod|<<H X^(1/2+epsilon)`.                      `(PSC9)`

The rectangular relative-trace target is `P=q^(1/2)` up to a fixed power,
where `H=q^(rho-1/2)` and `X=q^rho`.  Since

`H sqrt(X)=q^(3rho/2-1/2)`,                         `(PSC10)`

`(PSC9)` beats `P` by a fixed power throughout

`rho<2/3`.                                          `(PSC11)`

Thus the collision geometry is not intrinsically limited by the existing
`143/277` frontier.  A random-scale short-shift variance bound would have
more than enough exponent.

## 4. Why existing averaged Chowla is insufficient

Matomaki--Radziwill--Tao prove, for a shift range `A` tending to infinity,
an averaged Chowla estimate of the form

`sum_(a<=A)|C_X(a)|=o(AX)`,                          `(PSC12)`

with quantitative decay roughly logarithmic in the shift range.  Since
`||gamma||_infinity<<H^(-1)q^o(1)` and `A=H^2`, this yields only

`|C_prod|=o(HX)q^o(1)`.                             `(PSC13)`

For `rho>1/2`, the power exponent in `HX=q^(2rho-1/2)` is already larger
than `1/2`.  A logarithmic saving cannot convert `(PSC13)` into the target
`q^(1/2-omega)`.

The fixed-shift 2026 results of OpenAI and Lichtman likewise do not imply
`(PSC-MS)`: their shifts are fixed before `X` tends to infinity, whereas
here `a` ranges to

`A=X^(2-1/rho)`.                                    `(PSC14)`

This is a small but fixed power of `X` at the present frontier.

The hybrid short-arithmetic-progression theorem of Klurman--Mangerel--
Teravainen can be applied after fixing one factor `j`: the physical window
is `H^2` and the progression modulus is `j asymp H`.  Its conclusion has
only logarithmic decay and controls a short-sum variance, not the four-point
correlation mean square `(PSC-MS)`.  The 2026 every-interval higher-order
uniformity threshold `H^2>=X^(3/5+epsilon)` requires `rho>=5/7`, disjoint
from the sufficient collision range `rho<2/3`.  See
`product-shift-short-ap-literature-audit.md`.

## 5. Scope

`(PSC-MS)` would control the exact congruence collision in the canonical
correlation.  It would not by itself bound the remaining noncollision
Kloosterman correlations, conductor-descended layers, or complete the
direct/dual Ratios assembly.  Those still require the signed PBK covariance
identified in `mobius-orbital-pbk-filter.md`.

The gain is a sharper division of labor:

- product-shift Chowla variance controls the character-diagonal collision;
- nonabelian/PBK estimates control the off-collision spectrum;
- the direct and dual AFE diagonals are subtracted exactly before either
  estimate.

## 6. Primary sources and verification

- K. Matomaki, M. Radziwill and T. Tao, *An averaged form of Chowla's
  conjecture*, arXiv:1503.05121,
  `https://arxiv.org/abs/1503.05121`.
- OpenAI, *Ordinary two-point correlations of multiplicative functions*
  (2026), as audited in `openai-chowla-bridge.md`.
- J. D. Lichtman, *Improved bounds for the binary Chowla conjecture*,
  arXiv:2611.28392, `https://arxiv.org/abs/2611.28392`.

`verify_product_shift_chowla_angle.py` checks the congruence-to-shift
bijection, product-fiber norms, and every exponent comparison in
`(PSC9)--(PSC14)`.
