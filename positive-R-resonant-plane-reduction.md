# Positive-R Resonant-Plane Reduction

## 1. Equal-depth projective correction

In `positive-R-integral-alpha-classification.md`, dependence on the BFW
projective ratio occurs only when

`v(z)=g`, `z=varpi^g z_0`, `z_0 in O^x`.              `(PRR1)`

The bottom depth is generically `k=g` and jumps to `g+1` at

`z_0=a c_11/b_12 mod varpi`.                          `(PRR2)`

For an arbitrary residue weight `F(z_0)`, the radial sum therefore has
the exact decomposition

`W_g sum_(z_0!=0)F(z_0)`

` +(W_(g+1)-W_g)F(a c_11/b_12)`,                     `(PRR3)`

where `W_k` denotes the spherical output associated with bottom depth
`k`, including its central factor and support convention.  The first
term is projectively constant.  The second is a single evaluation
incidence and is diagonal after multiplicative Mellin transform unless
`F` itself contains an additive shift.

## 2. The only shifted radial plane

On `(PRR1)`, the outer variable is

`y=varpi^(-g)a^(-1)(varpi^mR_0-varpi^(g+1)z_0)`.     `(PRR4)`

There are three cases:

1. `m<g+1`: the leading unit of `y` is `R_0/a`, independent of `z_0`;
2. `m>g+1`: the leading unit is `-z_0/a`, a purely multiplicative ratio;
3. `m=g+1`: `y=varpi(R_0-z_0)/a`, which contains the shifted factor
   `R_0-z_0`.                                         `(PRR5)`

Thus a non-diagonal shifted-character correction can occur only on the
resonant plane

`m=g+1`.                                              `(PRR6)`

## 3. Spherical support leaves two resonances

Before the exceptional jump, the spherical dominant index is

`n=m-2g`.                                             `(PRR7)`

On `(PRR6)`, this is `n=1-g`.  Consequently all `g>=2` resonant blocks
are anti-dominant and vanish.  The only potentially nonzero shifted
blocks are

`(g,m)=(0,1)` and `(g,m)=(1,2)`.                      `(PRR8)`

At the exceptional incidence `(PRR2)`, the depth jumps to `g+1`, so its
index is `n-2<0` in both cases.  The exceptional Whittaker value is zero;
the correction in `(PRR3)` is therefore minus the generic radial value
evaluated at `(PRR2)`.

All other positive-`R`, integral-alpha contributions are either zero by
spherical support or multiplicatively diagonal radial wrappers.  To
finish their removal, one must insert the exact characters and verify
that the nonresonant Mellin multipliers match the natural synthesis Grams.
The genuinely shifted audit is reduced to the two finite blocks in
`(PRR8)`.

No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 4. Verification

`verify_positive_R_resonant_plane_reduction.py` exhausts the valuation
case split, checks the leading units in `(PRR4)--(PRR5)`, the support
indices, and the two-resonance conclusion over sampled prime fields.
