# Verification Report, 26 November 2026

## Scope

This report supersedes the executable-count summaries in
`verification-report-2026-11-25.md`. The older report remains as a historical
record of the earlier stages.

The current top-level package contains:

- 188 Markdown research documents;
- 109 Python programs;
- 103 `verify_*.py` programs.

## Fresh regression

All 70 verifiers present through the projective/injective multicopy audit
were run sequentially in one fresh regression. The five subsequent quiver-
capacity, finite-abelian-addition, centered-branch and weighted-addition
and tripartite-chirality verifiers were run after their final edits. The new
Goldbach--Hankel multicopy, exterior/fermionic, Volterra-rigidity, low-mode
character-lift, Euclidean probe/covariance, reflected zero-pair,
pair-correlation polarization, Gauss/root-number, parity cross-residue,
equivariant heat-parity and composite Gauss-layer
verifiers were then added. A
fresh sequential regression of the complete current set gives:

`91/91 verification programs passed` in the fresh sequential regression.
The subsequently added traffic/U-statistic verifier also passed, so all
current traffic and odd-twist additions passed separately and all `93/93`
current programs through that stage passed in this session. The subsequent
Maier optimization verifier also passed, so all `94/94` programs through that
stage passed in this session. The subsequent Kolmogorov-width verifier also
passed, so all `95/95` programs through that stage passed. The
fixed-reflection Gowers verifier was then run after its final edit, so all
`96/96` programs through that stage passed. The Sobolev sampling verifier
was then run after its final edit, so all `97/97` programs through that
stage passed. The pointer-gauge, Haagerup operator-space and cycle-holonomy
verifiers were then added and passed. The quantitative four-cycle gauge
stability verifier was added last and passed 302,999 checks, bringing the
set through that stage to `101/101`. The tropical log-curvature verifier was
then added and passed 363,000 checks, bringing the current set to `102/102`.
The weighted four-cycle Hodge verifier was added last and passed 12,061
checks, bringing the current set to `103/103`.

All 109 current top-level Python files compile with `py_compile`.
No Markdown or Python merge-conflict marker was found.

The largest fresh checks include:

- 6,827,776 truncated Popoviciu identities;
- 1,521,412 coprime positive-solution cases;
- 1,258,404 moving-leaf reindexing identities;
- 987,989 two-form large-period leaf identities;
- 523,365 affine solution-line injections;
- 123,676 discrepancy/Grothendieck/information checks;
- 30,224 Lee--Yang, stability and Tauberian barrier checks;
- 21,372 exact interval moment, centered-product and cumulant checks;
- 24,914 parity-twisted character-filter identities.
- 2,216 shifted-Selberg polarization, extraction and scale checks.
- 2,129,238 priority-state, Euclidean direct-sum, contraction and threshold checks.
- 180 Bohr coefficient-centering lower-bound checks.
- 5,467 Hardy-atom independence, contractive recovery and ordinary
  scalar-invariance checks.
- 1,800 weighted-reflection traffic, perfect-matching mean and
  randomization-loss checks.
- 25,318 odd-character pairing, even-modulus reflection, rank-one
  displacement and model-allocation variational checks.
- 96 full-parameter Maier--Buchstab saddle and subpolynomial-scale checks.
- 1,014 threshold-width, projection-trace, quadratic-rank and centered
  reflected-pulse checks.
- 69,701 Legendre reflection, Gauss-spectrum, `U^2` and target-Parseval
  checks.
- 16,720 real/complex Sobolev sampling, exact interpolation and scale
  checks.
- 4,803 pointer-gauge, diagonal equivalence, multicopy invariance and
  cancellation-after-compression checks.
- 4,152 Haagerup SVD, square-function, Schur dimension-loss, block and
  Kronecker checks.
- 19,006 forest gauge, cycle-space, four-cycle, minor and reflection-matching
  checks.
- 302,999 quantitative gauge-curvature, signed-frustration, phase--amplitude,
  anchored-minor and singular-value checks.
- 363,000 tropical log-curvature, ANOVA, polar-minor, valuation and
  row--column-potential checks.
- 12,061 weighted product-measure Hodge, phase-stability, distortion and
  zero-support checks.
- 7,707 periodized graph `H^-1`, minimum-flow and Schatten/operator bounds.
- 105,825 variational-BDH/P2H, path-spectrum and sharp factor-loss checks;
- 16,224 target Green-kernel, Parseval and roots-of-unity checks;
- 82,691 hyperuniform multiscale prefix-energy checks.
- 9,822 random-matrix ramp and coboundary checks;
- 9,361 reflection-biharmonic split checks.
- 14,210 sample-covariance moment and rank-barrier checks;
- 726 Hardy-feature coherence and effective-rank checks.
- 544,769 second-chaos moment and Green-ramp checks.
- 10,173 function-field second-chaos and error-ratio checks.
- 2,960 odd-character projector, signed fourth-energy and double-projector checks;
- 2,595 fixed-total square-root orbit checks.
- 280 odd-covariance projection, compressed-Gram and universality-barrier checks.
- 2,075 entropy, Fourier-energy and equal-histogram ordering checks.
- 3,335 multiscale block-Schur and summable-decay checks.
- 12,483 hyperuniform Green-ramp and Goldbach-phase checks.
- 2,891 periodic-weight duality and orbit-scale checks.
- 2,166 large-sieve Hilbert-amplification identities.
- 225 connected higher-order replica identities, including an explicit
  nonreal four-party/three-copy invariant.
- 4,139 quantum/amplitude fusion and copied-label identities.
- 4,717 projective/injective multicopy projection and lift identities.
- 2,384 quiver-capacity scale and norm-barrier checks.
- 3,422 finite-abelian addition-tensor Fourier and pointed-slice identities.
- 1,447 centered auxiliary branch-lift and leakage identities.
- 15,928 weighted-addition Hankel, slice and multicopy identities.
- 514 tripartite replica reversibility and chirality identities.
- 960 Goldbach--Hankel symmetric-projector, hierarchy and branch-leakage
  identities.
- 3,124 exterior-power, compound-matrix, determinant-generation and low-rank
  escape identities.
- 45,999 triangular-commutator, Plucker-minor, cluster-concentration, Fejer and
  normalized-assembly identities.
- 36,082 low additive-mode, reflection-parity, Gauss-sum, Ramanujan and character-Gram
  identities.
