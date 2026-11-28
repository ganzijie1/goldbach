# Non-Abelian Completion Polytope

## 1. Model fixed-modulus block

Let `q` be prime and consider

`T=sum_(c in C)gamma_c sum_(m in I)alpha_m`

`  *sum_(l in J)beta_l e(c m bar(l)/q)`,               `(NC1)`

where `c,m,l` are units modulo `q`, `|I|<=q^(1/2+o(1))`, and `J` is a
smooth interval of length

`L=q^(lambda+o(1))`.                                  `(NC2)`

This is the simplest pre-grouping fragment of the Ratios one-swap phase:
`m` remains a Kloosterman variable, `l` is the inverse variable, and the
other product variables are retained in the multiplier `c`.

Assume a complete-Kloosterman bilinear theorem with saving `sigma>0`:

`|sum_(m,h)u_m v_h S(c m,h;q)|`

` <=q^(1-sigma+o(1))||u||_2||v||_2`                  `(BK(sigma))`

for interval supports of lengths at most `q^(1/2+o(1))`, uniformly in the
unit multiplier `c`.  Pascadi gives `sigma=1/700` in the quoted general-
modulus theorem; stronger inputs give larger `sigma` in critical ranges.

## 2. Completion of the inverse variable

For fixed `c,m`, finite Fourier inversion gives

`sum_l beta_l e(c m bar(l)/q)`

` =1/q sum_(h mod q) betahat(h) S(c m,h;q)`,          `(NC3)`

with

`betahat(h)=sum_l beta_l e(-hl/q)`.                   `(NC4)`

Parseval gives

`sum_(h mod q)|betahat(h)|^2=q||beta||_2^2`.          `(NC5)`

If the **entire coefficient** `beta_l` is a smooth sampled amplitude, repeated
summation by parts truncates `(NC3)` at dual length

`H=q^(1-lambda+o(1))`.                                `(NC6)`

This is an additional Fourier-localization hypothesis, not a consequence of
a smooth dyadic envelope around arbitrary coefficients. In the actual
one-swap term,

`beta_l=mu(l)l^(-t)W(l/L)`,                            `(NC6a)`

so `(NC6)` is not known and is generally false as a coefficient-free claim;
see `mobius-reciprocal-fourier-support-audit.md`.

Conditionally on `(NC6)`, if `lambda>=1/2`, this is one admissible
Kloosterman block. Applying
`(BK(sigma))`, `(NC5)` and the factor `1/q` yields

`|T_c|<=q^(1/2-sigma+o(1))||alpha||_2||beta||_2`.    `(NC7)`

This improves the sharp reciprocal-Fourier norm `sqrt(q)` by `q^(-sigma)`.

If `lambda<1/2`, split the dual interval into

`B=q^(1/2-lambda+o(1))`                               `(NC8)`

blocks of length `sqrt(q)`. Summing the block bounds by Cauchy--Schwarz
costs `sqrt(B)`. Hence uniformly in `lambda`,

`|T_c|<=q^(1/2-sigma+(1/2-lambda)_+/2+o(1))`

`       *||alpha||_2||beta||_2`.                      `(NC9)`

## 3. Cost of the outer product variables

Suppose `C` has cardinality

`|C|=q^(kappa+o(1))`.                                 `(NC10)`

Applying `(NC9)` separately and using
`||gamma||_1<=|C|^(1/2)||gamma||_2` gives

`|T|<=q^(1/2-Omega+o(1))`

`      *||alpha||_2||beta||_2||gamma||_2`,            `(NC11)`

where

`Omega=sigma-kappa/2-(1/2-lambda)_+/2`.               `(NC12)`

Therefore, under `(NC6)`, this direct non-abelian completion route gives a
conductor power saving exactly in the open polytope

`kappa+(1/2-lambda)_+<2 sigma`.                       `(NCP)`

