# Extreme-Resonance Character Moment

## 1. Multiplicative Fourier form

On a prime unit layer, the extreme dual resonance is

`A m congruent plus_or_minus B n mod q`,             `(ERCM1)`

with

`A,m asymp q^alpha`, `B,n asymp q^beta`,
`alpha+beta>=1`, `beta<=2/15`.                       `(ERCM2)`

Let `x_A,y_m,z_B,w_n` denote the four centered dyadic coefficient
sequences, including all separated smooth and odd-twist factors.  Define

`X_chi=sum_A x_A chi(A)`, `Y_chi=sum_m y_m chi(m)`,
`Z_chi=sum_B z_B chi(B)`, `W_chi=sum_n w_n chi(n)`.

Multiplicative character orthogonality gives the exact nonprincipal
resonance projection

`R_q^circ=(q-1)^(-1)sum_(chi!=chi0)`
` X_chi Y_chi overline(Z_chi W_chi)`,                `(ERCM3)`

with the sign in `(ERCM1)` absorbed by `chi(-1)`.  Principal and imprimitive
directions belong to the explicit local-density model.

## 2. Why GRH is exactly critical

The natural GRH square-root bounds have the sizes

`|X_chi|,|Y_chi|<=q^(alpha/2+o(1))`,
`|Z_chi|,|W_chi|<=q^(beta/2+o(1))`.                  `(ERCM4)`

Substituting `(ERCM4)` term by term in `(ERCM3)` gives only

`|R_q^circ|<=q^(alpha+beta+o(1)).`                   `(ERCM5)`

The double-Voronoi prefactor and resonant Ramanujan amplitude are

`q^(1-alpha-beta) * q^2`.

Consequently `(ERCM5)` returns

`q^(1-alpha-beta)q^2q^(alpha+beta+o(1))`
` =q^(3+o(1))`,                                      `(ERCM6)`

exactly the generic energy scale.  GRH controls the individual real parts
and individual character sums, but supplies no decorrelation among the four
character factors in `(ERCM3)`.

## 3. Ordinary large sieve remains critical

Let `P_chi=Z_chi W_chi`.  Since the short product length is

`H=q^(2beta)<=q^(4/15)`,

orthogonality gives its natural second moment

`sum_chi |P_chi|^2=q^(1+2beta+o(1)).`                `(ERCM7)`

The analogous long product has wraparound residue energy of natural size
`q^(4alpha+o(1))`.  Cauchy between the two character vectors is weaker than
`(ERCM5)` in the extreme wedge.  Combining the large sieve on one side with
the GRH pointwise bound on the other reproduces `(ERCM5)`, not a strict
saving.

Thus neither another scalar GRH estimate nor an uncentered fourth moment is
the missing input.

## 4. Exact remaining theorem

The sufficient character statement is

`sum_(chi!=chi0) X_chi Y_chi overline(Z_chi W_chi)`
` =o(q^(1+alpha+beta))`,                              `(ERCM)`

uniformly on the extreme Vaughan length polytope, with primitive/imprimitive
and parity sectors separated and with the Voronoi zero-frequency model
subtracted first.  Any fixed power saving is more than enough; a genuine
uniform logarithmic saving also suffices for the qualitative slow target.

Geometrically, `(ERCM)` says that the long-product character vector
`(X_chiY_chi)` is asymptotically orthogonal to the short-product vector
`(Z_chiW_chi)` after all model contractions are removed.  It is a
restricted principal-angle statement, not a bound for either vector norm.

## 5. Relation to existing reciprocity interfaces

The short vector has conductor length below `q^(4/15)`, while the long
vector has formal product length above `q^(26/15)` at the first extreme
edge.  A useful spectral reciprocity would have to dualize the long
coefficient vector while preserving its `l2` norm and pair it with the
short vector before absolute values.  This is precisely the coefficient-
compatible feature missing from the audited Blomer--Khan/Yang reciprocity
theorems (`LTRC` and `SSR10`).

An equivariant tensor construction can retain the four factor and parity
labels in `(ERCM3)`.  Ordinary Strassen spectral points control only the two
vector norms and therefore recover Cauchy, which is critical here.

## 6. Status

The character identity `(ERCM3)` and critical exponent calculation
`(ERCM4)--(ERCM6)` are exact.  `(ERCM)` is not a consequence of GRH or the
currently audited fixed-modulus moments.  It is the current prime-unit
frontier for the extreme checkerboard wedge.  The unit-variable
arbitrary-modulus additive-conductor ledger is handled in
`composite-additive-conductor-descent.md`; nonunits and exact transform main
terms remain separate.  The Type-II coefficient itself reduces to the
reciprocal derivative `(1/L)'` modulo already closed Type-I boundaries; see
`vaughan-typeii-reciprocal-derivative.md`.  With the dual divisor coefficient
it cancels to `(L'/L)^2` only on a common Mellin parameter; general ratio
weights leave a linked shifted ratio.  See
`mobius-eisenstein-mellin-locking.md`.  The actual Voronoi argument is
`mr^2/A`, and after one functional-equation conversion the exact remaining
object is the amplified differentiated `2/2` Ratios target `(AD2R)` in
`voronoi-ratio-kernel-amplified-ratios.md`.  Its two amplifier-dependent AFE
diagonals are the explicit finite Euler deformations in
`amplified-ratios-diagonal-deformation.md`; the centered remainder is still
unproved.  Primitive Gauss--Fourier support now removes the zero and all
nonunit additive frequencies inside each primitive conductor layer, so the
surviving local problem is automatically unit/gcd-one.  A portion with
`|x-y|<[4(alpha+2beta)-3]/22` is now power-saving by the unbalanced
Bettin--Chandee calculation in
`unbalanced-bettin-chandee-extreme-strip.md`; the `y=1/2` slice is
`alpha+2beta<19/18`.  The Li--Liu slow spectral hypothesis is not proved.
