# Verification Report -- 2026-11-28

## Arithmetic-geometry catalog / Jacobi invariant projector

The new exact verifier passes 48 checks.  It constructs the diagonal
`sl_2` action on `Std^(tensor n)` and verifies invariant dimensions
`1,2,5` for `n=2,4,6`.  It enumerates all 15 pair partitions of six
positions, proves that their epsilon-contraction tensors have rank five,
checks that the five noncrossing pairings form a basis, and constructs the
exact rational orthogonal projector.  Symmetry, idempotence, trace five and
pointwise fixation of the basis are all checked.

This verifies the finite representation-theoretic cleanup.  It does not
verify the proposed compressed connected estimate `(AGJ9)` or the open
theorems `(JCR3-mu)/(CSCF3)`.

- `arithmetic-geometry-catalog-jacobi-audit.md`:
  `980C65368918B228E55D32E27E0DBFABEC51DFEF30DB77ECD52F161BB8668275`
- `verify_arithmetic_geometry_catalog_jacobi.py`:
  `7F33DC41DE4ACAD704C1C9F179D4B6995C3660CF712920086C0A5B378525A248`

## FKMS compression audit

Seven exact checks verify the exponent comparisons at `H=q^(1/5)` and an
exact non-descent witness over `F_7`.  Two label tuples with the same
paired products give different sixfold Kloosterman correlations; equality
is decided in the integral cyclotomic basis modulo
`1+X+...+X^6`.  Therefore the published one-dimensional monomial kernel
theorem cannot be applied after merely grouping interval axes.

- `fkms-bilinear-jacobi-compression-audit.md`:
  `D1165CF1BE3ADD23D2C6C9EE225FF8910DF2C2BDF666F8260D01CF7194FB42EF`
- `verify_fkms_jacobi_compression_audit.py`:
  `E419D1FC50722F58A19F008CD25C1A5A8A07347CDB3B962ECB7D879A31237A3B`

## Reciprocal-fiber and connected fourth-moment reduction

The reciprocal-fiber verifier passes 85 exact checks.  For nonzero triples
`v,w`, it verifies

`Qhat(v,w)=q^(-3)[q 1_{s(v)=s(w)}-1]`,

where `s(v)=v_1^(-1)+v_2^(-1)+v_3^(-1)`.  Thus the uncompressed fiber
operator has rank at most `q`, and the interval problem is its compression
by `K_I^(tensor 3)`.  The Temperley--Lieb verifier passes 5,099 checks for
the invariant pairings and the connected fourth Schatten expansion.

The resulting open target is `(TLCS4)`, `Tr(R^4) << q^(-8+eps)` for
`R=Q-q^(-2)W_H`.  Finite diagnostics are consistent with bounded normalized
fourth moments, but the Hilbert--Schmidt shortcut is false: its normalized
quantity grows on the tested primes.  Neither fact proves `(TLCS4)`.

## Schur-cube frame and independent SU(2) model

The Schur-cube verifier passes 49 checks and proves the exact frame identity
`U*U=I-((q+1)/q^2)J`.  It also verifies that the nonzero spectrum of the
cubic Gram matrix is the spectrum of `(UP_IU*)^(Hadamard 3)`.  Bounding the
full Schur-cube operator is a stronger surrogate, not an equivalent form of
the scalar spectral hypothesis.

The independent Haar `SU(2)` covariance model passes 32 exact symbolic and
moment checks.  Its centered fourth sample moment has only the `4` and
`2+2` partition types, giving the model scales `H^12 q^(-11)` and
`H^9 q^(-10)`.  Transferring this cancellation to Kloosterman samples is the
open arithmetic four-cycle pseudorandomness problem `(FCPI)`.

## FKMS large-value tail audit

Sixteen exact exponent checks show that the direct FKMS Type-II estimate,
even combined with the known fourth moment, improves the sixth-moment
exponent only from `1.8` to `1.800367726601679`.  The remaining deficit to
the required exponent `2` is `0.199632273398321`.  This rules out that
particular interpolation shortcut; it is not evidence against the target
estimate itself.  Retaining the additive phase through level-set duality
does not convert this number into the admissible Khintchine loss: relative
to the square-function exponent the pointwise gap is `0.299632...`, and the
squared moment-comparison defect is `0.599264...>1/5`.

## Twisted Veronese polarization reduction

The new verifier passes 103 checks.  It proves that the Goldbach form is a
symmetric six-linear form with a nonzero additive twist and that complex
polarization reduces its injective norm to the diagonal polynomial.  With

`b(v)=q^(-1/2) sum_h a(h)e_q(-hv)` and `c(0)=0`, `c(x)=b(x^(-1))`,

the exact identity is

`sum_t e_q(lambda t)(Ua(t))^6 = q^(-2)(c^{*6})(lambda)`.

Consequently the narrowest currently identified target is `(TIF6)`:

`|(c^{*6})(lambda)| << q^eps ||a||_2^6`, `lambda != 0`,

for interval-supported `a` with `H=q^(1/5)`.  This signed, fixed-frequency
estimate is strictly weaker than the positive triple-convolution energy
bound previously used as `(KSR6)`.  Deligne applied tuple by tuple with an
`l^1` summation still misses by `q^(1/10)`, so `(TIF6)` remains unproved.

## Nonzero-shift cubic autocorrelation audit

Sixty-three exact checks verify that, for `d=c*c*c`,

`c^(star 6)(lambda)=sum_s d(s)d(lambda-s)`,

and that summing over all shifts gives `(sum_x c(x))^6`.  The exponent
ledger confirms two independent barriers to a direct Bourgain--Garaev
application.  At `H=q^(1/5)` its general `J_6` term is `q^(9/10)`, versus
the diagonal `q^(3/5)`, while its optimal theorem is restricted to
`H<q^(1/18)`.  In addition, the relevant inverse-permuted Fourier
polynomial has full support even when `a` is a point mass, so it is not a
function supported on the reciprocal interval.

The remaining sufficient estimate is a weighted six-parameter short-box
bound saving `H^(1/2)=q^(1/10)` over the pointwise-Deligne plus `l^1`
estimate.  The verifier checks the identities and exponent requirement,
not that open short-box estimate.

## Twisted Schur principal-angle audit

Sixty-three exact checks verify the `3+3` flattening, its reciprocal-fiber
factorization

`M_(lambda,I)=q^(-2)L_I^T J_lambda L_I`,

the nonzero-twist four-cycle and dilation covariance.  The fourth Schatten
condition `(NTS4)` implies `(TSF6)`, and `(TSF6)` implies the narrower
Veronese target `(TIF6)`.  The checks do not prove either uniform estimate.

## Twist direct-sum replica audit

The new verifier passes 108 exact checks.  It proves for replica orders
`k=1,2,3` over sampled prime fields that

`Tr((M_lambda M_lambda^*)^k)`
` =Tr((D_lambda G D_lambda^* conjugate(G))^k)`,

checks the fully expanded `2k`-cycle, and verifies that summing nonzero
twists inserts the centered selector `q 1_(Delta=0)-1`.  It also checks

`Tr((mathcal M mathcal M^*)^k)=q mathfrak R_k`

and the Schatten domination of the largest twist block.  Therefore the
growing moment condition `(RDSM)` would imply `(TSF6)`.  `(RDSM)` itself is
not proved by the verifier.

## Kloosterman matrix Khintchine audit

The new verifier passes 6,155 exact checks.  It checks the rank-one
matrix-valued Fourier identity

`M_lambda=sum_t e_q(lambda t)B_t`, `B_t=v_t^Tv_t`,

both noncommutative square-function factorizations, additive Plancherel,
the `15H` exceptional-tuple bound, and the exponent ledger

`sigma<<H^2q^(-5/2)=q^(-21/10)` at `H=q^(1/5)`.

It also checks the exact independent-Steinhaus fourth-moment formula

`Tr(S_L^2)+Tr(S_R^2)-sum_t beta_t^4`,

its `H^10q^(-10)=q^(-8)` upper bound, and the centered additive-
parallelogram expansion of the deterministic fourth-moment defect.  The
finite identities do not prove the growing-order comparison
`(AKC_theta)`; the sufficient range remains `theta<1/5`.

