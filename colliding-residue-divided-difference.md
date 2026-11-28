# Colliding Residues as a Divided Difference

## 1. The universal two-pole identity

Let `A(lambda,s)` be holomorphic near `(lambda_0,0)`, and let `a(s)` and
`b(s)` be holomorphic pole tracks. For `a(s)!=b(s)`, put

`F(lambda,s)=A(lambda,s)/[(lambda-a(s))(lambda-b(s))]`. `(CRDD1)`

The sum of the two residues is exactly

`Res_(lambda=a) F + Res_(lambda=b) F`

`=[A(a(s),s)-A(b(s),s)]/[a(s)-b(s)]`.                `(CRDD2)`

The right side is the first divided difference of `A` in `lambda`.
Therefore, if `a(0)=b(0)=lambda_0`, it extends holomorphically to the
collision and

`lim_(s->0) (CRDD2)=partial_lambda A(lambda_0,0)`.     `(CRDD3)`

If the tracks agree identically, then `F` has a double pole and

`Res_(lambda=a(s)) A(lambda,s)/(lambda-a(s))^2`

`=partial_lambda A(a(s),s)`.                          `(CRDD4)`

Thus the separated-pole and collided-double-pole regularizations have the
same limiting derivative.

## 2. Constant-term regularization

Let

`CT_0 h=(2 pi i)^(-1) int_(|s|=epsilon) h(s) ds/s`.   `(CRDD5)`

This is coefficient extraction on a meromorphic germ and is linear.
Consequently, after all terms are expressed over a common numerator germ,
`CT_0` may be applied to the divided difference in `(CRDD2)`.  Derivative
terms caused by a collision are then forced by `(CRDD3)`; they are not
additional independent residue data.

The statement remains valid with nonzero analytic scalar factors in the
two denominators after absorbing them into `A`.  It does not identify two
different numerator germs.

## 3. Application to the BHKM--Yang comparison

`central-residue-germ-compression.md` proves that the BHKM `P^(3)` polar
families collide along the exact Yang diagonal specialization and that all
Yang type-I/dual tracks meet at `lambda=+/-1/2` at the center.  Equations
`(CRDD2)--(CRDD4)` imply:

1. once the BHKM and Yang local numerator germs agree at `lambda=1/2`,
   their complete positive collision term, including derivatives, agrees;
2. the same holds independently at `lambda=-1/2`;
3. no separate matching theorem is needed for every printed residue or
   for the derivative terms produced by coalescence.

The unresolved theorem is therefore numerator-germ equality at the two
points.  It includes the ramified Godement/Whittaker test, the principal
direction, scattering normalization, Archimedean transform and Haar
constants.  The divided-difference lemma does not prove this equality and
does not imply `(RDM)`, the full Motohashi wrapper, the projected Li--Liu
hypothesis or Goldbach.

## 4. Verification

`verify_colliding_residue_divided_difference.py` checks `(CRDD2)` for
random exact rational polynomials and pole locations.  It evaluates the
divided difference by the polynomial identity

`(a^j-b^j)/(a-b)=sum_(k=0)^(j-1) a^(j-1-k)b^k`

and verifies that its diagonal specialization is the exact derivative.
