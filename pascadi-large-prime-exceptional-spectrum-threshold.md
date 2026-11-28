# Large-Prime / Exceptional-Spectrum Threshold in the Pascadi Route

## 1. The single branch that blocks the product register

Retain the product-register notation

`M=p^x`, `N=p^y`, `A=p^(2x-1)`, `|vartheta|=p`, `x>=y`,

and pay the ordinary Mellin-separation cost `p^(x-y)` in Pascadi's
squared estimate.  Write `theta` for the exceptional Laplace exponent.  The
fourth exceptional branch of Pascadi's Theorem 4.7 has unoptimized squared
coefficient

`K4=|vartheta|^(1/8) A^(9/8) M^(3/8+3theta) N^(9/8-2theta)`. `(PES1)`

On the natural slice `y=1/2`, `x=1/2+gamma`, its margin below the squared
Cauchy scale, after the Mellin cost, is

`1/8-theta/2-(5/8+3theta)gamma`.                         `(PES2)`

Consequently this branch permits exactly

`gamma < (1-4theta)/(5+24theta)`.                        `(PES3)`

At the unconditional Kim--Sarnak value `theta=7/64`, `(PES3)` is
`gamma<9/122`.  To cross the already available Bettin--Chandee endpoint
`gamma=1/12` while leaving every other part of the argument unchanged, it
would be enough to prove the modest effective spectral improvement

`theta_eff < 7/72`.                                      `(PES-T1)`

This is not a proof of a better Selberg eigenvalue bound.  It is the exact
effective exponent required only on Pascadi's structured spectral blocks.

## 2. An equivalent large-prime target without improving Kim--Sarnak

Keep `theta=7/64`, but suppose a Hecke-weighted exceptional-spectrum
argument replaces the multiplier exponent `1/8` in `(PES1)` by `zeta`:

`K4(zeta)=|vartheta|^zeta A^(9/8)
          M^(3/8+3theta) N^(9/8-2theta)`.                 `(PES4)`

The margin becomes

`1/4-zeta-theta/2-(5/8+3theta)gamma`,                    `(PES5)`

so `gamma=1/12` is crossed precisely when

`zeta < 89/768 = 0.115885...`.                           `(PES-T2)`

Pascadi currently has `zeta=1/8=96/768`.  Thus the required new gain is
only

`p^(7/768+delta)`                                        `(PES6)`

in the squared mixed large-prime/exceptional branch.  The useful theorem
need not hold for arbitrary `nu_a`: in the ratios application one may retain

`nu_a=H^(-1) sum_(jk=a) c_j d_k`,                         `(PES7)`

whose product energy is only polylogarithmic.

An operational form of the missing theorem is therefore: rerun Pascadi's
amplified exceptional-spectrum estimate on the prime, unit, gcd-one block,
with `p` coprime to every spectral level and with `(PES7)`, and replace the
mixed branch `(PES1)` by `(PES4)` for some
`zeta<89/768`.  This statement is deliberately tied to the output branch;
no unproved identification with a standard Hecke second moment is assumed.

## 2a. A smaller coefficient-sensitive target

There is an algebraic second way to spend the same `7/768` deficit without
changing either Kim--Sarnak or the displayed large-prime exponent.  Replace
the `A`-power in the mixed branch by

`K4(kappa)=|vartheta|^(1/8) A^(9/8-kappa)`
`          M^(3/8+3theta) N^(9/8-2theta)`.                `(PES10)`

On the natural slice the margin in `(PES2)` increases by `2 kappa gamma`.
At `theta=7/64` and `gamma=1/12`, the exact threshold is

`kappa > 7/128`.                                          `(PES-T3)`

Thus a coefficient-sensitive treatment only has to save
`A^(7/128+delta)` in the squared exceptional branch.  Since the ratios
coefficient has `A=H^2`, this is `H^(7/64+delta)` after renaming `delta`.

Pascadi explicitly notes, immediately before the exceptional-spectrum
outline, that retaining `a1,a1',a2,a2'` inside the first Cauchy step and
using a second large sieve could pursue an `A`-aspect gain as large as
`A^(1/2)`.  The available formal budget is therefore much larger than
`(PES-T3)`.  The footnote is a proposed refinement, not a proved estimate.

This is not an independent way around the growing prime.  The technical
coupling can be read directly from the completed spectral block.  The four
variables occur through

`g1 g2 Delta1 = delta l1' l2'(a1 l1-a2 l2)`
`              -delta' l1 l2(a1' l1'-a2' l2')`,          `(PES11)`

together with a second linear form `Delta2` and the congruence

`z Delta1 = Delta2 (mod d0 delta delta' g0)`.              `(PES12)`

A second large sieve cannot first forget `(PES12)`: doing so separates the
`Delta1`-sequence from the `h`-spectrum but loses the sparsity in `z` and
the six-factor level average.  The product representation `(PES7)` is useful
precisely because it offers an extra rectangular second moment before that
separation.  Moreover, the fixed Kuznetsov argument remains
`k=d0|vartheta Delta1|`, so the second large sieve must also preserve the
large-prime sparse support.  Proving an `A^(7/128+delta)` gain while
preserving both `(PES12)` and this support is a valid conditional target,
not a prime-free alternative.

## 3. Why the obvious Hecke extraction does not prove the target

Pascadi's proof has spectral level