## Mellin shared-twist orbit audit

The new verifier passes 60 exact checks.  It verifies the full Mellin
normal form

`Mhat_lambda=D_lambda Mhat_1D_lambda`,

the interval compression and both physical/Mellin descriptions of the
dilation-orbit projectors.  For every sampled replica order it confirms

`||(q-1)^(-1)sum_lambda Pi_lambda^(tensor k)||=H/(q-1)`.

Thus shared-label replicas do not acquire the independent-label factor
`(H/(q-1))^k`.  This is an exact applicability barrier for tensor replica
heuristics, not a proof of `(AKC_theta)` or `(TSF6)`.

## Jacobi coboundary gauge audit

The new verifier passes 824 exact checks.  On the generic nonprincipal
block it checks the Gauss--Jacobi coboundary identity and the operator
factorization

`B_Theta=D_out C_3D_in`.

It compares the complete singular spectra with ordinary triple convolution
and checks the cubic coefficient identity for random vectors.  The squared
Jacobi phase therefore supplies no arbitrary-coefficient spectral gap; the
remaining object is ordinary convolution on the Gauss-rotated interval
Mellin subspace.  Principal-character hyperplanes remain separate explicit
degenerate channels.

## Gauss-phase ambiguity connected-triangle audit

The new verifier passes 651 checks.  It verifies the exact rational
character-sum formula for the multiplicative derivative of the Gauss
multiplier and checks the uniform bound `2q^(-1/2)` over sampled prime
fields.  For random interval vectors it verifies the induced
`2Hq^(-1/2)` autocorrelation coherence, the exact cubic convolution-energy
identity and its norm/fourth/connected decomposition.

It also checks positive definiteness and the exact triangle count in the
subgroup obstruction, the circulant square-function formula and the
operator-valued incidence/Cayley triangle identity.  Thus Gauss ambiguity
coherence and the known fourth
moment do not alone imply the sixth-moment theorem.  The remaining scalar
input `(GACT3)` is the connected autocorrelation triangle and is not proved
by the verifier.

## Kloosterman quadratic-link / Latin Hodge audit

The new verifier passes 2,368 checks.  It verifies the complete fourth-
invariant mask `q^(-1)(I+S+D-E)`, the norm-`H` diagonal contraction, the
dimension-free connected invariant part, and sampled Kloosterman link
spectra at the predicted square-root error scale.  This confirms the
coefficient-uniform connected twofold link bound at the critical length.

For cyclic character groups it exhausts every product-one vertex link and
checks that it is a permutation matrix with all singular values one.  Thus
the unweighted Latin-square complex has no local spectral gap and standard
Garland assembly cannot deduce the triangle estimate.  `(LHTG)/(GACT3)`
remains an unproved arithmetic holonomy theorem.

## Triangle thickening / deconvolution audit

The new verifier passes 55 checks.  For random scalar and matrix operator
families on cyclic groups it checks the exact Fourier factorization of a
weighted product-face triangle, the equality between weighted-link
singular values and multiplier magnitudes, the lazy-thickening identity and
the convolution-inverse recovery formula.  It also verifies the lower
bound of inverse `ell^1` cost by the largest reciprocal multiplier and the
subgroup coherence obstruction.

The audit shows that generic link smoothing cannot generate a net power
saving: suppressing the hard modes and recovering the exact product-one
fiber have reciprocal costs.  Coefficient-sensitive avoidance of those
modes remains `(LHTG)/(GACT3)` and is not proved.

## Gauss--Hankel weighted-angle audit

The new verifier passes 36 checks.  It proves numerically over sampled
prime fields the exact unitarity and symmetry of the aggregate
Gauss--Hankel transform, the coisometry of product aggregation and the
rank-`q-1` partial-isometry spectrum of the generic full core.  Random
compressions verify the weighted SVD identity and dyadic block Schur bound.

The diagnostic command now reports the bare and weighted angles separately.
At `q=1009,5003,10007`, the bare angle is at least `0.9986`, whereas
`||M||/||V||^2` is `0.1927,0.1250,0.0757`.  Thus a bare principal-angle gap
is false in the tested sections; the remaining viable statement is the
weighted holonomy `(WGH)` or its fourth-moment form `(NTS4)`.

## Temperley--Lieb cubic chaos / outlier-removal audit

The new verifier passes 174 checks.  For `H=2,...,8` it checks the complete
ordered-triple spectrum and multiplicities of the cubic moment kernel, the
orthogonal singleton-block decomposition, the `3H-2` support and `ell^1`
bound of every outlier eigenvector, and the symmetric-cube rank.  It also
checks the nonzero-twist exponent ledger and the signed-to-positive
compression inequality on sampled Kloosterman matrices.

Only the `H`-dimensional `lambda_+~3H` family is a positive outlier.  Its
signed self and cross blocks are already at or below the `q^(-2)` target.
The remaining sufficient theorem is `(HCF3)` on the harmonic complement;
the verifier does not prove its `q^(1/10)` collective saving.

## Harmonic cubic fourth-Schatten audit

The new verifier passes 43 checks.  It verifies the canonical harmonic
projector, its rank and model-spectrum bound, Schatten domination, the
`q^(2/5)` fourth-trace exponent ledger, and sampled Kloosterman residuals.
The FFT diagnostic command reproduces the larger-prime table.

The harmonic Hilbert--Schmidt mass still grows with `H`, while
`q^8Tr(R_harm^4)` remains near `3--4` on the tested sections.  Thus
`(HCS4)` is the first stable contractive target after outlier removal.  Its
connected `24`-factor arithmetic estimate remains unproved.

## Harmonic shared-twist orbit audit

The new verifier passes 101 checks.  It derives the exact all-equal
outlier mass `alpha_H`, checks it against the full cubic chaos projector,
constructs sampled simultaneous-dilation orbit averages and verifies the
physical-diagonal witness

`H(1-alpha_H)^k/(q-1) <=||A_(H,k)||<=H/(q-1)`.

Thus harmonic projection and fixed or `o(H)` shared replicas change only
the constant in the fusion-frame price.  This rules out orbit dilution as
a proof of `(HCS4)`; it does not disprove or prove `(HCS4)` itself.

## Pure cubic-chaos fourth-Schatten audit

The new verifier passes 118 checks.  It constructs the four exact spectral
projectors of `W_H`, verifies ranks `2H`, `H(H-2)` and `binom(H,3)`, checks
that both singleton eigenvectors remain in disjoint `3H-2` coordinate
blocks, and verifies the self/cross exponent ledger.  Sampled finite-field
compressions retain the target fourth-Schatten scale.

This proves that both singleton-chaos families may be removed from the
signed local target.  It reduces `(HCS4)` to the strictly weaker `(PCS4)`
on `P_3+P_6`; the projected connected arithmetic estimate is not proved.

## Distinct-triple fourth-Schatten audit

The new verifier passes 78 checks.  It constructs the symmetrized
distinct-triple basis and a localized Helmert basis for the repeated-label
sum-zero sector, proves that they are exactly the `6` and `3` spectral
projectors, checks their `ell^1` budgets, and verifies the general
coefficient-budget operator inequality and all critical exponents.

Every block touching a collision-label sector is thereby controlled at the
signed target scale.  The only remaining positive local theorem is
`(DTS4)` on `P_6`; its connected arithmetic estimate remains unproved.

## Disjoint-triple Kneser-edge audit

The corrected verifier passes 67 checks.  It verifies the exact degree of
`KG(H,3)` and its overlap complement, the complex-symmetric near/far split,
the row-sum Schur estimate, the critical exponents and sampled finite-field
fourth-Schatten diagnostics.

Every signed distinct-triple edge with intersecting three-subsets is below
target.  The open theorem is reduced directly to `(DTE4)` on disjoint
Kneser edges; it is not a restriction of the positive zero-twist `(DTS4)`
matrix.  Its conjugated arithmetic weighted four-cycle bound is not proved.

## Kneser four-cycle stratum audit

The corrected verifier passes 537,598 checks.  It exhausts closed four-walks in
sampled `KG(H,3)`, verifies that opposite intersection numbers `(a,b)`
classify the intersection matrix, checks the exact binomial count for all
sixteen strata, and matches their sum to `Tr(A_KG^4)`.  Random complex-
symmetric weights additionally verify that the conjugated stratum sum is
exactly `Tr((EE^*)^2)` and that rotation-related strata agree.