- 2,345,772 Euclidean compression, off-diagonal covariance, scalar-invariance
  and restriction-monotonicity identities.
- 21,815 reflected sum/difference phase, zero-diagonal and cross-character
  identities.
- 7,513 character-table, Gauss-vector, PSD tomography and polarization
  identities.
- 65,324 primitive Gauss, even/cosine centered reconstruction,
  nonprincipal root-number, odd-projector and sine-side identities.
- 3,456 even-modulus parity cross-residue, even--odd polarization, Goldbach-head support
  and anti-diagonal tomography identities.
- 7,944 equivariant twirling, antipodal heat-trace, finite-propagation and
  dual-Sobolev parity identities.
- 290,338 primitive/imprimitive conductor, generalized Gauss, centered-even
  synthesis, exact `R_4` conductor-sum and prime-power-fiber identities over
  even composite moduli.
- 139 Dirichlet local-embedding constants, finite von Mangoldt scaling,
  probability-space `L^p` monotonicity and tensor-price identities.

## New proved components

### Boundary-Walsh leaf certificate

For distinct prime events on one free interval variable,

`|E prod_(i=1)^k(X_(p_i)-a_(p_i))|<=(3^k-1)/L`.

More generally, at most `D` residues per prime gives
`((D+1)^k-1)/L`. This has no CRT-product factor and closes every rank-one,
distinct-label, fixed-interval marked AFEC leaf at trace order
`k=O(log log N)` on a polynomial interval.

It does not apply to the final zero-label state, where `k=0`.

### Parity-twisted zero-resolvent law

Exact character orthogonality proves that the `chi(-1)`-twisted covariance is
the fixed-total Goldbach sum. Under GRH it becomes a critical-line zero-wave
covariance, but GRH supplies no cancellation of that covariance.

The integrated law `(PTZR)` is weaker in formulation than the full `2/2`
Ratios Conjecture and implies projected slow S through the proved compactness
bridge. Full slow S still requires the periodized completely bounded version
`(PCB-RE)`.

### Corrected even-root and parity cross-residue KLM connectors

A parity audit found that the earlier odd/sine connector targeted the wrong
quadrature. The sine is a cumulative-path mode; integration by parts applies
`cos(2pi m u)-1` to the split measure. The exact character weight is therefore
`d_m=c_m-c_0` on even characters. Its principal coefficient is the terminal
channel, while each nonprincipal prime-modulus coefficient is one even
root-number-twisted scalar vector. The corrected identities and the retained
odd/sine side identities pass 65,324 finite checks.

After terminal separation, carrying the even nonprincipal twist through the
KLM explicit formula gives the prime-modulus large-height asymptotic
`(ERTKLM)` with constant
`C_m^cos=1/4+int_1^infinity cos^2(2pi m u)u^(-3)du`. This computes a positive
diagonal, not the model-centered fixed-window remainder.

The terminal mode is the reflection anti-diagonal of the two-residue KLM
matrix:
`phi(N)^(-1)sum_a K_N(a,-a)=sum_chi chi(-1)G_(chi,chi)`. At an even modulus
its unit prime-side head is exactly `n+m=N`, and its real part is
even-character energy minus odd-character energy. Same-residue KLM data do not determine this
anti-diagonal, while the large-height average suppresses the coherent `t=0`
Goldbach value. Montgomery--Vaughan bounds the integrated leading-prime
difference by `O(phi(N)Nlog N)`, but composite/imprimitive terms remain. The
remaining theorem is therefore a height-localized, model-centered parity
difference, not another scalar diagonal asymptotic.

The Hasse--Joris formula decomposes every even-composite Gauss vector into
explicit primitive conductor layers, with exact total energy `phi(N)^2` and
only the principal layer at `m=0`. Recombining the odd layers gives a valid
sine-weighted side theorem, but it is not the path-mode connector. The actual
even synthesis is `phi(N)(cos(2pi mn/N)-1)` and has a main-sized principal
coefficient whose pole mean square is nevertheless lower order. The printed
KLM assertion `R_4=0` has explicit counterexamples at `q=4` and `q=6`.
Primitive-conductor Mobius inversion gives the exact correction
`A_N(a;n)=sum_(d|(N,n-a),rad(N/d)|rad(n))phi(d)`; on `n=p^k` it collapses to
one residue fiber and yields
`int|R_4|^2<<phi(N)(T/N+1)log^2 N`. With this replacement, Dirichlet GRH
proves the corrected all-even-conductor large-height asymptotic `(CEKLM)`.
It remains positive and height-averaged, not model-centered at fixed height.

The zero-mode anti-diagonal also admits an exact spectral-geometric form.
Translation twirling preserves `Tr(T_(-1)H)` and makes `H` convolutional, so
the target is `phi(N)` times one antipodal kernel value. Heat-kernel locality
or high-order twist-Sobolev control would suppress it, but no audited
arithmetic theorem supplies that locality.

The height-localization audit proves that shifted Montgomery--Vaughan windows
retain an error `phi(N)Nlog N` independent of their length, against main term
`phi(N)Hlog N`. It also checks the scope of current large-value, prime-
polynomial, long-logarithmic-derivative and short-zero-window results. None
excludes the selected coherent `t=0` spike with the fixed parity/model
centering. The exact next interface is the fixed-window law `(FWKLM)`.

The 2026 solution of the Dirichlet-series local embedding problem supplies a
dimension-free unit-window trace for every `p>=2`. Applying it to the actual
KLM coefficients reveals an exact scale obstruction rather than a missing
trace theorem: the Bohr `H^2` energy is
`~A_m phi(N)Nlog N`, a factor `(4A_m/3+o(1))N` above the KLM diagonal.
Higher Bohr exponents are no smaller, and contractive Schatten/Crofton prices
repeat the square-root localization cost under tensor powers. The surviving
positive route is a coefficientwise model-centered Bohr-moment saving
`(DLE12)` before local embedding.

### Lee--Yang and Tauberian audit

The raw von Mangoldt polynomial cannot be real stable because its coefficient
sequence has internal zeros. Unit-circle root location does not force square
support, and a nonnegative sequence can have summatory asymptotic
`x+O(log x)` while vanishing infinitely often. A Hayman-admissibility proof
would still require the missing binary minor-arc square-phase estimate.

### Periodized discrete `H^-1` bridge

