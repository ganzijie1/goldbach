# Von Mangoldt Twist Energy and a Kuznetsov Reduction

## 1. The paired prime covariance

Let `N>2`, fix an odd character `omega mod N`, and take coefficient sequences
`a_n,b_m` supported on units in `(0,N)`.  Put

`F_chi=sum_(n,m)a_n b_m chi(n)bar(chi(m))`,

`D_chi=F_chi-F_(chi omega)`.                          `(VTK1)`

Then

`D_chi=sum_(n,m)a_n b_m chi(n)bar(chi(m))
 [1-omega(n)bar(omega(m))]`.                         `(VTK2)`

The parity supertrace is `sum_(chi even)D_chi`, and the earlier pairing
identity gives

`1/phi(N)sum_(chi even)D_chi
 =sum_(n+m=N)a_n b_m`.                                `(VTK3)`

Thus a model-centered version of `(VTK1)` is the direct prime-side object
behind `(PFZ-G)`.

## 2. Exact four-variable twist energy

Write

`Delta_omega(n,m)=1-omega(n)bar(omega(m))`.

Even-character orthogonality gives the exact identity

`E_omega=sum_(chi even)|D_chi|^2`

`=phi(N)/2 sum_(n,m,n',m')
 a_n b_m bar(a_(n')b_(m'))
 Delta_omega(n,m)bar(Delta_omega(n',m'))`

`  *[1_(nm'=mn' mod N)+1_(nm'=-mn' mod N)]`.         `(VTK4)`

The relevant congruences are determinant equations

`nm' minus_or_plus mn'=hN`.                           `(VTK5)`

They are the same geometric class of shifted divisor congruences treated by
the delta method, Voronoi summation, Kuznetsov and spectral large sieves in
fixed-modulus twisted fourth moments.

## 3. Required centered estimate

Let `D_chi^circ` denote `(VTK2)` after subtracting, before squaring, all
principal, Gamma, imprimitive and singular-series contractions.  Cauchy and
the exact pairing imply

`|phi(N)^(-1)sum_(chi even)D_chi^circ|^2
 <=[2phi(N)]^(-1)sum_(chi even)|D_chi^circ|^2`.       `(VTK6)`

Therefore the sufficient arithmetic theorem is

`sum_(chi even)|D_chi^circ|^2
 =o(phi(N)N^2 S(N)^2)`                               `(VTK-E)`

for every fixed smooth split pair.  This implies the weighted Goldbach
residual `o(NS(N))` and hence `(PFZ-G)`.

The centering in `(VTK-E)` is essential.  A generic positive fourth moment
contains main-sized diagonal determinant solutions and logarithmic factors;
bounding the uncentered energy cannot give the required little-oh statement.

## 4. A concrete analytic program

The exact reduction suggests the following non-elementary route.

1. Apply a fixed-depth Heath--Brown identity to each von Mangoldt factor,
   producing multilinear coefficient blocks with at least one short factor.
2. Insert a delta symbol for `(VTK5)` and separate the zero determinant,
   local-density and imprimitive contributions that form the exact model.
3. Apply Voronoi where a divisor-type convolution is present and Kuznetsov
   to the resulting Kloosterman bilinear forms.
4. Use a spectral large sieve uniformly in the prescribed modulus `N`, then
   sum conductor divisors without averaging the target.
5. Prove a power saving for the remaining centered determinant sums, strong
   enough for `(VTK-E)`.

Gao--Zhao demonstrate this architecture for divisor coefficients, primitive
characters and high odd prime-power modulus.  Their theorem does not execute
the program above: von Mangoldt coefficients lack the same direct Voronoi
formula, the Goldbach modulus is arbitrary and even, and their allowed
integer twists are far too short for a reciprocal approximation.  A
Heath--Brown decomposition plus composite-modulus spectral analysis is the
new work required.

Two 2026 inputs make the balanced-block part less speculative.  Blomer and
Pascadi prove a power saving `c^(-1/32)` for bilinear Kloosterman forms in
the critical square-root range, uniformly for all moduli `c`.  Pascadi's
non-abelian amplification supplies additional composite-level savings.  If
the centered Heath--Brown reduction reaches these forms with only
`N^o(1)` losses, any fixed power saving over the generic `N^(3+o(1))`
fourth-energy scale would imply `(VTK-E)`, since
`phi(N)=N^(1-o(1))` and the even Goldbach singular series is bounded below.

This is not yet a proof.  The unbalanced Type-I blocks, exact removal of the
zero-determinant/local-density terms and simultaneous treatment of all
conductor divisors still have to be fitted to the hypotheses of those
bilinear estimates.  The newest Kloosterman-fraction bound of Pascadi uses
level averaging for its exceptional-spectrum large sieve, so that component
cannot be specialized to the prescribed target `N` without de-averaging.

Primary sources:

- Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic
  characters*: https://arxiv.org/abs/2607.24311
- Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman
  sums*: https://arxiv.org/abs/2511.08445
- Pascadi, *Sums of Kloosterman fractions and applications*:
  https://arxiv.org/abs/2611.34917

## 5. Relation to tensor geometry

The commutator `[G,S]` from the supersymmetric pairing module packages the
same energy before diagonal compression.  OpenAI Euclidean placement can
retain the four coefficient labels and route a proved Hilbert--Schmidt bound
without an `l1` expansion.  Strassen tensor powers multiply or assemble the
local blocks, but they do not estimate the centered determinant sums in
`(VTK4)`.

Thus `(VTK-E)` is a genuine arithmetic interface at which automorphic
spectral theory could feed the tensor construction.  It is not a consequence
of tensor geometry alone.

## 6. Status

Equations `(VTK3)--(VTK6)` are exact.  They turn the odd-twist commutator
idea into a prescribed-modulus four-variable theorem and identify a
Kuznetsov/delta-method research program.  The power-saving estimate
`(VTK-E)` is not proved.
