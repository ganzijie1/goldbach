# Mollified Fourth-Moment Range Audit

## 1. What Zacharias proves

For prime `q`, Zacharias studies the twisted fourth moment

`T4(l1,l2;q)=2/phi^*(q) sum_(chi even, primitive)`

`                 |L(1/2,chi)|^4 chi(l1)bar(chi(l2)).` `(MFM1)`

For coprime cubefree `l1,l2`, Theorem 1.1 gives an explicit diagonal and
off-diagonal main term with error

`O((l1 l2)^(3/2)L^5 q^(-eta+epsilon))`,              `(MFM2)`

where

`theta=7/64`,

`eta=1/14-3theta/7=11/448`.                          `(MFM3)`

After summing the mollifier variables, Theorem 1.2 proves an asymptotic only
for

`L=q^lambda`, `0<lambda<11/8064=eta/18`.             `(MFM4)`

Numerically,

`11/8064=0.001364...`,

while the Pascadi exact-phase strip in this package reaches

`143/277=0.516245...`.                               `(MFM5)`

Thus the published mollified fourth moment is far inside the range already
covered here; it does not control the first unresolved reciprocal block.

## 2. Structural relevance and limits

The proof of `(MFM2)` is highly relevant structurally: after the exact AFE
and character orthogonality, the nonzero congruences become shifted divisor
convolutions, and the main terms must be retained before spectral estimates.
This agrees with the direct/swapped and centered-relative-trace architecture
of the present package.

It nevertheless cannot be substituted for a fixed-conductor `2/2` Ratios
theorem.  The quoted result has all of the following restrictions:

1. an unshifted central fourth moment rather than four independent complex
   shifts;
2. prime conductor and one parity class;
3. mollifier exponent below `11/8064`;
4. a final positive moment, not the signed determinant-frequency covariance
   needing the factor `H=X/sqrt(q)`.

Newer Kloosterman-fraction estimates improve pieces of the shifted-
convolution analysis and are already used in the Pascadi modules.  The old
mollified theorem supplies no additional range beyond `143/277`.

## 3. The 2025 general-modulus upgrade

Gao--Wu--Zhao prove, for all `q` not congruent to two modulo four, a twisted
shifted fourth-moment formula with error

`q^(-1/20+epsilon)(|h|+|k|)^(3/10) Delta^O(1)`.      `(MFM6)`

After averaging arbitrary mollifier coefficients `alpha_h<<h^epsilon`,
their mollified error is

`q^(-1/20+epsilon)y^(11/10) Delta^O(1)`.             `(MFM7)`

Thus the asymptotic permits

`y<=q^(1/22-epsilon)`.                               `(MFM8)`

This is a substantial improvement over `(MFM4)`.  It still does not state
the fixed-conductor `2/2` Ratios theorem needed here:

1. its integrand contains four numerator `L`-values and the square of one
   short arbitrary Dirichlet polynomial;
2. the four `L`-shifts are microscopic, with real parts bounded by a
   constant divided by `log q`;
3. representing each inverse `L(1/2+eta,chi)` near the critical scale needs
   reciprocal coefficients through the full length `X=q^rho`, whereas
   `(MFM8)` reaches only `q^(1/22)`; and
4. the theorem evaluates a positive mollified moment, not the centered
   determinant-frequency covariance.

There is nevertheless a precise useful clue.  At the first unresolved
Pascadi endpoint,

`rho_0-1/2=143/277-1/2=9/554<1/22`.                 `(MFM9)`

Hence the new mollifier range is long enough for the residual rectangle
`H=X/sqrt(q)` at that endpoint, but not for the complete reciprocal leg
`X`.  If a future exact factorization or relative trace absorbs the
square-root-conductor portion and leaves only an `H`-length inverse register,
the Gao--Wu--Zhao theorem has sufficient nominal length.  No such
factorization is proved by their positive fourth-moment formula.

For a fixed denominator displacement `eta>0`, GRH gives decay in a short
inverse-series tail, but the spectral target approaches the critical scale.
When `eta=O(1/log q)`, truncation at `q^(1/22)` gives only constant-size tail
decay, so this observation cannot be used to pass to the required boundary.

## 4. Function-field comparison

Bui--Florea--Keating prove `2/2` and `3/3` Ratios asymptotics and negative-
moment bounds for quadratic Dirichlet L-functions over function fields.  The
`2/2` denominator shifts are allowed when their real parts are larger than
`g^(-1/4+epsilon)`.  This confirms that negative moments can close a Ratios
problem when an exact finite polynomial model and function-field RH are
available.

The argument does not transfer from `F_q[x]` to fixed-conductor number-field
characters: polynomial degree gives an exact factorization cutoff, while a
number-field inverse L-series at `1/2+eta` has an infinite tail and the
remaining determinant congruences require the centered power saving already
isolated here.  Dirichlet GRH alone does not provide that family covariance.

## 5. Primary sources and verification

- R. Zacharias, *Mollification of the Fourth Moment of Dirichlet
  L-functions*, arXiv:1611.09582v3, Theorems 1.1 and 1.2,
  `https://arxiv.org/abs/1611.09582`.
- H. M. Bui, A. Florea, and J. P. Keating, *The Ratios Conjecture and upper
  bounds for negative moments of L-functions over function fields*,
  arXiv:2109.10396, `https://arxiv.org/abs/2109.10396`.
- P. Gao, X. Wu, and L. Zhao, *The mollified fourth moment of Dirichlet
  L-functions*, arXiv:2509.24690, Theorems 1.1 and 1.2,
  `https://arxiv.org/abs/2509.24690`.

`verify_mollified_fourth_moment_range.py` checks the old and new mollifier
exponents, the averaged-error conversion, and the strict distinction between
the residual `H` exponent and the full reciprocal length.