The jointly centered Toeplitz--Hankel source admits an exact graph-divergence
factorization. Natural transverse conductances make the normalized Hardy
feature Dirichlet energy dimension-free and give the explicit cumulative
target/split condition `(P2H)`. This avoids the `X/N` total-variation loss,
but independent square-root target errors leave energy `X/N^2`; a genuine
periodized low-frequency correlation is still required.

### Variation, Green kernel and multiscale target interfaces

For a zero-mass row, interval 2-variation controls cumulative path energy
only with a sharp factor equal to the row length. The exact factorization
`C(z)=(1-z)P(z)` identifies the target cumulative energy with `(TGK)`, a
singular circle norm; unweighted fourth moments supply only the corresponding
`L2` input and a high-mode bound. Finally, optimized binary prefix
decomposition proves `(MSH)`, reducing the low target mode to dyadic interval
energies. Its spectral interpretation is strong one-dimensional
hyperuniformity (`alpha>1`). No audited arithmetic theorem proves the needed
fixed-modulus `(TGL)/(MS-G)` or the coupled split-prefix estimate.

### Random-matrix and reflection stress tests

The sine-kernel structure factor has the critical linear ramp, producing
logarithmic Green growth; GUE pair statistics alone therefore do not prove
P2H. Green finiteness is exactly an `L2` coboundary condition. In the split
coordinate, however, reflection plus row centering forces a double zero and
converts the Green energy to a second-primitive Dirichlet energy. The target
ramp and the split quadratic/even jets are now separate arithmetic tasks.

### Sample covariance and Hardy effective rank

The character-family sample count is `M asymp phi(N)`, while a block has
`R asymp X/N` target rows. Exact Wishart moments and a deterministic rank
argument place the generic covariance transition at `X asymp N phi(N)`.
Positive Hardy features on a factor-two box, however, have bounded effective
rank by their uniform coherence. This is a genuine possible escape from the
raw aspect ratio, but only if the exact centered arithmetic covariance obeys
the full-model comparison `(HFC)`. An explicit common-mode counterexample
shows why low raw rank alone is insufficient after model subtraction.

### Connected second-chaos ramp

Exact stable-range Haar-unitary trace moments show that centered square trace
modes have variance proportional to `k^2`, while linear trace modes have
variance proportional to `k`. The quadratic normalized ramp has bounded Green
energy, so connected four-zero statistics remain a viable route even though
GUE pair statistics fail. The arithmetic transfer `(C4RC)/(C4E)`, including
the exact odd-character `D_N+K_N` subtraction and moving frequency `1/R`, is
not supplied by current `n`-correlation or Ratios theorems.

### Function-field geometric blueprint

Over `F_q[t]`, geometric Chebotarev proves an additive Goldbach asymptotic
for every polynomial target in a large-field range, while Frobenius
equidistribution turns character-family von Mangoldt-convolution variances
into unitary trace-product integrals. These are rigorous realizations of the
two proposed mechanisms. They do not combine into the needed theorem: the
second convolution is multiplicative and averaged, and the first loses
uniformity through factorial/exponential degree complexity.

### Odd-character deterministic design

Odd characters at one fixed modulus form an exact Fourier basis, not
independent random samples. Their single-character fourth tensor average is
the signed collision law `1_(ab=cd)-1_(ab=-cd)`, but the exact `(Z4_N)` double
character sum is a product of two order-two reflection projectors. The
auxiliary fourth design collapses on a fixed-total line to subpower-many
square-root orbits, but it does not reduce the cross-character projected norm.
This rejects both a free `1/phi(N)` heuristic and an initially tempting
single-character shortcut.

### Exact covariance projection

Odd-character completeness gives `A_N=2V_NP_-V_N^*` exactly. The nonzero
spectrum is the compressed Gram spectrum of `2P_-V_N^*V_NP_-`, and the
cross-character fourth energy is its deterministic Hilbert--Schmidt norm.
Thus `phi(N)/2` is a projection rank rather than an independent sample count.
The corrected target `(DFG)` is the prescribed centered approximation of this
compressed Gram operator by the exact `D_N+K_N` model.

### Prime-residue entropy audit

Cowan's small terminal KL statistic is strong evidence against iid residue
sampling, but the proved theorem controls the multinomial comparison tail,
not a growing-modulus prime upper bound. An explicit growing alphabet has
`D_KL->0` while normalized nontrivial character energy `chi^2->1`. Moreover,
clustered and alternating strings have identical zero-KL terminal histograms
but prefix energies of orders `B^3` and `B`. Thus terminal scalar entropy
cannot imply `(P2H)` or `(DFG)`. Quantum Pinsker does give the valid stronger
connector `(QRE)=>(DFG)` for normalized positive covariance operators; the
required arithmetic matrix-relative-entropy theorem remains open.

### Multiscale and prime-scattering audits

The sharp block-Schur theorem reduces `(DFG)` to the scalar scale-majorant
condition `(BAS)`. Summable decay in scale separation removes the number of
blocks, while a uniform block bound loses that number sharply. Known matrix
Carleson embeddings have dimension growth or need scalar/conditioning
structure.

Conditional prime hyperuniformity has an effective linear low-frequency ramp.
That ramp has logarithmically divergent Green energy. It also controls the
difference spectrum `|F|^2`, which does not determine the fixed-total
Goldbach phase in `F^2`.

### Automorphic orbit interface

The direct `SL_2(R)` Poincare-series method gives a fixed-modulus
`||t||_2` error for arbitrary periodic twists of shifted divisor
correlations. By duality this is the right residue-vector norm for a future
block estimate. Its determinant orbit does not encode the unmarked
`Lambda(n)Lambda(N-n)` term; the prime analogue `(PAO)` remains open.

### Operator-valued large-sieve audit

For every Hilbert amplification, `||A tensor I||=||A||` and the singular
values of `A` are only repeated. A centered Gram residual has the same exact
property. Thus vector-valued or completely bounded phrasing cannot improve an
uncentered large-sieve estimate. The active target is the arithmetic centered
large sieve `(CALS)/(BAS)`.

### Higher-order tensor spectrum audits

Connected replica contractions are additive and multiplicative and can be
genuinely complex, but modulus destroys direct-sum additivity and copied
labels erase phase at every order. Ordinary quantum functionals cannot be
nontrivially fused with Hilbert amplitude by a normalized monotone semiring
scalarization.