`Q_spec=P b g0`

and fixed Kloosterman argument

`k=d0 |vartheta Delta1|`.

On the coprime block, a prime factor `p=|vartheta|` can be extracted from a
Fourier coefficient by the Hecke relation.  Assing--Blomer--Li supply the
required newform/oldform and arbitrary-cusp bookkeeping.  Their Lemmas 3.1
and 3.2, however, bound the extracted factor pointwise by

`|lambda_f(p)|^2 <= p^(2theta+epsilon)`.                  `(PES8)`

At `theta=7/64`, this is `p^(7/32+epsilon)`, worse than Pascadi's existing
`p^(1/8)` branch.  It moves the loss rather than reducing it.

Applying a standard spectral large sieve after
`lambda_f(p)lambda_f(h)=lambda_f(ph)` is also insufficient.  It replaces a
length-`H` sequence by one supported near `pH`; the generic conductor term
pays `pH`, corresponding to a full `p` loss before any special geometry is
used.

Pascadi's independent Weil-bound theorem cannot be used to discard this
exceptional branch.  Its normalized parenthesis contains

`|vartheta|A/(MN)=p^gamma`,

so its square root is already larger than the trivial scale for every
`gamma>0` in this register.  The author's general observation that the Weil
route can be preferable for large multipliers does not cover this `B>1` ray.

Knightly--Li prove Sato--Tate equidistribution for `lambda_f(p)` when `p` is
fixed and the level tends to infinity.  That quantifier is the opposite of
the present register.  Humphries' joint density theorem likewise states its
Hecke-prime set is fixed; Remark 7.2 explains that the advertised uniformity
requires `p << T^epsilon`.  Here `p` is the main growing conductor and is far
outside that range.  Neither theorem supplies `(PES-T2)`.

## 4. Why merely extending Pascadi's `L^6` range is not enough

Pascadi's new level-averaged exceptional large sieve enlarges an auxiliary
range from the earlier `L^4` to `L^6`.  In the unbalanced amplifier its
residual exceptional factor is

`(1+M^3/(N^2 L^7))^theta`.                               `(PES9)`

Hypothetically extending `L^6` to `L^(6+eta)` changes the denominator in
`(PES9)` to `L^(7+eta/2)`, and changes the optimized `L`-power.  It does not
change the `L=1` coefficient

`(M^3/N^2)^theta`,

which is exactly the factor present in `(PES1)`.  The blocking `K4` term is
therefore invariant under this one-parameter range extension.  A successful
argument must improve the joint large-prime/exceptional coefficient itself,
or avoid the `L=1` endpoint using additional product structure.

## 5. Most focused next theorem

The preliminary GL(1) large sieve supplies only the flat `qH` Ratios
baseline, so a source-guided stronger target is to keep the four
`a`-variables and the `z Delta1=Delta2` incidence inside a second spectral
large sieve, using
`nu_a`'s rectangular product origin, and gain `A^(7/128+delta)` in `K4`.
This asks for much less than the `A^(1/2)` potential budget identified in
Pascadi's footnote, but it requires a new incidence- and large-prime-support
preserving large sieve.  Any such local gain must also survive the full
Ratios normalization and supply part or all of the missing second factor
`Hq^omega` identified in
`unbalanced-product-register-gl1-large-sieve.md`.

The alternative large-prime input is a sparse Hecke-weighted version
of Pascadi's level-dependent exceptional large sieve which simultaneously:

1. keeps the fixed large prime `p` inside the geometric Kloosterman phase;
2. averages over Pascadi's six-factor spectral levels and their residues;
3. retains the rectangular variables `j,k` behind `(PES7)`;
4. saves `p^(7/768+delta)` over the existing mixed branch.

This is substantially weaker than Ramanujan or Selberg, but stronger than a
standard spectral large sieve.  The likely proof interface is a
Hecke-weighted relative Kuznetsov formula followed by the same divisor
absorption that gives Pascadi's level average, without first replacing the
sparse indices `ph` by an arbitrary interval of length `pH`.

## 6. Sources and status

- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917v1, Theorem 4.7, Proposition 4.3 and the remark after it:
  `https://arxiv.org/abs/2611.34917`.
- E. Assing, V. Blomer and J. Li, *Uniform Titchmarsh divisor problems*,
  Advances in Mathematics 393 (2021), Lemmas 3.1--3.2:
  `https://arxiv.org/abs/2005.13915`.
- C. Li and A. Knightly, *Kuznetsov's trace formula and the Hecke
  eigenvalues of Maass forms*, fixed-prime level-aspect theorem:
  `https://arxiv.org/abs/1202.0189`.
- P. Humphries, *Density Theorems for Exceptional Eigenvalues for
  Congruence Subgroups*, Theorem 1.1 and Remark 7.2:
  `https://arxiv.org/abs/1609.06740`.

`verify_pascadi_large_prime_exceptional_threshold.py` checks `(PES2)`--
`(PES6)` and `(PES10)` over all sixteen Pascadi branches, verifies the
`A^(7/128)` coefficient threshold, and verifies symbolically that an
`L`-range extension does not alter `K4`.

No fixed-conductor `2/2` Ratios asymptotic is claimed.  The proved content is
the exact threshold reduction and the inapplicability of the four standard
shortcuts; `(PES-T1)` and `(PES-T2)` are new theorem targets.
