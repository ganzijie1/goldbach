# Corrected Motohashi Crossing Global Budget

## 1. Normalized local operator

Let `B_1` be the actual `delta=1` output-dependent incidence block from the
corrected BFW--Jacquet shell, and let `P` remove constants.  Put

`T_q=(q-1)^(-1)P B_1P`.                                `(MCG1)`

The fourth-Schatten trace-sheaf theorem gives

`||T_q||<<q^(3/4)/(q-1)=q^(-1/4+o(1))`.               `(MCG2)`

This normalization compares the regular crossing with the flat coherent
operator scale.  It is the quantity relevant to a canonical correlation,
not the unnormalized incidence norm by itself.

The older discriminant kernel `R_q` still obeys the exact bound
`||P_0R_qP_0||<=2sqrt(q)`.  That theorem concerns the block before the
output-dependent shell modulation is composed.  It cannot be substituted
for `(MCG1)`: the proposed identical endpoint for `B_1` is disproved at
`q=113`.

## 2. Deterministic factorization lemma

Let `A:E->H_1` and `B:F->H_2` be injective synthesis maps, with Gram
operators

`G_A=A^*A`, `G_B=B^*B`.                                `(MCG4)`

Suppose the exactly centered global cross-Gram has the factorization

`C=A^* T_q B`,                                          `(MCG5)`

after identifying the local conductor registers of `H_1,H_2`.  Then its
whitened cross operator is

`G_A^(-1/2) C G_B^(-1/2)`

` =(A G_A^(-1/2))^* T_q (B G_B^(-1/2))`.              `(MCG6)`

Both outer maps are isometries on the Gram supports.  Therefore

`kappa(A,B)<=||T_q||<<q^(-1/4+o(1))`.                 `(MCG7)`

This lemma is coefficient-independent.  All good-prime Hecke--Mobius
vectors may be arbitrary columns of `A` and `B`; no `l1` summation over
those coefficients occurs after `(MCG5)` is established.

More generally, if the assembled identity is

`C=A^* U T_q V B`                                      `(MCG8)`

with wrapper norms `||U||||V||<=H^c`, then

`kappa(A,B)<<H^c q^(-1/4+o(1))`.                       `(MCG9)`

The wrapper exponent is the only remaining norm budget.

## 3. Endpoint budget

At the current Ratios endpoint

`H=q^(9/554)`.                                          `(MCG10)`

The target is

`kappa<<H^(-1)q^(-omega+epsilon)`.                     `(MCG11)`

Combining `(MCG9)--(MCG11)` leaves the admissible power

`omega_c=1/4-(c+1)9/554`

`       =[277-18(c+1)]/1108`.                          `(MCG12)`

In particular,

`omega_0=259/1108`,                                    `(MCG13)`

`omega_1=241/1108`,                                    `(MCG14)`

`omega_14=7/1108>0`,                                   `(MCG15)`

while `omega_15=-11/1108<0`.                           `(MCG16)`

Thus any residue-compatible global assembly with total wrapper loss at
most `H^14` still proves a positive-power `(THCC)` estimate.  Optimizing a
local leading constant is irrelevant; the exponent and wrapper count are
what matter.

## 4. Exact remaining theorem

`arbitrary-selector-global-motohashi-factorization.md` proves the fixed-
conductor whitening lemma for the older unmodulated crossing.  The corrected
shell analysis shows that the actual local middle block is `B_1`, not that
older discriminant kernel.  The same coefficient-independent whitening
argument remains valid once the corrected block is inserted, but the exact
adelic identity must be written with its output-dependent character
translation retained.

The unproved statement is now a factorization theorem, not a new local
cancellation conjecture:

`(MCGF)` For the q-dependent matrix-space test encoding the two linked`

`Ratios legs, Han Wu's double-centered distribution, after the direct and`

`swapped residues are removed, has the form (MCG8) with c<=14.`

Its remaining obligations are:

1. construct the factorizable test `Psi_(q,H)` whose regular geometric
   orbit is the determinant-lift register `0<|h|<=H`;
2. identify `DeltaDelta_3` and `DeltaDelta_4` exactly with the two Ratios
   residue projections, including parity and ramified Euler corrections;
3. identify the two concrete Hecke--Mobius legs with the row and selector
   synthesis columns of the corrected output-dependent incidence block,
   rather than replacing that block by the older discriminant kernel or
   collapsing the legs by Hecke multiplication;
4. prove that the Archimedean cutoff, lift multiplicities and local
   Sobolev changes together cost at most `H^14` in the whitened norm.

If the wrappers are unitary partial Fourier/Hankel maps and orthogonal
projections, as the local formulas suggest, then `c=0` and `(MCG7)` gives
`(THCC)` immediately with any `omega<259/1108`.  That identification is not
claimed here: the published Motohashi identity is valid for each fixed
Schwartz test, but its source does not state the conductor-uniform
factorization `(MCGF)` for this growing linked test family.

## 5. Consequence for the research frontier

The prime-conductor arbitrary-superposition problem is closed.  The
remaining frontier is to audit the exact local-to-global test and its two
degenerate distributions.  A proof of `(MCGF)` with `c<=14` would imply
the projected two-leg canonical-correlation estimate; it would still need
to be inserted into the already recorded Ratios-to-Li--Liu reduction.  No
projected Li--Liu hypothesis or Goldbach theorem is asserted in this
module.

`verify_motohashi_crossing_global_budget.py` checks the whitening
factorization on exact rational matrices and every corrected endpoint
exponent in `(MCG12)--(MCG16)`.