Tensor projective norm is a genuine scale-sensitive contractive spectral
point. On natural lifts it reduces to `l1`, `l2,1`, or trace norm and is too
strong. Its injective dual admits the complete multicopy symmetric-projector
bound `(MC2)`. The exact permutation expansion `(MC4)` gives the new phase-
sensitive sufficient condition `(HIN)`; in the matrix case it reduces to
complete homogeneous singular-value moments and retains the effective-rank
loss.

### Quiver capacity and addition-tensor barriers

For a single Kraus matrix, operator-scaling capacity is `|det A|^2`.
Determinant-one diagonal matrices have unbounded operator norm, while nonzero
rank-deficient projections have zero capacity. Quiver capacity can only
precondition `(HIN)` after a separate condition-number estimate `(QCOND)`.

The finite-abelian addition tensor is locally Fourier-equivalent to
`sqrt(q)Delta_3(q)`. Its exact injective and nuclear norms are `sqrt(q)` and
`q^(3/2)`. The bare relation `x+y=t` is therefore a copy tensor; prime weights
and centered model subtraction contain all the unresolved arithmetic phase.

A linear arithmetic/model branch lift `P tensor u-M tensor v` is exactly
centered for all `P=M` only if `u=v`, which gives a trivial pure auxiliary
leg. Distinguishable labels leave the exact leakage
`2sqrt((1-rho)/(1+rho))||P||` after pointer normalization. Centering must
therefore occur before high-order labels are attached.

For `T_c=sum c_(x,y)e_x tensor e_y tensor e_(x+y)`, the injective norm is the
supremum of the weighted cyclic Hankel matrices
`[c_(x,y)z_(x+y)]`. It dominates each coefficient spike. The explicit even-
cycle phase `c_(x,y)=(-1)^x` cancels every fixed-target sum but retains norm
`sqrt(q)` and every multicopy projection value. Raw addition coefficients
must therefore be compressed through overlapping Hardy features before
`(HIN)` can be useful.

Exhaustive simultaneous-conjugacy enumeration proves every connected
three-party replica pattern is reversible through four copies. A first
chiral pattern occurs at five copies, and the explicit `3x3x3` contraction
equals `414213541-139776i`. The full symmetric-projector average pairs it
with its conjugate, leaving a real signed contribution.

### Goldbach--Hankel multicopy diagnostics

The exact matrix symmetric-projector value
`h_k(s_1^2,...,s_r^2)^(1/(2k))` was checked against explicitly constructed
row and column projectors. It decreases to the operator norm but retains the
known effective-rank price at finite copy number. In 120-node centered
Goldbach--Hankel sections, the 20-copy ratio to the sampled operator norm is
1.0444, 1.0078 and 1.0124 at `N=10^3,10^4,10^5`.

The arithmetic and singular-series components separately have main-sized
norm. Orthogonal branch labels lose factors 11.91, 9.71 and 37.01 over the
centered residual in the same sections, and a symbolic perfect-model test
shows positive leakage when the residual is zero. This verifies that any
useful high-order lift must center before labeling. It does not prove the
uniform centered `2k`-prime estimate.

### Exterior/fermionic spectrum

Explicit compound matrices verify
`||wedge^m A||_HS^2=e_m(s_1^2,...,s_r^2)` and the determinant generating
identity. Rank-one matrices of arbitrary norm have every exterior sector
above degree one equal to zero, so antisymmetrization cannot by itself bound
the top singular value. With normalized Frobenius tail `tau`, however,
`s_1<=e_2^(1/4)/sqrt(tau)`.

The sampled centered Goldbach--Hankel sections have tail ratios 1.220, 0.550
and 0.688 at `N=10^3,10^4,10^5`; the conditional exterior-square bound is
within factors 1.128, 1.030 and 1.046 of the sampled norm. This motivates an
antisymmetric four-prime estimate plus a separate low-rank-rigidity theorem,
without claiming either arithmetic input.

### Volterra--exterior low-rank rigidity

After removal of separable diagonal weights, the reflected kernel has matrix
`C_F(i,j)=(F_i-F_j)1_(j<i)`. Its increment decomposition into nested rank-one
rectangles is exact, and a selected `2x2` minor equals `d_kd_l`. This proves
that rank at most one is equivalent to at most one nonzero increment and
that exterior-square energy controls all pair products of increments.

The one-cell configuration surviving exact rank-one rigidity is
deterministically subthreshold. A dimension-free one-cell stability theorem
is nevertheless false: adjacent two-jump examples have ratio about
`2sqrt(n)`. The corrected lemma localizes squared increment mass to a short
cluster using far-pair exterior energy `E_L`; normalized triangular assembly
then gives the sufficient condition `(VFC)`,
`E_L=o(delta_N^2W/N)`, for `L=o(sqrt(N/log N))`.

The raw unit-cell arithmetic scale audit rejects this sufficient condition as
a viable proof input. At `N=10^3,10^4,10^5`, `E_L` exceeds its `(VFC)`
threshold by factors 8.75, 66.7 and 614.9, while 96.6--99.7 percent of pair
energy is far separated. Any remaining exterior route must aggregate through
the Hardy geometry before squaring increments.

Mesoscopic aggregation is scale-compatible. For block lengths near
`sqrt(N)log^(1/4)N`, representative `(BVFC)` ratios are 0.120, 0.417 and
0.858 at `N=10^3,10^4,10^5`; Brun--Titchmarsh makes each such block
`o(delta_N)` for every fixed exponent below `1/2`. The resulting unproved
coarse candidate is `(BFM)`, `W_B=o(delta_N^2B/N)`. It is not sufficient by
itself: intrablock zero-sum oscillations still require `(PLHF)` and exact
model matching, and its Fejer window is stronger than the minimal remaining
polylogarithmic low-mode condition.

The average over all shifted block partitions equals the cyclic sliding-
interval Selberg energy and, by Parseval, a Fejer-weighted Fourier energy.
The Fourier coefficient is the centered shifted circle integral `(BFC)`.
This identifies `(BFM)` as one mesoscopic split scale of `(MS-G)/(P2H)` and
shows that current average-target or average-modulus theorems do not supply
its fixed-`N` low shifts.

### Low additive-mode character lift

The surviving `K=polylog(N)` additive modes have an exact Gauss expansion in
Dirichlet characters. For prime modulus their Gram matrix is
`qI_K-11^*`, with eigenvalues `q` and `q-K`; the lift is almost isometric and
does not collapse the modes further. At general modulus the Gram entries are
Ramanujan sums; the normalized off-diagonal row mass is
`O(K^2loglog N/N)=o(1)`, so highly composite targets do not collapse them
either. This isolates the rank-`K` parity energy `(LC4)`.

