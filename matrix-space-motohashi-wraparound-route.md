# Matrix-Space Motohashi Route for Linked Wraparound

## 1. Why the matrix-space formula is structurally relevant

Han Wu constructs a tempered Motohashi distribution on
`S(Mat_2(A))`, the full Schwartz--Bruhat space on adelic `2 x 2` matrices.
The starting kernel is

`KK(x,y)=sum_(0!=xi in Mat_2(F)) Psi(x^(-1)xi y)`.   `(MSM1)`

Before spectral expansion it is double-centered:

`DeltaDelta=KK-NK-KN+NN`,                            `(MSM2)`

where `NK` and `KN` are the two unipotent constant terms and `NN` is their
intersection.  This is the automorphic analogue of applying
`(I-P_x)(I-P_y)` before taking norms.  It matches the ordering required by
the centered Ratios problem better than a positive moment followed by an
absolute-value estimate.

The acting torus is `H=(GL_1)^3`, with

`x^(t_1,t_2,z)=a(t_1)^(-1)x d(t_2 z,z)`.             `(MSM3)`

In particular,

`det(x^(t_1,t_2,z))=t_1^(-1)t_2 z^2 det(x)`.         `(MSM4)`

Thus the determinant-zero strata are invariant and naturally become the
degenerate distributions, while nonzero determinant orbits stay on the
regular spectral side.

## 2. The exact published identity

For every `Psi in S(Mat_2(A))`, Wu proves the identity of tempered
distributions

`M_3(0,Psi)+DS(0,Psi)=M_4(0,Psi)+DG(0,Psi)`.         `(MSM5)`

Here `M_4` is the GL(1) fourth-moment distribution, `M_3` is the GL(2)
cubic-moment distribution with a Godement--Jacquet zeta integral, and
`DG,DS` are the geometric and spectral degenerate terms.  In the trivial
character case the total degenerate distributions are expressed by
explicit residues of the projected `M_4` and `M_3` distributions.  The
formula therefore preserves the main/degenerate terms instead of hiding
them in an error estimate.

The theorem is valid for the whole Schwartz--Bruhat space, not merely a
single spherical test.  At any finite set of places one may choose compactly
supported locally constant matrix tests and use the unramified basic test at
all remaining places.  This gives enough formal room to encode finite Hecke
polynomials and determinant congruence projectors.

## 3. Proposed linked-ratio test family

The linked one-sided Ratios coefficient is

`c_(a,s)(n)=n^(-a)prod_(p|n)(1-p^(a-s)).`            `(MSM6)`

After smooth truncation, the first genuine fixed-conductor remainder is the
prescribed wraparound

`W_(q,H)=sum_(0<|h|<=H) sum_m`

` [c(m+hq)d(m)-Main_h(m;q)]`.                        `(MSM7)`

The high-value construction problem is to build a factorizable,
`q`-dependent test `Psi_(q,H)` with the following properties:

1. the regular geometric distribution `M_4(0,Psi_(q,H))` equals `(MSM7)`
   after Mellin integration over the numerator and denominator shifts;
2. the eight geometric degenerate distributions `DG_j` combine to the
   exact direct and swapped Ratios main terms, including parity and bad
   Euler factors;
3. the regular spectral distribution `M_3`, after its continuous residue
   `DS` is removed, has a conductor-uniform power saving.

Call these three statements the matrix-space transfer lemma `(MST)`.
Unlike a generic relative trace proposal, `(MST)` specifies the test space,
the centering operator and the degenerate terms that must be matched.

There are two possible ways to encode `(MSM6)`.  One may insert finite local
Hecke polynomials at the primes in a smooth truncation, or retain the
numerator and inverse Euler factors inside the local Godement--Jacquet zeta
integrals and prove a linked local transform.  The second option is more
economical because modifying a separate local test at every prime below the
truncation creates a growing ramification set.

## 4. What the published formula does not prove

Equation `(MSM5)` is qualitative with respect to the present conductor
family.  Its convergence estimates depend on Schwartz norms of `Psi`; the
paper does not bound those norms for a family ramified at a number of places
growing with `q`, nor does it construct `Psi_(q,H)` from `(MSM6)`.

Consequently, three quantitative obligations remain:

1. **Local fundamental lemma.**  Show that the linked Euler factor and the
   quotient shift `m_1-m_2=hq` transform to a short residual register
   `|h|<=H`, without changing the two Ratios main projections.
2. **Uniform test norm.**  Prove polynomial, preferably conductor-epsilon,
   control of the relevant adelic Schwartz/Sobolev norms of `Psi_(q,H)`.
3. **Regular spectral bound.**  Estimate `M_3+DS-DG` with a fixed power
   saving after the exact residue subtraction.

The BHKM residual-scale estimate in
`motohashi-residual-scale-reciprocity-route.md` gives evidence for the third
step once the transfer has produced a length-`H` test: at the first endpoint
it saves `q^(-259/1108+epsilon)`.  It does not prove the first two steps, and
its short polynomial is not automatically Wu's matrix test.

## 5. Relation to the determinant and tensor routes

The nonzero matrix orbit in `(MSM1)` is the natural home for the determinant
equation exposed by Pascadi, while `(MSM2)` performs the required centering
before spectral norms.  OpenAI/Strassen tensor constructions can retain the
linked prime factors and tagged lift labels when defining the finite local
test.  Their contractive spectra cannot prove the regular-orbit estimate;
that estimate must come from the GL(2) spectral distribution.

This route is therefore neither an elementary argument nor a formal change
of notation.  It converts the open arithmetic statement into a precise
adelic test-transfer and uniform relative-trace problem.  No instance of
`(MST)`, fixed-conductor `2/2` Ratios asymptotic, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 6. Primary source and verification

- H. Wu, *On Motohashi's Formula*, arXiv:2001.09733, Theorem 1.5,
  Proposition 1.6 and the Godement--Jacquet pre-trace formula,
  `https://arxiv.org/abs/2001.09733`.

`verify_matrix_space_motohashi_route.py` checks the torus determinant law
and the exact finite-dimensional double-centering analogue of `(MSM2)`,
including annihilation of both constant-term subspaces and idempotence.
