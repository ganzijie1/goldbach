# Mobius Parallelogram Mixing Frontier

## 1. Exact second-moment opening

Let `f_X` be a real sequence supported on a dyadic interval of length `X`,
extended by zero, and put

`C_X(a)=sum_n f_X(n)f_X(n+a)`.                         `(PM1)`

For `2<=A<=X`, define the triangular collision energy

`P_A(f_X)=sum_(a=1)^(A-1)(A-a)|C_X(a)|^2`.           `(PM2)`

Opening the square gives the exact three-variable parallelogram identity

`P_A(f_X)=sum_(a=1)^(A-1)(A-a) sum_(n,m)`

` f_X(n)f_X(n+a)f_X(m)f_X(m+a)`.                     `(PM3)`

The four affine forms in variables `(n,m,a)` have linear parts

`l_1=(1,0,0), l_2=(1,0,1), l_3=(0,1,0), l_4=(0,1,1)`. `(PM4)`

Every pair is linearly independent over `Q`.  The only relation is the
parallelogram relation

`l_1+l_4=l_2+l_3`.                                   `(PM5)`

This is a genuine improvement over the original two-form system
`n,n+a`: after the second moment is opened, the fixed-reflection degeneracy
has disappeared.

## 2. Diagonal and random scale

The contribution of `n=m` is

`D_A(f_X)=sum_(a=1)^(A-1)(A-a)sum_n |f_X(n)|^2|f_X(n+a)|^2`. `(PM6)`

For `|f_X|<=1`, one has `0<=D_A(f_X)<=A^2X/2`.  In the normalized form
factor of `mobius-autocorrelation-form-factor.md`, the extra factor `A`
in `(PM2)` is removed; equivalently the desired scale is

`P_A(mu_X) << A^2 X^(1+epsilon)`.                    `(PM7)`

Indeed, `(PM7)` is exactly the triangular version of `(CSG)/(MAQE)`.
For independent Rademacher signs,

`E |C_X(a)|^2=X-a`,                                  `(PM8)`

so `E P_A` is of order `A^2X`.  Thus `(PM7)` asks for the diagonal/random
scale, not merely an unspecified saving over the `A^2X^2` trivial bound.

All equal-value strata are harmless at this scale.  For `a>0`, a collision
among the four values can occur only on

`n=m`, `n=m+a`, or `n+a=m`.                           `(PM9)`

Their total weighted cardinality is `O(A^2X)`.  The new arithmetic target
can therefore be stated on the complement of `(PM9)`:

`|sum_(a<A)(A-a) sum_(n,m generic)`

` mu(n)mu(n+a)mu(m)mu(m+a)| << A^2 X^(1+epsilon)`.   `(ADPM)`

Call this **anisotropic diagonal-scale parallelogram mixing**.  It is a
four-point statement, but the averaging has exactly the geometry needed by
the character-diagonal collision in the Ratios route.

## 3. Audit of the 2026 short-interval theorem

Matomaki--Pandey--Pliego--Teravainen--Wang prove higher-order uniformity of
`Lambda-Lambda_X^sharp` on intervals of length

`H>=X^(3/5+epsilon)`,                                 `(PM10)`

and nilsequence discorrelation for `mu` on the same scale.  Their local
linear-equations theorem assumes pairwise independent linear parts.  The
system `(PM4)` passes that algebraic test.

It nevertheless does not prove `(ADPM)`, for two independent reasons.

First, their convex body is contained in an isotropic cube of side `H`.
After the long `n,m` directions are partitioned into boxes, the short
`a`-direction still has side `A`, so the theorem requires `A>=X^(3/5+eps)`.
In the Ratios application

`A=H_R^2=X^2/q=X^(2-1/rho)`,                          `(PM11)`

where `143/277<rho<2/3`.  Hence

`X^(9/143+o(1))<A<X^(1/2)`.                          `(PM12)`

The complete required window lies below `X^(3/5)`.

Second, Gowers uniformity or nilsequence discorrelation supplies a
qualitative or arbitrary-logarithmic relative saving.  Applied boxwise,
that scale is at best

`A^2 X^2/log^B X`,                                   `(PM13)`

whereas `(ADPM)` needs `A^2X^(1+epsilon)`.  For every fixed `B`, `(PM13)`
misses by essentially `X/log^B X`.  Lowering the interval exponent alone
would therefore still not close the argument; one also needs a
diagonal-sensitive power-scale theorem.

The source was audited at theorem, proof and limiting-case level.  In
particular, its Section 1.5 identifies the four length-`X^(1/4+o(1))`
Dirichlet-polynomial large-value configuration that blocks improvement
past `3/5` with current inputs.

### Almost-all intervals do reach the length, but not the precision

