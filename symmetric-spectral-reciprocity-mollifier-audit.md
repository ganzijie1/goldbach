# Symmetric Spectral Reciprocity and the Mobius Mollifier

## 1. A genuine non-elementary interface

Yang's symmetric GL(2) spectral reciprocity relates two regularized fourth
moments.  For paired data, the original spectral side is nonnegative.  At an
unramified ideal `r`, Corollary 5.2 inserts the modified Hecke eigenvalue
`lambda_pi^*(r)`, and Theorem 10.3 bounds the resulting weighted fourth
moment.

This can encode a finite Mobius polynomial, but only after an exact Hecke
linearization.  For trivial central character, standard normalized Hecke
eigenvalues satisfy

`lambda_pi(m)lambda_pi(n)`

` =sum_(d|(m,n))lambda_pi(mn/d^2).`                  `(SSR1)`

Yang's modified eigenvalues obey, locally,

`lambda_pi(p^k)=sum_(0<=j<=k/2)p^(-j)`

`                    *lambda_pi^*(p^(k-2j)).`        `(SSR2)`

Thus for every finite polynomial

`M_pi=sum_n a_n lambda_pi(n)`                        `(SSR3)`

there are explicit coefficients `b_r(a)` such that

`|M_pi|^2=sum_r b_r(a)lambda_pi^*(r).`               `(SSR4)`

By linearity, `(SSR4)` turns a positive mollified fourth moment into a finite
linear combination of Yang's weighted fourth moments.  This is an actual
spectral-reciprocity interface; it does not identify the smooth determinant
variables in Pascadi's Theorem 5.3 with an automorphic AFE.

## 2. The norm that the published theorem loses

Take a dyadic Mobius polynomial of length `X`,

`a_n=mu(n)n^(-1/2-eta)W(n/X).`                       `(SSR5)`

Up to divisor powers,

`||a||_1<<X^(1/2-eta+epsilon)`,

`||a||_2^2<<X^(-2eta+epsilon).`                      `(SSR6)`

The Hecke and square-divisor convolutions in `(SSR1)--(SSR2)` give

`||b||_1<<X^(1-2eta+epsilon)`,

`||b||_2<<X^(-2eta+epsilon).`                        `(SSR7)`

The second estimate follows by the divisor bound before summing the two
input square norms.  It is the norm one would need a vector-valued
reciprocity estimate to preserve.

For fixed central character and bounded Archimedean window, the two relevant
terms of Yang's pointwise Theorem 10.3 have the schematic size

`J_r<<q^(1+epsilon)r^(-1/2+epsilon)`

`       +q^(1/2+theta+epsilon)r^(1/2+epsilon).`       `(SSR8)`

Here `theta=7/64`.  Since `(SSR4)` has `r` as large as `X^2`, summing `(SSR8)`
with `||b||_1` gives at the top dyadic layer

`q X^(-2eta+epsilon)`

` +q^(1/2+theta+epsilon)X^(2-2eta).`                 `(SSR9)`

The first term has no fixed power saving as `eta` tends to zero, and the
second is much larger than the Ratios family scale when
`X=q^rho`, `rho>=143/277`.  The sparse-prime amplifier in Yang's proof avoids
this cost; it does not state a long arbitrary-coefficient vector theorem.

## 3. Precise missing theorem

A useful new result would have to be a vector-valued symmetric reciprocity
estimate for

`sum_r b_r J_r`                                      `(SSR10)`

that preserves the `l2` mass in `(SSR7)`, handles twist levels through
`r<=X^2`, and retains the signed determinant/Poisson kernel before taking
absolute values.  A positive mollified fourth-moment upper bound alone does
not imply the missing centered factor `H=X/sqrt(q)`: it controls size, not
correlation with the determinant lift and the direct/swapped subtraction.

Therefore symmetric reciprocity supplies a credible architecture for a new
relative trace, but Theorem 10.3 does not prove the projected Li--Liu spectral
hypothesis.  Ordinary Strassen tensor prices can organize the coefficient
vector after `(SSR10)` exists; they cannot convert the pointwise `l1` summation
in `(SSR9)` into the required arithmetic `l2` estimate.

## 4. Primary source and verification

- L. Yang, *Symmetric Spectral Reciprocity for GL(2) and Uniform
  Subconvexity*, arXiv:2607.04476v2, Theorem A, Lemma 4.1, Corollary 5.2,
  and Theorem 10.3, `https://arxiv.org/abs/2607.04476`.

`verify_symmetric_reciprocity_mollifier.py` checks the prime-power Hecke
linearization, Yang's modified-eigenvalue conversion, arbitrary finite local
mollifier squares, and the exponent comparison in `(SSR9)`.