The exponent ledger proves that all thirteen strata with `a+b>=2` are
termwise target-size.  Only the twelve-label `(0,0)` sum and the
rotation-equivalent eleven-label `(1,0)/(0,1)` sums remain unproved.
The separate open-stratum diagnostic finds both normalized contributions
at `O(1)` scale for `(q,H)=(1009,12)` and `(5003,12)`; these finite values
are not used as a proof.

## Ebadi `W_6` Kneser interface

The corrected verifier passes 49 checks.  It directly verifies additive
orthogonality between the signed sixfold Kloosterman edge and
`qSigma_6(h)`, the ordered and symmetrized full-`t` normalizations, and the
correction produced only when the zero row is deleted.  It audits rank `44`,
lower-weight multiplicities `5,9,5`, and demonstrates that the scalar `L4`
moment and the structured matrix fourth-Schatten cycle are different
functionals.

Ebadi's theorem therefore supplies the exact pure large-monodromy edge
sheaf but not the short-box four-pullback estimate required by `(DTE4)`.

## `W_6` four-pullback monodromy audit

The new verifier passes 93 checks.  It checks all support incidences on the
twelve- and eleven-label strata, verifies a private coordinate for every
ordered pair of pullbacks, audits the product-group invariant argument and
the complete-versus-short exponent ledger.

Together with the cited unipotence, irreducibility, non-self-duality and
robust Goursat--Kolchin--Ribet theorems, this removes every constant
top-weight summand.  It proves complete-sum cancellation, not the required
short-box estimate.

## Kneser--Johnson row-correlation audit

The new verifier passes 137 checks.  It verifies the four exact eigenvalues
of each common-neighbor `KG(n,3)`, the Johnson projector multiplicities,
the row-correlation expansion and the one-sided removal of the negative
spectral sectors.  The positive degree-two sector is below target at the
critical length.

Thus the remaining signed four-cycle is bounded by `R_0+2R_1` plus a
target-size remainder.  The positive large-sieve estimate `(KJ-RLS)` for
`R_0+R_1` remains unproved; pointwise estimates miss it by `H^2` and `H`
on the twelve- and eleven-label strata.

## Local tensor-to-slow-S interface audit

The new verifier passes 17 checks.  It verifies the exact exponent bridge
from `(TIF6)` to the balanced normalized constrained-Kloosterman sum, the
strict threshold `omega<1/10`, the direction of the local implication
chain and the absence of an ungated path to slow S.

This audit proves non-equivalence, not the spectral hypothesis.  The local
chain stops before arithmetic embedding, main-term matching, unbalanced
scales, composite conductors, zero-label critical compression and global
finite-window operator assembly.

## Squarefree cubic fixed-kernel audit

The new verifier passes 69 checks.  It verifies the exact common-neighbor
deletion count, the Newton squarefree identity, positivity and cardinality
of the collision Gram, the fixed row-kernel factorization and the
two-frequency phase-splitting formula.

The moving-neighbor and collision errors are both at most the
`q^(-8)` fourth-energy scale.  The remaining kernel is the ordered Schur
cube `(U_IU_I^*)^(circle 3)`.  This is a formula-level simplification and
shows that the Johnson route returns to the same arithmetic core; it does
not prove the required operator cancellation.

## FKMS phase-splitting applicability audit

The new verifier passes 440 checks.  It checks the bilinear exponent
`2/5<3/4`, the trilinear side exponent `2/5<1/2`, the distinction from the
special `q^(1/6)` reciprocal-difference kernel, and an exact `F_7` witness
showing that the additive phase does not descend to product fibers.

Thus FKMS v4 cannot be cited as a proof of the phase-split convolution.
The required rational-trace, coupled operator-valued extension remains
open.

## Affine-reflection and projective subgroup audit

The new verifier passes 20,565 checks.  It proves
`A_nu=W_I^TJ_nu W_I`, evaluates the full correlated two-frequency average
as `C^*J_lambda C`, and checks that this operator has rank `q`, norm one and
exactly `q` unit singular values.  Explicit normalized fiber indicators
witness the norm.  Both the phase-split compression and the reciprocal-fiber
formula reduce to the same matrix `q^(-2)L_I^TJ_lambda L_I`.

The verifier also exhausts the support quotients over the sampled fields.
They give every zero-sum translation and one reflection coset, hence the
generalized dihedral group `F_q^2 semidirect C_2` of order `2q^2`.  The
projective Mobius support preserves the reciprocal-sum fibration and is not
an ambient `PGL_2^3` expander.  These exact no-gain statements do not prove
the compressed principal-angle estimate `(TSF6)`.

## Conic Weyl-symbol audit

The new verifier passes 4,671 checks.  It evaluates the finite Weyl symbol
of the phase-split one-coordinate kernel first as a Salie sum and then as at
most two unit-phase branches on `r^2=1+nu^2xi^2`.  Every degenerate
`m,xi` value is included.  The true full matrix differs from the convenient
Kloosterman extension by the exact rank-two zero-label matrix
`q^(-1)(|0><1|+|1><0|)`, which disappears on the target interval.

The verifier also checks that the unphased product kernel has nonconstant
diagonal.  It therefore cannot be the difference-product Kloosterman block
in the 2026 spectral-incidence theorem, whose diagonal argument is zero.
The identities expose a possible correlated conic fourth-moment route but do
not prove that open estimate.

## Degenerate Weyl-channel elimination

The new verifier passes 510 checks.  It separates three different
degenerations that should not be conflated: the Weyl frequency boundary
`xi=0`, the phase label `nu=0`, and the exceptional conic locus
`1+nu^2xi^2=0`.  The first cancels the `r=1,xi=0` branch pointwise, or
equivalently deletes the `z=1` Kloosterman summand.  The second reduces
exactly to a twofold nonzero-twist Kloosterman Gram.  Each exceptional
conic point becomes a rank-one additive-character matrix, and Fourier
transformation in `nu` simultaneously block-diagonalizes the whole family.

Using the published nonzero-additive-twist product correlation theorem, the
hardest one-exceptional mixed block has
`||T||_op<<H^2q^(-5/2)` and `||T||_(S_2)<<H^3q^(-5/2)`.  Thus its fourth-
Schatten fourth power is `O(H^10q^(-10))`, at most `q^(-8)` for
`H<=q^(1/5)`.  All zero, two-exceptional and three-exceptional terms have a
strict reserve.  The exact remaining local theorem is `(GCB4)`, involving
only the correlated generic conic branches; it remains unproved.

## Generic reciprocal-incidence normal form

The new verifier passes 398 checks.  It proves that
`alpha=(z-1)/nu`, `beta=(z^(-1)-1)/nu` is a bijection onto
`alpha beta(alpha+beta)!=0`, with inverse
`nu=-(alpha^(-1)+beta^(-1))`, and that the exceptional conic divisor is
`alpha^2+beta^2=0`.  It then verifies the exact identity between `(GCB4)`
and the short-Fourier compression of the six-frequency reciprocal-sum
incidence matrix.

The undeleted full incidence matrix has exactly `q` nonzero singular values
`sqrt(N_sN_(-lambda-s))`, where `N_0=(q-1)(q-2)` and
`N_s=q^2-3q+3` for `s!=0`.  Its normalized norm remains asymptotically one.
The verifier also confirms that the interval Fourier Gram kernel has full
frequency support.  Thus reciprocal-energy theorems with variables
restricted to an interval do not directly estimate the required weighted
four-cycle `(RFI4)`, which remains open.

The same verifier checks the factorization `H_lambda=C^TJ_lambda C` and
the compressed form `q^(-2)XJ_lambda X^T`.  It confirms the finite
power-mean inequality behind the positive-restriction barrier.  Since the
complete sixth correlation has `||X||_S2^2 asymp H^3`, a route using only
`||XJX^T||_S4<=||X||_S8^2` necessarily loses `H^3`; the nonzero reflected
fiber cancellation is indispensable.

## Reflected dilation orientation obstruction