The polylogarithmic rank would absorb a fixed-modulus power-saving remainder,
but existing fourth moments still use primitive even central values and
short mollifiers rather than all odd boundary-length logarithmic derivatives
with the exact diagonal-plus-Beta model. No completion is claimed.

### Pointer gauge, Haagerup and cycle holonomy

Any lift `sum_x c_x e_x tensor w_x` retaining an orthogonal coefficient
pointer is locally unitarily equivalent to the lift with coefficients
`|c_x|`. Ordinary Strassen points lose the magnitudes as well by invertible
diagonal equivalence. This remains true at every separate-party symmetric
multicopy order. OpenAI's Euclidean lens lemma can route a local spectral
gap, but it does not create a gap before this pointer is removed.

The column--row Haagerup norm is exactly the matrix operator norm. Its
canonical arithmetic factorization is sign-blind, while the Schur-multiplier
orientation loses a sharp dimension factor. Thus operator-space notation
does not supply an intermediate two-leg certificate.

After pointer removal, all local phase information is classified by cycle
holonomies of the support graph. A matching or forest has none. On complete
bipartite support every long-cycle holonomy is a product of four-cycle
holonomies, and the corresponding amplitude-sensitive invariant is the
`2x2` minor, equivalently the second exterior power. Hence higher replica
order cannot reveal a new phase type beyond the post-Hardy four-cycle level;
the missing input is a fixed-target bound for its amplitude-weighted energy
plus quantitative control of the rank-one branch.

The quantitative refinement defines mean squared four-cycle curvature `K`
and distance `d_g` to a row-phase times column-phase gauge and proves
`d_g<=K<=16d_g`, uniformly in the matrix dimensions. Every complex minor
also has the exact nonnegative split
`|minor|^2=(P-Q)^2+PQ|kappa-1|^2`. Thus pure phase rigidity is closed, while
small or zero weights isolate the unresolved fixed-target amplitude and
rank-one estimates.

For positive amplitudes, logarithmic rectangular curvature has the exact
identity `K_log=4d_add`, where `d_add` is squared distance to a row potential
plus a column potential. The polar minor formula
`4PQ[sinh^2(Delta x/2)+sin^2(Delta theta/2)]` combines this with phase
curvature. Tropical valuation detects unequal scales but cannot force the
initial-coefficient cancellation when the scales tie. The remaining
interface is therefore a weighted four-cycle Hodge gap robust to zeros.

For product row/column measures, that Hodge gap is exactly four. Amplitudes
`rho_(ij)=a_i b_j exp(e_(ij))` with `|e_(ij)|<=eta` retain the gap up to
`exp(-4eta)`, while matching support has gap zero. The remaining arithmetic
input is the existence of a massive near-factorized four-cycle core in every
fixed-target centered Hardy compression.

The finite-section audit shows that such a core can still be almost entirely
rank one. At `N=10^3,10^4,10^5` the suffix half carries 81--98 percent of the
sampled norm while its rank-one tail ratio is only 0.066, 0.014 and 0.027.
The Hodge gap therefore leaves the terminal Goldbach-mass direction intact.

## Current frontier

The successful shared-label cycle is closed by polynomial rank, occupancy,
priority--Mobius collapse and resolved heavy/light contraction. The marked
rank-one large-period leaves are closed by the boundary-Walsh theorem. The
remaining branch is therefore the zero-label failure/mixed recombination,
which restores the original `Lambda` fixed-target channel jointly with the
continuous model. In tensor language this is now localized to the
pointer-free post-Hardy four-cycle/exterior energy and its rank-one branch.

No proof of slow S is claimed. Original full R remains contradicted under the
assumed Dirichlet GRH.

## SHA-256

- `weighted-four-cycle-hodge-gap.md`:
  `E4E58D2676FE69D4DBCB7C911C65A531C8F1EED67417DBFDE9CECE0C2A7A64D7`
- `verify_weighted_four_cycle_hodge.py`:
  `3266B499376880C02CBA85CFCCCD32FFA5C876ED017265E0F7D5304B85081ED1`
- `explore_weighted_hodge_core.py`:
  `60E8D0FDA7B0A268B436D99645460988D5E26523669A74D30F75866DC439D646`

- `tropical-log-curvature-rankone-reduction.md`:
  `B5C656546E4091A37F75C57E217F13697CA732CEE9ABBA6A1AC5D45E078C0C8D`
- `verify_tropical_log_curvature.py`:
  `2056AC6EAF149BD6C8A31EC4E416A3B04245B92CD2B975703F83C41C6357487A`

- `quantitative-four-cycle-gauge-stability.md`:
  `271800BF9AABB4DF325AA78D7DEB363EA4405933ACFDF6554E974950343AC916`
- `verify_four_cycle_gauge_stability.py`:
  `3C65026E22F756E9CAA4F794BF959EDBA389C7BC505813FCE002FA0476592E16`

- `pointer-gauge-multicopy-no-go.md`:
  `C4674044168F3A12E45385228410E814ABC041771C798A5A7203D36E0A22F5D9`
- `verify_pointer_gauge_multicopy.py`:
  `E7A3F9D85F330CC7D70A5721AF071289AFF68EF265D5DC4AA03726B4F0313255`
- `haagerup-operator-space-route-audit.md`:
  `3522E51877872D115CB88774A1B5F681FC9FBEB96CD9A088444446CC8C9CB429`
- `verify_haagerup_operator_space.py`:
  `CBA064C9C38A378DBD256AE0F656722DB9D57CB7F6D821CF6A986CFAB5B58DAE`
- `cycle-holonomy-spectrum-reduction.md`:
  `6E65737418328FA91BA85CAEEA5170EF0872AB7856C92442CA7E17C4B7BF6998`
- `verify_cycle_holonomy_reduction.py`:
  `D6747EDD6DECDE87FBC6A127ECAC5527ABBA910335FFE450D8A70BA54FCA84DE`

- `interval-prime-defect-cumulant-bound.md`:
  `EF0466FA78439FF6E6DDD083F21A1A20F2B1A2939917574944A3D71759A037FD`
