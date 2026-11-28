# Corrected Motohashi Wrapper-Loss Ledger

## 1. Purpose

The corrected local theorem is

`||P B_1P||<<q^(3/4)`,

so the normalized crossing has size `q^(-1/4+o(1))`.  At
`H=q^(9/554)`, the global assembly may spend at most `H^14`; `H^15`
already destroys the available power.  This note separates the wrapper
costs that are already proved from the exact regular and non-generic
identities that still have to be matched.

## 2. Costs already removed

The following operations do not consume a positive power of `H` in the
natural Gram norms.

| operation | proved cost | reason |
|---|---:|---|
| diagonal Gauss, Haar, zeta and root-number factors | `H^0` | polar decomposition after Gram whitening |
| Archimedean Mellin/Gamma multipliers | `H^0` | fiberwise whitening in the common Mellin parameter |
| conductor-one selector superposition | `H^0` | exact local character orthogonality |
| squarefree conductor supports | `H^0` | orthogonally tagged direct sum |
| signed determinant-lift labels | `H^0` locally only | disjoint valuation-one fibres `det X=p h (mod p^2)`; this is not by itself a global test-space direct sum |
| two-cocharacter tempered translate synthesis | `H^o(1)` | Harish--Chandra decay, gcd Schur bound |
| generic Rankin--Selberg restriction | `H^(1/2+o(1))` | translated Casselman--Shalika sample energy |
| fixed finite-rank principal/boundary channels | `H^0` | projected or retained as explicit residues |

These statements are proved respectively in
`ramified-normalization-whitening.md`,
`archimedean-mellin-whitening.md`,
`arbitrary-selector-global-motohashi-factorization.md`,
`squarefree-selector-direct-sum.md`, and
`valuation-one-determinant-shell-spectrum.md`, and
`gl3-two-cocharacter-gram-bound.md`, and
`rankin-selberg-translated-whittaker-energy.md`.  Their proofs are
structural and do not depend on the false `2sqrt(q)` endpoint.

## 3. The remaining wrapper identity

Let `E_H,F_H` be the natural coefficient Hilbert spaces for the two linked
Ratios legs, including the signed determinant label `0<|h|<=H`.  Let

`A_H:E_H->mathcal H_1`, `B_H:F_H->mathcal H_2`

be their actual adelic synthesis maps and let their Grams be
`G_A=A_H^*A_H`, `G_B=B_H^*B_H`.  After the direct and swapped residues are
removed, the exact statement needed is

`C_H=A_H^* U_H T_q V_H B_H`,                          `(CWL1)`

where `T_q=(q-1)^(-1)PB_1P` and

`||U_H||||V_H||<=H^(14+o(1))`.                        `(CWL2)`

This is sufficient.  For the generic Rankin--Selberg channel, the rank-one
period factorization, torus Riesz theorem and translated Whittaker energy
now prove the sharper exponent `c=1/2`, leaving

`omega_(1/2)=125/554>0`.                               `(CWL2a)`

What remains is to identify the actual regular adelic test with this
generic channel and to control the non-generic terms.  The stronger and
structurally natural target is that
`U_H,V_H` are partial isometries in the natural Plancherel/Gram measures;
then their cost is `H^0` and

`||G_A^(-1/2)C_HG_B^(-1/2)||`

` <<q^(-1/4+o(1))`.                                  `(CWL3)`

At the endpoint this leaves every

`omega<1/4-9/554=259/1108`.                           `(CWL4)`

The determinant register is an orthogonal direct sum in the finite
conductor-shell model.  It is not an independent rank-two orbit in Han
Wu's global kernel: rational scaling at the conductor is compensated at
the Archimedean place and at primes dividing the lift.  The proved global
control is instead the translated Rankin--Selberg sample energy, which
already sums the lift and Poisson-frequency coordinates at cost
`H^(1/2+o(1))`.  See
`adelic-determinant-register-compensation.md`.  No extra cardinality loss
may be added after that sample-energy estimate, but local disjointness
alone is not a proof of the global statement.

## 4. Why the published tempered-distribution statement is insufficient

Han Wu proves an equality of tempered distributions on
`S(Mat_2(A))` for every fixed test.  This supplies the correct exact
identity and the eight geometric degenerate distributions.  It does not,
by itself, supply `(CWL2)` for a growing family.

