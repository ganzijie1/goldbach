# Strongly Tempered Relative-Plancherel Wrapper Audit

## 1. The relevant spherical pair

After the generic Rankin--Selberg unfolding, the local `GL_3`--`GL_2`
period belongs to the Gross--Prasad-type pair

`H=Delta GL_2 subset G=GL_2 x GL_3`,

with the `GL_2` factor embedded in the standard upper block of `GL_3`.
This is a strongly tempered spherical variety in the sense of
Sakellaridis--Venkatesh.  For a tempered representation of `G`, restriction
of every matrix coefficient to `H` is integrable.  Their local Plancherel
theorem supplies a canonical nonnegative Hermitian period form on the
`H`-coinvariants.

This is the correct representation-theoretic setting for the desired
Hilbert continuity.  It is substantially stronger than treating the
period as an arbitrary tempered distribution on a Schwartz space.

## 2. What the published theorems do and do not give

Sakellaridis--Venkatesh prove the local Plancherel formula for strongly
tempered varieties and identify the canonical Hermitian form by integrating
tempered matrix coefficients over `H`.  Cai--Fan prove rationality and
meromorphy of canonical local periods in algebraic families for split
strongly tempered varieties without type-`N` roots; products of general
linear groups satisfy their rigidity condition.

These results give:

1. absolute local convergence on each tempered fibre;
2. positivity of the relative period Gram;
3. algebraic/meromorphic dependence on unramified representation
   parameters;
4. a relative Plancherel measure in which the period is the natural norm.

They do not state a uniform comparison between that relative norm and the
ordinary representation norm on a growing span of torus translates.  In
particular, rationality of a matrix coefficient in the Satake parameters
does not bound its size near poles, and pointwise `L^1(H)` convergence does
not provide a uniform operator norm on a family whose dimension grows with
`H`.

The global Yang identity also contains Whittaker-induced, degenerate and
residual pieces.  The strongly tempered theorem applies only after the
generic Rankin--Selberg piece has been separated; it does not perform the
Ratios residue matching.

## 3. Exact remaining Gram theorem

Let

`v_(m,n)=pi(t(m,n))v_0`, `m asymp X`, `n asymp H`,

be the explicit two-cocharacter translates from the BHKM--Yang embedding.
Define the ordinary and relative Grams

`G_std(i,j)=<v_i,v_j>`,

`G_rel(i,j)=alpha_pi(v_i,v_j)`,                       `(RPG1)`

where `alpha_pi` is the canonical local period form, with every polar
channel removed.  The exact quantitative target is

`G_rel <=H^(2c+o(1)) G_std` as positive forms,         `(RPG2)`

uniformly in the conductor and tempered spectral parameter.  Equivalently,

`||G_std^(-1/2)G_rel G_std^(-1/2)||`

` <=H^(2c+o(1))`.                                    `(RPG3)`

If `(RPG2)` holds with `c<=14`, the proved local `q^(-1/4)` gain survives
the global endpoint.  If the relative Plancherel normalization agrees with
the arithmetic synthesis Gram exactly, then `c=0` and every
`omega<259/1108` is available.

The earlier Harish--Chandra calculation proves the ordinary Gram bound
`||S||^2=(XH)^o(1)`.  It does not prove `(RPG2)`, because `G_rel` integrates
matrix coefficients over the subgroup and may have different boundary
asymptotics.  The arbitrary-vector open-orbit identity sharpens this
further.  On the generic `GL_3 x GL_2` tensor representation the relative
form factors as

`alpha_pi(v,w)=kappa ell(v)overline(ell(w))`,           `(RPG4)`

so `G_rel` is rank one.  The remaining theorem is the restriction norm of
the explicit Rankin--Selberg/Whittaker functional `ell` on the translate
span, equivalently `kappa b^*G_std^dagger b`.  This reduction and the
bounded base spherical density are proved in
`rank-one-rankin-selberg-period-reduction.md`.  The non-spherical translate
norm is still open.

## 4. Consequence for the proof program

Strongly tempered harmonic analysis supplies the correct Hilbert space but
not the required uniform comparison for free.  It replaces the unspecified
Schwartz-seminorm problem by the sharper theorem `(RPG2)`.  This is the
preferred non-elementary route because:

1. it is coefficient-compatible and acts before absolute values;
2. the determinant and conductor selector labels are already orthogonal;
3. all diagonal local and Archimedean multipliers disappear under Gram
   whitening;
4. only one explicit Whittaker functional on the translate span remains to
   be estimated in the generic channel.

No `(RPG2)`, full Motohashi factorization, projected Li--Liu hypothesis or
Goldbach theorem is asserted here.

## 5. Primary sources and verification

- Y. Sakellaridis and A. Venkatesh, *Periods and harmonic analysis on
  spherical varieties*, especially the strongly tempered local
  Plancherel theorem and Gross--Prasad examples.
- L. Cai and Y. Fan, *Families of Canonical Local Periods on Spherical
  Varieties*, Theorems 1.2, 4.18 and 4.22.
- M. Bjoerklund, D. Liu, J. Yu and G. Zhang, *Fourier Positivity for
  Spherical Functions I*, Lemma 3.1 and Theorem 3.2.

`verify_strongly_tempered_relative_plancherel_wrapper_audit.py` checks the
finite-dimensional generalized-Gram equivalence, support defects, and the
corrected endpoint ledger for `(RPG2)`.