No tensor or Euclidean rearrangement changes `(NC12)`: `kappa/2` is the
Hilbert-space price of summing independent multiplier fibers after applying
a theorem that is only uniform, rather than mean-square saving, in `c`.

## 4. Conditional numerical ranges from current theorems

Under `(NC6)`, at the critical inverse length `lambda=1/2`, `(NCP)` becomes

`kappa<2sigma`.                                       `(NC13)`

Thus:

- Pascadi's stated general-modulus exponent `sigma=1/700` permits only
  `kappa<1/350`;
- an all-modulus critical saving `sigma=1/32` permits `kappa<1/16`;
- the special factorization saving `sigma=1/12` permits `kappa<1/6`.

For a shorter inverse interval, the allowed multiplier range shrinks
linearly.  With `sigma=1/32`, even `kappa=0` requires

`lambda>7/16`.                                        `(NC14)`

## 5. Consequence for the long reciprocal expansion

The actual one-swap phase has the Mobius coefficient `(NC6a)`, whose finite
Fourier transform occupies the full residue frequency range. Thus before the
outer product variables are considered, the short-dual-support premise of
the displayed polytope is absent.

The one-swap phase also contains several product
variables in the multiplier.  Reserving one critical variable for the
Kloosterman input leaves the other numerator/reciprocal variables in `c`.
On the top dyadic reciprocal blocks their raw number is a fixed positive
power of `q`, far beyond `(NC13)` for every currently proved `sigma`.

The reciprocal weights reduce their `l2` norm but do not remove the
`||gamma||_1/||gamma||_2` square-root cardinality loss in the direct
fiberwise assembly.  Consequently current complete-sum theorems prove only
a thin local polytope of `(NAA-R)`.

To obtain an actual global result, one must first assemble all Fourier
frequency blocks with their signed Mobius coefficients. The full-frequency
Kloosterman matrix is flat on the mean-zero sector, so Parseval alone does
not preserve the local savings. After that issue is resolved, one might ask
for a theorem that averages the
multiplier itself, for example

`sum_c |sum_(m,h)alpha_m v_h S(c m,h;q)|^2`

with a saving beyond the trivial large-sieve value. However,
`multiplier-averaged-kloosterman-barrier.md` proves that the arbitrary-
coefficient version is false: already point masses in the two bilinear
variables satisfy

`sum_(c nonzero)|S(c,1;q)|^2=q^2-q-1`,

which saturates the natural scale. A viable theorem must retain the actual
Mobius/product coefficients and the exact main-term subtraction. Call this
missing input the **coefficient-sensitive multiplier average** `(CSMA-R)`.
Equivalently, one needs a multilinear amplification that keeps two or more
Ratios factors inside the same non-abelian trace before Cauchy--Schwarz.

The revised chain is

`full Mobius-frequency assembly -> (CSMA-R)`

` -> enlarge (NCP) -> (NAA-R) -> (PCA-R)`

`       -> parity inversion -> projected slow S`.     `(NC15)`

## 6. What has actually been proved

Equations `(NC3)--(NC5)` are unconditional consequences of finite Fourier
completion and Parseval. Equations `(NC6)--(NC12)` are rigorous only under
the extra Fourier-localization hypothesis `(NC6)`, which is not available
for the actual Mobius reciprocal coefficient. They therefore describe a
local/conditional exponent polytope, not a proved region of the full Ratios
remainder.

## 7. Sources

- A. Pascadi, *Non-abelian amplification and bilinear forms with
  Kloosterman sums*, arXiv:2511.08445.
- V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via
  quadratic characters*, arXiv:2607.24311.
- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917.

## 8. Verification

`verify_nonabelian_completion_polytope.py` checks the conditional completion
exponents, dual-block Cauchy cost, outer-fiber cost, the exact boundary
`(NCP)`, and the three numerical theorem ranges.
`verify_mobius_reciprocal_fourier_support.py` checks why `(NC6)` cannot be
inserted for the actual coefficient without a new theorem.
