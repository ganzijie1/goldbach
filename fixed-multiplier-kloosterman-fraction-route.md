# Fixed-Multiplier Kloosterman-Fraction Route

## 1. The exact balanced form

For `M,N asymp X`, let

`B_vartheta(A;X)=sum_(a asymp A) nu_a`

` *sum_(u asymp X)sum_(v asymp X,(u,v)=1)`

` alpha_u beta_v e_v(vartheta a bar(u)).`              `(FMK1)`

In the rectangular Ratios block,

`vartheta=q`, `A=H^2`, `H=X/sqrt(q)`,                  `(FMK2)`

and grouping the pairs `j,k asymp H` by `a=jk` gives
`||nu||_2<<q^epsilon` after the Poisson normalization.  The two Mobius
coefficient vectors also have critical `l2` norm `q^epsilon`.  Moreover

`vartheta A=qH^2=X^2`.                                `(FMK3)`

Thus the large multiplier is exactly at the natural balanced conductor,
not beyond it.

## 2. What the uniform classical theorem proves

Bettin--Chandee's theorem is uniform in every nonzero integer `vartheta`.
In the balanced case and under `(FMK3)`, its two terms reduce, up to
`X^epsilon`, to

`X^(19/20) A^(7/20)=X^(19/20)H^(7/10)`,              `(FMK4)`

`X^(7/8) A^(1/2)=X^(7/8)H`.                          `(FMK5)`

Writing `X=q^rho` and `H=q^(rho-1/2)`, `(FMK4)` is smaller than
`q^(1/2)` precisely for

`rho<17/33`,                                         `(FMK6)`

while `(FMK5)` is smaller precisely for `rho<8/15`.  The first term is
therefore the active obstruction.  This recovers the older balanced
Kloosterman-fraction boundary and does not reach `143/277`.

## 3. The sharper theorem and the missing uniformity

Dong--Robles--Zeindler prove, for the unmultiplied numerator family
`vartheta=1` and `A<=X^(1/10)`,

`B_1(A;X)<<||alpha||_2||beta||_2||nu||_2`

`              *X^(15/16+epsilon)A^(3/8).`           `(FMK7)`

At the first unresolved endpoint,

`rho=143/277`, `A=H^2=X^(9/143)<X^(1/10)`.           `(FMK8)`

If `(FMK7)` were uniform for a fixed prime multiplier satisfying
`vartheta A asymp X^2` and coprime to the denominator variables, it would
give

`X^(15/16)H^(3/4)`

` =q^(2199/4432)=q^(1/2-17/4432).`                   `(FMK9)`

More generally, this bound beats `q^(1/2)` exactly when

`rho<14/27`.                                         `(FMK10)`

Call this fixed-multiplier extension `(FMT15/16)`.  It would directly
supply a power saving for the rectangular Mobius--Kloosterman block at
`rho=143/277`, without first asserting an `X -> H` compression.

The published theorem does not state `(FMT15/16)`.  Replacing `a` by the
literal numerator `vartheta a` is invalid: its dyadic size is
`qH^2=X^2`, far outside `A<=X^(1/10)`.

## 4. Proof-level obstruction

The obstruction is visible in the repaired proof.  After amplification and
completion, the fixed Kloosterman index is

`Delta=d p_1' p_2'(a_2p_2-a_1p_1)`

`      -d'p_1p_2(a_2p_2'-a_1'p_1').`                `(FMK11)`

The argument uses both

`|Delta|<<P Q k`, `Delta H_spec<<C^2`,               `(FMK12)`

in its progression and Kuznetsov estimates.  Inserting `(FMK1)` replaces
this index by `vartheta Delta`.  Since the present `vartheta=q`, both size
conditions in `(FMK12)` acquire a factor `q`; coprimality with the
amplifier primes survives, but the quantitative spectral hypothesis does
not.

On the automorphic side, when `q` is prime and coprime to the small index,
this is the large Hecke factor

`lambda_pi(q Delta)=lambda_pi(q)lambda_pi(Delta).`   `(FMK13)`

Taking it pointwise loses at best the Kim--Sarnak factor `q^(7/64)`, which
is much larger than the prospective endpoint saving `q^(17/4432)`.  The
2026 Blomer--Pascadi exceptional-spectrum large sieve improves weights in
the Laplace exceptional parameter; it does not state a mean-square theorem
that removes this fixed large Hecke index from `(FMK11)`.

## 5. Sharpened research target

There are three equivalent useful formulations of the missing input:

1. prove `(FMT15/16)` directly for `vartheta A<=X^(2+epsilon)` with
   `(vartheta,uv)=1`;
2. prove a Kuznetsov estimate in which a prime factor `q` of the fixed
   index is controlled on average, rather than by `|lambda_pi(q)|`;
3. apply a level--twist spectral reciprocity that moves `q` from
   `lambda_pi(q Delta)` into the dual level, while matching all polar and
   zero-frequency terms before absolute values.

Blomer--Khan level--twist reciprocity, BHKM's non-Archimedean Motohashi
formula and Yang's centered reciprocity show that mechanism (3) exists for
closely related moments.  None of their published identities has yet been
matched term by term to `(FMK1)` with the Ratios direct/swapped centering.

This route therefore isolates a smaller quantitative target than the full
`(SRC)` compression: a fixed-multiplier trilinear estimate with only
`17/4432` endpoint saving.  No `(FMT15/16)`, projected Li--Liu hypothesis,
or Goldbach theorem is claimed.

## 6. Primary sources and verification

- A. Dong, N. Robles and D. Zeindler, *Bilinear forms with Kloosterman
  fractions and applications*, arXiv:2601.00292, Theorem 1 and Sections
  2--4, `https://arxiv.org/abs/2601.00292`.
- S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*,
  Adv. Math. 328 (2018), Theorem 1, arXiv:1502.00769,
  `https://arxiv.org/abs/1502.00769`.
- V. Blomer and R. Khan, *Twisted moments of L-functions and spectral
  reciprocity*, Duke Math. J. 168 (2019), arXiv:1706.01245,
  `https://arxiv.org/abs/1706.01245`.
- V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via
  quadratic characters*, arXiv:2607.24311, Theorems 1.1 and 1.6,
  `https://arxiv.org/abs/2607.24311`.

`verify_fixed_multiplier_kloosterman_route.py` checks the product-register
normalization, every exponent identity and threshold, the endpoint saving,
and the incompatibility of literal numerator substitution with the
published short-numerator range.