- `verify_interval_prime_cumulants.py`:
  `2D3D62FE714CBD8C716863D1A52C8E0BC0EC8B8BD359E88D8B741AB1D9244DAA`
- `parity-twisted-zero-resolvent-law.md`:
  `D2483FD11BF8EE681197F7F95113BA03C9A5C93A2D3832D9C255773B660FB485`
- `verify_parity_character_filter.py`:
  `2C6E0172624E327C8EAA0DCF908BE07D7EFAF7ECD76C59630936605B3F628199`
- `periodized-discrete-hminusone-bridge.md`:
  `113511A9D98EC353A1492CA384FADD2958C220CBE6ABE994367696B244A995B8`
- `verify_periodized_hminusone_bridge.py`:
  `49A76834DE328F8818AAAB7D58089C5E12564E49BE99589101BB6BCD1F66D29B`
- `variational-bdh-to-p2h-audit.md`:
  `CB06CA865DF3B450D13DBEF7A24EABCE504908CE5A3D120220F9B5E5E0C76862`
- `verify_variational_bdh_p2h_barrier.py`:
  `B2101188FAC8BC5E1A74236E86C739271B79519BAF2E332C5E6885065879A1BD`
- `fourth-moment-minor-arcs-to-p2h-audit.md`:
  `2BDB15B5506BE6F5C074B3B4A337868EDB649E1497E6656084F50CE2C0F41776`
- `target-green-kernel-circle-identity.md`:
  `B86E336ED9DC2D22731FD8A843BBEDC68D5E1EBE1EAA381E69F2E96A20F17E56`
- `verify_target_green_kernel.py`:
  `C1BE9680E768BC380DF5AB31003EDB1536580DD0E1FC0FEA812860B7641E46D9`
- `hyperuniform-multiscale-target-interface.md`:
  `63B62362282B6F39C8F6C212CC9D00AD7589D71A135881B6BC394C08B5EE9823`
- `verify_hyperuniform_multiscale.py`:
  `6F2985C1694FC3C0467F7FED0199459ED6E75618E3A05040F5A7BE1737CF1485`
- `random-matrix-coboundary-stress-test.md`:
  `C9D1F39A15DABB4CE9D2F2ED66DD06F3191B305CE16D90823D5D727618D18DEA`
- `verify_random_matrix_coboundary.py`:
  `E5DF7203BDEE186B8676B1EF638E5D526984E3EB0D5199BF014249A72BF0CAA3`
- `reflection-biharmonic-split-bridge.md`:
  `AC78CFC07FDD1AA6155E22F738D613E62DF7035D3C51ADBBCF8032AE9004E9D8`
- `verify_reflection_biharmonic_split.py`:
  `C1BA283DBF621E87DFB74E66F4961F0690CDB28246AB121D00ED5636542B1AA5`
- `sample-covariance-aspect-ratio-barrier.md`:
  `F52DF20C30755F715725D3003C66C11A14F1FFC4FD67D84212799547C9306310`
- `verify_sample_covariance_barrier.py`:
  `ABA4DCA50413EE73F5461FCE8222F7E3E20CEDF69BB2C17293943F51755B1F21`
- `hardy-feature-effective-rank-route.md`:
  `8CD029AAC892D3A8209EBBBE5ABB1E7F65E28EF43954033002467EF3B5EE7958`
- `verify_hardy_effective_rank.py`:
  `B540C3A3D78F82C1799DCAF25C067537A8B1486AB3019BFD8B5B594CD1AF2B02`
- `second-chaos-quadratic-ramp-route.md`:
  `409E27EBA0F7E8DF6CFBB0D075AC82BB07F588CF447CD876934CFAA279483D54`
- `verify_second_chaos_ramp.py`:
  `5E126E5CCCA544E9406F30A61624B73848CD71F4FE88A3DFB8EC4210E28A53C8`
- `function-field-geometric-second-chaos-blueprint.md`:
  `207C9F4D9498F8B5AD36FFB52294BED9150031A7423C9A15D1BE43EA1EB6C3BA`
- `verify_function_field_second_chaos.py`:
  `2C5F1D55591A676FB1210F50DCEBBB1D0FE1E6BCC10B201EB4BA04B5F5FC356E`
- `projected-zero-fourth-moment.md`:
  `1944D48FCE17EBDD614730FA596C632E00CA6A0DD881185EBBB27A029A1ED835`
- `character-fourier-design-vs-cue.md`:
  `DE467E390D81626F20BBB65B928D2C29528FCA2915027544445ABD0905B92D15`
- `verify_character_fourier_design.py`:
  `D9F33C14145E1D5B3DEA12D0A58D7602050A75F99BA0F1D0E73A9E3982FFE75C`
- `fixed-total-square-root-orbit-collapse.md`:
  `71C2300C6B9E281AFE837BE66F474F5DF588480AEB36BD9B788BA790EA049B73`
- `verify_square_root_orbit_collapse.py`:
  `ABF9491E0FFBE63571D2CBCD55F5EA1CC601FA7D755A24AEBE350DA6A8FB65E9`
- `odd-character-covariance-projection-law.md`:
  `D731DCCF1FADDD41B647892277A90852A6C546E744C7010B4BC09837D789FEF1`
- `verify_odd_covariance_projection.py`:
  `5A835396AF950E341124B3D66996EA64DD59DA8AC6F42D2D855E2B666FED5AC7`
- `prime-residue-entropy-to-gram-audit.md`:
  `13C3BEFE25537704909CDDD530CA7D6FF51948BEDD1A308E62944C0132475CDE`
- `verify_prime_residue_entropy.py`:
  `F7DEA322F45952B8F98A66D0330F753CA00DBF99CC1C46431A5DEB5486C5105E`
- `multiscale-cotlar-carleson-audit.md`:
  `72B62CF8F2CAF4B1F758342A2FEF9FF89A7209A7D3DEEF6D76392668FD02BA7D`
- `verify_multiscale_cotlar_carleson.py`:
  `061AEDEB5CED951A2F04460A3620D2D94107DE6006593F2784090B6587391745`
- `prime-hyperuniformity-goldbach-phase-audit.md`:
  `1331FC4604091CBA3A8F617B6DCFA006EFB897AD2FD516EA2255C11414649BB8`
- `verify_prime_hyperuniformity_phase.py`:
  `97F2D709F0259B83690BDAC63A5120DE9E1E76ED0E8038C17F126F24C1880652`
