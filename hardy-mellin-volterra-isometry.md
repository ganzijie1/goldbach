# Hardy--Mellin Volterra Isometry

## 1. Exact logarithmic form of one Hardy boundary

Put `x=log n`, `y=log X`. For one boundary exponent `gamma>0`, the
Fourier--Laplace measure is `exp(-2 gamma y)dy` and the normalized endpoint
feature is

`a_x(y)=sqrt(2pi)exp(x/2-y)1_(y>=x)`.                  `(1.1)`

For `f in L2(exp(-2 gamma y)dy)`, set

`g_gamma(y)=exp(-gamma y)f(y)`.                        `(1.2)`

Then `||g_gamma||_2=||f||_(L2_gamma)`. Direct substitution gives

`<f,a_x>_(gamma)
 =sqrt(2pi)exp(-(1/2+gamma)x)
   (V_(1+gamma)g_gamma)(x)`,                           `(1.3)`

where

`(V_cg)(x)=int_0^infinity exp(-cu)g(x+u)du`.           `(1.4)`

Thus the slowly varying part of every Hardy coefficient is not an arbitrary
function of `log n`; it lies in the range of a fixed Volterra resolvent.

## 2. Exact Fourier multiplier and Sobolev identity

With Fourier convention `hat(g)(xi)=int g(x)exp(-i xi x)dx`, (1.4) has
multiplier

`hat(V_cg)(xi)=hat(g)(xi)/(c-i xi)`.                   `(2.1)`

Plancherel therefore gives the exact identity

`int_R (c^2+xi^2)|hat(V_cg)(xi)|^2 dxi
 =int_R |hat(g)(xi)|^2 dxi`.                           `(HMI)`

In particular,

`||hat(V_cg)||_1
 <=[int_R(c^2+xi^2)^(-1)dxi]^(1/2)||hat(g)||_2
 =sqrt(pi/c)||hat(g)||_2`.                             `(2.2)`

Up to the Fourier normalization, the Mellin `L1` norm of the normalized
Hardy coefficient is uniformly bounded by the Hardy norm. This is a genuine
operator-unit-ball statement.

For the Li--Liu measure, which is the sum of the `alpha_N` and `beta`
boundary measures, apply (1.3)--(2.2) to the two canonical weighted copies.
Since `1+alpha_N` and `1+beta` stay in a fixed compact subset of `(0,infinity)`,
the constants are uniform in `N`.

## 3. Low Mellin frequencies amplify a parity-projected Ratios error

Suppose a differentiated **odd-character, or already parity-projected**
scalar Ratios error kernel `E_N(xi,zeta)` obeys

`|E_N(xi,zeta)|<=epsilon_N(1+|xi|+|zeta|)^B`           `(3.1)`

on `|xi|,|zeta|<=L_N`. Integrating it against two Hardy coefficient Mellin
amplitudes and using (2.2) gives

`|bilinear error|<<epsilon_N(1+L_N)^B||h||||k||`.      `(3.2)`

There is no net dimension, partition, or covering-number factor. On a
logarithmic height window `L_N asymp log N`, any fixed positive conductor
power saving absorbs the polynomial factor.

This removes one geometric operator-uniformity concern: on the low Mellin
band, a parity-projected scalar shift-uniform error amplifies to the Hardy
unit ball through the exact Volterra synthesis. An independently postulated
matrix-valued Ratios conjecture is unnecessary there.

The qualifier is essential. Gou--Wang--Xu assume an untwisted primitive
character average. Recovering the factor `chi(-1)` by the functional equation
introduces coefficients with exponential growth when the two Mellin heights
have opposite signs. Their special Goldbach beta weight cancels that growth;
the Volterra multiplier has only polynomial `1/|xi|` decay and does not.
Thus their published `RC_D` does not by itself provide (3.1) for an arbitrary
Hardy state. One needs either a direct odd-character Ratios estimate with
polynomial height growth or an additional beta-compatible factorization of
the Hardy amplitudes.

## 4. The three remaining arithmetic losses

The lemma does not by itself prove slow S.

First, the available untwisted Ratios hypothesis must be converted to an odd
or parity-projected error without the opposite-height exponential loss just
described.

Second, the source controls shifts only on a logarithmic height box. From
(2.1), the high-frequency Volterra multiplier has norm

`||1_(|xi|>L)V_c||_(2->2)<=1/sqrt(c^2+L^2)`.           `(4.1)`

At `L asymp log N` this gives one inverse logarithm. A separate centered
high-frequency estimate is still needed because the uncentered covariance
has polylogarithmic size.

Third, moving a product weight from endpoint scale `N` to `X=RN` multiplies
its Mellin transform on a displaced contour by a real power of `R`. Relative
to the main scale, the loss is `R^(2eta)` for denominator displacement
`eta`. With `R=N^(j-1)`, a fixed `eta` gives `N^(2eta(j-1))`; it is harmless
for any fixed `j` after choosing `eta` sufficiently small, but not uniformly
for `j=O(log log N)`. Appendix A of Gou--Wang--Xu explicitly retains a
positive power saving for the character/Goldbach argument, so its qualitative
moving-line result does not remove this loss.

## 5. Refined Ratios frontier

After `(HMI)`, the Ratios route to full slow S needs three additional
uniform statements:

1. a direct odd-character/parity-projected error with polynomial height
   growth, or a proved beta-compatible factorization for arbitrary Hardy
   amplitudes;
2. a centered high-Mellin-frequency bound beyond `C log N`;
3. quantitative Ratios uniformity as `eta` moves to `c/log N`, sufficient to
   keep `R^(2eta)` polylogarithmic through `j<=A log log N`.

The low-frequency Hardy amplification itself is now proved once the error is
in parity-projected polynomial-height form. This is weaker than `(PCB-RE)`
and locates a concrete analytic subproblem on which a Ratios/zero-spectral
proof can focus.

Primary source for the Ratios ranges:

https://arxiv.org/abs/2611.18825
