# Radial `W_6` Sixth-Moment Pairing Codimension

## 1. Six-ray cycle

Let `X_0,...,X_5` be disjoint ordered triples and put

`a_i=X_i union X_(i+1)` with indices modulo `6`.       `(SPC1)`

The sixth Schatten expansion uses the alternating tensor

`V_(a_0) tensor V_(a_1)^vee tensor ... tensor V_(a_5)^vee`. `(SPC2)`

Since the total tensor degree is `6<44`, an invariant of a product of
standard `SL_44` factors cannot use a determinant tensor.  Every classical
pairing mechanism therefore induces a perfect matching of the six ray
factors.  Direct and dual projective identifications both preserve the
second full exponent cumulant `Q`, so every such matching satisfies three
equations

`Q(a_i)=Q(a_j)` for `(i,j)` in the matching.           `(SPC3)`

There are fifteen perfect matchings.

## 2. Summary variables make the codimension exact

For a triple `X_i`, write

`s_i=sum_(x in X_i)x`, `b_i=sum_(x in X_i)x^2`.       `(SPC4)`

Then

`Q_i:=Q(a_i)=25(s_i+s_(i+1))^2-22(b_i+b_(i+1))`.     `(SPC5)`

For a fixed matching, regard its three differences `Q_i-Q_j` as affine
linear forms in `b_0,...,b_5`, over the polynomial ring in the `s_i`.
Their `b`-coefficient matrix has rank either three or two.

For nine of the fifteen matchings the rank is three.  Three independent
`b`-linear equations form a prime codimension-three ideal.

For the other six matchings the rank is two and the unique row
dependence eliminates every `b_i`.  Up to sign, the residual polynomial is

`50 Omega(s)`,
`Omega=s_0s_1-s_0s_5-s_1s_2+s_2s_3-s_3s_4+s_4s_5`. `(SPC6)`

This polynomial is nonzero.  Two independent `b`-linear equations give a
polynomial-ring quotient, in which `Omega` is a non-zero-divisor.  The three
matching equations again form a regular sequence of height three.

The map from each ordered triple to `(s_i,b_i)` is flat in characteristic
different from two: every fibre is the plane conic cut out by a fixed sum
and fixed sum of squares and has pure dimension one.  The product map is
flat, so pulling `(SPC3)` back to the eighteen label coordinates preserves
codimension.  Consequently every perfect-pairing locus has

`codimension at least 3`, hence `O(H^(15+epsilon))` box points. `(PUSS3)`

## 3. Exact sixth-moment exponent

Six top-weight edges cost `q^(-15)`.  A codimension-three pairing locus
therefore contributes

`H^15 q^(-15)=q^3q^(-15)=q^(-12)` at `H=q^(1/5)`.     `(SPC7)`

This is exactly the required sixth-moment scale.  The generic radial bound
alone gives

`H^18 q^(-15)q^(-1/2)=q^(-119/10)`,                  `(SPC8)`

which misses `q^(-12)` by `q^(1/10)`.  Thus the analytic requirement at
this first new order is precisely `(RSB_3)=q^(-1/10+epsilon)`.

## 4. What remains of `(USS_3)`

Uniform single-ray irreducibility rules out a one-factor invariant, and
`(PUSS3)` closes every standard/dual pairing component.  It does not by
itself classify a simultaneous specialization of several irreducible rays
to a smaller common Tannakian group with a primitive cubic, quartic or
sextic invariant.

The self-dual part of this problem is now closed by
`radial-w6-selfduality-codimension.md`.  Projective self-duality forces the
third, fifth and seventh translation-invariant exponent cumulants to
vanish; their three equations form a regular sequence.  Hence every
orthogonal or symplectic ray specialization has codimension at least three.

The connected irreducible nonseldual part is closed in
`radial-w6-tensor-decomposition-codimension.md`.  Dynkin's connected-
subgroup classification reduces every proper such rank-44 representation
to a `2*22` or `4*11` tensor decomposition.  The twelvefold tame exponent
then forces exponent support at most 23, whereas the exact critical-value
arrangement has support at least 25 on every allowed locus of codimension
at most two.  The unresolved non-pairing mechanism is therefore necessarily
disconnected/imprimitive at the identity component, or genuinely multi-ray.

Define

`(NPD3):` no non-pairing constant-specialization component of the six-ray
tensor has codimension below three.                   `(SPC9)`

Then

`(PUSS3)+(NPD3)=>(USS3)`,
`(USS3)+(RSB3)=>(FRL3)`.                              `(SPC10)`

The proved geometric statements are `(PUSS3)`, the self-dual exclusion
`(SD3)` and the connected tensor-decomposition exclusion `(TD3)`.  The
one-point tame-cover and subdirect-product argument in
`radial-w6-npd3-closure.md` closes the formerly residual
disconnected/imprimitive and multi-ray cases.  Thus `(NPD3)` and `(USS3)`
are proved.  The exact remaining sixth-order gate is the analytic
`q^(-1/10)` short-box saving `(RSB3)`.
Neither is supplied by ordinary Strassen tensorization of the fourth
average.

## 5. Verification boundary

`verify_radial_w6_sixth_pairing.py` enumerates all fifteen perfect
matchings, computes the exact `b`-matrix ranks, checks the six residual
cycle polynomials, and verifies `(SPC7)--(SPC10)`.  It does not prove
`(RSB3)`, `(FRL3)`, `(TSF6)` or slow Hypothesis S.  `(NPD3)` is closed by
the separate monodromy-drop module, not by this matching verifier alone.