- `automorphic-poincare-orbit-route.md`:
  `D63F9A24B421C2554B678E3F2C9EFC2782A12CAF0C8463A1D5591E0A9D28100A`
- `verify_automorphic_orbit_duality.py`:
  `B17E3E8E5B242F21DF6D350404CAF17444E10B21FA6D80E80ED6D2A16C3EE68C`
- `operator-valued-large-sieve-amplification-audit.md`:
  `F9FBFAEC26C3AA635EEC83603AF89E94319D5AD603F77D224641F87094F101D7`
- `verify_operator_large_sieve_amplification.py`:
  `61DB452D84EBD587DE8594C22044FC4B5AD089C62415455ECD59031B9EDFE223`
- `higher-order-replica-spectrum-audit.md`:
  `3496B6980DF054CE330942697137E6E2AD7007BD78E8058E3805C3032A924D66`
- `verify_higher_order_replica_spectrum.py`:
  `5DA60E939EA5A93D70CCC20F3EBD2973E137AB1542F6DEC6669819F0BCDF0FDB`
- `quantum-functional-scale-fusion-audit.md`:
  `A660C6E391174599244731BC52AFF6D2A4B038CF7AE8B3FAB8A5929A7D83898F`
- `verify_quantum_scale_fusion.py`:
  `ABF43D5D6F72BFE67250299AB416D97BB664D8934CBC67A9BCFC2E1AC3EC5832`
- `projective-injective-multicopy-audit.md`:
  `B8103759938338D9EF8D1FEF9D06E9C8CBCDDF25D94965D6C4A16FB945533145`
- `verify_projective_injective_multicopy.py`:
  `734A405416C7767BB1A1B6A1FDFB05C5B6C178E7E446E246FEAAD64110B7E441`
- `quiver-capacity-operator-norm-audit.md`:
  `E17ACDDFA83CD3328DBF7914551F8DD4B62FA1B6EBEA0AADFB0FCF11D374D599`
- `verify_quiver_capacity_norm_barrier.py`:
  `84DEF138C7E5B5FF7244AB5305F190AD85EBBA408DD3FEDE2D2DB6CC4C183C13`
- `finite-abelian-addition-tensor-audit.md`:
  `6FF37FF49BB32B54F6DED93236E672EE15AFAB4FA15494A5C33ACD51BF257FE6`
- `verify_finite_abelian_addition_tensor.py`:
  `BE725F6C8152F418011EFE5CECF22ABD2D30F43B709CB881ED5202D034561120`
- `centered-branch-lift-no-go.md`:
  `42AD2A98ACEFBCBAA396306A3CD111F6CDB36E9EF7E07911F4EE4F3DBA4BC743`
- `verify_centered_branch_lift.py`:
  `C066930BF09F3E8B4025F38066CC273DBAF005ABE415FA1B8ABAF3A27D08B33D`
- `weighted-addition-injective-obstruction.md`:
  `D1B24E267DE51CCCAD16F6E6B67CDC8746263FDF640329575C672931BE46FE06`
- `verify_weighted_addition_injective.py`:
  `1073FF875A6D49931D4BB2178136937C7BE9D15BE720CA3467D1C5840D5A6360`
- `tripartite-replica-chirality-threshold.md`:
  `D2A1EFFB4653957EF031B4E29952A0481442100E621845D6BF18C2554241AB30`
- `verify_tripartite_replica_chirality.py`:
  `09637C58002DB441E1E6F65253942BE8D02367452E7B82459CDA36CF20546C98`
- `goldbach-hankel-multicopy-finite-section.md`:
  `BA15EEADFE22E781DBC9BCA912F9D084868E42B6FE0373A0E3CB6837A75CB105`
- `verify_hankel_multicopy_diagnostics.py`:
  `C06D3CDC99492847BC29E39DB2380BAA3536C93B444020B17971665DE0424183`
- `exterior-fermionic-spectrum-audit.md`:
  `1FB9C6E4744D7541099C301D6A02E8F2A83D1E815C1261AB91DC90405A57D275`
- `verify_exterior_fermionic_spectrum.py`:
  `515E7DF2BAC1CE939B7791AEBE6AA04EE025E121C86C1331C661A7D8727A6FE6`
- `volterra-exterior-low-rank-rigidity.md`:
  `44C8D09E29318114A315C92FC54B98D1BB335986341238E9F1474424AD9342CB`
- `verify_volterra_exterior_rigidity.py`:
  `9E3CC33B95962831553437BA911EE89B345B6F49726042C2DD535DF8E03070F1`
- `explore_volterra_rankone_stability.py`:
  `25E4C606832245AFB176A2D7F224B2436001CB56630A30332A89DCA83C39F78C`
- `explore_volterra_increment_energy.py`:
  `4AA8E3EF0368956DACDE0EEE08DF501ADACD1B648DDF037CDA5676E180B9255A`
- `low-additive-mode-character-lift.md`:
  `4C40AD2460685E1AB9E6DBFA703E7538297195FABB3F26F9880C03F89D6343D7`
- `verify_low_additive_character_lift.py`:
  `EF4C53C29C1E9E5322B4852A221501474CCDD0712B5D98B569375B8B656336D6`
- `openai-euclidean-probe-covariance-audit.md`:
  `3B12747519655ED8829FBB7DA41872298CE7995C6BD82B6D9EBF570CA3CA9452`
- `verify_euclidean_probe_covariance_barrier.py`:
  `1D3C950F893E177FFA22316A80C76278AEE3FD3464028492530B914DE46340C8`
- `dirichlet-grh-zero-mode-correlation-audit.md`:
  `532262440E7B3735E5EECFEE01E725E15712429645960BB6EC0DB5338A8D9B70`
- `reflected-dirichlet-zero-pair-route.md`:
  `B7CE4EABAD50D0B03F2CBD961304D7B39E227E0F3000C06B2DED68040D75B4A6`
- `verify_reflected_zero_pair_route.py`:
  `C5574C9C4AABD8D381A7D924D79D1C6EF1CD297D52E488CCA2225FF05F0D53AF`
- `pair-correlation-polarization-gap.md`:
  `4A4659BAD11EAC4FE3D9805291625C03059335B07BE05276257734318BCA77FD`
- `verify_pair_correlation_polarization_gap.py`:
  `5A82234ACB096814DCA4FD01CAC912603AA72CA53883821D783954AB8A860163`