The new verifier passes 30,660 checks.  It verifies directly from the
reciprocal-fiber phase distribution that the `s`-th row is the fixed row
restricted to `s^(-1)I`, not `sI`.  The projectors paired by additive
reflection therefore have diagonal multiplicity
`#{(i,j) in I^2:i+j=lambda x}`, whose maximum is `H+O(1)`.  The normalized
overlap remains `asymp H/q`.

For comparison, the verifier confirms that the opposite orientation
`sI,(lambda-s)I` is equivalent to
`(i-x/lambda)(j-x/lambda)=(x/lambda)^2`, the short modular hyperbola to
which Cilleruelo--Garaev applies.  It also verifies that inversion changes
the reflection law to `r^(-1)+u^(-1)=lambda`, restoring the additive
convolution, and constructs a disjoint-subspace partial isometry showing
that projector overlap alone cannot control a dense cross-kernel.  Thus
the modular-hyperbola theorem does not imply `(RFI4)`.

## Radial `W_6` fourth-average route

The new verifier passes 1,350 checks.  It proves the matrix-autocorrelation
formula for the nonzero-twist fourth average and gives an exact scalar PSD
counterexample to the tempting comparison with independent Steinhaus
phases: on `F_17`, three unit scalar coefficients have defect `1/8>0`.
Thus the favorable Kloosterman diagnostics require arithmetic structure.

Using Ebadi's ray trace formula, four far edges contribute `q^(-10)` times
a normalized four-ray correlation.  The sufficient condition `(RRC4)`
gives an additional `q^(-1/2)` away from paired ray sheaves.  The full
rank-44 exponent cumulant
`Q(a)=25(sum a_i)^2-22sum a_i^2` gives exact equations for all three pair
matchings.  Two independent quadratic equations leave `O(H^10)` exceptional
twelve-label tuples.  The generic and paired exponent ledgers are therefore
`q^(-81/10)` and `q^(-8)`, respectively, so `(RRC4)` implies averaged
`(NTS4)`.

The audited source arXiv:2611.16254 proves single geometric-generic-ray
monodromy and complete-ray cancellation, but does not by itself give
uniform full monodromy.  The uniform-ray module below supplies the weaker
irreducibility statement needed on every direction divisor and therefore
closes `(RRC4)` and `(AN4)`.  A fourth average alone still gives only
`q^(-7/4)` for the worst twist.

## Radial `W_6` generic product monodromy

The new verifier passes 62 checks.  It confirms pairwise private-coordinate
separation on the twelve- and eleven-label strata, the normal-subgroup
projection argument, and the exact codimension threshold.  The global
four-ray group is `SL_44^4`; Ebadi's geometric-generic-ray theorem and
normality force the radial generic-fibre group to be the same product.

This proves generic four-ray independence.  A divisorial
constant-specialization locus contributes
`q^(-39/5)` and is too large, while codimension two gives exactly `q^(-8)`.
The expected pairing components already have codimension two.  The condition
`(NPD1)` excludes a genuinely non-pairing divisorial invariant; the cumulant
and uniform-ray audits below prove it.

## Radial `W_6` cumulant divisor exclusion

The new verifier passes 14,867 checks.  It enumerates all 32 signed critical
values, adds the twelve tame zero exponents, and verifies the full
translation-invariant cumulants

`Q=25A^2-22B`, `R=1151A^3-3102AB+1936C`.

It checks translation invariance, convolution additivity, and the exact
four-cycle factorizations.  If the two opposite ray tensor products are
isomorphic up to rank-one twist, their second-cumulant equation is
`50(s_A-s_C)(s_B-s_D)=0`; the third cumulant supplies an independent
equation on each branch.  Hence every such isomorphism component has
codimension at least two.  The same full cumulants put all ordinary
two-pair loci in `O(H^10)`.

Therefore no non-pairing divisorial **isomorphism** mechanism remains.  A
divisor could contribute a constant only if the opposite tensor products
became reducible and shared a proper constituent.  The uniform-ray module
closes exactly this gate.

## Radial `W_6` uniform ray irreducibility

The new verifier passes 23 checks.  The source-theoretic proof uses the
strictly generous scaled-`Kl_2` criterion to make the sixfold source tensor
irreducible.  Its middle extension is simple, Laumon's Fourier equivalence
preserves simplicity, and Ebadi's parabolic-cohomology identification makes
the nonpunctual transform the rank-44 top-weight `W_6` ray.  Thus every
pairwise-distinct direction ray is geometrically irreducible.

For two disjoint directions, standard and dual twist-isomorphisms require
`Q(a)=Q(b)` together with `R(a)=R(b)` or `R(a)=-R(b)`.  The verifier checks
that the quadratic difference has rank twelve and that neither cubic
vanishes on it identically, so both loci have codimension at least two.  It
also checks the opposite-edge support decomposition and divisor-dimension
dichotomy.  At least one projection of every divisor is dominant; the
generic-ray `SL_44` theorem and Goursat then make each opposite tensor
product irreducible.  Hence `(ODI1)`, `(NPD1)`, `(USS2)`, `(RRC4)` and
`(AN4)` are proved.

## Radial `W_6` sixth pairing codimension

The new verifier passes 263 checks.  It enumerates all fifteen perfect
matchings of the six-cycle and writes their three necessary second-cumulant
equations in the triple sum/square-sum variables.  Nine coefficient
matrices have rank three.  In the other six cases, two independent linear
equations remain and the unique dependence produces, up to sign, the
nonzero cycle quadratic

`50(s_0s_1-s_0s_5-s_1s_2+s_2s_3-s_3s_4+s_4s_5)`.

Thus every classical pairing locus has codimension three and contributes
exactly `H^15q^(-15)=q^(-12)`.  This proves `(PUSS3)`.  The exact residual
sixth-order gates are the non-pairing specialization condition `(NPD3)` and
the analytic short-box saving `(RSB3)=q^(-1/10+epsilon)`.

## Radial `W_6` self-duality codimension

The new verifier passes 14 checks.  The full rank-44 exponent multiset at
radial infinity is the mixture of the 32 signed critical values
`(sum_i epsilon_i sqrt(a_i))^2` and twelve zeros.  Projective self-duality
translates and negates this multiset, so its translation-invariant odd
cumulants `kappa_3`, `kappa_5` and `kappa_7` must vanish.

In the symmetric power-sum ring these three primitive cumulant numerators
form a regular sequence.  The third equation eliminates `p_3`; the fifth
then eliminates `p_5`; after both eliminations the seventh is a nonzero
multiple of `p_1F(p_1,p_2,p_4,p_6)`, where `F` has content one and a nonzero
`p_6` coefficient.  Thus the projectively self-dual locus has codimension at
least three in every characteristic `p>47`.  This proves `(SD3)` and closes
all symplectic/orthogonal self-dual ray mechanisms below the sixth-moment
threshold.  The nonseldual and multi-ray cases are closed by the later
tensor-decomposition and non-pairing modules; `(RSB3)` is unchanged.

## Radial `W_6` tensor-decomposition codimension

The new verifier passes 17 checks.  Dynkin's connected-subgroup
classification and the dimension-44 Weyl list reduce every proper connected
irreducible nonseldual specialization to factor dimensions `2*22`, `4*11`
or `2*2*11`.  A multiset sum of those dimensions containing a value of
multiplicity twelve has support at most 23 (and at most 19 in the `4*11`
case).

On the finite square-root cover, the verifier constructs all 364 projective
normals for equalities among the 32 critical squares and their equality with
the tame zero exponent.  It enumerates all 45,051 rank-two spans exactly.
After excluding `s_i=0` and `s_i=+-s_j`, the minimum exponent support is 29
on a codimension-one flat and 25 on a codimension-two flat.  Hence the
tensor-decomposable locus has codimension at least three, proving `(TD3)`.
Together with `(SD3)`, every proper connected irreducible single-ray
mechanism is closed below the sixth-moment threshold.  The following
non-pairing module closes the disconnected/imprimitive and genuinely
multi-ray cases; `(RSB3)` remains open.

## Radial `W_6` non-pairing closure

