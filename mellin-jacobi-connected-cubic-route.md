# Mellin--Jacobi Route for the Connected Cubic Kloosterman Frame

## 1. Objective

The connected Schur-cube target `(CSCF3)` asks for collective cancellation
among complete sixfold Kloosterman correlations.  This note diagonalizes
the one-copy Kloosterman transform first and obtains an exact dual target:
a cubic convolution on the character group whose apparent squared Jacobi
phase is a removable Gauss coboundary.  The true target is ordinary triple
convolution on a Gauss-rotated interval Mellin subspace.

The reduction and gauge equivalence are exact.  The resulting
Gauss-rotated restriction theorem is new and remains unproved.

## 2. Unitary Mellin conventions

Let `G=F_q^*`, `N=q-1`, with `q` prime.  For a function `f:G->C`, set

`fhat(chi)=N^(-1/2)sum_(h in G)f(h)conjugate(chi(h))`,  `(2.1)`

`f(h)=N^(-1/2)sum_chi fhat(chi)chi(h)`.                `(2.2)`

Put

`k(a)=K_q(a)/q`,

`(U_qf)(t)=sum_h k(th)f(h)`.                           `(2.3)`

Because `(2.3)` uses a product rather than a quotient, Mellin
diagonalization includes reflection.  If

`m_chi=sum_a k(a)conjugate(chi(a))`,                   `(2.4)`

then

`widehat(U_qf)(chi)=m_chi fhat(conjugate(chi))`.       `(2.5)`

Let

`tau(chi)=sum_(x in G)chi(x)e_q(x)`.                   `(2.6)`

Opening the Kloosterman sum and writing `a=xy` gives the exact multiplier

`m_chi=tau(conjugate(chi))^2/q`.                       `(2.7)`

For nonprincipal `chi`, `|m_chi|=1`; for the principal character,
`m_1=q^(-1)`.  Formula `(2.7)` is the Mellin proof of the near-unitarity in
the hypercontractive-spectrum module.

## 3. Sixth moment as a phased cubic convolution

Write

`c_chi=fhat(conjugate(chi))`,

`d_chi=m_chi c_chi`.                                  `(3.1)`

The Fourier transform of a pointwise cube is a normalized triple
convolution.  Parseval therefore gives

`||U_qf||_6^6=N^(-2)sum_eta |T_f(eta)|^2`,             `(3.2)`

where

`T_f(eta)=sum_(chi_1 chi_2 chi_3=eta)
           prod_(i=1)^3 m_(chi_i)c_(chi_i)`.           `(3.3)`

There is no inequality in `(3.2)`.  The sparse restriction target becomes

`sum_eta |T_f(eta)|^2 <<q^epsilon||f||_2^6`            `(JCR3)`

for `f` supported on an interval of length at most `q^(1/3-epsilon)`, or
only for the required Mobius/Heath--Brown coefficient classes.  Since
`N^2` is the outer normalization in `(3.2)`, `(JCR3)` is exactly
`||U_qP_I f||_6^6<<q^(-2+epsilon)||f||_2^6`.

## 4. Gauss phases become squared Jacobi phases

Extend every multiplicative character by zero at `0`.  Define the
three-variable Jacobi sum

`J_3(alpha,beta,gamma)
 =sum_(x+y+z=1)alpha(x)beta(y)gamma(z)`.                `(4.1)`

If `alpha beta gamma` is nonprincipal, the standard Gauss--Jacobi identity
is

`tau(alpha)tau(beta)tau(gamma)
 =J_3(alpha,beta,gamma)tau(alpha beta gamma)`.         `(4.2)`

Take `alpha_i=conjugate(chi_i)` and
`eta=chi_1chi_2chi_3!=1`.  Squaring `(4.2)` and using `(2.7)` gives

`prod_i m_(chi_i)
 =m_eta Theta(chi_1,chi_2,chi_3)^2`,                  `(4.3)`

where

`Theta(chi_1,chi_2,chi_3)
 =J_3(conjugate(chi_1),conjugate(chi_2),
      conjugate(chi_3))/q`.                            `(4.4)`

In the generic nondegenerate range `|Theta|=1`.  Thus, for every
nonprincipal output character,

`T_f(eta)=m_eta sum_(chi_1chi_2chi_3=eta)
 Theta(chi_1,chi_2,chi_3)^2 prod_i c_(chi_i)`.         `(4.5)`

The common phase `m_eta` disappears after taking the modulus.  However,
`(4.3)` also shows that the squared Jacobi phase is the exact coboundary

`Theta^2=prod_i m_(chi_i)/m_eta`.                      `(4.5a)`

Hence it can be removed by diagonal input/output gauges on the generic
nonprincipal block.  The arithmetic difficulty is the position of the
interval Mellin subspace after multiplication by the Gauss phases `m_chi`,
not equidistribution of `Theta^2` as an arbitrary kernel.  See
`jacobi-coboundary-gauge-audit.md`.

The principal output `eta=1` is not covered by `(4.2)`.  It cannot be
deleted, but it is already controllable in the full natural range.  The
Fourier product formula gives

