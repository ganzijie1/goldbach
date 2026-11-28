# Pointed Hankel--Schur Spectrum

## 1. A positive matrix-valued extension

Let `P=(H,e)` consist of a finite-dimensional self-adjoint operator `H`
and a marked vector `e`, not necessarily normalized.  Put

`m_k(P)=<H^k e,e>`, `k>=0`,

and for `r>=0` define the truncated moment matrix

`K_r(P)=[m_(i+j)(P)]_(0<=i,j<=r)`.                    `(HS1)`

This matrix is positive semidefinite because

`K_r(P)_(ij)=<H^i e,H^j e>`;                           `(HS2)`

it is the Gram matrix of `e,He,...,H^r e`.  Unlike a scalar positive
spectral point, `K_r` retains every signed odd moment as an off-diagonal
entry.  In particular,

`K_1(P)=[[m_0,m_1],[m_1,m_2]]`.                        `(HS3)`

For the normalized projected Goldbach pair
`P_N=(H_N^G,e_N^G)`, the target in `(GVS)` is exactly the entry

`K_1(P_N)_(0,1)=m_1(P_N)=<H_N^G e_N^G,e_N^G>`.         `(HS4)`

Thus matrix-valued positivity can preserve the Goldbach sign.  It avoids
the scalar positivity obstruction in `pointed-phase-spectrum-obstruction.md`
without pretending that the signed entry itself is nonnegative.

## 2. Exact semiring laws

Use coherent direct sum and tensor product

`P direct_sum Q=(H direct_sum A,e direct_sum f)`,

`P box_tensor Q=(H tensor A,e tensor f)`.              `(HS5)`

Then

`m_k(P direct_sum Q)=m_k(P)+m_k(Q)`,

`m_k(P box_tensor Q)=m_k(P)m_k(Q)`.                    `(HS6)`

Consequently

`K_r(P direct_sum Q)=K_r(P)+K_r(Q)`,

`K_r(P box_tensor Q)=K_r(P) circ K_r(Q)`,              `(HS7)`

where `circ` is entrywise, or Schur, multiplication.  The Schur product
theorem keeps the second matrix positive semidefinite.  The multiplicative
unit is the all-ones rank-one matrix, which is `K_r(1,1)`.

Therefore `K_r` is an exact homomorphism from pointed operator objects to
the positive semiring

`(PSD_(r+1), +, circ)`.                                `(HS8)`

Loewner order is compatible with multiplication: if `0<=X<=Y` and `Z>=0`,
then `0<=X circ Z<=Y circ Z`.  This is a genuine matrix-valued ordered
extension of the pointed tensor spectrum, not a scalar norm in disguise.

## 3. Why positivity still does not bound the Goldbach entry

The leading `2x2` principal minor gives exactly

`|m_1|^2<=m_0m_2`.                                    `(HS9)`

No use of larger Hankel matrices can improve `(HS9)` from positivity alone.
Fix `s>0` and any real `t` with `|t|<=s`.  The probability measure

`mu_(s,t)=((s+t)/(2s)) delta_s
          +((s-t)/(2s)) delta_(-s)`                   `(HS10)`

has

`m_(2j)=s^(2j)`,

`m_(2j+1)=t s^(2j)`.                                  `(HS11)`

Every finite Hankel matrix of these moments is positive semidefinite, since
for every polynomial `p`,

`sum_(i,j) conjugate(c_i)c_j m_(i+j)
 =int |p(x)|^2 dmu_(s,t)(x)>=0`.                       `(HS12)`

Yet `m_1=t` can be any point of the full interval `[-s,s]`.  At `t=+/-s`
the Cauchy bound `(HS9)` is attained at every truncation order.  Hence even
the complete hierarchy of positive moment matrices contains no universal
mechanism forcing the first signed moment to be smaller than its natural
spectral scale.

This is the relevant distinction from moment determinacy.  If all numerical
moments of the arithmetic pair were already known, they would of course
include `m_1`.  The issue is that abstract Hankel positivity supplies no new
estimate for that entry.

## 4. Tensor powers do not create a saving

From `(HS6)`,

`m_k(P^(box_tensor n))=m_k(P)^n`,

`K_r(P^(box_tensor n))=K_r(P)^(circ n)`.               `(HS13)`

Taking the `n`th root of the first-moment estimate therefore returns the
single-copy value.  Likewise `(HS9)` for `n` copies is

`|m_1|^(2n)<=m_0^n m_2^n`,                             `(HS14)`

whose `n`th root is precisely `(HS9)`.  Schur powers amplify a saving that
is already present, but cannot manufacture one.

The same obstruction survives scalarization.  Extracting the `(0,1)` entry
recovers the desired signed moment, but it is not a positive functional on
the PSD cone: `K_1(-1,1)=[[1,-1],[-1,1]]` is positive semidefinite and has
negative `(0,1)` entry.  Positive scalar prices can bound its magnitude only
through diagonal/even-moment information, returning `(HS9)` or a stronger
phase-blind condition.

## 5. Consequence for the surviving Li--Liu target

The construction gives the cleanest positive container currently available
for the Goldbach-visible phase:

- it preserves coherent direct-sum cancellation entrywise;
- it is tensor multiplicative through the Schur product;
- it stays inside a positive ordered cone;
- it exposes `(GVS)` as one named off-diagonal entry.

But it also proves a boundary.  Neither positivity of all local moment
matrices nor asymptotic Schur powers imply

`m_1(P_N)=o(S(N))`.                                    `(HS15)`

A proof must add an arithmetic comparison that excludes the extremal
two-point measures `(HS10)` for the projected prime operator.  Examples of
sufficient extra input are a signed fixed-target correlation estimate, a
uniform comparison with a reference moment matrix whose first odd moment is
small, or a phase-sensitive relative trace estimate.  Such an input is
exactly where the two Hecke legs and determinant frequency must remain
visible; it cannot come from the abstract tensor semiring.

Thus the matrix-valued route is viable as an interface, but not as a proof
of the remaining spectral hypothesis.  It sharpens the search: the missing
theorem is an arithmetic Loewner or off-diagonal comparison, not another
universal positive tensor functional.

## 6. Verification

`verify_pointed_hankel_schur_spectrum.py` checks in exact integer and
rational arithmetic:

- the Gram identity and positive quadratic forms for `K_r`;
- direct-sum additivity and tensor/Hadamard multiplicativity;
- the two-point moment formula through arbitrary tested orders;
- positivity of every tested two-point Hankel truncation;
- sharpness of `(HS9)` and invariance of the bound under tensor powers.