The new verifier passes 370 checks.  Clifford theory gives a finite
permutation quotient on the isotypic components of a ray's identity-group
restriction.  Tame-unipotent inertia at zero maps trivially to that quotient,
and `p>44` kills the wild permutation image at infinity.  Riemann--Hurwitz
then rules out the resulting cover of `A^1` tamely ramified only at infinity.
The restriction is isotypic, and multiplicity greater than one is exactly a
tensor decomposition already excluded by `(TD3)`.  Thus every proper
single-ray monodromy drop has codimension at least three.

On a hypothetical lower-codimension six-ray component, all six connected
projections are consequently `SL_44`.  Subdirect-product Goursat makes the
joint group a product of diagonal factors.  Since degree six is less than
44, each invariant diagonal class must have equal numbers of standard and
dual factors and refines a perfect matching.  The verifier enumerates all
203 set partitions, all 320 balanced orientation cases and the fifteen
perfect matchings.  Together with `(PUSS3)`, this proves `(NPD3)` and
`(USS3)`.  The sole remaining sixth-order gate is `(RSB3)`.

## Radial `W_6` fixed-replica ladder

The new verifier passes 4,033 checks.  It checks pairwise private coordinates
for every cyclic `2k`-edge support through `k=12`.  The same Goursat,
normality and projection argument therefore proves geometric-generic radial
monodromy `SL_44^(2k)` for every fixed `k`.

It also verifies the fixed-order implication

`F_k<<_(k,epsilon)q^(-4k+epsilon) for every fixed k => (TSF6)`.

For any requested exponent loss, one first chooses a sufficiently large
fixed `k`; no replica order growing with `q` and no uniform-in-`k` conductor
bound are needed.  The generic radial exponent is nevertheless only
`-19k/5-1/2`, with deficit `k/5-1/2` from the target.  Thus the fourth
average has reserve `q^(-1/10)`, while the sixth moment already misses by
`q^(1/10)`.  Pairing loci of codimension `k` lie exactly at the target.
At `k=3`, `(USS3)` is proved and only `(RSB3)` remains.  For `k>=4`, the
remaining hierarchy is `(USS_k)` plus `(RSB_k)`.

Finally, the verifier checks that diagonal Strassen tensorization gives only
`sum a_lambda^n<=(sum a_lambda)^n`; it cannot improve the fourth-average
worst-twist bound `q^(-7/4)`.

## Full Schur-cube compression obstruction

The new verifier passes 45 checks.  Exact Kloosterman orthogonality gives
`UU^*=I-cJ`, `c=(q+1)/q^2`, and the full rowwise cubic Gram has only the
two nonzero eigenvalues

`(1-c)^3+c^3`, `(1-c)^3-(q-2)c^3`.

Both tend to one.  The exact Temperley--Lieb norm formula then gives an
order-one lower bound for the full centered residual.  Direct construction
over sampled prime fields verifies that the short Gram, moment kernel and
centered residual are coordinate compressions of their full-label parents.
Thus bare compression monotonicity cannot produce the target `q^(-2)`.

The same computation constructs the polar row-space projector `Pi_q`,
checks Hermitian idempotence and rank `q-1`, and verifies the exact Loewner
comparison between a compressed cubic Gram and its squared principal angle.
The resulting open target is
`(DPA3): ||Pi_qE_IP_6||<<q^(-1+epsilon)`.  This no-go theorem and
reformulation do not prove `(DPA3)`, `(DTS4)` or `(TSF6)`.

## Cubic Mellin product-fiber normal form

The new verifier passes 64 checks.  Unitary Mellin transformation gives
the exact factorization
`FV_3(U)=B_0D^tensor3R^tensor3F^tensor3`.  Here `B_0` averages with factor
`1/(q-1)` over each product-character fibre and satisfies
`B_0B_0^*=I`.  The actual Gauss multiplier differs from a phase only at the
principal character; the resulting cubic row Gram is Mellin-diagonal with
the explicit eigenvalues in `(PF8)`, uniformly `1+O(q^-1)`.  Polar
normalization verifies that `(DPA3)` is exactly the restricted norm of this
coisometry on the Gauss-rotated interval chaos.  Thus bare Mellin
diagonalization and fibrewise Cauchy provide no saving; the rotated
principal-angle theorem remains open.

## Gauss-phase product-fiber equidistribution audit

The new verifier passes 627 checks.  The generic fibre correlation is a
six-term Gauss word in the three primitive monomial directions
`(1,0),(0,1),(-1,-1)`, so Rojas-Leon's independence theorem applies away
from the explicit principal-ratio strata.  Its quantitative proof gives
`O(q^(3/2))` for the complete two-character correlation.  Parseval and
Cauchy show that termwise insertion yields only `q^(-6/5)` at
`H=q^(1/5)`; even an ideal `O(q)` correlation followed by absolute outer
summation gives `q^(-17/10)`, still `q^(3/10)` short of the `q^-2`
principal-angle scale.  The audit therefore isolates a coupled outer
character large sieve as the next missing theorem.

## Distinct shared-dilation orbit obstruction

The new verifier passes 25 checks.  On the symmetrized distinct-triple
sector, every common-dilation interval projector is diagonal in the global
three-set basis.  The averaged eigenvalue at `A` is exactly
`m_I(A)/(q-1)`, where `m_I(A)` counts dilations taking `A` into the
interval.  The explicit cluster `{6n,8n,9n} subset [H,2H)` gives
`m_I({6,8,9})>=H/18+O(1)`.  Sampled prime-field enumeration confirms the
exact multiplicity formula and the upper bound `m_I(A)<=H`.

The same coordinate tensor power is a witness for every replica order when
the dilation label is shared.  Thus collision removal does not improve the
orbit price below `H/q`.  This rules out another support-geometric shortcut
but does not disprove `(DPA3)`, `(DTS4)` or `(RSB3)`.

## Gauss diagonal-spreading normal form

The new verifier passes 1,328 checks.  It proves the exact identity
`F^*B_0F^tensor3=Delta`: normalized product-character fusion is common-
diagonal restriction in physical multiplicative coordinates.  With the
Gauss multiplier restored, the cubic Kloosterman row map is
`Delta U^tensor3`; after the explicit principal-character whitening it is
`L Delta U^tensor3`.  The verifier checks the Kloosterman kernel, row Gram,
polar coisometry, whitening spectrum and restricted-projector norm.

Replacing the Gauss multiplier by the identity leaves a common coordinate
permutation, whose diagonal restriction annihilates every distinct triple
exactly.  Thus the open leakage is genuinely caused by Gauss-phase spreading.
The normal form does not prove `(DPA3)` or `(RSB3)`.

## Short Kloosterman `ell^2 -> ell^6` GDS interface

The new verifier passes 100 checks, while the updated local-to-global
interface passes 20 checks.  For separated coefficient vectors, the sharp
restriction hypothesis
`(K26): ||U_qP_I||_(2->6)<<q^(-1/3+epsilon)` implies `(TIF6)` directly by
six-factor Holder.  Exact Kloosterman orthogonality proves that `-1/3` is the
best possible uniform exponent.  The verifier also checks the cubic
Veronese identity, collision sixth moment, coherence bound and exponent
ledger.  This is the previously defined `(KSR6)/(WSK6)` target, now
connected exactly to the GDS normal form and the local implication graph;
it is not a new independent conjecture.

At `H=q^(1/5)`, absolute summation of the connected fixed-tuple Deligne
error is `H^3q^(-5/2)=q^(-19/10)`, so the rank-one route still lacks
`q^(-1/10)`.  It is nevertheless strictly weaker in quantifiers than the
entangled principal-angle target.  `(K26)` and its weighted connected form
`(CRS6)=(CSCF3-mu)` remain open.

## Mohammadi small-box applicability audit

The new verifier passes 40 checks.  It confirms two exact forms of the
short Kloosterman transform.  The form with phase `e_q(t/(xy))` has supports
`G times I^(-1)`, so Mohammadi's two-box theorem does not apply.  The form
with supports `I times G` absorbs inversion into a one-variable weight and
leaves the excluded `b=0` bilinear Fourier kernel.  The verifier also checks
that sampled inverse intervals are not cyclic intervals and audits the
scalar `ell^infinity` to pointwise exponent loss.