`T_f(1)=N^(1/2)sum_t (U_qf)(t)^3`.                     `(4.6)`

The standard fixed-tuple trace-sheaf estimate for three Kloosterman factors
has square-root size: the odd tensor power has no invariant vector, even
when some dilation labels coincide.  With the normalization `(2.3)`,

`|sum_t U_q(th_1)U_q(th_2)U_q(th_3)|<<q^(-1)`.        `(4.7)`

Consequently

`|T_f(1)|^2
 <<q^(-1)H^3||f||_2^6`.                              `(4.8)`

Thus the principal channel is `O(||f||_2^6)` throughout
`H<=q^(1/3)`.  The open target is only the nonprincipal sum in `(4.5)`.

## 5. What this gains over the original expansion

The original sixth moment has six interval variables and one complete
Kloosterman parameter.  The Mellin form has three character variables with
one product constraint and a geometrically defined unit phase.  It offers
three possible tools.

1. **Character-group decoupling.**  Prove an `ell^2 x ell^2 x ell^2 ->
   ell^2` restriction bound for ordinary triple convolution on the
   Gauss-rotated `H`-dimensional Mellin image of interval-supported vectors.
2. **Geometric control of the rotated subspace.**  Use the Gauss multiplier
   and interval projector together; treating `Theta^2` alone as a random
   hypergeometric phase is invalid because of `(4.5a)`.
3. **Heath--Brown factorization.**  For the actual coefficient classes,
   insert the exact Dirichlet-convolution factors into `c_chi`; this retains
   products of short character polynomials rather than replacing them by
   arbitrary vectors.

The formulation also shows what does not work.  Since `|m_chi|=1` away
from the principal mode, pointwise Mellin diagonalization alone supplies no
small factor.  In fact the Jacobi phase is gauge-equivalent to ordinary
triple convolution, so unweighted phase equidistribution cannot supply the
missing operator saving.

## 6. Relation to the connected Schur cube

Expanding `sum_eta|T_f(eta)|^2` produces six characters.  Terms in which
the two character triples match through invariant contractions are the
Mellin image of the pairing block `D_A`; all other terms form the connected
block `C_A` from `(CSCF3)`.  Thus `(JCR3)` and `(CSCF3-mu)` are two bases for
the same pointed sixth-moment assertion.

The uniform operator theorem `(CSCF3)` is stronger: it bounds arbitrary
triple tensors after pairing subtraction.  `(JCR3)` only asks for the
diagonal cubic vector `c tensor c tensor c`, which is sufficient for
`(WSK6)` and may be substantially easier.

## 7. Remaining theorem

The exact coefficient-sensitive target is:

**Gauss-rotated cubic restriction theorem.**  For every coefficient vector `f` in
the finite Heath--Brown/Mobius classes supported on `I`, `|I|=q^(1/5+o(1))`,
the nonprincipal sum in `(4.5)` obeys

`sum_(eta!=1)|T_f(eta)|^2<<q^epsilon||f||_2^6`.        `(JCR3-mu)`

The principal term is then added using `(4.8)`.

Six copies of `(JCR3-mu)` feed the existing common-parameter Holder
argument and retain the same formal `omega<1/10` ceiling.  No cited theorem
currently proves `(JCR3-mu)`.

## 8. Nearby Jacobi-sum literature

Lu--Zheng--Zheng prove equidistribution of normalized multivariate Jacobi
sums when at least two character sets are sufficiently large.  Lu--Zheng
later obtain explicit conditions such as one set of size
`q^(1/2+epsilon)`, or a product of two set sizes exceeding `q`.  Xi improves
the two-variable result to one character set above `q^(1/2+epsilon)` and a
second above `q^epsilon`, using Katz hypergeometric-sum bounds.

Those theorems establish unweighted phase equidistribution over Cartesian
sets of characters.  They cannot imply `(JCR3-mu)` for a more basic reason:
on the product constraint the squared phase is the separable coboundary
`(4.5a)`.  After a unitary gauge change their linearized kernel is the
ordinary product-incidence matrix with exactly the same singular values.
A useful large sieve must retain the Gauss-rotated interval subspace, not
merely average Jacobi phases over character sets.

Primary references:

- Qing Lu, Weizhe Zheng and Zhiyong Zheng, *On the distribution of Jacobi
  sums*, arXiv:1305.3405.
- Ping Xi, *Equidistributions of Jacobi sums*, arXiv:1809.04286.
- Qing Lu and Weizhe Zheng, *On the distribution of multivariate Jacobi
  sums*, arXiv:2005.14358.

## 9. Verification

`verify_mellin_jacobi_connected_cubic.py` verifies `(2.5)--(2.7)`, the
sixth-moment identity `(3.2)`, direct finite-field Jacobi sums in `(4.1)`,
the nonprincipal phase factorization `(4.3)`, and the exact principal
identity `(4.6)` over sampled prime fields.  The exponent in `(4.8)` uses
the published fixed-tuple square-root theorem; the program checks its
normalization but does not replace that theorem.  None of these checks
verifies `(JCR3-mu)`.