- `gauss-root-number-pair-correlation.md`:
  `598CBD92A50748644C8E9F30C9F9B1E37A7D0E06870F078F6B7367D1EC3FBEE4`
- `verify_gauss_root_number_connector.py`:
  `8160AD88D63D4E18F86E12E306878D755AEFBADABDB553ABFD1749C9B84274F1`
- `even-cosine-character-correction.md`:
  `25E649FCC10A8434D5BB5D3872E8C3A2B2CF169F647C2986EEF0D02CD6ACDCB2`
- `root-twisted-klm-prime-side-transfer.md`:
  `4E47DF3F8745DF29BC8147952FB75B00C7EE2E00B9D549FAA09E0B874489D14C`
- `explore_root_twisted_prime_energy.py`:
  `DF1932F664A96DAB6A0FC4BCE7FA6429C5BF30C21CC2B127DEAF45459EF4947D`
- `parity-cross-residue-klm-zero-mode.md`:
  `66ADAC2E2F2E0A90C0A78677350E8D133A0D950322DBA4D783ECB0424252B7B1`
- `verify_parity_cross_residue_klm.py`:
  `DAF87D8516596F9BB3282140FFB00DCEA2EF3C10E923AA6042226FCCE2088FF1`
- `equivariant-heat-kernel-parity-route.md`:
  `665EBE1A97FEA90A277B53D7FB2E02DED2B6A130B274FCF9ABF3F4A5FC424407`
- `verify_equivariant_heat_parity.py`:
  `AE373899E55C8F2F6DCD79090864552882AFA49ED09F9A82226F406DCF948951`
- `composite-conductor-gauss-layer-decomposition.md`:
  `6B584FF4D2572B11087FB03C34823742D29DF1D5F5A0EE67B811515845B43C3D`
- `verify_composite_gauss_layers.py`:
  `4DBF0B6018080702D90B9C90522792A8B46D99244EC574858C134B2AD062A878`
- `composite-gauss-weighted-klm-transfer.md`:
  `4B1CF795FF3008EE0841F2C89702A04F6B1D41FCBBC783D7E9AAC08F30BA7D19`
- `klm-imprimitive-r4-correction.md`:
  `265DB162B0BAF5AA7EAA36D82FADEFD59C461D20A6E47AADBE424D969EFDD8C0`
- `short-height-klm-localization-audit.md`:
  `91A50C3B3BF4AF40E4EDB3E2FD03C97AD492D54D9A6A6C20BD878474DC77D5DD`
- `dirichlet-local-embedding-tensor-price-audit.md`:
  `529469EEF7226421AAF014FB024A6F70ACEBC1360E7F729A998985B8385C0E89`
- `verify_dirichlet_local_embedding_price.py`:
  `27D04195A6FC4B6CCF03B43172B1DA902DBBAF083C7A792432B646EBDA8D3BC2`
- `shifted-selberg-euclidean-presieve-route.md`:
  `50C919B90B9973F1AA88190CD4AE5D0B7B1FA160FAE0186AA3BA9CCDB7047243`
- `verify_shifted_selberg_euclidean.py`:
  `B8089F433D442960072E01FD2895EDBC4C03ACFD65115A11E2794BD7A4FA6F50`
- `priority-shifted-selberg-euclidean-closure.md`:
  `EAAE7132A2E0ED8DB77DCE9D7E925E0AA0D009C442079C67B2FCC80A2F17BB06`
- `verify_priority_shifted_selberg_closure.py`:
  `6E877063E3925E3988E74B74F0AC0619234AAF1150877AD4C25E6CADD2A5A35C`
- `bohr-coefficient-centering-no-go.md`:
  `DA4850925069F13FA936D891262D4209E2063B585A1DDA369E561AFCE948617B`
- `verify_bohr_coefficient_centering_no_go.py`:
  `E0280E37EB1A69372303EF298ED2EE571DD97B7F117BCD050284DE47CF0B0701`
- `contractive-auxiliary-recovery-rigidity.md`:
  `768F227804E54E81223A106ADECE14482FE0B54A4E038E9D40049049D2AA1197`
- `verify_contractive_auxiliary_recovery_rigidity.py`:
  `30A7567003B6509AFFEF0B5A6D246AA0F6C53E6A56A122AA4B08F9009ED3138D`
- `traffic-u-statistic-fixed-reflection-audit.md`:
  `EB522D6229F80DBD7D2CD84D2E3F3550E87B4DD26845C06DF574C34C99FE5055`
- `verify_traffic_u_statistic_reflection.py`:
  `22D66DB8EB66E464AC76832B5E42C329DF72A788FE58A65FA54D0C8BBDE85753`
- `odd-character-twist-pairing-barrier.md`:
  `D1E0A047769D96E10CE73FE85B413A0E89EF53F457EB1614D7C2AB46315CF137`
- `verify_odd_character_twist_pairing.py`:
  `F93BF0D0BCCC4063431ED534F808C6C76A837145BC02030DF1C30EFF93F285AB`
- `slow-s-maier-principal-optimization.md`:
  `49882F29D3D31D115042839CE1FAAEC9704B5D4BD4E7D0B693CDDE6A24D3EE0A`
- `verify_slow_s_maier_optimization.py`:
  `4CAE3462EEF1277436B9B15DD8D2F28600C82A45D08E09F86CC1A3498A762CE9`
- `cross-scale-kolmogorov-width-barrier.md`:
  `3FF7B2F1F8A522F3EAE1791E1B033B28FA1AB56E02B5CB7C5383E8AD7A304BBA`
- `verify_cross_scale_kolmogorov_width.py`:
  `6A92B868DAC2B04019B78855447D449A42774E6D19A03D284F76C4D31B27EF26`
- `fixed-reflection-gowers-rigidity.md`:
  `63E271F05F301F13E2A209A3AF2824E85C4F6449652B4A6DC8B4E2214E6E9F51`
- `verify_fixed_reflection_gowers.py`:
  `7664B9A791D6A8E48204ED7FB6A4942DC2E41777477CAF409FD600D1D1BDC3FC`
- `sobolev-sampling-goldbach-interface.md`:
  `0A857AE53208E2FC744ED5A24E998A4FFC30A2801CE18A5880083DE5AB95F0AA`
- `verify_sobolev_sampling_interface.py`:
  `8C78B579E07E4CE532F087B46F65AFAC7E266CE3304E0D824323A12379E7330B`