Matomaki--Radziwill--Tao--Teravainen--Ziegler prove average-in-the-base-point
Gowers uniformity for Liouville, and likewise Mobius, whenever the interval
length is `X^theta` for any fixed `theta>0`.  This does cover the full
polynomial window `(PM12)`.  It does not imply `(ADPM)`.

To see the additional obstruction exactly, partition the support into
`B asymp X/A` consecutive blocks `I_b` and put

`c_b(a)=sum_(n in I_b) f_X(n)f_X(n+a)`.               `(PM15)`

Then `C_X(a)=sum_b c_b(a)`.  Define the positive semidefinite block Gram
matrix

`G_(bc)=sum_(a=1)^(A-1)(A-a)c_b(a)conjugate(c_c(a))`. `(PM16)`

The global and block-local energies are exactly

`P_A=1^*G1`, `L_A=Tr G`.                              `(PM17)`

Average local `U^2` information controls an object of the shape `L_A`.
Even a hypothetical random-scale bound `L_A<<A^2X^(1+epsilon)` gives only

`P_A<=B L_A<<A X^(2+epsilon)`                         `(PM18)`

by Cauchy--Schwarz, losing the factor `B=X/A`.  Let
`u=B^(-1/2)1`.  What is additionally required is the pointed isotropy bound

`kappa_block:=B <G u,u>/Tr(G)=P_A/Tr(G)<<X^epsilon`.  `(BPI)`

The isotropic benchmark is `kappa_block` of constant size, while the
unconditional positive-semidefinite bound is `kappa_block<=B`.  Thus the
almost-all short-interval theorem solves neither the random-scale rate
(`U^2` must reach its diagonal floor, not just `o(1)`) nor the coherence of
different base-point blocks.  The long difference variable `d=m-n` in
`(PM14)` is exactly this missing cross-block covariance.

## 4. What a usable theorem must retain

A successful dispersion theorem must do all of the following in one
estimate:

1. retain the anisotropic range `A<=X^(1/2)`;
2. subtract the collision hyperplanes before taking absolute values;
3. gain a full factor `X^(1-o(1))` over volume-scale uniformity;
4. allow the triangular weight `(A-a)` and dyadic endpoint smoothings;
5. remain uniform for `A>=X^(9/143+epsilon)`.

This points to a two-dimensional dispersion or relative trace formula, not
another direct application of an ordinary Gowers norm.  With `d=m-n`, the
generic core is

`sum_(a<A)(A-a)sum_(n,d) mu(n)mu(n+a)mu(n+d)mu(n+d+a)`. `(PM14)`

The long `d` average is the extra variable on which a delta/Kuznetsov,
large-values, or function-field Frobenius analogue would have to act.  Any
candidate theorem should be tested directly against `(ADPM)`, rather than
against fixed-shift Chowla alone.

## 5. Tropical and tensor placement

Ordinary tropicalization records only whether the four Mobius values in
`(PM14)` vanish and the common valuation of the surviving terms.  Almost
all generic summands have the same valuation.  Signed tropical or
hyperfield refinements can record their individual signs, but hyperaddition
does not provide the quantitative `X^(1-o(1))` cancellation in `(ADPM)`.
Thus tropical geometry can classify dominant strata and collision
hyperplanes, but cannot supply the required mixing estimate.

Once `(ADPM)` is proved, the centered shift Gram identity converts it into
`(MAQE)`, and the product-shift module converts that into the required
character-diagonal principal-angle bound for `rho<2/3`.  OpenAI Euclidean
tensor geometry may then route the already bounded connector.  Its positive
price cannot prove `(ADPM)` before the signed four-point sum is estimated.

This closes only the diagonal product-shift collision.  The off-diagonal
PBK/Kloosterman covariance `(THCC)` remains a separate obligation.

## 6. Primary source and verification

- K. Matomaki, M. Pandey, J. Pliego, J. Teravainen and M. Wang,
  *Higher order uniformity of the primes and cancellation of the Mobius
  function in shorter intervals*, arXiv:2610.09567,
  `https://arxiv.org/abs/2610.09567`.
- K. Matomaki, M. Radziwill, T. Tao, J. Teravainen and T. Ziegler,
  *Higher uniformity of bounded multiplicative functions in short intervals
  on average*, arXiv:2007.15644,
  `https://arxiv.org/abs/2007.15644`.

`verify_mobius_parallelogram_mixing.py` checks `(PM3)`, the diagonal split,
the collision-hyperplane classification, pairwise independence in `(PM4)`,
the exact block-Gram identities `(PM15)--(PM18)`, the Rademacher expectation
`(PM8)`, and the exponent endpoints in `(PM12)`.
