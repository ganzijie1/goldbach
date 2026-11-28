# Coefficient-Sensitive Type-II Convolution Region

## 1. Keep the product factorization before residue grouping

Let `q` be a modulus and consider the completed one-swap block

`T=sum_z gamma_z sum_m alpha_m sum_h v_h S(zm,h;q)`, `(CT1)`

where `z,m` are units modulo `q`, the three sequences are supported on
dyadic intervals of lengths

`C=q^(kappa+o(1))`, `M=q^(mu+o(1))`, `H=q^(nu+o(1))`. `(CT2)`

Put `U=CM=q^(rho+o(1))`, where `rho=kappa+mu`, and retain the
multiplicative convolution

`A_u=sum_(zm=u) gamma_z alpha_m`.                    `(CT3)`

If `D` is the largest number of representations `u=zm` in the two chosen
intervals, Cauchy--Schwarz on each product fiber gives the exact estimate

`||A||_2^2 <= D ||gamma||_2^2 ||alpha||_2^2`.        `(CT4)`

Here `D<=max_(u<=4CM) tau(u)=q^o(1)` whenever `CM=q^O(1)`.  This is the
coefficient-sensitive step missing from the fiberwise completion
polytope: the outer variables are not replaced by an arbitrary residue
vector, and there is no `||gamma||_1/||gamma||_2=C^(1/2)` loss.

The argument uses product localization, not a special unproved Mobius
cancellation.  It therefore applies in particular to the actual Mobius
reciprocal coefficients.

## 2. The grouped critical region is proved

Blomer--Pascadi Theorem 1.1 states, uniformly for every modulus, that the
Kloosterman matrix on two intervals of lengths at most `sqrt(q)` has
operator norm

`q^(1-1/32+o(1))`.                                  `(CT5)`

Apply `(CT5)` to the variables `u,h` and use `(CT4)`.  The coprimality
condition in their theorem is automatic because `u` is a unit.  After the
factor `q^(-1)` from completion and Parseval
`||v||_2<=sqrt(q)||beta||_2`, this gives

`|T_completed| <= q^(1/2-1/32+o(1))`

` *||gamma||_2||alpha||_2||beta||_2`                 `(CT6)`

whenever

`rho<=1/2`, `nu<=1/2`.                               `(CT7)`

Thus the **individual completed frequency block** in `(CSMA-R)` is proved on
the whole grouped critical rectangle `(CT7)`. This strictly enlarges the
earlier fiberwise local polytope: its saving does not decrease with `kappa`
as long as the product length `CM` remains below `sqrt(q)`. It is not yet a
global one-swap estimate, because the actual Mobius inverse coefficient has
full Fourier support and all frequency blocks still have to be assembled.

## 3. A second proved region from the unbalanced Type-II theorem

Blomer--Pascadi Theorem 5.7 gives, for arbitrary moduli,

`sum_(x,y) a_x b_y S(x,y;q)`

` << ||a||||b|| q^(1+o(1))`

` *[(XY)^(1/2)q^(-3/4)+Y^(1/2)q^(-1/2)`

`   +X^(1/2)q^(-1/4)]`,                              `(CT8)`

provided the first variable is a unit.  On the unit-frequency slice, use
symmetry `S(u,h;q)=S(h,u;q)`, put `X=H`, `Y=U`, and insert `(CT4)`. Relative
to the Weil/Cauchy scale, the saving factor is

`B=q^(-1/4)+H^(-1/2)+q^(1/4)U^(-1/2)`.              `(CT9)`

For `1/2<rho<1` and `0<nu<1/2`, completion and Parseval yield the net
flat-kernel saving

`Omega_TII=min((1-rho)/2,(1/2-nu)/2)>0`.             `(CT10)`

This proves a second local block region of `(CSMA-R)`, for prime `q` on every
nonzero completed frequency and for general `q` on the unit-frequency
slice.

The boundary is exact.  At `nu=1/2` or `rho=1`, `(CT10)` becomes zero.
In particular, when the completed dual variable has critical length
`sqrt(q)` and the grouped product has any fixed length between `sqrt(q)`
and `q`, Theorem 5.7 reaches the flat reciprocal-Fourier scale but does not
beat it.  Splitting `U` into `sqrt(q)` blocks and applying `(CT5)` would
cover only the thin strip

`1/2<rho<1/2+2/32`.                                  `(CT11)`

The unequal-length Theorem 5.5 is stronger on this face. Substitute
`H=q^(1/2)` and `U=q^rho` into its five-term function `H(M,N,q)` and choose
the better orientation of the two variables. All five terms save a fixed
power precisely when

`1/2<rho<3/5`.                                       `(CT12)`

The limiting term is `(M^(1/3)+N^(1/3))/q^(1/5)` as `rho` approaches
`3/5`; its saving is `(3-5rho)/15`. Close to `rho=1/2`, the first term
instead gives `(3/2-2rho)/16`. Thus Theorem 5.5 enlarges `(CT11)` to the
full all-modulus strip `(CT12)`.

## 4. Nonunit completed frequencies

There is an exact local reduction.  Let `(a,q)=1` and `d=(b,q)`.  If a
prime `p` satisfies `p^2|q` and `p|d`, then

`S(a,b;q)=0`.                                        `(CT13)`

Otherwise `d` is a product of primes occurring to the first power in `q`,
so `(d,q/d)=1`, and Chinese remaindering gives

`S(a,b;q)=mu(d) S(a*bar(d),b/d;q/d)`,                `(CT14)`

where `bar(d)` is taken modulo `q/d`.  Hence every nonzero nonunit
frequency either vanishes or descends to a unit-frequency problem at a
proper divisor of the conductor.

