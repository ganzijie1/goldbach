# Post-Transform THCC Interface Audit

## 1. Question

The two-leg canonical-correlation target `(THCC)` asks for

`kappa(A_c,B_c)<<H^(-1)q^(-omega+epsilon)`,            `(PTI1)`

where `X=q^rho`, `H=X/sqrt(q)`, and the direct, swapped, Poisson-zero and
Eisenstein components are removed before absolute values.  This note checks
three plausible ways of deriving `(PTI1)` by combining the strongest
available non-elementary inputs:

1. Yang's symmetric spectral reciprocity with Pascadi's level-averaged
   exceptional large sieve;
2. completion to Blomer--Pascadi bilinear Kloosterman sums;
3. a Hilbert-valued Fouvry--Kowalski--Michel Mobius--trace theorem.

All three interfaces are genuine, but their published or coefficient-blind
forms retain a precise loss that prevents `(PTI1)`.

## 2. Yang reciprocity is linear before the estimate

Yang's Corollary 5.2 inserts `conjugate(lambda_pi^*(r))` into a positive
fourth-moment spectral measure.  The exact reciprocity formula is linear in
the local Hecke test indexed by `r`.  Hence the finite identity

`|sum_n a_n lambda_pi(n)|^2
 =sum_r b_r(a)lambda_pi^*(r)`                          `(PTI2)`

may be inserted before reciprocity.  This is stronger than merely applying
Theorem 10.3 one `r` at a time: the original spectral side remains a positive
mollified fourth moment.

The subsequent published estimate is nevertheless pointwise in `r`.  On a
dyadic layer its schematic terms are

`J_r<<q^(1+epsilon)r^(-1/2)
       +q^(1/2+theta+epsilon)r^(1/2)`.                `(PTI3)`

Summing `(PTI3)` uses `sum_r|b_r|`; the exact formula itself does not provide
an `l2` estimate for the signed correction and dual terms.

Yang's square-level concentration does not automatically repair this.  It
identifies the dominant conductor strata of the dual spectrum, but a scalar
linear combination of nonnegative masses on orthogonal strata still has
dual norm `l1` unless a second moment across the strata is proved.

## 3. Pascadi's level average retains `l1`

Pascadi Theorem 4.1 allows a level-dependent additive phase and complex
weights `w_(r,t)`.  Its right side is proportional to

`||w||_1=sum_(r,t)|w_(r,t)|`,                         `(PTI4)`

and its incidence parameter `W` is also defined using `|w_(r,t)|`.  Taking
`w_r=b_r` therefore does not convert `(PTI3)` from `l1` to `l2`.  The theorem
controls a first moment of positive spectral squares; Cauchy across levels
would require a second moment of those squares, or a double-Kuznetsov
estimate, which is not part of Theorem 4.1.

Thus Yang plus the published level-averaged exceptional large sieve gives a
valid joint architecture but no new exponent for `(THCC)`.  A useful theorem
would have to estimate the **centered signed** level covariance before
replacing `w` by `|w|`.

## 4. Fixed-modulus Kloosterman completion is maximally unbalanced

For a prime `v` and nonzero `c`, exact additive completion gives

`e_v(c bar(u))
 =v^(-1) sum_(m mod v) S(-m,c;v)e_v(mu)`.             `(PTI5)`

After completing the long Mobius variable `u asymp v`, its Fourier
frequency `m` occupies a full interval of length

`M=v`.                                                `(PTI6)`

The product frequency `a=jk` has length

`N=H^2<<v`.                                          `(PTI7)`

Blomer--Pascadi Theorem 5.5 bounds the resulting bilinear Kloosterman form
by `||alpha||||beta||v^(1+o(1)) H_BP(M,N,v)`.  But its displayed factor
contains

`(M^(1/15)+N^(1/15))/v^(1/15)`.                      `(PTI8)`

At `M=v`, `(PTI8)>=1` identically.  Therefore the theorem gives no power
saving in this completed geometry.  The critical `v^(-1/32)` saving applies
when both Kloosterman arguments have length about `sqrt(v)`; it cannot be
copied to `(PTI6)--(PTI7)`.

This pinpoints the role of the Mobius coefficient: a smooth long leg would
have rapidly decaying Fourier support, while the Mobius leg fills the whole
dual modulus.

## 5. Exact correlation of the inverse-phase family

It remains tempting to vectorize the Fouvry--Kowalski--Michel theorem over
the product parameter.  For a finitely supported coefficient vector
`gamma=(gamma_a)`, define on `F_p^*`

`K_gamma(x)=sum_a gamma_a e_p(a bar(x))`.              `(PTI9)`

The complete Type-II correlation used in FKM is exactly

`C_gamma(m_1,m_2,h)
 =sum_(z!=0) conjugate(K_gamma(m_1z))K_gamma(m_2z)e_p(hz)`

` =sum_(a,b) conjugate(gamma_a)gamma_b
   S(h,b bar(m_2)-a bar(m_1);p)`.                     `(PTI10)`

For `h=0`, Ramanujan orthogonality gives

`C_gamma(m_1,m_2,0)
 =p sum_(b bar(m_2)=a bar(m_1))
      conjugate(gamma_a)gamma_b
   -|sum_a gamma_a|^2`.                              `(PTI11)`

The exceptional relation is now a multiplicative permutation of the whole
parameter vector, not a bounded exceptional set.  Consequently the fixed-
sheaf FKM proof does not Hilbert-vectorize for free.

There is also an exact fourth-moment obstruction.  If

`hat(gamma)(y)=sum_a gamma_a e_p(ay)`,

