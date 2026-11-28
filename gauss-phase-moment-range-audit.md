# Gauss-Phase Moment Range Audit

## 1. Target being audited

For a prime conductor `q`, the signed full-frequency one-swap remainder is

`q^(-1/2) sum_(chi mod q)^* tau(bar(chi)) Z(chi)`,          `(GPM1)`

where `Z(chi)=X_chi Y_bar(chi)` is built from two numerator polynomials and
two Mobius reciprocal polynomials.  Exact diagonal and swapped terms are to
be removed before estimating `(GPM1)`.  This is the target `(GPC-R)` from
`mobius-frequency-gauss-diagonalization.md`.

The question here is narrow: do the asymptotic large sieve or currently
proved fixed-modulus twisted/mollified fourth moments already imply a power
saving for `(GPM1)`?

## 2. Asymptotic large sieve: the conductor quantifier is wrong

Conrey--Iwaniec--Soundararajan, *Asymptotic Large Sieve*,
arXiv:1105.1176, studies

`sum_q Psi(q/Q)/phi(q) sum_(chi mod q)^* ...`.             `(GPM2)`

The modulus is averaged over a segment.  Their Theorem 2.3 reaches
Dirichlet-polynomial length `N<=Q^(2-epsilon)` for structured coefficients,
with mollifier length `X<=Q^(1-epsilon)` in degrees one and two and
`X<=Q^(1/2)` in degree three.  The theorem is powerful but it does not give
a uniform estimate at each fixed `q`; one exceptional conductor can be
invisible in `(GPM2)`.  It also has no distinguished single Gauss multiplier
`tau(bar(chi))/sqrt(q)`.

Primary source: https://arxiv.org/abs/1105.1176, Theorems 2.2--2.4.

## 3. Fixed-modulus fourth moment: the phase and length are wrong

Gao--Wu--Zhao, *The mollified fourth moment of Dirichlet L-functions*,
arXiv:2509.24690v2, does work at a fixed general modulus.  In the paper's
normalization, Theorem 1.1 gives

`M_(h,k)=main_(h,k)`

` +O(q^(-1/20+epsilon)(|h|+|k|)^(3/10) Delta^O(1))`.      `(GPM3)`

Theorem 1.2 treats one polynomial and its conjugate through `|A(chi)|^2`,
with error

`O(q^(-1/20+epsilon)y^(11/10) Delta^O(1))`;              `(GPM4)`

the main term dominates only for `y<=q^(1/22-epsilon)`.

These are genuine fixed-modulus spectral theorems, but `(GPM1)` differs in
three decisive ways.

1. It contains one root-number/Gauss phase, rather than the unweighted
   same-character fourth moment.
2. It contains two independently truncated reciprocal polynomials, not one
   short positive mollifier `|A|^2`.
3. The reciprocal/Mellin audit requires `R=q^delta` with `delta>2`; the
   available asymptotic mollifier exponent is only `1/22`.

Primary source: https://arxiv.org/abs/2509.24690, Theorems 1.1--1.2.

## 4. Expanding the root number does not repair the theorem

For nonprincipal prime-modulus characters,

`epsilon_bar(chi)=tau(bar(chi))/sqrt(q)`.

Thus a root-number weighted moment is a complete additive Fourier sum of
ordinary multiplicatively twisted moments:

`sum_chi epsilon_bar(chi) F(chi)`

` =q^(-1/2) sum_(x in F_q^*) e(x/q)`

`    *sum_chi bar(chi(x))F(chi)`.                        `(GPM5)`

Applying `(GPM3)` separately for every `x` and taking absolute values gives
the error exponent

`-1/2 + 1 + 3/10 - 1/20 = 3/4`.                         `(GPM6)`

It grows rather than saves.  Formula `(GPM5)` is still useful, but only if
the errors in `x` are estimated together with their additive phase.  That
joint estimate is precisely new information; it is not a corollary of the
published pointwise twisted-moment theorem.

Likewise, substituting the necessary `y=q^delta`, `delta>2`, into `(GPM4)`
gives at least

`q^(-1/20+(11/10)delta) > q^(43/20)`.                   `(GPM7)`

This comparison is not claiming that the Gao--Wu--Zhao formula applies in
that range.  It shows that its stated error term ceases to be useful long
before the reciprocal length needed by the Ratios/Mellin step.

## 5. What can actually be imported

The Estermann--Voronoi, Kuznetsov, spectral-large-sieve and incomplete
Kloosterman machinery in the fixed-modulus proof is directly relevant after
the Gauss phase is retained.  A usable strengthening would have to prove a
single theorem with all of the following features:

1. fixed conductor, uniformly through the required primitive conductor
   layers;
2. one normalized root-number/Gauss multiplier;
3. two linked Mobius reciprocal polynomials of effective exponent
   `delta>2`, or a different family-averaged reciprocal approximation that
   avoids that length;
4. exact diagonal and one-swap subtraction;
5. a power saving larger than the two-line Mellin cost.

Call this strengthened input the **root-number mollified ratios covariance**
`(RMRC)`.  It is equivalent in role to `(GPC-R)`, but states explicitly the
features absent from current moment theorems.

## 6. Reference-integrity matrix

| Requirement | Published coverage | Verdict |
|---|---|---|
| Fixed conductor | Gao--Wu--Zhao | covered |
| General primitive characters | Gao--Wu--Zhao, subject to `q not ==2 mod 4` | covered for their moment |
| Root-number/Gauss multiplier | neither cited theorem | open |
| Two linked reciprocal polynomials | neither cited theorem | open |
| Reciprocal exponent `delta>2` | current asymptotic mollifier exponent `1/22` | incompatible ranges |
| Uniform pointwise twists sufficient for Gauss reconstruction | `(GPM3)` summed trivially gives `q^(3/4+epsilon)` | insufficient |
| Fixed-`q` power-saving `(GPC-R)` | no cited theorem | open |

No proof of `(GPC-R)` follows from these sources.  The result of this audit
is a precise theorem-design target, not a proof of the spectral hypothesis.

## 7. Verification

`verify_gauss_phase_moment_range_audit.py` checks `(GPM5)`, the exact
exponent arithmetic in `(GPM6)--(GPM7)`, and the disjoint reciprocal and
mollifier ranges.
