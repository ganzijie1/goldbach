# Graded Parity Supertrace Rigidity

## 1. The Goldbach statistic is graded

Let `H_N` be the character space modulo `N>2` and let

`J_N e_chi=chi(-1)e_chi`.                              `(GPS1)`

Because `-1` is a nonidentity element of the unit group, character duality
shows that the even and odd character sectors have equal dimension.  Write

`P_+=(I+J_N)/2`, `P_-=(I-J_N)/2`.

For a positive zero covariance `G_N`, the reflection anti-diagonal is

`Str_J(G_N)=Tr(J_NG_N)
 =Tr(P_+G_N)-Tr(P_-G_N)`.                              `(GPS2)`

Thus the fixed-total Goldbach signal is a `Z_2`-graded supertrace, not an
ordinary trace or norm.

## 2. Ordinary spectral geometry cannot see its sign

Choose a unitary parity swap `U_N` with

`U_N^*J_NU_N=-J_N`.                                   `(GPS3)`

For every positive semidefinite `G`, put `G'=UGU^*`.  Then `G` and `G'`
have identical eigenvalues and therefore identical Schatten norms, ordinary
moments `Tr(G^r)` and all other unitarily invariant operator data.  But

`Str_J(G')=Tr(U^*JU G)=-Str_J(G)`.                    `(GPS4)`

The same obstruction applies to an ordinary Strassen asymptotic spectrum:
once the parity involution is forgotten, `G` and `G'` are related by an
allowed isomorphism, so every ordinary spectral point takes the same value.
No scalar-invariant OpenAI Euclidean placement or unrestricted tensor
restriction can recover which of the two signs is the arithmetic one.

This is stronger than the earlier diagonal-tomography counterexample.  Even
complete knowledge of the ordinary spectrum of the positive covariance does
not determine the Goldbach supertrace.

## 3. Tensor powers preserve, rather than repair, the gap

For graded covariances `(G,J)` and `(H,K)`,

`Str_(J tensor K)(G tensor H)=Str_J(G)Str_K(H)`.       `(GPS5)`

Hence

`Str_(J^tensor r)(G^tensor r)=Str_J(G)^r`.            `(GPS6)`

Parity swapping every copy changes this by `(-1)^r`, while all ordinary
tensor spectral data remain unchanged.  Even powers erase the sign and odd
powers merely retain it; taking tensor roots cannot create a missing
little-oh cancellation.

## 4. The correct decorated bookkeeping

Set

`tau_+(G)=Tr(P_+G)`, `tau_-(G)=Tr(P_-G)`.             `(GPS7)`

Under tensor product the two nonnegative sector energies obey

`tau_+(G tensor H)=tau_+(G)tau_+(H)+tau_-(G)tau_-(H)`,

`tau_-(G tensor H)=tau_+(G)tau_-(H)+tau_-(G)tau_+(H)`. `(GPS8)`

Equivalently, `tau_++epsilon tau_-` is multiplicative in the hyperbolic
semiring `epsilon^2=1`.  Ordinary trace evaluates at `epsilon=1`; the
Goldbach supertrace evaluates at `epsilon=-1`.

This suggests the minimal tensor category for the problem: objects are
pairs `(G,J)` and admissible contractions must intertwine the parity
involution.  In that decorated category the sector traces are positive and
monotone separately.  Their difference is multiplicative but is not a
positive monotone spectral point.  Consequently category decoration fixes
the information loss but supplies no arithmetic cancellation by itself.

## 5. Consequence for the proof frontier

Any successful tensor route must retain `J_N` through every restriction and
prove a correlated estimate for

`Tr(P_+G_N)-Tr(P_-G_N)`                               `(GPS9)`

after the common pole, Gamma, imprimitive and singular-series model has been
subtracted.  Separate ungraded bounds, ordinary singular values, scalar
Strassen spectral points and tensor-power amplification cannot prove
`(PFZ-G)`.

The remaining arithmetic statement is exactly the fixed-window parity
supertrace law already identified in the reflection anti-diagonal module.
The new contribution here is a no-go theorem: forgetting the grading is an
irreversible quotient even when the full ordinary spectrum is known.

## 6. Status

Equations `(GPS2)--(GPS8)` are exact finite-dimensional identities.  They do
not prove that the parity supertrace is small.  They rule out ungraded
spectral geometry as a source of that saving and identify a `Z_2`-equivariant
tensor formulation as necessary bookkeeping for any further route.