This is useful but does not by itself close the all-frequency or
all-conductor assembly.
The descended dual interval has length `H/d`; summing all divisor layers
while preserving a uniform power saving still has to be matched to the
Ratios weights and the exact diagonal/swapped subtraction.

## 5. What remains

The previous arbitrary-multiplier obstruction is not the final word:
`(CT4)--(CT10)` prove genuine coefficient-sensitive **local block** regions.
They do not prove the full primitive `2/2` Ratios remainder. The actual
inverse coefficient `mu(l)l^(-t)W(l/L)` has no proved short Fourier support;
the global frequency assembly is therefore unresolved before the local
critical boundary

`rho>=3/5, nu=1/2`,                                  `(CT15)`

together with the global frequency assembly and the uniform assembly of the
descended conductor layers in `(CT14)`. A complete proof must first assemble
the full Mobius Fourier vector without returning to the flat complete
operator, and must then beat the flat scale on `(CT15)` or show that the
exact Ratios main-term subtraction removes that boundary.

Korolev--Shparlinski's Mobius/trace theorem gives only logarithmic saving
for lengths `p^(1/2+epsilon)` and therefore cannot cross `(CT15)` by itself.
Fouvry--Kowalski--Michel give a power saving for the scalar Mobius twist
from length `p^(3/4+epsilon)`, but applying that scalar result termwise to
the two remaining critical variables loses their full dimension.  The
joint convolution estimate above is the relevant stronger input.

The 2025 revision of Kowalski--Michel--Sawin's stratification theorem also
does not cross `(CT15)` for arbitrary coefficients. For prime `q`, take
their Theorem 4.1 with the arbitrary set of size `U=q^rho`, interval
`H=q^(1/2)`, and moment parameter `ell>=4`. Its saving over the normalized
bilinear trivial bound is at most

`delta_KMS <= (rho-1/4)/(2ell) <= (rho-1/4)/8`.       `(CT16)`

Returning from the normalized Kloosterman trace to the completed block
requires `delta_KMS>(rho-1/2)/2` to beat the flat scale. But

`(rho-1/4)/8 <= (rho-1/2)/2` for `rho>=7/12`,        `(CT17)`

in particular throughout `rho>=3/5`. Thus the high-moment finite-field
stratification result is a genuine bilinear saving, but not a sufficient
angular saving on the remaining face.

## 6. Corrected high-trace route on the remaining face

For an integer `k>=2`, the Schatten implication

`||B||_op^(2k) <= Tr((B B^*)^k)`                     `(CT18)`

remains valid. The previously proposed direct application of the prime-power
shift-alignment theorem does not. If `B_(h,u)=K(hu)`, exact expansion gives

`Tr((BB^*)^k)=sum_(h_1,...,h_k) sum_(u_1,...,u_k)`

` *prod_i K(h_i u_i) conjugate(K(h_(i+1)u_i))`.      `(CT19)`

There are `k` independent multiplicative variables `u_i`, not one common
additive variable `x`. An `ab`-shift or another amplification is required
before Milicevic--Robinson--Shupe Theorem 1.1 can be applied, and all losses
from that conversion must be retained.

There is a second, decisive correction. At prime powers the exceptional
alignment strata are strictly larger than exact pairings. For
`q=p^(2m)` and `a=p^m`,

`(X-a)(X+a) == X^2 mod q`,                            `(CT20)`

although `{a,-a}` is not `{0,0}` modulo `q`. Their Example 1 shows that the
four-factor correlation with shifts `(a,-a,0,0)` has full size comparable
to `q`. Thus diagonal/swapped subtraction cannot be assumed to remove every
deep p-adic alignment.

The corrected target is `(PACM-R)`: after a legitimate amplification, group
the resulting shifted correlations by their full polynomial-alignment depth
`Delta^*`, prove a weighted bound for every depth, and sum those bounds over
prime powers, CRT factors and descended conductors below the flat scale by a
fixed power. Exact pairings may be removed only where they are proved to be
the actual Euler-product main terms.

Any fixed `k` for which `(PACM-R)` yields
`Tr((BB^*)^k)<=q^(2k-2k omega+o(1))` still gives
`||B||_op<=q^(1-omega+o(1))` by `(CT18)`. The missing result is now the
weighted codimension of all deep polynomial-alignment strata after the
amplification costs, not merely a generic complete-correlation estimate.
The exact identity, counterexample and local alignment budget are in
`connected-schatten-alignment-audit.md`. The preceding full-frequency
obstruction is in `mobius-reciprocal-fourier-support-audit.md`.

## 7. Primary sources

- E. Fouvry, E. Kowalski and P. Michel, *Algebraic trace functions over
  the primes*, arXiv:1211.6043, Theorems 1.7 and 1.17.
- M. A. Korolev and I. E. Shparlinski, *Sums of algebraic trace functions
  twisted by arithmetic functions*, arXiv:1804.01337, Theorem 2.1.
- V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via
  quadratic characters*, arXiv:2607.24311, Theorems 1.1, 5.5 and 5.7.
- E. Kowalski, P. Michel and W. Sawin, *Stratification and averaging for
  exponential sums: bilinear forms with generalized Kloosterman sums*,
  arXiv:1802.09849v5, Theorem 4.1.
- D. Milićević, C. Robinson and C. Shupe, *Sums of products of Kloosterman
  sums to prime power moduli*, arXiv:2608.21346, Theorem 1.1.

## 8. Verification

`verify_coefficient_sensitive_typeii.py` checks the convolution norm,
the exponent identity `(CT10)`, both zero-saving boundary faces, the
critical-block and unequal-length strips, the KMS exponent deficit, and
the conductor descent. `verify_connected_schatten_alignment.py` checks the
cycle identity `(CT19)` and the full-scale non-pairing configuration `(CT20)`.