then

`sum_(y mod p)|hat(gamma)(y)|^4
 =p E_+^(p)(gamma)`,                                  `(PTI12)`

where

`E_+^(p)(gamma)=sum_(a+b=c+d mod p)
 gamma_a gamma_b conjugate(gamma_c gamma_d)`.         `(PTI13)`

For the normalized flat rectangular product coefficient

`gamma_a=H^(-1) # {(j,k) in [H,2H)^2:jk=a}`,          `(PTI14)`

assume `p>8H^2`, so modular and integer additive relations agree on the
support.  Then

`sum_a gamma_a=H`,                                   `(PTI15)`

and `gamma*gamma` is supported on `O(H^2)` integers.  Cauchy--Schwarz gives

`E_+(gamma)=||gamma*gamma||_2^2
 >=||gamma*gamma||_1^2/O(H^2)
 >>H^2`.                                             `(PTI16)`

Hence the completed family has fourth moment at least `cpH^2`.  Any
coefficient-blind Type-II argument that applies Cauchy and then controls the
complete correlations through `(PTI12)` necessarily loses at least `H`.
This is exactly the factor that `(MTF-V)` was supposed to remove.

The stronger FKM Type-`I_2` exponent does not change the conclusion.  Its
scalar `p^(-1/8)` saving can pay two factors of `H` while

`H^2<p^(1/8)`,                                       `(PTI17)`

which corresponds to `rho<8/15`; the Type-II family correlation remains the
bottleneck before the proposed `rho<12/23` vector range is reached.

## 5a. The 2025 composite-modulus bilinear bounds do not reach this aspect

Pascadi's nonabelian-amplification theorem and the independent
Milicevic--Qin--Wu theorem substantially improve bilinear Kloosterman sums
for arbitrary composite moduli.  They do not cover the completed geometry
`(PTI6)--(PTI7)`.

For Pascadi's general Theorem 7.8, put

`M=c`, `N=H^2=c^n`, `n=(2rho-1)/rho=2-1/rho`.       `(PTI19)`

One displayed factor in that theorem is

`c^((1-delta)/6) N^(-1/3)`, `0<=delta<=1/24`.       `(PTI20)`

It can save only if `n>(1-delta)/2>=23/48`.  In the
present range `rho<=8/15`, one has `n<=1/8`, so `(PTI20)` grows by a fixed
power.  The square-root-length special case is therefore inapplicable, and
the modulus-averaged corollary sums the absolute value of every modulus
block, discarding `mu(c)`.

Milicevic--Qin--Wu Theorem 1.1 requires, after orienting the two variables,

`M<=N c^(1/4)`.                                      `(PTI21)`

With `{M,N}={c,H^2}`, this forces `n>=3/4`, again disjoint from `(PTI19)`.
Their balanced threshold near `c^(10/21)` does not address a full-length
leg paired with the very short product leg `H^2`.

Thus both new theorems confirm that composite-modulus factorization is a
real source of cancellation, but neither removes the maximally unbalanced
full-frequency obstruction in this problem.

## 6. Surviving analytic target

The audit does not rule out a theorem using the actual Mobius and modulus
weights.  It rules out obtaining it from any of the following local steps:

- pointwise Yang twists followed by absolute summation;
- Pascadi's existing `||w||_1` level average;
- full additive completion followed by the published fixed-modulus
  Kloosterman-sum bound;
- a coefficient-blind Hilbert-valued FKM Type-II argument.

The remaining possibility must keep all three sources of sign together:

`mu(v)`, `mu(u)`, and the centered Ratios direct/swapped subtraction,      `(PTI18)`

while averaging the product-frequency register and varying modulus before
local absolute values.  Equivalently, one needs a signed two-modulus
relative trace or double-Kuznetsov covariance whose geometric side subtracts
the permutation correlations `(PTI11)` and whose cuspidal side proves the
principal-angle estimate `(PTI1)`.

This is a smaller and more precise target than a generic vector-valued trace
theorem, but it is not presently proved.

## 7. Primary sources

- L. Yang, *Symmetric Spectral Reciprocity for GL(2) and Uniform
  Subconvexity*, arXiv:2607.04476v2, Corollary 5.2, Theorems 10.3 and 10.7,
  `https://arxiv.org/abs/2607.04476`.
- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917v1, Theorem 4.1,
  `https://arxiv.org/abs/2611.34917`.
- V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via
  quadratic characters*, arXiv:2607.24311v1, Theorem 5.5,
  `https://arxiv.org/abs/2607.24311`.
- E. Fouvry, E. Kowalski and P. Michel, *Algebraic trace functions over the
  primes*, arXiv:1211.6043v3, Theorems 1.7, 1.16 and 1.17,
  `https://arxiv.org/abs/1211.6043`.
- A. Pascadi, *Non-abelian amplification and bilinear forms with
  Kloosterman sums*, arXiv:2511.08445v2, Theorems 1.1 and 7.8,
  `https://arxiv.org/abs/2511.08445`.
- D. Milicevic, X. Qin and X. Wu, *Bilinear forms with Kloosterman sums and
  moments of twisted L-functions*, arXiv:2511.07550v1, Theorem 1.1,
  `https://arxiv.org/abs/2511.07550`.

## 8. Verification

`verify_post_transform_thcc_interfaces.py` checks exact finite-field
completion, `(PTI10)--(PTI12)`, the rectangular energy lower bound, the
full-frequency obstruction `(PTI8)`, the composite-modulus exclusions
`(PTI19)--(PTI21)`, and all exponent thresholds.