The original source proof was inspected at its decisive step.  It applies
the convolution-dispersion corollary to
`A=B_2^(-1) union -B_2^(-1)`.  Substituting `B_2=I^(-1)` gives
`A=I union -I`; the alternating `2k`-fold sums are supported on at most
`2k(H-1)+1` residues.  This is an explicit counterexample to the proof
property needed for the reciprocal-box extension, despite low
multiplicative energy.

Thus arXiv:2608.01203 does not prove `(K26)`.  A vector-valued or `ell^2`
theorem with a different mechanism for the additively structured inverse-
box case would be a relevant new input.

## Cross-regression

Fifty-five related verifiers pass 898,760 checks in total:

- arithmetic-geometry invariant projector: 48;
- FKMS Jacobi compression audit: 7;
- reciprocal-fiber principal-angle route: 85;
- Temperley--Lieb connected Schatten route: 5,099;
- Schur-cube design-frame audit: 49;
- full Schur-cube compression no-go: 45;
- cubic Mellin product-fiber normal form: 64;
- Gauss-phase product-fiber equidistribution audit: 627;
- Gauss diagonal-spreading normal form: 1,328;
- short Kloosterman `ell^2 -> ell^6` route: 100;
- Mohammadi small-box applicability audit: 40;
- independent `SU(2)` covariance model: 32;
- FKMS large-value tail audit: 16;
- twisted Veronese polarization route: 103;
- nonzero-shift cubic autocorrelation route: 63;
- twisted Schur principal-angle route: 63;
- twist direct-sum replica route: 108;
- Kloosterman matrix Khintchine route: 6,155;
- Mellin--Jacobi connected cubic route: 7,421;
- Mellin shared-twist orbit route: 60;
- Jacobi coboundary gauge audit: 824;
- Gauss-phase ambiguity connected-triangle audit: 651;
- Kloosterman quadratic-link / Latin Hodge audit: 2,368;
- triangle thickening / deconvolution audit: 55;
- Gauss--Hankel weighted-angle audit: 36;
- Temperley--Lieb cubic chaos / outlier-removal audit: 174;
- harmonic cubic fourth-Schatten audit: 43;
- harmonic shared-twist orbit audit: 101;
- distinct shared-dilation orbit no-go: 25;
- pure cubic-chaos fourth-Schatten audit: 118;
- distinct-triple fourth-Schatten audit: 78;
- disjoint-triple Kneser-edge audit: 67;
- Kneser four-cycle stratum audit: 537,598;
- Ebadi `W_6` Kneser interface: 49;
- `W_6` four-pullback monodromy audit: 93;
- Kneser--Johnson row-correlation reduction: 137;
- local tensor-to-slow-S interface: 20;
- squarefree cubic fixed-kernel reduction: 69;
- FKMS phase-splitting applicability: 440;
- affine-reflection and projective subgroup audit: 20,565;
- conic Weyl-symbol audit: 4,671;
- degenerate Weyl-channel elimination: 510;
- generic reciprocal-incidence normal form: 398;
- reflected dilation orientation obstruction: 30,660;
- radial `W_6` fourth-average route: 1,350;
- radial `W_6` generic product monodromy: 62;
- radial `W_6` cumulant divisor exclusion: 14,867;
- radial `W_6` uniform ray irreducibility: 23;
- radial `W_6` sixth pairing codimension: 263;
- radial `W_6` self-duality codimension: 14;
- radial `W_6` tensor-decomposition codimension: 17;
- radial `W_6` NPD3 closure: 370;
- radial `W_6` fixed-replica ladder: 4,033;
- Kloosterman hypercontractive spectrum: 8,580;
- Stepanov/Mobius/Fourier extension: 247,918.

Every process completed with exit code zero.  The Mellin and
hypercontractive verifiers explicitly report that `(JCR3-mu)` and
`(CSCF3)` remain unproved; the new verifiers likewise do not assert
`(TLCS4)`, `(DPA3)`, `(FCPI)`, `(TIF6)`, pointwise `(NTS4)`, `(RDSM)`, `(AKC_theta)`,
`(DPA3)`, `(K26)`, `(CRS6)`, `(RSB3)`, `(USS_k)/(RSB_k)` for `k>=4`, `(FRL_k)` or
`(GACT3)/(LHTG)/(WGH)/(HCF3)/(HCS4)/(PCS4)/(DTS4)/(DTE4)/(KJ-RLS)/(GCB4)`,
or slow S.
The shared-orbit, harmonic-orbit, distinct-orbit and gauge verifiers rule
out four invalid proof shortcuts while preserving those open targets.

## Integration hashes

- `reciprocal-fiber-principal-angle-route.md`:
  `591BAA3BFA2EA65DC474ACBC82EE1294C5116E2E4A2766ACB5CF439C9EFE95C7`
- `verify_reciprocal_fiber_principal_angle.py`:
  `FFA0B0A829A51AC8A91CB631AD082C569707E05BDD25232C46F4DF7CF46A623A`
- `temperley-lieb-connected-schatten-route.md`:
  `D7FAB4A873BB8F0C9A38D73B8260B2371D9151861207A37A0B83E187323787E3`
- `verify_temperley_lieb_connected_schatten.py`:
  `CAD7283A4EB654A16EEEEBB6BDA2BE7640412E86F98B955B02F8B6F3025D864E`
- `schur-cube-design-frame-audit.md`:
  `B6B869208F2B8C9B3B56BF95ED051957B9DB0E6A90CA91F70867968B7510A3B5`
- `verify_schur_cube_design_frame.py`:
  `AF9ADA38FD3652122B9B5C77F3B42EA797B022399B122B291203632760F10934`
- `independent-su2-sample-covariance-model.md`:
  `CD8D0AC828979348BDE4D31183C0C47A1804C4BD5592A6063489B9ADA56ED25F`
- `verify_independent_su2_covariance_model.py`:
  `257D380EDBFADA3DD57BE9ED1882EBF4E103099E0822E459BE1D6BE0B468BF82`
- `fkms-large-value-tail-audit.md`:
  `8F3FB1B7B5DE8A3B8CAE4A83B2DC76EA811188BCCEC9186C70D139A08F8AC0C0`
- `verify_fkms_large_value_tail.py`:
  `5B36CA4B5DF3498A4C3CED3C9633B2F4C4517C07A062E68FA10B91F42C4D7484`
- `twisted-veronese-polarization-route.md`:
  `AE22065CB439F0A675180F334FD350FDFC9FC50DF169227D5D0657F9F7F80795`
- `verify_twisted_veronese_polarization.py`:
  `A2816950D8758CDF3ECF20985895DA9B62AFC45B79A014169FBA655E460C8D6B`
- `nonzero-shift-cubic-autocorrelation-route.md`:
  `96D0D65CFD0BC5840ADF252A2968481F4BE90265C218300BDD036632DAFEB420`
- `verify_nonzero_shift_cubic_autocorrelation.py`:
  `9CB656E35A1512D2FD987971C819C48CD736FDB1184333A02E99BC6CCCAE09BD`
- `twisted-schur-principal-angle-spectrum.md`:
  `E9785A86A023AE63A6F81450EAE406A87655E23A027C8815D3A71891FC183AD6`
- `verify_twisted_schur_principal_angle.py`:
  `2655C632F6FDF65D6E0F271CD320C717BE761E9F28D35055F71A11F568524232`
- `twist-direct-sum-replica-spectrum.md`:
  `981893396CFD6D1B540A1E51979D980DF6E32BC6002AA5947B11F43EEDD35619`
- `verify_twist_direct_sum_replica.py`:
  `FCF626419491F87B87623269861742EB98A3988379F9207AFF0EA1DC5665883F`
- `diagnose_twisted_schur_principal_angle.py`:
  `A0EDA1AF7313E35C7A875DD7B039A88055C08D00B324B457F8FAE010D74FDED3`
- `kloosterman-matrix-khintchine-square-function.md`:
  `6F20B83E7F49D8D292246D5A1B985AE0C5C80978CB2455C315DBC57DECBB2DCA`
- `verify_kloosterman_matrix_khintchine.py`:
  `16F1A0EC3F890BBC7311E3602E797FC99D1FFBF9F61302B90A4C22319D42BB4D`

- `mellin-jacobi-connected-cubic-route.md`:
  `1E7153E77AFF81C9DCC5585AC0F19B5AC401DBED046BD492F8B2BABBC7350408`
