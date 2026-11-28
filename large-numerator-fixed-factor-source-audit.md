# Large-Numerator / Fixed-Factor Source Audit

## 1. The phase that must be estimated

After Poisson summation, an amplified determinant block contains

`e(-Delta k inverse(lh)/z)`,                              `(LFA1)`

with dyadic lengths

`lh asymp q^x`, `z asymp q^y`, `k asymp q^(x-1/2)`,
`x>=y`, and `|Delta|<=q^(x+1/2)`.                       `(LFA2)`

Write the amplifier length as

`h asymp H=q^r`, `l asymp q^(x-r)`.                     `(LFA3)`

The already proved Bettin--Chandee treatment absorbs `h` into `u=lh`.
At the maximal determinant it gives the cone in
`unbalanced-bettin-chandee-extreme-strip.md`.

This note checks whether three newer variants genuinely enlarge that cone.

## 2. Wright I: fixed denominator factor

Additive reciprocity gives

`e(-Delta k inverse(lh)/z)`
` =e(Delta k inverse(z)/(lh)) e(-Delta k/(lhz))`.        `(LFA4)`

For a fixed `h`, the first factor formally has Wright's variables

`M_W=q^y`, `N_W=q^(x-r)`, `A_W=q^(x-1/2)`,
`R_W=h asymp q^r`, `vartheta=Delta`.                    `(LFA5)`

The coprimality condition is the right one:
`(z,lh)=1` becomes `(m,nR)=1`.  However, the second factor in `(LFA4)`
is a nonseparable oscillatory weight.  Its normalized phase size is

`|Delta|A_W/(M_W N_W R_W)=q^(x-y)`                     `(LFA6)`

at the maximal determinant.  Thus Wright's theorem is not a literal bound
for `(LFA1)` without a separate oscillatory-weight decomposition.

There is nevertheless a decisive optimistic audit: grant that decomposition
for free.  Theorem 2.1 of Wright I then gives, relative to the full trivial
four-variable scale, the outer exponent

`O=(x-y)/4+r/2`,                                       `(LFA7)`

and the five bracket exponents

`b_1=-(x-r)/8`,
`b_2=x/8-y/4`,
`b_3=y/10-x/5+1/40`,
`b_4=-3r/20+3/40-y/5`,
`b_5=3(x-r)/8-y/2`.                                   `(LFA8)`

The `h`-sum costs `H^(1/2)` by Cauchy, but this exactly converts
`(A_W M_W N_W)^(1/2)` into the original
`(A_W q^x q^y)^(1/2)` trivial scale.  It is not an additional relative
loss; all genuine `h`-dependence is already present in `(LFA7)--(LFA8)`.

On the first extreme boundary

`x=1/2+beta`, `y=1/2`, `r=2beta`,                      `(LFA9)`

the five relative exponents `W_i=O+b_i` are

`W_1=W_2=-1/16+11beta/8`,
`W_3=-1/40+21beta/20`,
`W_4=-1/40+19beta/20`,
`W_5=-1/16+7beta/8`.                                  `(LFA10)`

The third term is decisive near the origin, so even this optimistic use is
power-saving only for

`beta<1/42`.                                           `(LFA-W)`

This is strictly contained in the existing Bettin--Chandee range
`beta<1/18`.  Accounting for the nonseparable correction in `(LFA4)` can
only add work or loss; it cannot turn Wright I into an extension of the
proved cone.

## 3. Dong--Robles--Zeindler: the numerator is the actual numerator

The new form in Dong--Robles--Zeindler is

`sum_(a,m,n) nu_a alpha_m beta_n e(a inverse(m)/n)`.    `(LFA11)`

To apply it to `(LFA1)`, the actual numerator label must be
`a=Delta k`.  Sparse support on multiples of `Delta` is allowed by arbitrary
coefficients, but its dyadic support scale is still

`A_D=|Delta|A_W`.                                      `(LFA12)`

At the maximal determinant,

`A_D=q^(2x)=X_D^2`, `X_D=max(q^x,q^y)=q^x`.            `(LFA13)`

Theorem 1.1 requires `A_D<=X_D^(1/10)`.  The larger-numerator estimate in
Section 6.3 reaches only `A_D<=X_D^(1/4-eta)`.  Neither condition is close
to `(LFA13)`.  Treating `k` as the numerator length while hiding `Delta` as
a fixed multiplier would change the theorem being applied.

The same paper explicitly says that a variant combining its improvement
with a fixed denominator factor is not proved there and is left for future
work.  Hence the Dong--Robles--Zeindler numerator saving and Wright's fixed
factor saving cannot be spliced into a published hybrid estimate.

## 4. Wright II: subdyadic support is absent here

Wright II improves Bettin--Chandee when both inverse variables are supported
on genuinely subdyadic intervals or congruence-class segments.  In
`(LFA1)`, the arbitrary `l` and `z` coefficients occupy full dyadic blocks;
the determinant and primitive additive projector do not localize both
supports to shorter intervals.

Artificially partitioning each full block into `X^eta` short pieces creates
`X^(2eta)` pairs.  Even the stated `X^(-7eta/5)` per-piece improvement then
leaves `X^(3eta/5)` after absolute summation.  A useful application would
need an additional square-summable orthogonality across the short pieces;
Wright II does not provide that statement for the present coefficient
array.

## 5. Consequence

The three source-level comparisons rule out a false enlargement:

1. Wright I has the right fixed-factor syntax only after reciprocity, but
   even a free treatment of the correction gives merely `beta<1/42`;
2. Dong--Robles--Zeindler controls the actual numerator, whereas the present
   maximal actual numerator has scale `X_D^2`;
3. Wright II needs native subdyadic support, which the present block lacks.

These three newer source theorems do not improve the fixed-lift cone. A later
reorganization does: `unbalanced-product-register-bettin-chandee.md` exploits
the forced progression `Delta=jq` by grouping `j` with the Poisson frequency
`k` before applying the original uniform Bettin--Chandee theorem. It reaches
`beta<1/12` on the first extreme boundary. That improvement does not alter the
negative applicability conclusions for Wright I, Wright II, or
Dong--Robles--Zeindler above.

The remaining target is still a full-conductor, unit-frequency estimate on
the more unbalanced cone, together with zero modes and global face assembly.
The Li--Liu slow spectral hypothesis is not proved.

Primary sources:

- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli
  and unbalanced convolutions*, Theorem 2.1,
  https://arxiv.org/abs/2604.25177
- Thomas Wright, *Trilinear Kloosterman fractions II: subdyadic intervals
  and nearly balanced convolutions*, Theorem 2.1,
  https://arxiv.org/abs/2608.27732
- Anji Dong, Nicolas Robles and Dirk Zeindler, *Bilinear forms with
  Kloosterman fractions and applications*, Theorem 1.1 and Section 6.3,
  https://arxiv.org/abs/2601.00292

