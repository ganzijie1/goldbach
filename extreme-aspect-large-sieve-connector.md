# Extreme-Aspect Large-Sieve Operator Connector

## 1. Setup

Let `2<=A<=B`, `a asymp A`, `b asymp B`, and, for a fixed `C`,

`2(A+B)<=n<=C AB`.                                      `(1.1)`

For coprime `a,b`, Popoviciu gives

`E_n(a,b)
 =-psi((n bar(b)-1)/a)-psi((n bar(a)-1)/b)`.           `(1.2)`

Let `mathcal E_(n;A,B)` be the corresponding rectangular matrix. Its
entrywise trivial operator scale is `(AB)^(1/2)`.

## 2. Residue-function large-sieve lemma

For each `a`, let `f_a` be any function of absolute value at most one on
`(Z/aZ)^*`. Then the matrix

`F_(a,b)=1_((a,b)=1)f_a(b mod a)`                       `(2.1)`

satisfies

`||F||_(l2(B)->l2(A))
 <<(A^2+B)^(1/2)(AB)^epsilon`.                         `(2.2)`

Indeed, expand

`f_a(r)=sum_(chi mod a)c_(a,chi)chi(r)`,               `(2.3)`

with normalized Fourier coefficients. Parseval gives

`sum_chi |c_(a,chi)|^2
 =(1/phi(a))sum_(r mod a)^*|f_a(r)|^2<=1`.             `(2.4)`

For arbitrary `beta`, Cauchy--Schwarz in the character coordinate gives

`sum_(a asymp A)|sum_(b asymp B)F_(a,b)beta_b|^2
 <=sum_(a asymp A)sum_(chi mod a)
   |sum_(b asymp B)beta_b chi(b)|^2`.                  `(2.5)`

The multiplicative large sieve, with the routine imprimitive-character
divisor loss absorbed by `(AB)^epsilon`, bounds (2.5) by

`(A^2+B)(AB)^epsilon||beta||_2^2`.                     `(2.6)`

This proves (2.2), uniformly for every subrectangle of the two dyadic
ranges.

The first sawtooth in (1.2) is directly of the form (2.1), so it already has
the bound (2.2).

## 3. Reciprocal sawtooth with a smooth Schur weight

For the second sawtooth, additive reciprocity gives

`e(h(n bar(a)-1)/b)
 =e(-h n bar(b)/a) w_h(a,b)`,                           `(3.1)`

where

`w_h(a,b)=e(h(n/a-1)/b)`.                              `(3.2)`

Since `n/(AB)<<_C1`, the scaled first derivatives of `w_h` are `O_C(h)`
and its scaled mixed derivative is `O_C(h+h^2)`. Hence its two-dimensional
Hardy--Krause variation is

`V_HK(w_h)<<1+h^2`.                                    `(3.3)`

The phase `e(-h n bar(b)/a)` is a bounded residue function of `b mod a`.
Two-dimensional partial summation, using (2.2) uniformly on subrectangles,
therefore gives

`||1_((a,b)=1)e(-h n bar(b)/a)w_h(a,b)||
 <<(1+h^2)(A^2+B)^(1/2)(AB)^epsilon`.                 `(3.4)`

## 4. Vaaler optimization

Use Vaaler's degree-`H` approximation to the second `psi`. The main Fourier
coefficients are `O(1/h)`. The positive Fejer error has zero coefficient
`O(1/H)` and nonzero coefficients `O(1/H)`. Applying (3.4) to the main and
nonzero error modes, and Cauchy--Schwarz to the zero mode, yields

`||mathcal E_(n;A,B)||
 <<(AB)^epsilon [L H^2+(AB)^(1/2)/H]`,                 `(4.1)`

where

`L=(A^2+B)^(1/2)`.                                     `(4.2)`

The first sawtooth contribution `O(L)` is absorbed for `H>=1`. Choose

`H asymp ((AB)^(1/2)/L)^(1/3)`                         `(4.3)`

when the right side is at least two; otherwise (4.1) reverts to the trivial
bound. We obtain

`||(AB)^(-1/2)mathcal E_(n;A,B)||
 <<(AB)^epsilon [L/(AB)^(1/2)]^(1/3)`.                `(ELS)`

Consequently,

`||(AB)^(-1/2)mathcal E||
 <<(AB)^epsilon (A/B)^(1/6)`, if `A<=B<=A^2`,          `(4.4)`

and

`||(AB)^(-1/2)mathcal E||
 <<(AB)^epsilon A^(-1/6)`, if `B>=A^2`.                `(4.5)`

## 5. Uniform hyperbolic connector

Write `B=AR`, `R>=1`. The DFI connector from
`moderately-unbalanced-dfi-connector.md` gives

`A^(-1/66)R^(5/66+epsilon)`,                           `(5.1)`

while (4.4) gives `R^(-1/6+epsilon)` for `R<=A`. They are
equal at

`R=A^(1/16)`,                                          `(5.2)`

where both have size `A^(-1/96)`. For `R>=A`, (4.5) is stronger. Taking the
better of the DFI and large-sieve estimates proves the arbitrary-coefficient
operator bound

`||(AB)^(-1/2)mathcal E_(n;A,B)||
 <<_epsilon A^(-1/96+epsilon)`                         `(UHC)`

uniformly for every `A<=B` in the hyperbolic and super-hyperbolic regime
(1.1). In particular, the bound becomes no weaker when `AB/n` grows.

This removes both aspect ratio and the large-divisor/short-cofactor range as
obstructions for a single centered Popoviciu connector. If `A+B>n`, then
`C_n(a,b)=0`; only the explicit separable area/boundary terms remain. The
remaining issues are to extract the connector inside every coupled trace
pattern, preserve the global model subtraction, and treat the small-product
boxes `AB<<n`.
