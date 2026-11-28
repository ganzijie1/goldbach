# Unbalanced Bettin--Chandee Extreme Strip

## 1. Fraction-sum parameters

Use the determinant-to-fraction scales from
`unbalanced-pascadi-maxshift-saturation.md`.  Let

`M=q^x`, `N=q^y`, `x>=y`,

`A_P=q^(x-1/2)`, `|vartheta|<=q^(x+1/2)`.            `(UBC1)`

The absorbed amplifier is part of the coefficient on the length-`M` leg;
its `l2` norm costs only `q^o(1)`.  Logarithmic derivatives and bounded
Mellin shifts also cost only `q^o(1)` on a separated dyadic block.

## 2. Insert the uniform trilinear theorem

Bettin--Chandee bound the Kloosterman-fraction form, apart from coefficient
norms and `q^o(1)`, by

`(1+|vartheta|A_P/(MN))^(1/2)`
` *[(A_PMN)^(7/20)(M+N)^(1/4)`
`   +(A_PMN)^(3/8)(A_P(M+N))^(1/8)].`                `(UBC2)`

The trivial scale is `(A_PMN)^(1/2)`.  At the maximal determinant, the
large-numerator prefactor in `(UBC2)` has exponent `(x-y)/2`.

The two terms in `(UBC2)`, relative to the trivial scale, therefore have
exponents

`E_1=(9x-13y)/20+3/40`,                              `(UBC3)`

`E_2=x/2-5y/8`.                                      `(UBC4)`

Both formulas include the maximal-shift prefactor; no small-`Delta`
restriction is being used.

## 3. The general near-balanced cone

Put

`S=x+y`, `gamma=x-y>=0`.                             `(UBC5)`

Then `(UBC3)--(UBC4)` become

`E_1=(-4S+22gamma+3)/40`,

`E_2=(-S+9gamma)/16`.                                `(UBC6)`

In the checkerboard polytope `S<=19/15<27/14`, the first inequality is the
decisive one.  Hence the gcd-one, unit-variable, nonzero-frequency block has
a power saving throughout the cone

`S>3/4`, `0<=gamma<(4S-3)/22`.                       `(UBC-C)`

In particular, every exactly balanced split `x=y=S/2` with `S>3/4` is
power-saving, including balanced blocks deep inside the extreme region.
The unresolved maximal-shift blocks are the sufficiently unbalanced ones,
not all blocks beyond a single `beta` threshold.

## 4. The `y=1/2` slice

On the natural first-edge slice

`y=1/2`, `x=1/2+gamma`,                              `(UBC7)`

equations `(UBC3)--(UBC4)` become

`E_1=-1/40+9gamma/20`,

`E_2=-1/16+gamma/2`.                                 `(UBC8)`

The first term is decisive throughout the relevant range.  Hence the
gcd-one, unit-variable, nonzero-frequency block has the relative saving

`q^(-delta_BC)`, `delta_BC=1/40-9gamma/20`,          `(UBC9)`

whenever

`gamma<1/18`.                                        `(UBC10)`

At `gamma=0`, `(UBC7)` recovers the balanced `1/40` saving.  At
`gamma=1/18`, the first term becomes critical; the second would remain
nontrivial until `gamma=1/8` but cannot dominate the sum in `(UBC2)`.

## 5. Translation to the checkerboard exponents

After absorbing the short product of length `q^(2beta)`, the arbitrary-leg
lengths satisfy

`S=x+y=alpha+2beta`.                                 `(UBC11)`

Thus the general proved cone is

`|x-y|<[4(alpha+2beta)-3]/22`.                       `(UBC-S)`

On `y=1/2`, one has

`gamma=x-y=alpha+2beta-1`.                           `(UBC12)`

Therefore `(UBC8)` closes the local extreme strip

`1<=alpha+beta`, `alpha+2beta<19/18`,                `(UBC-SLICE)`

subject to the dyadic placement `y=1/2` and the unit/gcd-one restrictions.
On the first extreme boundary `alpha=1-beta`, it covers

`0<=beta<1/18`.                                      `(UBC13)`

This is a genuine extension beyond the previously closed
`alpha+beta<1` region.

## 6. What remains

The estimate above is a local nonzero-frequency error bound.  A complete
checkerboard proof still has to:

1. propagate `(UBC7)` uniformly through gcd and composite conductor layers;
2. identify the zero Poisson frequencies with the exact Ratios/Voronoi
   principal and imprimitive model;
3. cover the unbalanced cone
   `|x-y|>=[4(alpha+2beta)-3]/22` and the remaining zero/one-Type-I
   four-cycle faces;
4. sum Mellin and dyadic partitions before any loss exceeds `delta_BC`.

Thus `(UBC-C)` enlarges the proved local checkerboard region but does not
prove `(AD2R)` or the Li--Liu slow spectral hypothesis.

Subsequent improvement: on the smooth top lift-frequency block, grouping the
forced lift `j` with the Poisson frequency `k` before applying the same theorem
improves the first exponent. The combined local frontier reaches
`alpha+2beta<13/12` on `y=1/2` and `beta<1/12` on the first extreme boundary.
See `unbalanced-product-register-bettin-chandee.md`. The zero-mode, composite
and global face-assembly limitations above remain unchanged.

Historical primary source for the fixed-lift calculation:

- Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1,
  https://arxiv.org/abs/1502.00769
