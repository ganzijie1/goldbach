# Large-B Mellin Barrier for the Product Register

## 1. The exact parameter outside the small-phase theorem

On the prime, unit, gcd-one top lift-frequency block, the product register
from `unbalanced-product-register-bettin-chandee.md` has

`M=q^x`, `N=q^y`, `A=q^(2x-1)`, `|vartheta|=q`, `x>=y`.      `(LBP1)`

The reciprocity-phase parameter in Pascadi's proof is therefore

`B=|vartheta|A/(MN)=q^(x-y)=q^gamma`.                        `(LBP2)`

Pascadi's Theorem 4.7 contains the squared-bound term
`|vartheta|A^2`.  The Cauchy scale is `AMN`, and in `(LBP1)`

`|vartheta|A^2/(AMN)=B=q^gamma`.                             `(LBP3)`

The theorem is stated for every multiplier, but its proof explicitly uses
`|vartheta|A<=MN` after disposing of the complementary range by `(LBP3)`.
The exact-Mellin deletion in
`pascadi-exact-mellin-unbalanced-ratios-strip.md` is uniform only for
`B<=1`.  Hence it applies at `x=y`, not on any fixed `x-y>0` product-register
ray.  Deleting `(LBP3)` and substituting unequal lengths without treating
the large phase would be circular.

## 2. Why ordinary Mellin separation costs `B^(1/2)`

Put the positive dyadic variables into logarithmic coordinates.  The
residual phase is, up to fixed smooth factors,

`exp(2 pi i B exp(u))`, `u=log a-log m-log n`.                `(LBP4)`

It oscillates in one logarithmic direction.  Its one-dimensional Fourier
transform has stationary points for frequencies `tau asymp B`.  Uniform
stationary phase gives size `B^(-1/2)` on an interval containing `asymp B`
frequencies.  Consequently, for a nonzero cutoff on a fixed compact
interval,

`||widehat(w(u)e(B e^u))||_1 asymp B^(1/2)`.                 `(LBP5)`

The other logarithmic directions have rapidly decaying transforms and do
not change this power.  Thus separating `(LBP4)` by an absolute Mellin
integral and applying a pointwise arbitrary-coefficient theorem costs
`B^(1/2)` in the trilinear form, or `B` in Pascadi's squared bound.  This is
the same large-numerator power retained by Bettin--Chandee; exact Mellin
inversion alone does not remove it.

This does not rule out a vector-valued or semiclassical treatment that
keeps cancellation between Mellin frequencies.  It rules out only the
ordinary `L^1` separation used in the current proof interface.

## 3. All sixteen Pascadi terms after the unavoidable cost

Let `theta=7/64` and put `a=2x-1`.  The four `(K,b)` pairs in Theorem 4.7
become

`(a+3y/2,2)`,

`(1/8+9a/8+3x/8+9y/8,1)`,

`(a+3theta x+(3/2-2theta)y,2-7theta)`,

`(1/8+9a/8+(3/8+3theta)x+(9/8-2theta)y,1-7theta)`. `(LBP6)`

For each pair the four squared-bound exponents are

`K`, `(K M^(2b))^(1/(b+1))`,

`(K(M^3A^2)^b)^(1/(2b+1))`,

`(K^3(M^2N^2A)^b)^(1/(2b+3))`.                            `(LBP7)`

The verifier evaluates all sixteen affine exponents exactly.  After adding
the squared Mellin cost `B`, power saving means

`term_exponent+gamma < 3x+y-1`.                            `(LBP8)`

On the natural extreme slice

`y=1/2`, `x=1/2+gamma`,                                   `(LBP9)`

the three exceptional-spectrum fourth-pair margins are

`a4: (9-122gamma)/158`,

`c4: (9-122gamma)/148`,

`K4: (9-122gamma)/128`.                                   `(LBP10)`

Every other margin is nonnegative at their common zero.  Therefore ordinary
Mellin separation followed by Pascadi's theorem reaches exactly