The quantitative estimate used in the proof is stated with an implied
constant depending on a Schwartz norm whose order depends on decay
parameters `N` (Proposition 2.8 and the estimates following it).  The paper
does not print that order as a function usable for the present family.  A
raw argument of the form

`|Theta(Psi_H)|<=C p_m(Psi_H)`                         `(CWL5)`

would give a wrapper exponent determined by the scaling of the unspecified
seminorm `p_m`.  Temperedness only says that some finite `m` exists; it does
not imply `m<=14`.  Therefore the phrase "tempered distribution" cannot be
used as a proof of the endpoint budget.

For the generic open orbit, the viable replacement has now been proved by
an exact Rankin--Selberg factorization and Whittaker coefficient sum, without
assigning a raw Schwartz seminorm to each translated summand.  The source
limitation remains relevant to the non-generic distributions until their
explicit formulas are matched.

## 5. Exact residual obligations

For the exact BHKM central test realized in
`archimedean-dual-weight-realization.md`, the fifth-order zeros at
`z=+/-1/2` annihilate Han Wu's two geometric residues, and the
conductor-one selector annihilates the continuous degenerate term. See
`central-test-annihilates-degenerate-terms.md`. Thus the non-generic
obligation is removed for this test.

Only one nonlocal statement remains in this route.

1. Prove the compensated adelic identity `(ADRC11)`: the rational
   determinant lift must act simultaneously at the conductor, at every
   prime dividing the lift and at infinity, while the conductor component
   is the corrected output-dependent `B_1` and the global short-register
   norm is the already proved `H^(1/2+o(1))` sample energy.

The good-prime compensation is also exact: under the BHKM dictionary the
lift and Poisson-frequency variables are precisely the `GL(2)` and `GL(3)`
translate registers used in the proved sample-energy theorem.  See
`lift-frequency-rankin-selberg-translate-dictionary.md`. The
conductor-local equality `(CMEU_q)` with the complete corrected `B_1`
distribution is now proved in natural Gram coordinates by
`sakellaridis-torus-kuznetsov-closure-audit.md`. What remains is a fresh
global assembly audit of `(ADRC11)`, not another local fundamental lemma.

The abstract regular identification is proved in
`han-wu-regular-rankin-selberg-identification.md`: the regular spectrum is
the `E_3 times GL(2)` Rankin--Selberg moment and the normalized bad-prime
weights reduce to natural projection Grams. The remaining statement is an
exact arithmetic test identity and does not follow from the published
qualitative distributional identity alone.

The local uniqueness part is now a theorem rather than a conjectural
comparison. Sakellaridis's split-torus transfer
`T=F_(Id,1)oF_(Id,1)` is a topological isomorphism from the nonstandard
Kuznetsov test space to `A\PGL_2/A`; it carries the singular germs and
matches relative characters. For the BFW conductor-one test over `Q_q`,
the exact raw dual factor is `tilde h_q=K_q/(q-1)^3`. After the proved Yang
output-dependent modulation, the corrected crossing is
`M_1=F B_1F^T`. The raw transformed matrix is
`(q-1)^(-2)U B_1U^T`. Both residue-class synthesis Grams equal
`(q-1)^(-1)I`, so two-sided whitening supplies the factor `(q-1)` and
gives the canonical block `(q-1)^(-1)P B_1P`, up to the explicit Mellin
unitaries. See `sakellaridis-torus-kuznetsov-closure-audit.md`. Thus no
conductor-local Haar or Gram scalar remains.

## 6. Sources and verification

- H. Wu, *On Motohashi's Formula*, arXiv:2001.09733, Theorem 1.5,
  Proposition 2.8 and the Godement--Jacquet kernel estimates.
- L. Yang, *Spectral Reciprocity: A Fourier--Analytic Approach*,
  arXiv:2512.03305, for the exact type-I/type-II regular, degenerate and
  residual distributions.
- Y. Sakellaridis, *Beyond Endoscopy for the Relative Trace Formula I:
  Local Theory*, Theorems 5.1 and 5.4, and *Transfer Operators and Hankel
  Transforms Between Relative Trace Formulas I*, Section 4.5.

`verify_corrected_motohashi_wrapper_loss_ledger.py` checks the rectangular
Gram-whitening identity, partial-isometry invariance, direct-sum accounting,
and every endpoint exponent used above.