- `mellin-shared-twist-orbit-rigidity.md`:
  `F1F61C65AF4965E94484603A05E06E0B158872E615EC544DE300C95B2E9064A4`
- `verify_mellin_shared_twist_orbit.py`:
  `75D0ADEE6F77862300F3580F20D82F0F7AC0AB0008D43F9C4AFEFA2FDA88CCEF`
- `jacobi-coboundary-gauge-audit.md`:
  `CE7008A0C587B3838F7AE57B81DE0E07EEF0B86638532E8FC47188730C99F172`
- `verify_jacobi_coboundary_gauge.py`:
  `B0FC289F888835E17897DCDDF905D11366B57B8BCEE48E38F684A14618C9F177`
- `gauss-phase-ambiguity-cubic-spectrum.md`:
  `BACA53CD6017769ECA94232362AB180E546606E57A30C4E7419A89F1FD6F612A`
- `verify_gauss_phase_ambiguity_cubic.py`:
  `2D73EEB88AEC749027FECBBF0EBF4D28BEE8EC57B39ECA7BA13F9ECE92D152EB`
- `kloosterman-link-latin-hodge-audit.md`:
  `F28E7F10FDCE7CE55A49EAFE690FCCC9389704312EA7A26348D64EF4B6821FEB`
- `verify_kloosterman_link_latin_hodge.py`:
  `AB83D131F2E557DEB20DC8283412225CDC879C55E388B94B886B0FC55C5E0E4C`
- `triangle-thickening-deconvolution-barrier.md`:
  `337A61C1D4DF0C4BDA6E32696D71181C987D894138FDEDAF63C6B2303E729A5F`
- `verify_triangle_thickening_deconvolution.py`:
  `2545A124F65F69B4C57457DEC65B53E2E5EB64ACC03D61EB69726FA8CD03F695`
- `gauss-hankel-weighted-angle-spectrum.md`:
  `A198F831679DC3185E84BDAE8B022D1FE5870D5F4E08FB17A88506ADBCC0EEDD`
- `verify_gauss_hankel_weighted_angle.py`:
  `73CA3FBAAF1483643456CBE831DE5D4A64AEE83CCF9FCC0BD8B8C5265E67B2AD`
- `temperley-lieb-cubic-chaos-spectrum.md`:
  `76302D291A5F8A5961682D5B599057C9D4C4EF662F9221B82AD158F3AC1D28E3`
- `verify_temperley_lieb_cubic_chaos.py`:
  `5870999E2C9E28437A81C6434E63C47AF442A2618BCA8CC96D2ACC8360E0DAC2`
- `harmonic-cubic-fourth-schatten-frontier.md`:
  `5E05CA8C341CC41EFE3DF8AA92B1F9EA2AD5D814930F78C577D36DB5B29F8CAB`
- `verify_harmonic_cubic_fourth_schatten.py`:
  `C365EA53303BA944799B36DE8BBC139D25402232B3224EC9AE7303EA5BC94B51`
- `harmonic-shared-twist-orbit-rigidity.md`:
  `9E7E2ACA8E53B0D790F6D5F1A663A098EBDA826E037162B1F1FED232C779B615`
- `verify_harmonic_shared_twist_orbit.py`:
  `7AC9E6CF80265C17DDF289C2E05CB3EFBD8BC90543E46542B670DB473EA7BA65`
- `pure-chaos-fourth-schatten-frontier.md`:
  `561246C1CA7127107C2DEEBFF89914BB977B3C58B388773C4A4A6B26E7DD1895`
- `verify_pure_chaos_fourth_schatten.py`:
  `ED30F3BC7701714735E8C460561A1B269FEB9FF2096B541CFCF1A3966790DE4C`
- `distinct-triple-fourth-schatten-frontier.md`:
  `917F61A470C4734046032636EC606FBAE1B63F03174DFA934BE8B23BFC5679AB`
- `verify_distinct_triple_fourth_schatten.py`:
  `99ADD336945F478D2A124B1BED72EFA64F50913BBFD25AF6027BE395D247ED20`
- `disjoint-triple-edge-schatten-frontier.md`:
  `FCDDC006B21D389C8971BB5B876DE03ADC4AAEF1C1577D48DC0F632F018C9405`
- `verify_disjoint_triple_edge_schatten.py`:
  `E1FAF0AFE9F64610E62A77046D05F8727A6A7187C01F1EB3D4311967E92AECC4`
- `kneser-four-cycle-intersection-strata.md`:
  `762B46F5C856C3367AC206E6B433258E033FD9DE734BB9777307D491CC8B1268`
- `verify_kneser_four_cycle_strata.py`:
  `4BD20B9F375ED6453383CA3B9334DD2F40928EBE104CB3B71737B4823CBDE9A8`
- `diagnose_kneser_open_strata.py`:
  `5D8347D25F4034A65E10FE91826D5B1CAD6C63594CBBC44D5EC9A67C873BB38C`
- `ebadi-w6-kneser-four-cycle-interface.md`:
  `4FA3FD15F404D62D815ED663BBE089E38904D420366189F088B77B789830E811`
- `verify_ebadi_w6_kneser_interface.py`:
  `F619156B4548B6513590CCFBA4FC41D7DDDE49104792FC51CF3A14EDF06E2603`
- `w6-four-pullback-monodromy.md`:
  `8FC9DE66A9D8ECEB6BCD7A60F6199268D389E7E193924C879FD770D718CA5FBB`
- `verify_w6_four_pullback_monodromy.py`:
  `F3EC98BAFB58585A8A567D9D2F4FCF810C607158ED661277DA48D44E44AD2DC4`
- `kneser-johnson-row-correlation-reduction.md`:
  `C7B80413D5096F13343F2B23270F7AEEC15C09A2C2DA971E152BBB7054E26BA5`
- `verify_kneser_johnson_row_correlation.py`:
  `B7FDDC2DE28070216C6A95028951897D1EE0CE045CBE14344AEED7F91D9C1DAD`
- `local-tensor-to-slow-s-interface.md`:
  `96B1C6A9AB0357225FAC0CE68EF397B1131A5B3E4A3134FC3E8299150A92B235`
- `verify_local_tensor_to_slow_s_interface.py`:
  `5F3FCFF308F78C1E9C47E78E237F50BCD7FAC31C79C980706EB778035D7352AD`
- `squarefree-cubic-fixed-kernel-reduction.md`:
  `305B5C0CD93C5CAC1A191C0F345CB6788DED9ABC51BFB3D2CAA91AAB5490A846`
- `verify_squarefree_cubic_fixed_kernel.py`:
  `119A1D00DC472629FD48EEF48A8973650387A3F75D277F7F0D025CC85FA845B3`
- `fkms-phase-splitting-applicability.md`:
  `33174DAF682F5BE8992838A98192A1A99C9CA0698645E1E87259AD90596EFC01`
- `verify_fkms_phase_splitting_applicability.py`:
  `ECD8CE28A76F9C17F98EFCC272E84FD33FCCA3FBAAE45FF1F3251749AED36B0A`
- `affine-reflection-fiber-rigidity.md`:
  `EC63522CFE1895C5A82F4C29B0C29721B020869ACF6070A2EDEDA646001E3883`
- `verify_affine_reflection_fiber_rigidity.py`:
  `CBFDF4A77462EB7C0C98CA8F1006017D8099BF5532C75F86750F325F61915117`
- `conic-weyl-symbol-audit.md`:
  `9B484D9DDE53034FB10FA6744382100C81ED636636BF5A5D2093669CD08B3653`
- `verify_conic_weyl_symbol.py`:
  `BD2E0CE41382340C6A593514FF4BE951B91D9350EF70500AB81AA80F9A429D54`
- `degenerate-weyl-channel-elimination.md`:
  `AF6DF26082D4198CDC0BA5F662EFAC37948F97FF6F026940F40EDC0CD2147385`
- `verify_degenerate_weyl_channel_elimination.py`:
  `DB1E3415098317F16FF815A5B3D4865EE352CC01FE7CFF8CBAC1852F985BCA6D`
- `generic-reciprocal-incidence-normal-form.md`:
  `251D65F0990E1A93EAAF4FF69BF1D51CFA6C85E7347148B0050689B2FB7B108D`