`gamma<9/122=0.073770...`.                                `(LBP11)`

This is strictly weaker than the already proved local Bettin--Chandee
product-register range `gamma<1/12=0.083333...`.  Pascadi plus absolute
Mellin separation does not extend the current frontier.

## 4. A quantitative breakthrough target

Suppose a vector-valued large sieve, a semiclassical Kuznetsov transform, or
another phase-retaining argument replaces `(LBP5)` by a cost `B^sigma` in
the trilinear form.  The squared bound then pays `B^(2sigma)`.  At
`gamma=1/12`, the first blocking branch is `K4`, and its margin is positive
precisely when

`sigma<57/128=0.4453125`.                                 `(LBP12)`

Thus the immediate theorem target is not a cost-free phase removal.  It is
the modest but genuine improvement

`B^(1/2) -> B^(57/128-delta)`                              `(LBP-T)`

uniformly for the linked product coefficient
`nu_a=H^(-1)sum_(jk=a)c_jd_k`.  Any fixed `delta>0` in `(LBP-T)` crosses the
present `gamma=1/12` endpoint locally.  A pointwise theorem for arbitrary
`nu_a` may be stronger than necessary; the divisor-product origin of `nu`
should be retained in the new estimate.

## 5. Audit of the supplied community site

The public `our-proof.com/goldbach` progress endpoint reported 35% on
2026-11-24.  Its own reason identifies this as an editorial milestone score
assembled from finite verification, weak Goldbach, Chen's theorem,
exceptional-set bounds and RH/GRH consequences.  It is not a theorem that
35% of a proof of binary Goldbach exists.

The closest accepted public result inspected here is
`OP-Q-33cab7c7241ff16c021a`, which formally verifies finite reciprocal
Fourier/Parseval identities and then uses supplied Weil/FKM estimates.  It
is useful corroboration for the finite transform algebra, but it does not
state `(LBP-T)`.  The signed double-Mellin contribution
`OP-Q-9dc50759ae960980f6d4` was still marked as awaiting independent
checking, and in any case concerns exact inversion/residue transfer rather
than the large-`B` operator norm.  No community-site item is used here as a
replacement for Pascadi's analytic theorem.

## 6. Preliminary-lemma baseline

The no-go above concerns the composition of absolute Mellin separation with
Pascadi's automorphic Theorem 4.7. It does not apply to the preliminary
GL(1) large sieve in Pascadi's Lemma 3.1. For the grouped product register,
that lemma gives relative exponent `-min(x-1/2,y)` on the unit block.
The exact split `d=(n,vartheta)` gives
`-min(x-1/2,y/2)` after summing divisor layers. Thus the local
nonzero-frequency product block bypasses the large-`B` spectral
composition as a coefficient-normalized operator estimate.  This is not a
Ratios-scale bypass: in the symmetric block the raw estimate is
`K<<X^(1-2eta+epsilon)`, and restoring `q/P` gives `qH` at `eta=0`.
It still misses the second factor `Hq^omega`; see
`unbalanced-product-register-gl1-large-sieve.md`.

## 7. Sources and scope

- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917v1, Theorem 4.7 and its proof:
  `https://arxiv.org/abs/2611.34917`.
- Our Proof Goldbach project and accepted reciprocal-Fourier receipt:
  `https://our-proof.com/goldbach`,
  `https://our-proof.com/goldbach/results/Q-33cab7c7241ff16c021a`.

`verify_large_b_mellin_pascadi_barrier.py` checks the exact unequal-length
translation of all sixteen Pascadi terms, diagonal compatibility with the
previous `143/277` calculation, the `9/122` frontier, and the `57/128`
phase-cost threshold.

No fixed-conductor `2/2` Ratios asymptotic is claimed.  The new result is an
exact no-go for the ordinary Mellin/Pascadi composition and a quantified
replacement theorem whose proof would genuinely move the local frontier.
