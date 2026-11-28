# Vaughan Type-II Reciprocal-Derivative Normal Form

## 1. Exact coefficient identity

Write `mu_>U=mu-mu_<=U` and
`Lambda_>V=Lambda-Lambda_<=V`.  The arithmetic coefficient carried by a
Vaughan Type-II leg is

`c_(U,V)=mu_>U * Lambda_>V`.                         `(VRD1)`

Since Dirichlet series differentiation gives

`mu * Lambda = -mu log`,                             `(VRD2)`

where `(-mu log)(n)=-mu(n)log n`, inclusion-exclusion yields the exact
decomposition

`c_(U,V)=-mu log`
`          -mu_<=U * Lambda`
`          -mu * Lambda_<=V`
`          +mu_<=U * Lambda_<=V`.                   `(VRD3)`

Every term after `-mu log` contains a factor of length at most `U`, `V`, or
`UV`.  With `U=V=q^(1/30-epsilon)`, each is an admissible Type-I boundary
kernel for the determinant-progression estimate.

## 2. Four-cycle consequence

The seven residual Vaughan patterns are exactly the patterns whose Type-I
vertices form an independent set of the determinant four-cycle.  Expand
every remaining Type-II vertex by `(VRD3)`.  If a boundary term makes two
Type-I vertices adjacent, that summand is already power-saving by
`(DPT-TI)`.  The only unclosed summands again have an independent Type-I
set, but every other vertex now carries the explicit coefficient

`f(n)=-mu(n)log n`.                                  `(VRD4)`

Thus the apparently arbitrary Type-II coefficient family is unnecessary:
modulo the already closed adjacent-Type-I faces, all seven residual shapes
reduce to the same seven independent-set patterns with `f` on the
complement.  In particular, the extreme checkerboard has two opposite
`f`-legs and two opposite Type-I legs.

This is a structural reduction, not an estimate for the remaining seven
forms.

## 3. Dirichlet-series interpretation

For `Re(s)>1`, define

`M_U(s,chi)=sum_(d<=U)mu(d)chi(d)d^(-s)`,
`P_V(s,chi)=sum_(m<=V)Lambda(m)chi(m)m^(-s)`.

Then `(VRD1)` is exactly

`C_(U,V)(s,chi)`
` =(1/L(s,chi)-M_U(s,chi))`
`   *(-L'/L(s,chi)-P_V(s,chi))`                     `(VRD5)`

and hence

`C_(U,V)=(1/L)' - M_U(-L'/L) - L^(-1)P_V + M_UP_V.` `(VRD6)`

The hard full coefficient `-mu log` is therefore the coefficient sequence
of `(1/L)'`, not of `L` or `L'/L`.  A dyadic block is obtained from `(VRD6)`
by Mellin inversion; it is not a central value of an ordinary positive
fourth moment.  On GRH, `1/L` has poles at the critical zeros, so shifting
this representation to `Re(s)=1/2` also requires explicit residue and
zero-avoidance control.

## 4. Audit of the 2025 mollified fourth moment

Gao--Wu--Zhao prove, for primitive even characters of general modulus, a
shifted fourth-moment error

`q^(-1/20+epsilon)(|h|+|k|)^(3/10)`

and a mollified error

`q^(-1/20+epsilon)y^(11/10)`.                       `(VRD7)`

Their asymptotic therefore permits `y<=q^(1/22-epsilon)`.  The short
product in the extreme checkerboard can have length

`q^(2beta)<=q^(4/15)`.                               `(VRD8)`

Inserting `y=q^(4/15)` into `(VRD7)` gives the positive exponent

`-1/20+(11/10)(4/15)=73/300`.                       `(VRD9)`

Moreover, their observable is
`|L(1/2,chi)|^4 |A(1/2,chi)|^2`, whereas `(VRD6)` requires a signed,
model-centered cross moment involving dyadic coefficients of `(1/L)'`.
The coefficient allowance in their theorem does not change either the
length obstruction or this reciprocal-versus-positive-moment mismatch.

The longer `q^(1/4-epsilon)` result mentioned there is an upper bound, not
an asymptotic with the off-diagonal main term subtracted; it is also shorter
than `q^(4/15)`.  It cannot imply the little-oh character inner product
`(ERCM)`.

## 5. Sharpened remaining theorem

After `(VRD3)`, `(ERCM)` may be restricted to coefficient vectors generated
by dyadic `-mu log` blocks, restricted divisor transforms, and the two short
Type-I kernels.  At the level of a single separated block this asks for a
connected fixed-modulus cross moment for the reciprocal derivative `(1/L)'`,
with:

1. the long and short vectors paired before absolute values;
2. primitive, imprimitive and parity sectors retained;
3. the Voronoi zero modes and local-density contractions subtracted;
4. uniformity through `alpha+beta>=1`, `beta<=2/15`.

This is strictly narrower than an arbitrary-coefficient `(ERCM)`, but it is
not supplied by the audited mollified fourth-moment theorems or by GRH.
There is also an exact cancellation after compatible block reassembly:
two `-mu log` legs times the dual `d_2` coefficient give `Lambda*Lambda`.
Whether the transformed kernel permits that common Mellin locking, and the
linked shifted ratio left when it does not, are treated in
`mobius-eisenstein-mellin-locking.md`.

## 6. Status

Equations `(VRD1)--(VRD6)` and the four-cycle reduction are exact.  They
replace the opaque Type-II frontier by an explicit logarithmic-Mobius,
blockwise negative-moment frontier.  Equations `(VRD7)--(VRD9)` prove that the current
general-modulus mollified fourth moment is outside the necessary length and
observable class.  No connected reciprocal-derivative moment with the
required saving, or compatible Mellin-locking assembly, is proved here, so
the Li--Liu slow spectral hypothesis remains open.

Primary source:

- Gao, Wu and Zhao, *The mollified fourth moment of Dirichlet L-functions*,
  https://arxiv.org/abs/2509.24690
