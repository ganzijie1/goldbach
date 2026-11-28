# Vaughan Four-Leg Face Reduction

## 1. Exact two-cutoff identity

Let `mu_<=U`, `Lambda_<=V` denote the corresponding truncated arithmetic
functions, and let `1` denote the constant-one function under Dirichlet
convolution.  Vaughan's identity in the form needed here is

`Lambda = mu_<=U * log`
`         -mu_<=U * Lambda_<=V * 1`
`         +mu_>U  * Lambda_>V  * 1`
`         +Lambda_<=V`.                              `(VFR1)`

The first two terms are Type I.  Their short convolution lengths are at
most `U` and `UV`, respectively.  The third is Type II.  On a central
Goldbach shell `n asymp q`, the last term vanishes once `V=o(q)`.

Choose

`U=V=q^(1/30-epsilon)`.                              `(VFR2)`

Every Type-I short coefficient then has length

`D<=UV<=q^(1/15-2epsilon)`.                          `(VFR3)`

## 2. Unequal short factors

The determinant-progression calculation extends to dyadic short lengths
`D,E`, not necessarily equal.  Put `W=max(D,E)`.  After cross-grouping,
the two arbitrary lengths are `Dq/g,Eq/g`, the numerator length is
`qDE/g`, and the Poisson prefactor is `g/(DE)`.

The two Bettin--Chandee contributions become

`q^(14/5+o(1))(DE)^(7/10)W^(1/4)g^(-9/5)`
` +q^(23/8+o(1))(DE)^(7/8)W^(1/8)g^(-15/8).`        `(VFR4)`

If both `D,E<=q^(1/15-epsilon)`, the first short-factor exponent is at most
`11/100-(33/20)epsilon`, below its budget `1/5`; the second is at most
`1/8-(15/8)epsilon`, strictly below its budget `1/8`.  Hence every pair of
Type-I legs that can occupy the two smooth positions has a power saving.

## 3. Which pairs can be smooth

Arrange the four variables of

`x y'-y x'=j q`                                      `(VFR5)`

at the vertices of a four-cycle.  A row or a column of the associated
`2 by 2` determinant can be chosen as the two smooth slots.  These are
exactly the four edges of the cycle.  The odd-twist multiplier is a sum of
products of one-variable character weights, so choosing a different edge
only reallocates those weights among the coefficient sequences.

Therefore a Vaughan type pattern is closed by `(VFR4)` whenever two
adjacent vertices are Type I.

## 4. The exact residual face list

A pattern is not closed precisely when its Type-I vertices form an
independent set of the four-cycle.  There are seven such patterns:

- one pattern with no Type-I legs: four Type-II legs;
- four patterns with one Type-I leg: three Type-II legs;
- two checkerboard patterns with two opposite Type-I legs: two opposite
  Type-II legs.

No pattern with three or four Type-I legs remains.  No pattern with two
adjacent Type-I legs remains.  Thus the full four-von-Mangoldt problem has
been reduced, at the level of Vaughan types, to the Type-II checkerboard
family and its three/four-Type-II extensions.

## 5. Internal Type-II lengths

The Type-II term in `(VFR1)` has the form

`sum_(r s=n) a_r`,
`a_r=sum_(d m=r,d>U,m>V)mu(d)Lambda(m)`.             `(VFR6)`

It satisfies `r>UV`, but `r` can range almost up to `q`; the complementary
plain variable has length `q/r`.  Consequently `(VFR3)` does not turn a
Type-II leg into another admissible Type-I leg.  The remaining task is to
dyadically resolve the exponent `rho=log r/log q` on each residual vertex
and cover the resulting two-, three-, and four-vertex polytope using:

1. the unequal Blomer--Pascadi Kloosterman bounds;
2. their shifted-convolution input near three-balanced faces;
3. a new fixed-modulus estimate if the checkerboard faces remain critical.

The relevant next certificate is a finite region cover in the internal
Type-II exponents, not a further refinement of the Type-I cutoff.

## 6. Status

The Vaughan identity, the unequal Type-I exponent ledger, and the seven-
pattern graph classification are exact.  They remove all four-leg patterns
containing an adjacent Type-I pair.  No bound is yet proved here for the
seven residual Type-II patterns, so `(VTK-E)` and the Li--Liu slow spectral
hypothesis remain open.

Primary sources:

- Bettin--Chandee, *Trilinear forms with Kloosterman fractions*:
  https://arxiv.org/abs/1502.00769
- Pascadi, *Sums of Kloosterman fractions and applications*:
  https://arxiv.org/abs/2611.34917

