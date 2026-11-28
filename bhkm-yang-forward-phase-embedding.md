# BHKM--Yang Forward Phase Embedding

## 1. The target and the BHKM phase

The remaining rectangular block has phase

`e_v(q j k bar(u))`,                                      `(BYF1)`

with `u,v asymp X`, `(u,v)=1`, `j,k asymp H`, and the
external prime `q>v`.  In BHKM, equations `(poisson1)` and `(tildeT)`
turn the conductor-`Q` congruence

`a n m = b r (mod Q)`

into the reciprocal phase

`e(+- bar(Q) b r n/(a m))`.                              `(BYF2)`

The exact balanced dictionary is

`Q=u,  a=b=1,  m=v,  r=q j,  n=k`.                      `(BYF3)`

Substitution in `(BYF2)` gives `(BYF1)` literally.  Before additive
reciprocity the corresponding Poisson phase is

`e_u(-q j k bar(v))`.                                    `(BYF4)`

The elementary identity

`e_u(-N bar(v)) e(N/(uv))=e_v(N bar(u))`,                `(BYF5)`

for `N=qjk`, is exactly BHKM's additive reciprocity step.  The small
Archimedean phase in `(BYF5)` is incorporated into their Mellin--Barnes
weight before `(tildeT)`.

This dictionary is preferable to putting `v` or `j` into `a,b`: it keeps
`a=b=1`, so no imbalance factor is introduced by the finite test.  It also
places the crossing upstream, and therefore does not encounter the
square-root inverse loss proved in
`crossing-inverse-budget-barrier.md`.

## 2. What must be encoded in the input vector

Under `(BYF3)`, the two long/linked coefficient coordinates are

`(m,r)=(v,qj)`,                                           `(BYF6)`

while the remaining short coordinate is `n=k`.  BHKM's special moment has
fixed Dirichlet coefficients in these coordinates, so its published
formula cannot simply be restricted to `(BYF6)` term by term.

Yang's type-I Fourier reciprocity is formally better suited to this
problem.  Theorem A is stated for every vector `varphi` in a generic
automorphic representation of `GL(3)`, and its generic geometric term is
linear in the two-variable Whittaker function

`W_varphi(diag(alpha gamma,gamma,1))`.                    `(BYF7)`

Thus a prospective input is a single pre-transform vector of the form

`varphi_(beta,gamma)`

` =sum_(v asymp X)sum_(j asymp H) beta_v gamma_j`

`       *pi(t(v,qj))varphi_0`,                            `(BYF8)`

where the torus translate `t(v,qj)` is chosen so that the Whittaker
samples in `(BYF7)` produce `(m,r)=(v,qj)`.  The `n=k` cutoff is then put
in the remaining Rankin--Selberg/Kirillov leg.  Linearity applies to the
whole vector `(BYF8)` before reciprocity; no pointwise summation over
`v,j` is logically necessary.

## 3. The exact missing vector theorem

Call `(YMWV)` the following statement.

1. Construct `(BYF8)` in the minimal or maximal Eisenstein realization
   used by Yang, with Whittaker samples equal to the two Mobius--Ratios
   coefficient legs, including the exact good-prime inverse Euler
   polynomials.  The unramified interpolation is now proved in
   `gl3-casselman-shalika-interpolation.md`.
2. Prove that the natural Gram norm of this growing translate vector is
   `q^(o(1))` times the coefficient `l2` norm.  The tempered spherical
   Hilbert-Gram statement is now proved in
   `gl3-two-cocharacter-gram-bound.md`; continuity of the regularized
   global period maps in this norm remains open.
3. Carry the squarefree conductor superposition in `u` through the
   identity before absolute values and retain the finite crossing operator
   on its regular channel.
4. Identify Yang's type-I terms `J_sing`, `J_dual`, `J_degen`,
   `J_degen^dagger` and `R_I^+-R_I^-` with the direct, Poisson-zero and
   swapped Ratios projections.

The exact local ratio polynomial from
`godement-jacquet-linked-hankel-transfer-audit.md` supplies the formal
inverse-Euler-factor encoding in a Schwartz test space.  It does not by
itself prove item 2 for the automorphic vector `(BYF8)`.  Conversely,
Yang's arbitrary-vector identity proves the required linearity but the
published analytic-newvector and spherical estimates do not state the
uniform growing-vector bound in item 2.

The common stabilizer of all translates in `(BYF8)` may have primorial
size.  This is not, by itself, a valid norm obstruction: the relevant
quantity is their matrix-coefficient Gram operator.  The rank-one
tempered estimate in `tempered-spherical-translate-gram.md` proves that
such a translate synthesis map can have only `X^(o(1))` norm despite its
large common stabilizer.  Extending that argument to Yang's two
`GL(3)` cocharacters is carried out in the two modules cited above.  The
next representation-theoretic step is continuity of the regularized
type-I periods on that explicit translate span.

No `(YMWV)`, `(THCC)`, projected Li--Liu hypothesis, or Goldbach theorem is
claimed here.

## 4. Primary sources and verification

- V. Blomer, P. Humphries, R. Khan and M. B. Milinovich, *Motohashi's
  fourth moment identity for non-archimedean test functions and
  applications*, equations `(defT)`, `(poisson1)`, `(addrec)` and
  `(tildeT)`, arXiv:1902.07042.
- L. Yang, *Spectral Reciprocity: A Fourier--Analytic Approach*, Theorem A
  and Proposition 2.2, arXiv:2512.03305.

`verify_bhkm_yang_forward_phase_embedding.py` checks `(BYF3)--(BYF5)`
over exhaustive coprime finite grids, and verifies the endpoint length
and inverse-budget ledgers.
