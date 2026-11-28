# Crossing-Inverse Budget Barrier

## 1. Any right inverse pays quarter-power conductor

Let

`T_q=(q-1)^(-1)P B_1P`,                               `(CIB1)`

for the actual output-dependent conductor-one block.  The fourth-Schatten
sheaf theorem gives

`||T_q||<=C q^(3/4)/(q-1)=q^(-1/4+o(1))`.            `(CIB2)`

Suppose one starts from the post-Poisson one-character diagonal vector
`V` and tries to manufacture a selector vector `b` by solving

`V=T_q b`.                                            `(CIB3)`

Then, for every solution and every nonzero `V`,

`||b||>=||V||/||T_q||`

`     >=C^(-1)(q-1)q^(-3/4)||V||`.                   `(CIB4)`

This lower bound already holds on the largest-singular-value direction up
to the fixed sheaf constant.  Small singular values and support defects can
only increase the cost.  Thus quotienting all boundary directions and
proving invertibility does not make the inverse route quantitatively useful.

## 2. Endpoint exponent

At the current endpoint

`H=q^(9/554)`,                                        `(CIB5)`

the unavoidable factor `q^(1/4)` is

`q^(1/4)=H^(277/18)=H^(15+7/18)`.                     `(CIB6)`

The corrected global crossing budget permits a wrapper exponent only
through `c<=14`.  More exactly, inserting the inverse exponent `c=277/18`
into

`omega_c=1/4-(c+1)9/554`                             `(CIB7)`

gives

`omega_(277/18)=-9/554<0`.                            `(CIB8)`

Hence even a perfectly conditioned inverse on the regular image misses the
target by the residual factor `H`.  No lower bound for the smallest
singular value can repair this sign.

## 3. Consequence for the trace-formula route

The diagonal pairing

`sum_(v,chi)U_(v,chi)conjugate(V_(v,chi))`            `(CIB9)`

cannot be converted into a useful crossing estimate by inserting
`T_qT_q^(-1)` or `K_vK_v^(-1)`.  The local quarter-power contraction and the
inverse quarter-power expansion cancel before the required extra `H^(-1)`
gain is obtained.

The crossing must instead occur **forward** in an upstream Motohashi,
Blomer--Khan/Yang or matrix-space relative-trace identity, with the two
original Ratios coefficient legs serving as the row and selector synthesis
spaces before the one-character diagonalization.  The arbitrary-selector
factorization in
`arbitrary-selector-global-motohashi-factorization.md` proves that such a
forward assembly would retain the local norm.  It does not supply the
missing upstream embedding.

This barrier rules out an argument, not the target `(THCC)`.  No projected
Li--Liu hypothesis or Goldbach theorem is claimed.

## 4. Verification

`verify_crossing_inverse_budget_barrier.py` checks the exact rational
endpoint identities and verifies the abstract right-inverse lower bound on
deterministic matrices normalized to the proved `q^(-1/4)` ceiling.