- `verify_generic_reciprocal_incidence_normal_form.py`:
  `7A1B9376B41E8D028E37F228D3224939A8C97BA636D8C14D92EA19BB99CA6F6E`
- `reflected-dilation-orientation-obstruction.md`:
  `1EB03285FDEF9087092E86BFD4B66E78A91445E9899E37A5E946766059FAC726`
- `verify_reflected_dilation_orientation.py`:
  `246B1628AC89877E27BC1D3AF9CC6129EC556BA829F60D5ED58CF35F7B9A485D`
- `radial-w6-fourth-average-route.md`:
  `30A44ABB109DAD41484ADC28C76095DEE8EBA4A38CD3DE131A58684080AA3067`
- `verify_radial_w6_fourth_average.py`:
  `4253F25A9275385C5A66791C3963258E8C44711B451CF6DA20C1AF1E6BF669F7`
- `radial-w6-generic-product-monodromy.md`:
  `DA88509C4FAC79A41B49076BD138B40F2F777E502906ED689966FA990E9A6E7D`
- `verify_radial_w6_generic_product.py`:
  `D671B4FCA8974B1865C85187DC9BC2D8E093DF574CDD145AC329E5467E8CA960`
- `radial-w6-cumulant-divisor-exclusion.md`:
  `08A3598205F6BEC5E514FB7F922FE6AF6D073856A9D89F1F5AE8948106597C73`
- `verify_radial_w6_cumulant_divisor.py`:
  `5D9351394800E56352C12925F3831370532D3B3C5B6F1B0B481298C696663AB0`
- `radial-w6-uniform-ray-irreducibility.md`:
  `8DDAE5F59561432E3DAA314372D54689185F18CE302A2CB39B356306FB17E4B4`
- `verify_radial_w6_uniform_ray.py`:
  `254BE069CB20A5382C06033516969F3BD9ADD6E159B4E81BBE1A3A9447BFD2B5`
- `radial-w6-sixth-pairing-codimension.md`:
  `ECDD12EE6BFABABAF1201C70D12DF60C72CA8DFD8999E1A266D4F531AEE6E6E1`
- `verify_radial_w6_sixth_pairing.py`:
  `30263433D419BC4BB3D14E9E04FE3AA8396D120130EAF1E924E8B371124EE514`
- `radial-w6-selfduality-codimension.md`:
  `33B41647E1D70ABF95F9BCE5B4F909B16262D640C6B2799774C0866EFE5C7536`
- `verify_radial_w6_selfduality_codimension.py`:
  `E1050453A959DB5876E21F82DDDF5393BB60520C9C868217AB59B0DF16A78B3D`
- `radial-w6-tensor-decomposition-codimension.md`:
  `0CBC02D90D97CB7942C732645E1F3F7C768A002405A1FD274E4BB1CDB5F902AD`
- `verify_radial_w6_tensor_decomposition_codimension.py`:
  `469E9E4664B007DB89239851BC677778EA0ADDEADE1B53DBC00B36720A0CFA26`
- `radial-w6-npd3-closure.md`:
  `A97FF13169F2DA13449146700968DCD20441BB27F5C39913BA97E6B425F4F00A`
- `verify_radial_w6_npd3_closure.py`:
  `F4207480FF19780B287EB2034E731759C1A4004ADDFC8AB6ED35055A5DD3B78B`
- `radial-w6-fixed-replica-ladder.md`:
  `B1822861B57EB47D15AA5CB355FA617D88AF2B05D9D41BFF8C455CF800945EC8`
- `verify_radial_w6_fixed_replica.py`:
  `85E438EA2FAB1CB2C87C7AAE044FDB0AD1AEA07A84182F410AA89D82C6754E8F`
- `sources/ebadi-2611.16254.pdf`:
  `899E8E3655374474248BB59C4E42A3370ACDFF56DC22A0C499AC9BB47463A9F9`
- `sources/ebadi-2611.16254.txt`:
  `0EF7E554C0302505F64D19CF5D5220201933D3CDB25EDB64C1CA57398DDA242E`

- `full-schur-cube-compression-no-go.md`:
  `D92F05AFBE62DE53967DAC823530B52EDFD3C4537D967C84F2E505A6F9F329A8`
- `verify_full_schur_cube_compression_no_go.py`:
  `EA8FB870F8DF49D48A5F0E0970E037CE7B5FBDC2674D16901E38CFD5C7EDB3A0`
- `kloosterman-mellin-product-fiber-normal-form.md`:
  `D95FCB8B74B4E0E2DC3E9C0F9B2D3E849900FC8E47AE2E5D1ABCD3EA8BA25D08`
- `verify_kloosterman_mellin_product_fiber.py`:
  `CD3CC2B533F9B8ED449364A6880BCB82440298B9AF36E443DE64458A6897DF5C`
- `gauss-phase-product-fiber-equidistribution-audit.md`:
  `83B8541B472786B97739FC846F93BFF281EC3ACE2CFBE13949C29EBAB5C6132C`
- `verify_gauss_phase_product_fiber_equidistribution.py`:
  `49DECCC394B6C9EFC782CFBD15EEFAB9B576909972E6EDD3437679AB53814DF7`
- `sources/rojas-leon-2207.12439.pdf`:
  `2E441BCAB6C5A0DDC7E963F9F907774BAFE3F3550C7D945B5ADB34231D0C7D36`
- `sources/rojas-leon-2207.12439.txt`:
  `A8DAC60B58B927E68A4334468A1B97D41547314611977C9B1FA75926A11D0C6F`
- `distinct-shared-dilation-orbit-no-go.md`:
  `21B135B804ECD8CEBA174200D22F6C8FB441B7662858C8CF002598E12EE34775`
- `verify_distinct_shared_dilation_orbit.py`:
  `AC3A5AA679A2C3F21632478D2318A31B84F84FF865C412F683DE7CE707F47FFC`

- `gauss-diagonal-spreading-normal-form.md`:
  `9E3F51E0FFD96E8B1D94DCFC6837299F214E4776D944244DB7B8122DECC4B8D9`
- `verify_gauss_diagonal_spreading.py`:
  `695D5892E05E88646BBF15E62004679FA300854EE4AF844D35D7CE06B7DACE5F`
- `kloosterman-l2-l6-restriction-route.md`:
  `D5654A1E4F63CF2DFEC3478AF593866D6AC662D7E74A5CECD36314FE4F99642F`
- `verify_kloosterman_l2_l6_route.py`:
  `D013FB5220699C3C88702C2303D0BBE530C06DC0E6EEBFEC0671E9BD043B4C0E`
- `mohammadi-small-box-kloosterman-applicability.md`:
  `ED04DB3C361661CF65CC60BFEEF8A52E6A0406D7FFD7F735664EC38B2DC7F2FA`
- `verify_mohammadi_small_box_applicability.py`:
  `97F3D112007DB01D39A247BF405B5EFDB11FB3AF7F68B7A6FD605204647C1F78`
- `sources/mohammadi-2608.01203.pdf`:
  `7B310FB95D7C0AB2F2E36BB3FAEAC475E95EEF20F6EC76FAD27D005BE0F59B1B`
- `sources/mohammadi-2608.01203.txt`:
  `363D132ACA18BCB6F40AA00348DE618706ABB4FBAFB37FAE6412E0013B392FC3`

- `kloosterman-hypercontractive-tropical-spectrum.md`:
  `F305B246C3C3DE43B4B3EFFEAD8C93063396F743A76B136D427A7C9099EC3D9D`
- `README.md`:
  `9D8E4DA4947DFFF9B0653472ADAB966C95D63ED9FF6CDF977286242495EA886D`
- `requirements-matrix.md`:
  `B0CADED3C8C6F16C6408C51A37AEBDC4751B5C75C91412E439CDC134AEC43E2D`
- `current-2026-literature-audit.md`:
  `062C0BB57280DB7E3F9D66B52E4602C438DDF9FBBA3DCE958A6B3EA58BDC90D9`
- `proof-frontier-certificate.md`:
  `20AE5BD95736B04464B10926DA1254787DC6427F81AC1C3F7D36201278FF2F67`
