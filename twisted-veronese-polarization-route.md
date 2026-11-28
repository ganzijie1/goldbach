# Twisted Veronese Polarization Route

## 1. The original common-parameter form is signed

The Goldbach common-parameter expression contains a nonzero additive
twist.  In the normalized Kloosterman notation it asks for

`T_lambda(a_1,...,a_6)`
` =sum_(t in F_q)e_q(lambda t)prod_(j=1)^6 (U_q a_j)(t)`, `(TV1)`

where `lambda!=0` and `U_q(t,h)=K_q(th)/q`.  The sufficient target is

`|T_lambda(a_1,...,a_6)|`
` <<q^(-2+epsilon)prod_j||a_j||_2`.                    `(TV2)`

This is not the positive sixth moment used in `(KSR6)`.  Holder replaces
`(TV1)` by that stronger positive problem and discards the additive twist.

## 2. Complex polarization removes the six different weights

Let

`P_lambda(a)=T_lambda(a,a,a,a,a,a)`
` =sum_t e_q(lambda t)(U_qa(t))^6`.                    `(TV3)`

For every symmetric six-linear form over the complex numbers, the signed
polarization identity gives

`T(x_1,...,x_6)=1/(2^6 6!) sum_(eps_j=+-1)`
` (prod_j eps_j) P(sum_j eps_j x_j)`.                  `(TV4)`

Consequently

`||T||_injective <=(6^6/6!) sup_(||a||_2<=1)|P(a)|`.  `(TV5)`

The constant is absolute.  Thus the diagonal estimate

`|P_lambda(a)|<<q^(-2+epsilon)||a||_2^6`              `(TV6)`

implies the full six-weight statement `(TV2)`.  Different dyadic intervals
can be embedded in their common coefficient Hilbert space before applying
polarization.

## 3. Exact sixfold-convolution identity

Extend `a` by zero to `F_q` and use the unitary negative additive Fourier
transform

`b(v)=q^(-1/2)sum_h a(h)e_q(-hv)`.                    `(TV7)`

Define

`c(0)=0`, `c(x)=b(x^(-1))` for `x!=0`.                `(TV8)`

One-coordinate orthogonality gives the exact factorization

`U_qa=F_q^- c`.                                       `(TV9)`

It includes `t=0`: both sides there equal `-q^(-1)sum_h a(h)`.  Since a
unitary Fourier transform converts sixfold additive convolution into
`q^(5/2)` times a sixth power, orthogonality in `t` gives

`P_lambda(a)=q^(-2)(c*c*c*c*c*c)(lambda)`.            `(TV10)`

Hence `(TV6)` is exactly the pointwise nonlinear uncertainty principle

`|(c^(star 6))(lambda)|<<q^epsilon||a||_2^6`,
`lambda!=0`, `c=Inv(F_q^-a)`.                          `(TV11)`

By contrast, the untwisted positive estimate `(KSR6)` is equivalent, up
to the same normalization, to

`||c*c*c||_2^2<<q^epsilon||a||_2^6`.                  `(TV12)`

Thus `(TV11)` asks for one nonzero convolution coefficient, while
`(TV12)` asks for the full additive energy.  The former is strictly the
right target for `(TV1)`.

## 4. Geometric meaning of the nonzero twist

Expanding `(TV3)` in the physical labels gives

`q^(-6)sum_h a(h_1)...a(h_6)`
`       sum_t e_q(lambda t)prod_j K_q(th_j)`.          `(TV13)`

The inner sum is the linearly constrained Kloosterman family studied by
Ebadi, up to the explicit `q` normalization and lower-weight term.  The
companion papers arXiv:2610.03081v3 and arXiv:2610.04099v2 determine its
cohomology, boundary monodromy and large geometric monodromy.

The nonzero additive twist also suppresses the invariant pairing block.
In normalized trace variables its constant contribution is multiplied by

`sum_(t!=0)e_q(lambda t)=-1`,

so it has scale `q^(-3)W_H`, rather than the `q^(-2)W_H` main term in the
positive sixth moment.  A fixed non-pairing label tuple still has Deligne
scale `q^(-5/2)`.  Absolute summation over `H^6` weighted labels gives
`q^(-5/2)H^3`; at `H=q^(1/5)` this is `q^(-19/10)`, leaving only a
`q^(1/10)` gap to `(TV6)`.

## 5. Finite diagnostic

Direct complex-sphere optimization for `I=[H,2H)`, `H=round(q^(1/5))`,
and `lambda=1` gives the following sampled values of
`q^2 sup_(||a||_2=1)|P_lambda(a)|`:

`(q,H)=(1009,4): 3.001408`,

`(5003,5): 2.243624`,

`(20011,7): 1.246685`.

These diagnostics are consistent with `(TV6)` and are substantially
smaller than the corresponding positive sixth-moment values near `14`.
They are not a proof and the numerical optimizer supplies only lower bounds
for the true suprema.

## 6. Remaining theorem and route comparison

Call `(TV11)` the **twisted inverse-Fourier sixfold flattening theorem**
`(TIF6)`.  It is sufficient for the common-parameter Goldbach block by
polarization.  It is weaker than each of the previously isolated uniform
targets:

`(KSR6) => (TIF6)`, and `(CSCF3) => (KSR6)`.

The current published inputs do not prove `(TIF6)`.  Ebadi proves complete
unweighted moments and monodromy, not a coefficient-sensitive short-box
bound.  Bourgain--Garaev controls reciprocal sums of interval sets, whereas
`c` in `(TV8)` is an inverse-permuted Fourier polynomial.  FKMS Type II
controls a one-dimensional product kernel and its direct large-value use
misses the required exponent.

Nevertheless `(TIF6)` is now the narrowest exact arithmetic target found
for the signed common-parameter route.  It avoids both the artificial
entangled vectors of the full Schur-cube relaxation and the full-energy
cost of the positive sixth moment.

## 7. Verification

`verify_twisted_veronese_polarization.py` checks `(TV4)`, `(TV9)--(TV10)`
over sampled prime fields, including the `t=0` row and cyclic convolution
normalization.  It does not prove `(TIF6)`.
