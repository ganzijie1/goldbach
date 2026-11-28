# Current 2026 Literature Audit

## Scope

This note checks recent claims against the exact fixed-total estimate forced by
the critical Goldbach-Hankel compression.  The required arithmetic scale is,
for an explicit nontrivial family of macroscopic weights `w`,

`sum_n Lambda(n)Lambda(N-n) w(n/N)
 = S(N) N int_0^1 w(u)du
   + O(sqrt(S(N)N) (log N)^(3/2))`

for every sufficiently large even `N`.  An averaged theorem, an upper bound,
or information about a generating function does not imply this statement.

## 1. Withdrawn elementary-proof claim

K. Qazaqzeh and A. Rawashdeh, *An Elementary Proof of the Binary Goldbach
Conjecture*, arXiv:2611.09007, was withdrawn on 21 November 2026.  The current
arXiv record says that flaws were identified.

The v1 argument also fails independently of the withdrawal notice:

- its displayed main estimate is only an upper bound
  `G(2n)=O(n/log^2 n)`, which is compatible with `G(2n)=0`;
- the induction uses the Goldbach count at the new input while attempting to
  prove positivity at that input;
- a strict exponent inequality is inferred from a Big-O estimate;
- nested Big-O classes are treated as mutually exclusive;
- the final positivity assertion has no proved lower bound behind it.

It supplies neither Goldbach nor the spectral estimate.

## 2. Spectral large sieve beyond one half

J. D. Lichtman, with an appendix by S. Drappeau, arXiv:2309.08522, proves a
triply well-factorable level of distribution `66/107` for primes and applies
it to the linear sieve.  Its Goldbach theorem is

`G(a) <= (3.3907+o(1)) Pi_a(a)`.

This is an upper bound.  The spectral input is a Kuznetsov/automorphic large
sieve controlling weighted averages of progression errors.  The parity
problem remains: the linear sieve cannot convert this distribution theorem
into a positive lower bound for the two-prime count.  In particular, the
theorem is compatible with `G(a)=0` at an individual `a`, so it cannot imply
any adjacent-interval test for the Goldbach-Hankel commutator.

The phrase "Goldbach beyond the square-root barrier" refers to the level of
distribution used in this improved upper bound, not to a proof of Goldbach or
to square-root cancellation in the fixed-total Goldbach error.

## 3. Natural boundary of the Goldbach series

L. P. Slothouber, *The Egami-Matsumoto conjecture: a natural boundary of the
Goldbach generating series*, Hexagon 2611.00834v2, claims under RH that

`Phi_2(s)=sum_(m,n>=1) Lambda(m)Lambda(n)(m+n)^(-s)`

has natural boundary `Re(s)=1`.  The implication is formalized relative to
explicitly assumed classical zeta/Gamma theorems; the public provenance also
states that no human mathematician has checked the proof line by line.

Even accepting the theorem, it does not give pointwise positivity.  Writing

`Phi_2(s)=sum_(N>=2) R(N) N^(-s)`,  
`R(N)=sum_(n<N) Lambda(n)Lambda(N-n)`,

changing or deleting any finite set of coefficients adds a Dirichlet
polynomial, hence does not change a natural boundary.  More generally, a
natural boundary is a global obstruction to analytic continuation and does
not provide a lower bound for each coefficient.  It therefore cannot rule
out isolated or sparse Goldbach exceptions and does not control the required
operator norm.

## 4. Goldbach numbers in short intervals

A. Vynohradov, *Goldbach Numbers in Intervals of Length `2 log^2 x` under RH*,
Hexagon 2611.00885v1, claims that under RH each sufficiently large interval
`(x,x+2 log^2 x]` contains an even integer having a Goldbach representation.
This is a covering statement about the set of represented even integers.  A
representation of `N+h` does not transport to `N`: subtracting `h` from one
prime does not preserve primality.  Thus the theorem, even if fully correct,
does not yield the pointwise fixed-total estimate or the spectral hypothesis.

## 5. Hardy--Littlewood--Chowla on shifted primes

G. Lu, Z. Wang, and J. Wu, *On the Hardy--Littlewood--Chowla conjecture*,
arXiv:2610.20242v2, prove

`sum_(p<=x) mu(p+2)=o(pi(x))`.

This is a genuine parity-breaking theorem.  Its Vaughan decomposition, Type
II determinant square, auxiliary-prime operators, and major-arc energy bounds
are relevant templates for a high-trace attack.  It does not prove the
projected spectral estimate:

- the paper deliberately fixes the shift `2`; its constants and threshold
  may depend on fixed affine data and it states no uniformity for a reflected
  intercept of size `N`;
- the arithmetic weight is `Lambda(n)mu(n+2)`, not
  `Lambda(n)Lambda(N-n)`;
- the squarefree-density corollary still includes squarefree composites, so
  sign equidistribution does not isolate a second prime;
- the conclusion is qualitative `o(x)`, whereas `(PSC_N)` needs an explicit
  square-root error uniformly over an `N`-dependent Sobolev unit ball.

The method may inform a centered trace proof, but the published theorem is
not a substitute for one.

## 6. Fixed-modulus fourth moments

P. Gao, X. Wu, and L. Zhao, *The mollified fourth moment of Dirichlet
L-functions*, arXiv:2509.24690, prove fixed-general-modulus shifted fourth
moment asymptotics with a normalized error `q^(-1/20+epsilon)` and allow
mollifiers only up to `q^(1/22-epsilon)` in their asymptotic theorem.

The projected zero target is instead the Hilbert--Schmidt error of an entire
two-variable covariance kernel.  Its squared target is
`S(N)(log N)^3/N`, and the projection reaches the boundary length `N`.
Neither differentiating the shifts nor changing parity upgrades
`N^(-1/20)` to `N^(-1)` or extends the mollifier through the full projection.
The exact comparison is in `fixed-modulus-fourth-moment-audit.md`.

## 6a. Gauss-phase Ratios covariance

The fixed-modulus fourth-moment result does not contain the single
root-number phase exposed by the one-swap Ratios diagonalization. Expanding
that phase as a Gauss sum requires all multiplicative twists `x mod q` at
once. Summing the published pointwise twist error gives exponent
`-1/2+1+3/10-1/20=3/4`, so it loses rather than saves. The asymptotic large
sieve has the separate defect that it averages the conductor. The complete
range comparison and the resulting open root-number mollified covariance
`(RMRC)` are in `gauss-phase-moment-range-audit.md`.

The complete Gauss sequence has perfect character-shift autocorrelation and
flat dual magnitude. This gives the exact phase-sensitive target `(GAF-R)`,
but tensor powers retain normalized radius one and aligned vectors saturate
the norm. See `gauss-perfect-autocorrelation-route.md`.

The October 2026 revision of Fouvry--Kowalski--Michel--Sawin's general
bilinear trace-function theorem reaches `MN>=q^(3/4+delta)` for
non-solvable geometric monodromy. The Gauss-derivative kernel here is
`psi(x/(1-x))`, a rank-one Kummer trace function with cyclic solvable
monodromy, so it is outside the theorem's hypotheses. Its exact replacement
is a reciprocal-difference energy, and Wiener--Khinchin reduces the full
character mean square to the additive power-spectrum variance `(APSF-R)`;
see `jacobi-kernel-additive-energy-audit.md` and
`jacobi-wiener-khinchin-factorization.md`.

## 7. Large-modulus residue moments and variational BDH

Sun-Kai Leung, *Moments of primes in progressions to a large modulus*, Forum
Mathematics 38 (2026), 555--574, assumes a uniform `q`-variant prime
`k`-tuple conjecture and computes scalar moments over residue classes. Its
range

`X^(1-2delta/(K+3))<=phi(q)<=X/log X`

does not cover the Li--Liu high blocks: with `q=N`, `X=N^j`, `K=2`, and the
largest allowed `delta<1/2`, it forces `j<5/4+o(1)`. It is also a one-time
scalar statistic and does not include the reflected fixed-total channel.
The exact Toeplitz--Hankel comparison is in
`periodized-toeplitz-hankel-covariance.md`.

Allison and Mark Lewko's variational Barban--Davenport--Halberstam theorem
controls a family of cutoff points, which is closer to the Hardy cumulative
process than ordinary BDH. It still averages over moduli. It therefore permits
an infinite sparse set of exceptional even `N` and supplies neither the
fixed-total Hankel channel nor the centered fourth moment `(FFM)`.

## 8. Reflected Type-II energy at `N-p`

Wren Aquila, *Conditional results at N-p: higher divisor sums, band-prime
cofactors, and a conditional reduction* (Hexagon 2611.00959v1), defines a
reflected square

`Q_Y^sgn=(product_i V_i^N)^(-2)sum_(h!=0)|S_Y(h)|^2`

for the equation `N-mn=ah`. Its Hypothesis RE gives arbitrary power-log
saving for this square after one coefficient is a rough Mobius phase. This
would supply a scalar Type-II connector of exactly the parity-sensitive kind
missing from the asymptotic-sieve route.

RE is explicitly unproved. Moreover, it is a one-target scalar statement in
a near-target range. Fubini does amplify it without loss to classical
conditioned Hardy states and diagonal weighted sums of targets. It does not
control nonseparable shared-label cycles, the joint Toeplitz--Hankel model
subtraction, or off-diagonal pairs of period targets `qN,q'N`. The exact
conditional consequence and the missing periodized amplification are audited in
`reflected-re-to-spectral-audit.md`.

The same preprint's Theorem D still assumes a second unproved near-level
distribution statement `(I'_a)` before deriving the scalar Goldbach
asymptotic. The priority--Mobius collapse in the present package explains
this split structurally: marked successful states collapse to zero or one
prime label, while the zero-label failure/mixed state retains the unmarked
rough Goldbach channel. RE addresses the former Type-II parity term;
`(I'_a)` is the scalar near-level input for the latter. Neither is proved,
and their scalar combination still does not prove the periodized operator
bound required for slow S.

Primary source:
https://hexagonmath.org/pdf/2611.00959v1

## 9. Status

No audited 2026 source supplies a signed, every-`N`, square-root-scale
two-prime covariance estimate.  The newest credible inputs sharpen global
analytic structure, short-interval coverage, or sieve upper bounds, but none
fills the fixed-total lower-bound/cancellation step.

### Rejected claimed proof

Qazaqzeh--Rawashdeh, arXiv:2611.09007, claims an elementary proof of binary
Goldbach. Its key Lemma 2.4 subtracts relative prime-counting asymptotics
after their leading terms cancel, without an error estimate. The subsequent
induction treats a global asymptotic class as a pointwise inductive property
and excludes the uncontrolled `O(n/log n)` case by the desired conclusion.
Moreover, the stated standard upper bound `G(2n)=O(n/log^2 n)` would not
imply `G(2n)>0`. The source is rejected in
`claimed-elementary-goldbach-audit.md` and contributes no input here.

### Additive fourth moment

Li--Liu, arXiv:2610.26756, prove under `Q_Theta` a minor-arc fourth moment
`<<X^(5/2)(log X)^100`. Additive Parseval turns it into a square sum over all
Goldbach or prime-difference targets and yields a square-root exceptional
set. For one prescribed target the resulting bound is only
`X^(5/4)(log X)^50`, larger than the main term. It therefore does not imply
the every-`N` fixed-modulus `(FFM)` target. The exact variable and scaling
comparison is in `additive-fourth-moment-to-ffm-audit.md`.

Projecting that coefficient square sum onto targets divisible by `N` does
not repair the loss. Root-of-unity averaging is an orthogonal projection of
norm one and is sharp even for exact squares of exponential sums. On
`X=N^j`, the most favorable scalar-diagonal Hardy estimate remains
`e^(-2j)X^(1/4)(log X)^50`. Even granting an additional random-density
factor `1/N` gives `N^(j/4-1/2)` and fails for `j>2`. The exact calculation
and finite Fourier verifier are in `sparse-target-projection-barrier.md` and
`verify_sparse_target_projection.py`.

### Zero large-sieve and nonsharing results

The Chandee--Lee--Liu--Radziwill asymptotic-large-sieve pair correlation
averages primitive conductor families; it is not an every-fixed-`N` theorem.
Banks--Loftus, arXiv:2607.22930, prove qualitative nonsharing of zeros from a
twisted first discrete moment. Nonsharing gives neither a centered second
moment nor a largest-eigenvalue bound. Hybrid large sieves and fixed heat
form factors likewise control an uncentered frame or one scalar test. The
matrix-valued centering and high-frequency remainder required for slow S are
spelled out in `zero-large-sieve-centering-audit.md`.

### Moving-line Ratios and Hardy amplification

The full Gou--Wang--Xu source, arXiv:2611.18825, was rechecked at equations
(3.14)--(3.24) and Appendix A. Dilating a fixed product weight from scale `N`
to `X=N^j` changes the relative power error to
`N^(-omega+2eta j+epsilon)`. Their Dirichlet Ratios hypothesis is uniform for
each fixed positive `eta`, with uncontrolled dependence on `eta`; Appendix A
explicitly says the character/Goldbach argument continues to require a
positive power saving. It therefore does not justify taking
`eta=c/log N` in the full finite window.

The package now proves that normalized Hardy coefficients are exact Volterra
resolvents in `log n`, giving uniform Mellin `L1` control. This removes the
low-frequency geometric dimension loss once a parity-projected Ratios error
has polynomial height growth. It does not remove the source's
opposite-height exponential factor when `chi(-1)` is recovered from the
untwisted average. The remaining Ratios input is precisely the moving-line
odd/parity estimate `(MLRC_D)` plus a centered high-frequency bound; see
`hardy-mellin-volterra-isometry.md` and
`ratios-mellin-scale-dilation.md`.

### Shifted Selberg correlations and Euclidean presieving

Xiao--Li, arXiv:2609.24248v2 and 2609.24255v2, prove a uniform correlation
formula for quadratic Selberg divisor sums when the cutoff profile is
translated by `s,u in [0,1/2]`. Polarization turns their formula into the
exact Euclidean estimate

`||U_0-U_t||_2^2 <<(t+1/log Y)Y/log Y`.

Their Part II combines the prime-extraction identity
`Lambda_(0,R)(pm)=Lambda_(0,R)(m)-Lambda_(t_p,R)(m)` with this estimate and
proves that the total Selberg mass having a prime factor below `X^epsilon`
is `O((epsilon+loglog X/log X)X/log X)`. A moving choice
`epsilon=(log X)^(-1/3)` therefore discards `o(1)` normalized mass and leaves
a factor at least `exp((log X)^(2/3))`, large enough for the existing
Kloosterman/tensor connector savings to pay the complementary pattern
entropy.

The applicability limit is exact. The theorem has one divisor-sum variable
and a fixed smooth scalar weight. It does not allow insertion of the
opposite prime endpoint `N-pm`, a Hardy operator coefficient, or the
Goldbach model subtraction. The missing reflected operator-valued extension
is `(RSW)` in `shifted-selberg-euclidean-presieve-route.md`. This is a
promising synthesis theorem, not an already proved binary-prime estimate.

### October Gowers uniformity and Kloosterman advances

Matomaki--Pandey--Pliego--Teravainen--Wang, arXiv:2610.09567, prove
`U^s` uniformity of `Lambda-Lambda^sharp` in every interval of length
`X^(3/5+epsilon)`. Their local-to-global theorem assumes pairwise
independence of the linear parts. The Goldbach forms `x,N-x` fail this
assumption. The gap is intrinsic to ordinary Gowers data: shifted quadratic
characters over `F_p`, `p=1 mod 4`, have every fixed `U^s->0` but a selected
reflection convolution tending to one. The exact proof and finite checks
are in `fixed-reflection-gowers-rigidity.md` and
`verify_fixed_reflection_gowers.py`.

Dong--Robles--Zeindler, arXiv:2601.00292, and Blomer--Pascadi,
arXiv:2607.24311, improve bilinear Kloosterman bounds. They can strengthen
the package's arbitrary-coefficient Popoviciu connector after a modular
inverse phase is exposed. They do not address the zero-label failure state,
which has no divisor coefficient or Kloosterman phase. These advances are
therefore real inputs to nondegenerate branches, not proofs of the remaining
binary covariance theorem.

### Cubic toroidal moments and non-solvable completion

Fouvry--Kowalski--Michel--Sawin, arXiv:2511.09459v4, together with the
companion cubic toroidal moment result recorded there, gives a
phase-sensitive multi-variable model whose completed trace sheaf has
non-solvable geometric monodromy outside classified exceptions.  This is a
serious template for the Ratios one-swap phase, but not a theorem about it:
the published moment has three numerator values and no two long Mobius
reciprocals or singled-out root-number multiplier.  Collapsing first to
`psi(mn/(m-n))` loses the required hypothesis because that kernel is a
rank-one cyclic Kummer sheaf. The exact comparison and the subsequently
corrected broken-toric target `(BNSCR-R)` are in
`cubic-toroidal-ratios-audit.md`.

### Mobius-twisted inverse trace functions

Fouvry--Kowalski--Michel, arXiv:1211.6043, Theorem 1.7 applies directly at
prime conductor to the non-exceptional inverse phase
`K_a(l)=e(a bar(l)/q)`, `a!=0`, and gives a relative power saving with every
exponent below `1/24`.  Korolev--Shparlinski, arXiv:1804.01337, extends the
nontrivial range down to `q^(1/2+epsilon)` at the cost of retaining only
`(loglog q)/(log q)`.  The prime power saving would pay the two-line Mellin
charge if the outer Ratios variables were already assembled without a
polynomial loss.  They are not: scalar absolute summation gives
`q^(1+delta-theta)` for `delta>2`, while the target is `q^(1-omega)`.

Banks--Shparlinski, arXiv:2506.08787, proves strong multiple-Mobius bounds
for additive ternary equations and obtains a `7/8+o(1)` exponent under GRH
for a linear third phase.  Its weight is `mu(n1 n2 n3)`, and the paper
explicitly leaves binary analogues out of reach; it does not cover the
two independent Mobius factors, modular inverse phase or primitive
projector here.  The exact source conditions and the remaining
double-Mobius composite target `(DMTC-R)` are recorded in
`mobius-trace-completion-range-audit.md`.

Ye's all-modulus theorem, arXiv:1406.7326, becomes useful here only after
keeping its progression formulation.  On `Re(t)=1/2+eta`, partial summation
turns its square-root-in-length bound into `L^(-eta+o(1))` for each unit
residue class.  Exact residue-space `l2` summation of the inverse phases
then closes all blocks `L=q^lambda` with `lambda>2+1/(2eta)` after the
Ratios Mellin cost.  This does not imply an individual character twist by
Fourier inversion.  Separately, Gao--Zhao Lemma 2.6 supplies the inverse-`L`
bound needed for a `q^epsilon X^(1/2+epsilon)` smooth dyadic twist on
fixed-polynomial ranges.  Neither statement closes the shorter dyadic
window.  The progression normalization is in
`grh-progression-ultralong-reciprocal-tail.md`.

An exact completion audit further limits the toroidal analogy. The raw
four-variable phase `e_q(c m n r/l)` is Fourier self-dual on the dense
frequency torus: `Khat=q^2e_q(h1h2h3/(c h4))+q+1`. Therefore ordinary
completion preserves a solvable rank-one toric phase and does not meet the
non-solvable monodromy assumptions in Fouvry--Kowalski--Michel--Sawin. A
usable toroidal import must first produce a second independent Laurent
monomial or non-product incidence relation. This corrected target
`(BNSCR-R)` and the exact finite-field calculation are in
`toric-four-variable-fourier-duality.md`.

That local phase search has now succeeded after one additional
multiplicative split.  Replacing `r` by `uv` turns `mnr/l` into `mnuv/l`,
and its full dense-torus Fourier transform is
`q^2 Kl_q(h3,h4h1h2/(ch5))-q-1`.  This is the classical rank-two
Kloosterman family, whose geometric monodromy is `SL_2` by Katz.  The
calculation supplies a concrete non-solvable kernel compatible with a
bilinear Mobius decomposition.  It does not supply the global estimate:
the exact complete Gram matrix is `q^2I-(q+1)J`, so arbitrary full-support
frequency coefficients still attain the flat scale.  The refined target
`(BNSCR-R5)` is to preserve the needed interval/coefficient structure and
sum all boundary and conductor layers after exact one-swap subtraction.
See `five-variable-kloosterman-activation.md`.

The formal factor split can be replaced by the coefficientwise `K=2`
Heath--Brown identity.  On a dyadic block it expands `mu(r)` as a triple
convolution with two Mobius factors bounded by `sqrt(2R)`, with no
rough-number remainder.  The resulting six-variable completion is a
rank-three hyper-Kloosterman trace with geometric monodromy `SL_3`.  This
matches the qualitative hypotheses of the 2025 Fouvry--Kowalski--Michel--
Sawin bilinear theorem.  It does not yet match a uniform quantitative
placement: the dyadic convolution includes extreme Type-I pieces, and full
completion produces full-support Fourier vectors.  Exact Mellin
diagonalization gives eigenvalues of modulus `sqrt(q)` on every
nonprincipal character, showing that generic full-interval use reaches
only the natural complete scale.  The remaining allocation theorem is
`(HBK-R)` in `heath-brown-hyperkloosterman-activation.md`.

An exponent-polytope comparison makes the remaining mismatch precise.
On the three-factor Heath--Brown simplex, FKMS Type III covers the side
regions where one factor has exponent in `(0,rho-1/2)` and the other two
have product length above `q^(1/2)`.  For `3/5<=rho<3/4`, the central region
`alpha,beta,gamma>=rho-1/2` survives; at `rho=3/5` it contains the balanced
triple `(1/5,1/5,1/5)`.  FKMS Type II also needs total product exponent
above `3/4`, so it does not fill this core.  These statements assume that
the `Kl_3` trace can be exposed while preserving the original intervals;
that partial-completion step is itself still open.  The precise residual
target is `(HBK-CORE)` in `heath-brown-typeiii-range-polytope.md`.

The simplest way to preserve those intervals does not work.  Exact partial
completion of `(m,n,l)` in the split phase gives the product incidence
`q^2 1_(cabdh6=h1h2)-q-1`, and the Heath--Brown coefficient sum on that
incidence reconstructs the original `-mu(r)`.  Thus no `Kl_3` trace family
remains for the published trilinear theorem.  The missing geometric bridge
must include a shift/amplification before completion, denoted
`(SHIFT-HBK)`, or use a new full-frequency coefficient-sensitive estimate.
See `partial-completion-incidence-collapse.md`.

### Five-variable Type I bridge and the remaining deficit

Completing `(m,n,a,b,l)` while retaining the unweighted Heath--Brown factor
`d` gives a classical `Kl_2(s/d)` trace without the incidence collapse.
FKMS Theorem 1.3(1) applies, and exact additive/multiplicative Parseval
cancels all five completion powers.  Gao--Zhao's uniform GRH discussion and
inverse-`L` lemma justify the short twisted Mobius bounds for `a,b,l`.  At
the balanced `D=q^(1/5)` point the exact displayed exponent with `ell=6`
is `0.5875`.

The primitive Gauss kernel contributes `phi(q)/sqrt(q)`, so the Ratios
exponent is still about `1.0867` before Mellin cost.  Blomer--Pascadi,
arXiv:2607.24311, saves `q^(-1/32)` in the square-root critical bilinear
Kloosterman range and is nontrivial for equal interval lengths between
`q^(13/28+epsilon)` and `q^(7/12-epsilon)`.  This neither reaches the
required `7/80` saving nor applies to the full-support additive Fourier
vectors produced by Mobius coefficients.  Their special-sequence large
sieve results require Fourier concentration of a different form.  No cited
2026 theorem closes the balanced block.

The OpenAI Euclidean tensor paper cannot change this comparison.  Local
additive Fourier transform is an invertible, normalized-unitary map on each
tensor leg, so ordinary Strassen prices and contractive cut spectra are
identical before and after hyper-Kloosterman completion.  The exact
obstruction is in `fourier-orbit-strassen-hyperkloosterman-audit.md`.

For arbitrary conductor, primitive Gauss orthogonality decomposes exactly
over squarefree unitary divisors.  This supplies a CRT descent interface but
retains the dominant `phi(q)/sqrt(q)` layer.  See
`primitive-gauss-unitary-divisor-decomposition.md`.

### Single-functional-equation absorption

The direct root-number formulation is not the minimal global theorem.
For a primitive character of parity `e`,

`tau(bar(chi))/sqrt(q)=i^e overline(epsilon(chi))`.

Applying one numerator functional equation therefore turns the complete
Gauss-weighted one-swap ratio into a parity-separated ordinary `2/2`
ratio.  Combining this with the exact two-ratios parity inversion expresses
the target through the two unweighted placements
`R_q(b,1-a;s,t)` and `R_q(a,1-b;s,t)`.  The determinant vanishes when the
two placements coalesce, but a `1/log q` contour displacement costs only a
logarithm locally.  This is an exact algebraic reduction, verified on
actual primitive characters, not a published asymptotic theorem.

The literature verdict is correspondingly sharper: no new root-number
moment is logically necessary after full `L`-functions are restored, but
no cited result proves the required fixed-conductor, parity-resolving `2/2`
Ratios remainder.  The reduction cannot be inserted termwise into the
truncated Heath--Brown polynomials, whose local `q^(-7/80)` deficit remains.

### Linked ratio coefficients

The full ordinary ratio has more local cancellation than four separately
truncated polynomials suggest.  On one character side,

`L(a,chi)/L(s,chi)=sum_n n^(-a)prod_(p|n)(1-p^(a-s))chi(n)`.

For the Gou--Wang--Xu shift geometry, the coefficient square energy through
`X` is `O((log(2X))^4)`.  At prime conductor, linked lengths below `q` give
only the exact diagonal and the principal-character rank-one subtraction;
nonzero congruence shifts first appear as `u-v=hq` after a length crosses
the conductor.  This exact compression suggests importing fixed-modulus
fourth-moment dispersion machinery only after numerator and reciprocal
coefficients have been linked.

No audited spectral large-sieve theorem controls all resulting wraparound
layers with the two exact Ratios main terms removed.  Thus the new
coefficient organization narrows the missing theorem but does not change
the literature verdict.

### Marked-prime replicas and product wraparound

Marking one prime factor in a linked ratio coefficient exposes a
multiplicative convolution kernel on `F_q^*`.  The GRH explicit formula
bounds its nonprincipal eigenvalues polylogarithmically, producing a
`P^(-1/2)` relative gain against the coefficient-blind convolution norm.
Before any prime product reaches `q`, character orthogonality and unique
factorization give exact replica pairing bounds and exact factorization for
disjoint interval legs.  These facts provide the first arithmetic connector
that OpenAI tagged routing and Strassen tensor powers can propagate rather
than merely price.

Szabo, arXiv:2303.14561, proves sharp GRH upper bounds for shifted
Dirichlet-`L` moments and character sums.  This can control positive
numerator/cofactor moments in a Holder step, but it does not include two
inverse `L`-factors or the signed diagonal-plus-swapped Ratios subtraction.
Matomaki--Teravainen, arXiv:2301.07679, prove a multiplicative dense-model
theorem and strong representation results for products of primes modulo
`q`; those conclusions concern coverage/density, not the weighted connected
energy of the linked Ratios coefficients.

Accordingly, the first unproved tensor is the product-wraparound stratum
`prod p_i-prod r_i=hq`, `h!=0`, coupled to the centered linked cofactor.
Neither cited theorem supplies its fixed-modulus power or logarithmic
saving in the required signed normalization.

### ACZ control of the bare first wraparound

The classical prime-modulus theorem of Ayyad--Cochrane--Zheng gives, for
four intervals, a uniform main term plus
`O((H_1H_2H_3H_4)^(1/2)log^2 q)` for
`x_1x_2=x_3x_4 mod q`.  For two repeated intervals this is exactly the
fourth character moment that appears when two marked-prime replicas first
cross the conductor.  Ambient-interval domination is valid for arbitrary
complex linked prime weights and gives

`E_chi |A(chi)B(chi)|^2<<PR/q+log^2 q`.

This closes the coefficient-blind incidence estimate for the first
product-wraparound layer.  It does not contradict the preceding literature
verdict: the Li--Liu application needs a signed, coefficient-sensitive
version after the principal mode, diagonal Ratios term and swapped Ratios
term have been removed, with an inverse-`L` cofactor inserted.  Neither ACZ
nor the higher unweighted character-moment estimates provide that coupled
statement.  The narrowed frontier is recorded in
`acz-product-wraparound-tensor-bound.md`.

### Higher-replica generic failure and prime repair

The higher-moment result of Cochrane--Zheng does not extend the ACZ strength
to arbitrary replica number.  Its general bound contains
`q^(k-1+epsilon)+P^kq^epsilon` for the nonprincipal `2k`-th moment.  After
ambient restriction to linked weights, the first product crossing
`P^k asymp q` leaves `q^(k-2+epsilon)`.  This is a positive conductor power
for every `k>=3`; in relative `l1` normalization the cubic replica is
critical and higher replicas are worse.

The 2026 finite-field-extension character-sum literature found in this
audit concerns additive boxes and does not provide the corresponding
unweighted integer prime-field multiplicative-energy asymptotic.  That
unweighted theorem is not needed for the marked-prime tensor.  Keeping the
integer product before reduction modulo `q`, unique factorization gives
square energy at most `k!sigma^(2k)`, while the residue reduction has at
most `H_k=1+floor(((2P)^k-P^k)/q)` lifts per fiber.  Therefore

`E|lambda|^(2k)<=H_k k!sigma^(2k)`.

At a balanced first crossing this is diagonal-scale for every `k`.  The
literature gap has consequently moved from bare high-dimensional incidence
to the global balanced marking decomposition and the signed Ratios
cofactor covariance.  See `higher-replica-wraparound-range-audit.md` and
`prime-replica-bounded-lift-theorem.md`.

### Prescribed-shift spectral frontier

The integer-lift proof also gives an exact connected decomposition.  After
the unique-factorization pairing is removed, every balanced marked sector
is a finite sum of correlations

`sum_m b_(m+hq)bar(b_m)`, `0<|h|=O(2^k)`.

This permits a direct comparison with the shifted-convolution literature.
Topacogullari, arXiv:1506.02608 and arXiv:1605.02364, proves power-saving
asymptotics for `d_3` or `d_k` against `d` in explicit shift ranges using
Kuznetsov/Voronoi methods.  Those coefficients do not contain the two
linked inverse-`L` factors or the Ratios swapped projection.  Evans's
*Correlations of almost primes* proves the closer semiprime correlation for
almost all shifts, but the present problem requires the specified shift
`hq` for every conductor.  Thus no exceptional set is admissible.

The remaining theorem is consequently a prescribed-shift,
coefficient-sensitive delta/Kuznetsov estimate with exact Ratios main-term
subtraction, recorded as `(BLS9)` in
`balanced-lift-shifted-convolution-frontier.md`.

### Fixed-determinant orbit at the critical two-copy layer

For `k=2`, the prescribed shifted correlation is the weighted prime-entry
matrix equation

`det[[p_1,r_1],[r_2,p_2]]=hq`.

The local parity projection is exact: for odd conductor and marked primes
greater than `2`, odd `h` contributes zero.  Nevo--Sarnak,
arXiv:0902.0692, prove prime-entry Zariski density on fixed-determinant
`n x n` matrix varieties for `n>=3`, but Remark 1.5(2) explicitly states
that the `2 x 2` binary case is unknown for each fixed determinant.  The
2025 uniform unweighted matrix counts of Dhanda--Haynes--Prasala become
generic above `D^(1/2+delta)` and show exceptional critical behavior at
`D^(1/2)`; they do not contain prime or linked weights.

Thus homogeneous dynamics supplies the correct orbit and its unrestricted
spectrum, but not the parity-breaking prime-weighted cuspidal estimate.  A
linked-weight `SL_2` relative trace formula is recorded in
`determinant-orbit-prime-wraparound.md` as the concrete rank-two route.

### 2026 fixed-factor and large-numerator Kloosterman fractions

Wright's first 2026 theorem allows a partially fixed denominator factor.
After reciprocity, the present amplified phase has the formal variable
placement required by that theorem, but it also carries a nonseparable
correction of normalized size `q^(x-y)` at maximal determinant.  Even if
that correction is separated at no cost, the five theorem terms give only
`beta<1/42` on the first extreme boundary, which is strictly inside the
already available Bettin--Chandee range `beta<1/18`.

Dong--Robles--Zeindler cannot be applied with only `k` counted as the
numerator length: the theorem's numerator variable is the actual product
`Delta k`, whose maximal scale here is `X^2`, outside both its `X^(1/10)`
main range and its `X^(1/4-eta)` auxiliary range.  Wright's second theorem
requires native subdyadic support in both inverse variables; partitioning
the present full blocks and summing absolutely loses more than the quoted
per-piece gain.  These source checks leave the published maximal-shift
frontier unchanged.

### Langlands and arithmetic geometry

Ebadi's 2026 linearly constrained Kloosterman family supplies an exact
geometric model for a product of Kloosterman traces with a common spectral
parameter:

`Sigma_n(h)=q^(-1)sum_t e_q(lambda t)prod_i K_q(h_i t)`.

Its top-weight sheaf has large connected geometric monodromy in the stated
range, so the invariant tensors and exceptional strata are geometrically
classifiable.  This is relevant to the missing shifted hyper-Kloosterman
step.  However, the published fourth moment is at its natural complete-
family scale.  Holder applied to a short support of size `q^b` is worse than
the pointwise Deligne estimate by `(n-b)/4`; it does not yield the required
Mobius/divisor-weighted incomplete-box saving.

The finite-field target is consequently the separated-weight theorem
`(LCG-A)` after a legitimate shift creates the common parameter and after
all invariant/lower-weight terms are matched to the two Ratios main terms.
On the number-field side, Langlands organizes the relevant automorphic
representations, but the analytic input remains a centered relative trace
formula retaining the inverse factors
`sum mu(n)lambda_f(n)n^(-w)=L(w,f)^(-1)C_f(w)`.  Neither functoriality nor
automorphic GRH by itself proves the required signed negative-moment
correlation `(AIL-RT)`.

### Condensed mathematics

Scholze's 2026 condensed-mathematics lectures make the profinite conductor
tower exact: locally constant character vectors live on `Zhat^*`, and solid
measures provide the compatible pushforward/pullback formalism.  At finite
level this yields the exact-conductor idempotent
`sum_(d|q)mu(q/d)E_(q,d)` and its CRT tensor law.  The construction does not
reduce operator norms.  Moreover naive solid tensor products can annihilate
Archimedean information (for example the standard `Z_p` solid vanishings),
so a number-field application must use the analytic/liquid realization.
No cited condensed or solid locally analytic theorem supplies `(LCG-A)` or
the negative-moment relative trace `(AIL-RT)`.

### Stepanov with Mobius/Fourier weights

Cochrane--Pinner proves complete rational-function character-sum bounds by
Stepanov--Schmidt.  Kim--Yip--Yoo applies Hasse derivatives to shifted
multiplicative subgroups.  The new Cochrane--Cochrane--Spencer preprint
arXiv:2611.28533 (21 November 2026) runs Stepanov in reverse and obtains a
uniform `|A+A|>=|A|^(3/2)/8` theorem for generating multiplicative
subgroups in arbitrary finite fields.  These results use low algebraic
degree or subgroup/Frobenius invariance; a Mobius-weighted integer interval
has neither.

For the present reciprocal locus, inversion gives the linear hyperplane
`sum x_i=lambda`, so an unweighted Stepanov point count cannot save a
power.  A direct interval encoding also fails: its unique finite-field
interpolant has degree `p-1`.  The viable extension isolated here is the
sixth-moment restriction estimate `(WSK6)` for the actual decomposed
Mobius/divisor classes.  If proved on six `q^(1/5)` axes it leaves up to
`q^(-1/10+epsilon)` before later costs.  Fixed-tuple correlation bounds
give `(WSK6)` only through `H<=q^(1/6)` and miss the balanced length by the
same `q^(1/10)` factor.  Existing scalar Mobius--trace
theorems and Bourgain--Garaev product-reciprocal estimates do not state this
`l2`-preserving common-parameter bound.

Equivalently, with `U_q(t,h)=K_q(th)/q`, the target is the finite-field
sparse restriction estimate
`||U_qP_I||_(l2->l6)<<q^(-1/3+epsilon)`.  Generic unitary interpolation
pays `H^(1/3)`; the fixed-correlation argument removes it through
`H<=q^(1/6)`; restricting a conjugate row gives the natural obstruction at
`H about q^(1/3)`.  No located restriction, decoupling, large-sieve-for-
Frobenius or higher-complete-moment theorem covers the intermediate uniform
`H=q^(1/5)` operator bound.  The 2026 complete twisted-moment formulas of
Dutta--Saikia concern unweighted point counts/modular-form identities, and
the Jiang--Lau mixed moments vary the modulus with nonnegative arithmetic
weights; neither has the coefficient geometry of `(KSR6)`.

### Hypercontractive tensor and Schur-cube reformulation

The `2->q` norm literature supplies a useful language but not the missing
arithmetic estimate.  Barak--Brandao--Harrow--Kelner--Steurer--Zhou relate
`2->4` optimization to injective tensor norms and sum-of-squares.  In the
present commutative coordinate spaces, a direct mixed-Minkowski argument
proves the stronger structural identity

`||A tensor B||_(p->q)=||A||_(p->q)||B||_(p->q)`, `p<=q`.

Thus the relevant `2->6` norm is already a single-letter tropical spectral
point.  This rules out a gain from ordinary tensor-power regularization,
rather than supplying one.  Aubrun--Muller-Hermes study different
injective-to-projective tensor-power norms whose roots converge to a
2-dominated ideal norm; that phenomenon does not override the exact
coordinate identity above.

The constructive output is the Khatri--Rao lift.  For `A=U_qP_I`, let
`V_3(A)` have rows equal to the third tensor powers of the rows of `A`.
Then

`||Aa||_6^6=||V_3(A)a^(tensor 3)||_2^2`,

`V_3(A)V_3(A)^*=(AA^*)^(circle 3)`.

The full Schur-cube operator norm is too strong: its leading eigenvectors
are pairing contractions on arbitrary triple tensors, while `(KSR6)` tests
only rank-one cubes `a^(tensor 3)`.  Mask the Gram entries for which all six
indices have even multiplicity and call that block `D_A`.  Its quadratic
form on `a^(tensor 3)` is `O(q^(-2)||a||_2^6)` by the 15 pair partitions.
Consequently the connected estimate

`(CSCF3)  ||V_3(A)^*V_3(A)-D_A||<<q^(-2+epsilon)`

would prove `(KSR6)`.  Standard positive Schur-multiplier bounds give only
`H^2/q^2`, exactly reproducing the generic `H^(1/3)` loss after the sixth
root.  No located sum-of-squares, hypercontractivity, frame-design,
association-scheme or Banach tensor-power theorem proves `(CSCF3)` for a
short interval of Kloosterman columns.  This is therefore a new arithmetic
connected-frame theorem, not a consequence of the general
functional-analytic literature.

Multiplicative Mellin diagonalization sharpens the arithmetic form further.
The Kloosterman multiplier is `tau(bar chi)^2/q`, and the nonprincipal
threefold product of these multipliers equals a harmless output phase times
the square of the normalized three-variable Jacobi sum.  The same identity
shows that this squared phase is a separable coboundary.  After diagonal
unitary gauges, `(WSK6)` is equivalent to the weighted cubic restriction
target `(JCR3-mu)` for ordinary triple convolution on the Gauss-rotated
Mellin image of the interval coefficient classes.  The principal Mellin
output is already bounded for `H<=q^(1/3)` because the complete correlation
of three Kloosterman traces has no odd invariant and has square-root size.

Lu--Zheng--Zheng and Lu--Zheng prove multivariate Jacobi-sum
equidistribution for sufficiently large Cartesian character sets.  Xi's
two-variable theorem reaches one set above `q^(1/2+epsilon)` and another
above `q^epsilon`.  These are unweighted phase-distribution statements.
They do not control a dense Mellin coefficient vector, a character-product
constraint and the `ell^2` energy over all output characters simultaneously.
More decisively, phase equidistribution alone cannot help: on the generic
product-constraint block the squared phase is gauge-equivalent to the
unweighted product-incidence map.  A coefficient-sensitive restriction
theorem retaining the Gauss-rotated interval subspace is still required.

### Arithmetic-geometry catalog: what survives the applicability test

The supplied catalog of perfectoid, prismatic, derived, condensed,
motivic, Langlands and arithmetic-geometric tools has been checked against
the actual requirements of `(JCR3-mu)`: sixfold-invariant subtraction,
`ell^2` weights, the Gauss multiplier and physical support `H=q^(1/5)`.
Derived categories, six-functor correspondences and the Tannakian
convolution category define the cubic transform and its adjoint
geometrically and isolate the constant summands before applying Deligne
weights.  They do not turn the removable Jacobi coboundary into a spectral
gap.

This also improves the earlier pairing mask.  Rank-two Kloosterman
monodromy is `SL_2`, so the sixfold invariant space has dimension five.
The 15 epsilon pairings obey Plucker relations; the five noncrossing
pairings form a basis and give a canonical orthogonal projector.  Exact
rational computation verifies invariant dimensions `1,2,5` in degrees
`2,4,6` and the projector identities.

The improvement does not close the estimate.  The interval projector has
complexity growing with `q` and is not a bounded-complexity sheaf.  The
catalog controls each connected fixed correlation, but not the compressed
operator on the growing Mellin subspace.  Perfectoid/prismatic and
condensed tools help with level/conductor packaging; geometric Satake and
spectral action help identify invariant idempotents; modularity lifting and
Langlands organize representations.  None currently proves the ordinary-
convolution compression `(AGJ9)` on the Gauss-rotated short-support
subspace.  See
`arithmetic-geometry-catalog-jacobi-audit.md`.

### October 2026 FKMS bilinear theorem

The latest FKMS theorem supplies arbitrary-`ell^2` power savings for
`K(m^b n^c)` when `MN>=q^(3/4+delta)` under broad nonsolvable-monodromy
hypotheses.  This is closer to `(AGJ9)` than ordinary Frobenius
equidistribution.  At `H=q^(1/5)`, two axes give only `H^2=q^(2/5)`.
Grouping two axes into each side gives `H^4=q^(4/5)`, but the required
one-dimensional monomial descent is false: an exact `F_7` example has
equal grouped products and unequal sixfold Kloosterman correlations.

The paper's soft stratification and multicorrelation results correctly
identify bounded-dimensional exceptional loci, but their weighted analytic
theorems still use special monomial/difference kernels.  The remaining
connected correspondence has five ratio moduli.  A multivariable
coefficient-sensitive extension, retaining the pair-product pushforwards
of the original weights, would transfer; the published theorem does not.
See `fkms-bilinear-jacobi-compression-audit.md`.

## 2026 update: reciprocal fibers and the signed sixfold target

The two October 2026 Ebadi preprints give the precise geometric package for
the nonzero additive twist.  arXiv:2610.03081v3 computes the cohomology,
weights, coordinate-boundary monodromy, determinant and full geometric
monodromy of the top-weight sheaf.  arXiv:2610.04099v2 derives power
moments and Sato--Tate laws for the centered constrained sums.  These
results validate the invariant/lower-weight decomposition, but complete
unweighted moments do not imply a weighted `q^(1/5)` short-box estimate.

The additive Fourier normal form shows why.  After inversion the large
Fourier locus is a reciprocal-sum fiber, and interval restriction is a
rank-`H` Fourier projection.  The new theorem must be a quantitative
principal-angle or frame-potential estimate, not another monodromy
calculation.

The October 2026 FKMS v4 theorem is the strongest located arbitrary-`ell^2`
one-dimensional trace-function input.  Two applicability tests rule out a
direct transfer.  Grouping interval axes fails because the six-variable
correlation does not descend to one grouped monomial.  Applying FKMS to
large-value sets and combining with the fourth moment improves the sixth
exponent only to `1.8003677266`, not `2`.

The signed Goldbach form permits a narrower target than the positive sixth
moment.  Complex polarization and exact Fourier inversion give

`sum_t e_q(lambda t)(U_qa(t))^6=q^(-2)c^(star 6)(lambda)`.

For `lambda!=0`, one pointwise convolution coefficient is enough; the full
positive energy `(KSR6)` is unnecessary.  Call the pointwise statement
`(TIF6)`.  No located restriction, reciprocal-energy, FKMS or arithmetic-
geometric theorem proves it for inverse-permuted Fourier polynomials from
arbitrary interval `ell^2` weights.  Bourgain--Garaev applies to reciprocal
interval sets, a different coefficient geometry.

Primary sources checked for this update:

- H. Ebadi, *Cohomology of Linearly Constrained Kloosterman Families:
  Newton Polytopes, Weights, and Boundary Monodromy*, arXiv:2610.03081v3.
- H. Ebadi, *Moments and Large Geometric Monodromy for Linearly
  Constrained Kloosterman Families*, arXiv:2610.04099v2.
- E. Fouvry, E. Kowalski, P. Michel and W. Sawin, *Bilinear forms with
  trace functions*, arXiv:2511.09459v4.
- J. Bourgain and M. Z. Garaev, *Sumsets of reciprocals in prime fields
  and multilinear Kloosterman sums*, arXiv:1211.4184.

The exact local-to-global normalization is now also audited.  Since
`S_6=q^(-5/2)Sigma_6`, `(TIF6)` bounds the separated normalized sum by
`q^(1/2+epsilon)`.  At six balanced lengths `q^(1/5)`, this is strong enough
for the numerical exponent in `(LCG-A)` for every `omega<1/10`.  No cited
paper supplies the preceding `(SHIFT-HBK)` embedding or the subsequent
unbalanced, composite-conductor and finite-window operator assembly.
Therefore the local exponent comparison is not a proof of slow S and is
not an equivalence with it.

The exact phase-splitting identity now gives a sharper test of FKMS v4.
For one nonzero phase parameter the relevant matrix kernel is

`q^(-1)[e_q(-(h+k)/nu)K_q(hk/nu^2)-1]`.

The additive factor is separable for fixed `nu`, so Theorem 1.1 has the
right bilinear kernel shape, but it requires `MN>=q^(3/4+delta)` while
`M=N=H=q^(1/5)` gives `MN=q^(2/5)`.  Theorem 1.3 allows a long `nu` axis
but still requires the other two lengths to have product at least
`q^(1/2+delta)`.  Its special quadrilinear example at side
`q^(1/6+delta)` applies to `K(bar(m_1)n_1-bar(m_2)n_2)`, not to the pair of
invariants `((h+k)/nu,hk/nu^2)`.  Thus the latest theorem does not prove
the operator-valued phase convolution; see
`fkms-phase-splitting-applicability.md`.

### Reciprocal-energy boundary

Bourgain--Garaev's interval theorem gives, at `k=3` and `H=q^(1/5)`,
the general energy scale `H^(9/2)=q^(9/10)`, while its optimal `J_6`
range requires `H<q^(1/18)`.  More importantly, its object is the sparse
set `I^(-1)`, whereas the function in `(TIF6)` is
`c(x)=q^(-1/2)sum_h a(h)e_q(-h/x)` and generally has full support.  The
exact single-frequency witness `a=delta_(h_0)` makes this mismatch
unavoidable.  The relevant future input is therefore a weighted
short-box theorem for the linearly constrained Kloosterman family, not an
unweighted reciprocal-set energy estimate.

### November 2026 complete higher-moment formulas

Dutta--Saikia, arXiv:2611.16713, gives exact formulas connecting the point
counts of `X_5` and `X_6`, fixed power moments of classical Kloosterman
sums, multiplicative-character-twisted fourth moments and Fourier
coefficients of modular forms.  In particular, its basic objects are

`S(n,chi)=sum_(a in F_p^*)chi(a)K(a)^n`

and character-weighted averages of `S(4,chi)`.  These formulas are useful
checks on scalar invariant contributions at small fixed order.

They do not imply `(NTS4)` or the replica condition `(RDSM)`.  The current
operator contains an interval projection in six label variables, a
nonzero additive twist, and a `2k` matrix cycle whose order must grow
slowly with `p`.  None of those three features is present in the complete
scalar moments of arXiv:2611.16713.  The paper is therefore retained as a
low-order modularity input, not cited as a short-support large-sieve
theorem.

Primary source:

- M. Dutta and N. Saikia, *Higher moments of twisted Kloosterman sums and
  the arithmetic of algebraic varieties*, arXiv:2611.16713v1.

### October 2026 Fock-space matrix concentration

Bandeira--Kunisky--Nizic-Nikolac--Pesenti--Wang,
arXiv:2610.01982, represents random matrix series by deterministic
operators on Fock space and sharpens noncommutative Khintchine bounds using
low-particle restrictions and commutation data.  This is the right operator
language for the Wick/pairing benchmark of the Kloosterman replica cycle.

It does not apply directly to `M_lambda=sum_t e_q(lambda t)B_t`: the
additive characters are prescribed deterministic phases, not independent
Gaussian, Steinhaus, free or Gamma-independent variables.  In the present
problem the coefficient square function can nevertheless be bounded
arithmetically:

`sigma<<H^2q^(-5/2)`.

The paper therefore supplies the comparison model, while the remaining
theorem is an arithmetic universality statement.  The exact sufficient
form `(AKC_theta)` compares the nonzero additive-character `2k` moment to
the independent Steinhaus moment with loss `q^(theta k)`; the existing
square-function reserve allows any `theta<1/5` at `H=q^(1/5)`.  No theorem
in arXiv:2610.01982 asserts this deterministic comparison.

Primary sources:

- A. S. Bandeira, D. Kunisky, P. Nizic-Nikolac, L. Pesenti and R. Wang,
  *Matrix Concentration and Equivalent Operators on Fock Spaces*,
  arXiv:2610.01982.
- E. Fouvry, E. Kowalski and P. Michel, *A study in sums of products*,
  arXiv:1405.2293.

### Shared-twist and Jacobi-gauge corrections

Two exact finite-group calculations further restrict how the preceding
literature may be transferred.

First, the Mellin twist family is a unitary congruence orbit
`Mhat_lambda=D_lambda Mhat_1D_lambda`.  If `Pi_lambda` projects onto the
dilated interval subspace, then

`||(q-1)^(-1)sum_lambda Pi_lambda^(tensor k)||=H/(q-1)`

for every shared-label replica order `k`.  Independent replica labels would
give `(H/(q-1))^k`, but they describe a different problem.  Consequently
neither the OpenAI Euclidean placement theorem nor an asymptotic Strassen
root supplies per-copy orbit dilution while the common additive twist is
retained.

Second, on the generic nonprincipal block the squared Jacobi phase obeys

`Theta^2=prod_i m_(chi_i)/m_eta`,

so its linearized operator is a diagonal-unitary conjugate of ordinary
triple convolution.  The cited Jacobi equidistribution papers therefore
cannot prove an arbitrary-coefficient norm saving even with stronger
discrepancy exponents.  What remains genuinely arithmetic is the relative
position of the Gauss-rotated interval Mellin subspace and the ordinary
product-incidence fibers, equivalently the connected additive four-cycle.

These are applicability no-go results, not counterexamples to `(TSF6)`.
They leave `(AKC_theta)` as a valid sufficient theorem but require its proof
to use connected deterministic correlations rather than independent-label
or random-Jacobi heuristics.

The Gauss multiplier does retain a useful deterministic substitute for
random phases.  Its nonprincipal multiplicative ambiguity function is an
explicit rational character sum with four branch points and hence has size
at most `2q^(-1/2)`.  This gives `2Hq^(-1/2)` coherence for every
nontrivial character shift of the rotated interval subspace.  After the
known fourth moment is removed, the positive sixth-moment route is exactly
the connected autocorrelation triangle `(GACT3)`.  A positive-definite
subgroup model shows that coherence and fourth energy alone do not bound
this triangle.  In spectral-graph language, the compressed translations
form a controlled-degree operator-valued Cayley graph, but a triangle
holonomy gap is an additional arithmetic input not supplied by the cited
matrix concentration or trace-function theorems.

The closest general comparison results do not fill this new interface.
Harrow's quantum-expander construction transfers a classical Cayley graph
gap to a one-step quantum channel, not to a fixed product-one triangle.
Parzanchevski's high-dimensional expander mixing theorem controls triangles
only after spectral concentration of the relevant higher Hodge Laplacians
is assumed; that is the missing holonomy datum in this problem.  The
Fouvry--Kowalski--Michel inverse theorem for Gowers norms applies to fixed
bounded-conductor trace functions, whereas `(GACT3)` contains an arbitrary
coefficient vector in a growing interval compression.  None of the three
results implies `(GACT3)` without a new coefficient-sensitive higher-face
estimate.

Primary sources:

- A. W. Harrow, *Quantum expanders from any classical Cayley graph
  expander*, arXiv:0709.1142.
- O. Parzanchevski, *Mixing in high-dimensional expanders*,
  arXiv:1310.6477.
- E. Fouvry, E. Kowalski and P. Michel, *An inverse theorem for Gowers
  norms of trace functions over prime fields*, arXiv:1211.3282.

The local-link audit makes the high-dimensional obstruction exact.  The
fourfold Kloosterman theorem proves the connected twofold Khatri--Rao link
bound with room to spare at `H=q^(1/5)`.  However, the product-one
three-partite complex is a Latin square: each vertex link is a perfect
matching and has no nontrivial spectral gap.  Therefore the hypotheses of
local spectral expansion used by Parzanchevski and Kaufman--Oppenheim fail
before coefficient weights are considered.  A new twisted triangle
holonomy estimate, not another graph-link estimate, is required.

Additional primary source:

- T. Kaufman and I. Oppenheim, *High dimensional expanders and coset
  geometries*, arXiv:1710.05304.

An exact Fourier audit also rules out a generic thickening workaround.  A
weight on the product face diagonalizes into its link multipliers times the
same tensor blocks.  Suppressing nonconstant link modes by `lambda` forces
at least `lambda^(-1)` convolution-inverse cost when the exact product-one
fiber is recovered.  Standard normalized high-dimensional mixing has an
unnormalized `N^(1/2)` ceiling, and the multiplier needed to remove it has
the reciprocal `N^(1/2)` deconvolution price.  Existing expander theorems
therefore cannot produce a net arithmetic power saving through smoothing
alone.

The nonzero-twist aggregate transform supplies a distinct exact structure:
the Gauss--Hankel matrix `tau(eta zeta)/(q-1)` is unitary and product
aggregation is a coisometry.  The generic uncompressed tensor is therefore
a partial isometry, explaining why scale-free asymptotic spectra see no
decay.  After interval compression the true object is the singular-value-
weighted angle `Sigma(R^THR)Sigma`.  Diagnostics show the bare Euclidean
angle is nearly one, so results controlling only subspace position are too
strong in the wrong direction.  A useful theorem must retain the singular
weights, as in `(WGH)` or `(NTS4)`; no located principal-angle or quantum-
expander theorem provides this arithmetic weighted holonomy bound.

The positive pairing spectrum can also be removed canonically rather than
bounded wholesale.  Semicircle orthogonal polynomials diagonalize the
Temperley--Lieb cubic moment kernel: it has one `H`-dimensional eigenfamily
of size `3H+O(1)` and all remaining nonzero eigenvalues are at most six.
The nonzero additive twist plus the standard fixed-tuple correlation
theorem already controls that outlier family and its cross terms at the
required scale.  The literature gap is consequently the harmonic cubic
frame theorem `(HCF3)`, a coefficient-uniform short-support estimate on the
complement.  Complete unweighted moments and ordinary principal-angle
theorems do not imply this projected norm.

After this projection, Schatten order two still exhibits multiplicity
growth, while order four is stable at the target scale in finite sections.
The resulting `(HCS4)` is a `24`-factor connected Kloosterman four-cycle
with four canonical harmonic projectors.  Fixed-order scalar moment
formulas do not contain these coefficient projections, and the published
weighted FKMS theorem does not cover the resulting multivariable cycle.
This is now the narrowest arithmetic-geometry extension required by the
positive contractive route.

The catalog's derived and spectral projectors do not improve the remaining
orbit price by themselves.  The exact all-equal coordinate of the removed
Temperley--Lieb outlier has mass
`alpha_H=(1-(3H-5)/sqrt(9H^2+18H-23))/2=O(H^(-1))`.
Consequently the harmonic common-twist orbit, even after `k=o(H)` shared
replicas, has norm `(1-o(1))H/(q-1)`.  This closes a formal loophole:
six-functor or spectral-action idempotents can make the connected
correspondence canonical, but no general projector/fusion-frame theorem
supplies the missing power.  A usable arithmetic-geometric theorem must
bound the weighted Frobenius trace after that projection.

The spectral projection can be sharpened once more without new literature.
Both eigenvectors in each singleton chaos block, `lambda_+` and
`lambda_-`, have support `3H-2`; the standard fixed-tuple Deligne bound
therefore controls their combined signed self and cross blocks.  The
narrowest current target is `(PCS4)`, the fourth Schatten moment after
projection to only the eigenvalue-`3` and eigenvalue-`6` semicircular-chaos
sectors.  Existing complete moments, geometric Satake idempotents and
six-functor composition define this pure correspondence but do not prove
its short-interval weighted Frobenius estimate.

The repeated-label eigenvalue-three sector is likewise not load-bearing.
An explicit Helmert basis has bounded `ell^1` norm and total coefficient
budget `O(H^2)`, so the fixed-tuple residual controls both its self block
and its cross block with the `O(H^3)` distinct sector.  The literature gap
has therefore narrowed to `(DTS4)`, a fourth Schatten estimate solely on
symmetrized pairwise-distinct triples.  This removes all collision
diagonals before derived pull-push composition.  No located trace-sheaf
large sieve provides the required twelve-short-label weighted estimate on
that open configuration space.

There is a separate direct signed route inside the distinct sector.  For
the nonzero-twist complex-symmetric matrix, intersecting left/right triples
are noncritical: their Kneser-complement degree is only `O(H^2)`, so Schur's
test closes them from the fixed-tuple estimate.  This matrix is not the
positive zero-twist `(DTS4)` residual.  The current literature target
`(DTE4)` is the arithmetic fourth Schatten bound
`Tr((E_far E_far^*)^2)<<q^(-8+epsilon)` on disjoint edges of `KG(H,3)`.
Every edge has six different labels, while nonadjacent vertices of the
four-cycle may still intersect.  The known Kneser eigenvalues and high-
dimensional expander theory concern the unweighted adjacency operator and
do not imply cancellation for this Kloosterman edge weight.

The remaining Kneser four-cycle degeneracies are now completely
classified.  Adjacent disjointness leaves only two opposite intersection
numbers `(a,b)` and exactly `12-a-b` distinct labels.  Codimension at least
two already pays for the fourth-moment target.  Up to rotation, the only
new arithmetic-geometry estimates needed are the generic twelve-label
open stratum and its eleven-label codimension-one boundary, requiring
collective savings `q^(-2/5)` and `q^(-1/5)`.  This is the precise derived-
fiber-product scope; deeper boundary strata need no sheaf cancellation.

Ebadi's October 2026 linearly constrained Kloosterman family supplies the
exact sheaf on each remaining signed edge.  Additive orthogonality identifies
the full-`t` ordered edge with `q^(-5)Sigma_6(h)` and the normalized distinct-
triple far edge with `6q^(-5)Sigma_6(h)`.  This includes the zero row required
by `(TIF6)`; the `-6q^(-6)` correction appears only after deleting it.  The
top-weight sheaf has rank `44` and connected monodromy `SL_44` in odd
characteristic.  The paper's
fourth moment is scalar and complete in the six-dimensional parameter
`h`; the Kneser trace instead correlates four pullbacks at different
six-coordinate points with three-coordinate overlaps and restricts every
label to a `q^(1/5)` interval.  Consequently the monodromy theorem is a
genuine structural input but not the missing short-box large sieve.

Primary source: H. Ebadi, *Moments and Large Geometric Monodromy for
Linearly Constrained Kloosterman Families*, arXiv:2610.04099v2.

The geometric four-pullback issue can be completed using Ebadi's
coordinate-line unipotence, irreducibility and non-self-duality together
with the robust Goursat--Kolchin--Ribet criterion of Fouvry--Kowalski--
Michel--Sawin.  Private coordinates distinguish every pair of pullbacks on
both the twelve- and eleven-label bases, giving connected monodromy
`SL_44^4` and no invariant in the fourfold standard/dual tensor.  Thus the
complete sums have no constant top-weight term.  The outstanding theorem
is exclusively the short-box transfer; the published FKMS analytic bound
is one-dimensional and does not cover this multi-coordinate incidence
kernel.

The phase-split operator also falls outside classical `SL_2(F_p)` expansion
for an exact structural reason.  After Fourier--inversion conjugacy, the
two-frequency average is `C^*J_lambda C`, the norm-one conditional
expectation between additive sum fibers.  Under projective inversion its
support consists of Mobius triples `x_i -> x_i/(a_ix_i-1)` with
`sum_i a_i=lambda`.  These preserve the reciprocal-sum fibration up to
reflection and generate only `F_q^2 semidirect C_2`, not the ambient
`PGL_2(F_q)^3`.  Helfgott product growth and Bourgain--Gamburd expansion
therefore do not apply to create a gap: the measure is trapped in a proper
imprimitive subgroup and has an explicit `q`-dimensional unit singular
space.  A coefficient-sensitive bound after the interval Fourier
compression would be exactly `(TSF6)`, rather than a consequence of those
ambient expansion theorems.  See
`affine-reflection-fiber-rigidity.md`.

Yao Zhi, *Spectral Incidence Bounds for Bilinearly Coupled Polynomial
Families over Finite Fields* (arXiv:2610.03819), supplies a closer finite-Weyl
comparison.  Its quadratic coefficient-curve theorem writes a complete
Kloosterman block with argument `d^2Q(m)` as the Weyl quantization of a single
quadratic-character symbol, then obtains the Vinh-scale norm through the
finite Weil representation.  For the phase-split block here, a direct Weyl
calculation instead gives a Salie symbol and two canonical branches
`r^2=1+nu^2xi^2`, together with an explicit rank-two zero-label boundary.
The two matrices cannot be identified: the paper's difference-product
argument vanishes on the diagonal, whereas `K(h^2/nu^2)` is nonconstant.
Moreover its theorem has one complete block and no shared
`nu_1+nu_2+nu_3=lambda` convolution or short interval compression.  The
paper therefore does not prove `(TSF6)`, but its quantization method motivates
the now-explicit correlated three-conic fourth-moment target in
`conic-weyl-symbol-audit.md`.

The degenerate-channel follow-up uses a second published input more sharply.
Fouvry--Kowalski--Michel, *A study in sums of products* (arXiv:1405.2293),
Theorem 1.5 and Corollary 1.6, give square-root cancellation for a fixed
product of normalized Kloosterman trace functions whenever the additive
twist is nonzero, even on the repeated-label diagonal.  Combined with an
exact parameter-Fourier factorization, the Weyl boundary cancels the
`r=1` branch exactly, while the argument closes the phase label `nu=0` and
every exceptional point `1+nu^2xi^2=0` at the
required `q^(-8)` fourth-Schatten scale.  It does not control the remaining
three generic canonical relations simultaneously.  The resulting minimal
open theorem `(GCB4)` and the full exponent ledger are in
`degenerate-weyl-channel-elimination.md`.

The generic term can be rewritten as a reciprocal-sum incidence operator
using `alpha=(z-1)/nu`, `beta=(z^(-1)-1)/nu`.  This makes the comparison with
Bourgain--Garaev, *Sumsets of reciprocals in prime fields and multilinear
Kloosterman sums* (arXiv:1211.4184), exact.  Their Theorem 1 bounds equality
counts for reciprocal variables themselves restricted to an interval; at
`k=3` its principal exponent is `9/2`.  In the present operator all
reciprocal variables range over `F_q^*`, while the interval appears through
a dense Fourier Gram kernel.  No Fourier/inversion transference theorem of
the required matrix-weighted form is stated there.  Rudnev--Wheeler's
Mobius-hyperbola incidence bounds are positive Cartesian incidence bounds
and likewise do not control the signed twelve-kernel Schatten cycle.  The
exact mismatch and the new target `(RFI4)` are recorded in
`generic-reciprocal-incidence-normal-form.md`.

Fraser--Rakhmonov's 2025 improved finite-field `L^2` restriction theorem is
also positive and fiberwise.  In the factorization
`q^(-2)XJ_lambda X^T`, it can control `X` but not the reflected cross-fiber
pairing.  Since `||X||_S2^2 asymp H^3`, power mean gives
`||X||_S8^8>>H^3`; the generic Schatten-Holder use of any positive
restriction estimate loses `H^3=q^(3/5)`.  Thus an averaged Fourier-decay
improvement alone is not `(RFI4)`.

Cilleruelo--Garaev's modular-hyperbola concentration theorem
(arXiv:1007.1526) does give the attractive bound `H^(o(1))` for a nonzero
hyperbola in two intervals when `H<q^(1/4)`, so it applies numerically at
the present `H=q^(1/5)`.  The exact reciprocal-fiber covariance prevents
its use here.  Fiber `s` restricts the fixed row to `s^(-1)I`; pairing
`s` with `lambda-s` therefore counts `i+j=lambda x`, with maximal
multiplicity `H+O(1)`.  The modular hyperbola arises only for the reversed
placement `sI,(lambda-s)I`.  Inverting its labels changes the reflection
to `r^(-1)+u^(-1)=lambda` and recovers the additive count.  Thus the source
is applicable to the comparison orbit but not to `(RFI4)`; see
`reflected-dilation-orientation-obstruction.md`.

Ebadi's 12 November 2026 preprint *Stationary Phase along Rays and the
Determinant of Linearly Constrained Kloosterman Families*
(arXiv:2611.16254) is directly relevant to the remaining common-twist
average.  It proves the critical-value polynomial, explicit complete-ray
cancellation and `SL_(r(n))` connected monodromy on the geometric generic
ray, conditional on the companion ambient theorem.  For `n=6` its first
three critical moments, after adding the twelve tame zero exponents, give
the full twist-invariant cumulants `Q=25A^2-22B` and
`R=1151A^3-3102AB+1936C`.  In a Kneser four-cycle, two ray-sheaf
pairings impose two independent quadratic `Q` equations; their interval
box has `O(H^10)` points.  A uniform four-specialization Goursat theorem
`(RRC4)` would therefore give `q^(-1/2)` cancellation on the other
`H^12` tuples and prove averaged `(NTS4)` with generic reserve `q^(-1/10)`.
The paper's Theorem 15.6 and Remark 15.9 explicitly restrict full `SL_44`
monodromy to the geometric generic direction.  A separate argument now
supplies the weaker uniform statement actually needed: the six distinct
scaled `Kl_2` factors are strictly generous, their tensor has simple middle
extension, and Laumon's Fourier equivalence identifies its nonpunctual
transform with the top-weight ray.  Thus every distinct-direction `W_6`
ray is irreducible, without claiming uniform full monodromy.  See
`radial-w6-uniform-ray-irreducibility.md`.

The same cumulant method settles the pairing part of the sixth moment.
All fifteen perfect matchings of the six-cycle give height-three ideals in
the eighteen label variables, so their short-box contribution is exactly
`q^(-12)`.  This proves `(PUSS3)`.  Before the later monodromy-drop closure
it did not classify the primitive non-pairing condition `(NPD3)`, and it
does not supply the complementary analytic saving
`(RSB3)=q^(-1/10+epsilon)`.  See
`radial-w6-sixth-pairing-codimension.md`.

Ebadi's symmetric directions are the explicit source of proper symplectic
ray monodromy, but they no longer contribute an unresolved low-codimension
exception.  More generally, projective self-duality forces the third,
fifth and seventh cumulants of the 32 critical exponents plus twelve tame
zeros to vanish.  Their equations form a height-three regular sequence in
the six direction variables.  Thus every self-dual `Sp/SO` specialization
has codimension at least three, whether or not it is presented by an
explicit coordinate involution.  This reduces the then-remaining `(NPD3)`
question to nonseldual proper monodromy or genuinely multi-ray primitive
invariants; the following two modules close both.  See
`radial-w6-selfduality-codimension.md`.

Dynkin's connected-subgroup classification closes the remaining connected
irreducible nonseldual single-ray case without assuming a specialized
fourth moment.  The only proper rank-44 possibilities are tensor products
of dimensions `2*22`, `4*11` or `2*2*11`; all tensor-indecomposable
dimension-44 simple representations are self-dual, apart from the standard
or dual `SL_44` representation itself.  A multiset sum of those factor
sizes with a twelvefold exponent has support at most 23.  An exact
enumeration of the 32 critical squares shows support at least 25 on every
allowed codimension-at-most-two collision flat.  Therefore this monodromy
drop locus has codimension at least three.  Guralnick--Tiep's small-tensor
classification is consistent with the reduction but is not used to infer
an unproved specialized ray moment.  At this stage the remaining `(NPD3)`
cases were disconnected/imprimitive or genuinely multi-ray; see
`radial-w6-tensor-decomposition-codimension.md`.

The one-point tame-cover argument closes the disconnected case.  The
finite permutation quotient on Clifford isotypic blocks is unramified at
zero and has trivial wild inertia at infinity because `p>44`; a nontrivial
cover of `A^1` tamely ramified only at infinity is impossible.  Residual
isotypic multiplicity is tensor decomposable.  Hence every ray projection
is `SL_44` away from codimension three.  For six such projections,
subdirect-product Goursat and degree-six `SL_44` invariant theory reduce
every constant tensor to a perfect matching.  Consequently `(NPD3)` and
`(USS3)` are proved; only `(RSB3)` remains at replica order three.  See
`radial-w6-npd3-closure.md`.

Combining Ebadi's Theorem 15.6 with the already verified private-coordinate
four-pullback monodromy does prove more than a single-ray statement over
the label function field.  On the common-ray family the global group is
`SL_44^4`; generic-fibre normality and surjectivity to every factor force
the geometric generic radial group to remain `SL_44^4`.  Thus the generic
four-ray correlation has no constant summand.  The specialization theorem
of sufficient codimension is obtained by combining uniform irreducibility
with the cumulants.  A
codimension-one bad locus is too large for the interval box; codimension
two is exactly sufficient.  The known rank-one-twist pairing loci are
codimension two by the full exponent cumulants.  The same cumulants show
that a direct isomorphism between the two opposite ray tensor products also
has codimension two.  On every divisor at least one opposite direction
projection is dominant, so generic-ray `SL_44`, uniform irreducibility of
the other factor and Goursat prove `(ODI1)`.  Hence `(NPD1)`, `(USS2)`,
`(RRC4)` and `(AN4)` follow.  This closes the fourth average, but not the
higher fixed-replica requirements.  See
`radial-w6-cumulant-divisor-exclusion.md`,
`radial-w6-generic-product-monodromy.md` and
`radial-w6-uniform-ray-irreducibility.md`.

The same normality argument extends to every fixed even replica cycle:
pairwise private coordinates give global `SL_44^(2k)`, and Ebadi's generic
ray theorem forces the geometric generic radial group to remain the full
product.  This removes growing-order monodromy as a source gap.  It does not
remove the analytic one.  A `2k`-cycle has `6k` interval labels and `2k`
top-weight edges, so one radial square-root gives exponent
`-19k/5-1/2`, versus the required `-4k`.  It has a reserve only at `k=2`
and misses by `q^(k/5-1/2)` for `k>=3`.  The resulting fixed-order route
needs codimension `k` for constant-specialization components `(USS_k)` and
the complementary short-box saving `(RSB_k)`.  The former is now closed at
`k=3`, leaving `(RSB3)`; both remain open for `k>=4`.  Proving them for every
fixed `k` is enough for `(TSF6)`; uniform control as `k` grows with `q` is
unnecessary.  See `radial-w6-fixed-replica-ladder.md`.

The complete-label Schur cube does not supply the missing short-box theorem
by compression.  Exact Kloosterman orthogonality makes its nonzero cubic
Gram eigenvalues `1-O(q^(-1))`, and subtracting the full
Temperley--Lieb model changes the norm by only `O(q^(-1))`.  Thus the parent
connected residual has order-one norm.  Polar normalization converts the
same calculation into a useful exact formulation: the open positive
distinct-triple estimate is a principal-angle bound of size
`q^(-1+epsilon)` between the interval cubic-chaos subspace and a rank-`q-1`
subspace of an ambient `~q^3` space.  This is an arithmetic uncertainty
theorem, not a consequence of Euclidean placement or Strassen restriction
monotonicity; see `full-schur-cube-compression-no-go.md`.

The 2026 short-box papers located in the final audit do not state this
uncertainty theorem.  Chattopadhyay's arXiv:2602.22167 treats multiplicative
characters of boxes in extension fields, with side-length hypotheses tied
to the two largest sides.  Chu's arXiv:2609.04092 reaches side length
`p^(1/(k-1)+epsilon)` only for Dirichlet characters evaluated at a class of
high-variable degree-`k` polynomials.  The present object is a
matrix-valued connected correlation of sixfold Kloosterman trace sheaves
with shared labels and a cubic-chaos projection.  Neither theorem provides
the coefficient-uniform operator estimate `(DPA3)/(RSB3)` without a new
trace-sheaf Burgess amplification theorem.

An exact Mellin calculation sharpens what that new theorem must say.  The
cubic Kloosterman row map is unitarily equivalent, up to its explicit
principal-character correction, to normalized summation over the
`(q-1)^2` triples on each product-character fibre.  That fibre map is a
coisometry, so Hausdorff--Young, Young convolution or character
diagonalization alone has norm one.  The open estimate is specifically a
largest-angle large sieve for the Gauss-rotated Mellin image of the short
interval third-chaos space; none of the surveyed 2026 box-character or
Jacobi-sum theorems states this operator bound.  See
`kloosterman-mellin-product-fiber-normal-form.md`.

Rojas-Leon's Theorem 1 does apply to the resulting generic complete Gauss
word.  Its three primitive monomial directions are
`(1,0),(0,1),(-1,-1)`, and the shifted/unshifted characters are independent
unless a ratio character is principal.  However the quantitative proof has
relative error `O(q^-1/2)`, hence absolute size `O(q^(3/2))` in two
variables.  Even replacing this by the ideal `O(q)` and then taking
absolute values in the outer interval Mellin sum reaches only
`q^(-17/10)`.  Therefore this source establishes generic phase
independence but not the coupled large sieve required here; see
`gauss-phase-product-fiber-equidistribution-audit.md`.

Nor can the missing factor be obtained by averaging the distinct-label
interval subspaces over common multiplicative dilations.  The resulting
projection is diagonal on unordered three-sets, and the elementary cluster
`{6n,8n,9n} subset [H,2H)` gives an eigenvalue `>>H/q`.  The same diagonal
witness survives every tensor replica sharing the dilation label.  Thus
collision removal does not turn the orbit price into `1/q`; a source theorem
must control the Gauss/Kloosterman weights themselves.  See
`distinct-shared-dilation-orbit-no-go.md`.

The exact inverse-Mellin identity reconnects the audit to the already
identified weighted-Stepanov target.
Product-character fusion is common-diagonal restriction after three
independent Kloosterman transforms.  For separated coefficients, six-factor
Holder shows that the sharp short restriction estimate
`||U_qP_I||_(2->6)<<q^(-1/3+epsilon)` already implies `(TIF6)`; the full
entangled principal-angle theorem is unnecessary.  Direct expansion still
misses by `q^(1/10)` at `H=q^(1/5)`, but now only in a rank-one weighted
six-correlation.

No primary source located in this audit states that precise `2->6` estimate.
Bourgain--Garaev's reciprocal-energy theorem concerns reciprocal variables
whose supports are intervals; here the interval becomes a dense Dirichlet
kernel before the reciprocal permutation.  The surveyed bilinear
Kloosterman theorems also require longer grouped ranges and do not state the
rank-one six-label estimate.  Thus `(K26)=(KSR6)=(WSK6)` and
`(CRS6)=(CSCF3-mu)` remain the narrower open targets, not consequences
currently supplied by those papers.  See
`gauss-diagonal-spreading-normal-form.md` and
`kloosterman-l2-l6-restriction-route.md`.

Mohammadi's arXiv:2608.01203 is the closest additional 2026 sum-product
input found after that audit.  Its Theorem 1 permits arbitrary bounded
separated weights and reaches `|B_1||B_2|>q^(1/2+epsilon)`, but the exact
Kloosterman transform match has supports `G` and `I^(-1)`.  Rewriting it on
the boxes `I` and `G` moves the inverse phase into a weight and makes the
kernel the degenerate `b=0` case.  Consequently the theorem is not a proof
of `(K26)`.  The source proof makes the obstruction exact: after setting
`B_2=I^(-1)`, its final set `B_2^(-1) union -B_2^(-1)` becomes
`I union -I`, whose alternating convolution powers remain on `O(kH)`
residues and fail the required dispersion corollary.  A transferable
`ell^2` or vector-valued theorem must replace that step rather than simply
generalize the statement to reciprocal boxes; see
`mohammadi-small-box-kloosterman-applicability.md`.

The one--five connected flattening isolates an even smaller-looking
analytic task, but it is also not stated in the surveyed literature.  Its
row Gram asks for a factor `H` of cancellation in a five-variable interval
sum of products `K_q(tz)conjugate(K_q(sz))`, after the invariant entries are
removed.  At `H=q^(1/5)` this is exactly the random rectangular scale and
would imply `(K26)`.  FKMS Proposition `multicorrelation` instead
stratifies additive shifts in products `K(s(r+v_i))`; preserving the five
independent interval variables gives no reduction between these families.
Thus `(OFC5)` is a concrete multiplicative-dilation large-sieve target, not
a corollary of the 2026 additive-shift or small-box theorems.  See
`connected-sixfold-one-five-flattening.md`.

An exact Fourier calculation sharpens that target.  For a raw one--five
row `Gamma_h`, its five-axis transform vanishes when a frequency coordinate
is zero and otherwise equals
`q^(-1)+1_(S!=0)e_q(-h/S)`, `S=sum_j xi_j^(-1)`.  The complete rows are
therefore controlled by the equicardinal reciprocal-sum fibres and have an
explicit almost-diagonal Gram matrix.  What remains is the punctured
short-box estimate `(PRF5)`, with all pairwise physical collision
hyperplanes removed.  The puncture is mathematically necessary: without it
the Wick entries dominate the target norm.

Bourgain--Garaev's reciprocal-sum energy does not state `(PRF5)`.  Their
short variables themselves lie in an interval before inversion.  Here the
five reciprocal-frequency variables range over all of `F_q^*`; the
physical interval becomes a product of dense Dirichlet kernels, followed
by a diagonal puncture.  Thus the exact normal form explains the thematic
similarity but also the remaining quantifier mismatch.  See
`kloosterman-fivefold-reciprocal-sum-normal-form.md`.

Three broader restriction/short-sum inputs were checked against the new
normal form and do not close the gap:

1. Fraser--Rakhmonov, *An improved L2 restriction theorem in finite fields*
   (arXiv:2505.09293), derives global extension bounds from pointwise mass
   and global `L^p` Fourier decay of a measure.  `(PRF5)` instead asks for
   near-uniform `L^2` energy on one prescribed set of only `H^5=q^(1+o(1))`
   points inside an ambient `q^5` space, with physical diagonals removed.
   The stated global theorem contains no such local-box conclusion.
2. Pierce--Xu, *Burgess bounds for short character sums evaluated at forms*
   (arXiv:1907.03108), needs side exponent greater than
   `1/2-1/(2(n+1))`, which is `5/12` in five variables.  Chu,
   *Estimates for short character sums evaluated at homogeneous
   polynomials* (arXiv:2501.12325), reaches `p^(1/4+kappa)` but concerns a
   scalar multiplicative character of an admissible homogeneous
   polynomial.  Both length thresholds exceed `p^(1/5)`, and neither
   statement is a vector-valued reciprocal-fibre restriction theorem.
3. Sawin--Shusterman, *Short sums of trace functions over function fields
   and their applications* (arXiv:2512.24080), obtains very short trace-sum
   cancellation over `F_q[u]` with fixed base field and growing polynomial
   modulus.  Its asymptotic regime is not the growing prime field in
   `(PRF5)`, and the theorem does not state a five-axis punctured-box
   operator estimate.

These are applicability boundaries, not negative theorems.  They leave
open a tailored punctured reciprocal-fibre large sieve, an interval-specific
decoupling estimate, or a coefficient-sensitive average row-correlation
bound.

Set-partition Mobius inversion gives a further constraint on any such
theorem.  The punctured kernel is the full alternating Newton combination
of seven short Kloosterman power sums, and also a positive square-free
Veronese Gram kernel.  In finite diagnostics, each separated Newton channel
is orders of magnitude above target while the combined kernel is at target
scale.  Therefore existing scalar trace-function estimates cannot simply be
applied to each partition and summed absolutely.  A relevant source theorem
must preserve the ordered-distinct/cumulant combination, or control the
positive Gram kernel directly.  See
`punctured-fivefold-cumulant-kernel.md`.

The supplied Feishu catalogue *Frontiers of Analytic and Transcendental
Number Theory: Theory Map and Research Routes (2026)* was screened against
this exact target rather than treated as a list of analogies. Restriction,
decoupling, high-order Fourier analysis and l-adic trace-function large
sieves have genuine interfaces. Delta/Voronoi/Kuznetsov and pretentious
multiplicative-function methods belong mainly to the later embedding and
assembly gates. The principal transcendence branches produce algebraic-
dependence, period or special-value statements and do not imply a uniform
finite-field operator saving.

The screening also refines the restriction geometry. For
`phi(x)=-(sum_i x_i^(-1))^(-1)`, one has
`Hess(phi)=2S^(-2)diag(x_i^(-3))-2S^(-3)vv^T`, so its
rank is four and its kernel is the radial vector `x`. The relevant surface
is a smooth cone. Consequently nonzero-curvature restriction, global
finite-field restriction, and Vinogradov mean-value machinery do not state
the needed theorem. The new candidate is a punctured reciprocal-cone
square-function estimate retaining the radial coefficient and the ordered-
distinct observation mask, coupled to a connected trace-function large
sieve. See `analytic-transcendence-frontier-pce5-audit.md`.

Revision 24 of the supplied arithmetic-algebraic-geometry catalogue adds a
useful categorical refinement. The physical puncture is the trace of
`j_!` on the relative configuration space `Conf_5`, and the collision
Mobius coefficients are its diagonal-boundary expansion. Etale cohomology,
derived fiber products and six operations therefore preserve the full
cumulant before any absolute value. They still bound only each fixed
additive-frequency twist. Fourier expansion of the short interval produces
`q^5` twists with dense Dirichlet-kernel coefficients, so a family large
sieve retaining coefficient `ell^2` geometry remains necessary. Perfectoid,
prismatic, patching, Chabauty, Arakelov and anabelian tools in the catalogue
do not provide that estimate. See
`arithmetic-geometry-configuration-space-pce5.md`.

Projectivizing the reciprocal cone supplies an additional exact bridge to
that catalogue. Dilation orbits are the projective-torus hyperplane
`sum_i y_i=0`, and radial character summation turns the surface Fourier
value into `qN_x-n_5`, with `N_x` the point count on the additional fibre
`sum_i x_i/y_i=0`. This is a concrete family to which etale pushforward,
monodromy and discriminant stratification apply. Published fixed-fibre
weight bounds still do not yield the coefficient-sensitive operator norm on
one prescribed `q^(1/5)` configuration-space box. See
`projective-reciprocal-cone-incidence.md`.

The geometric discriminant of that family has also been computed. It is a
degree-16 signed-square-root norm and intersects the fully distinct physical
sector. This does not obstruct the restriction program: combinatorial
Schwartz--Zippel bounds the singular short-box set by `16H^5`, while the
standard uniform non-Wick Katz--Deligne correlation bound is
`q^(-5/2+epsilon)` entrywise. The singular submatrix is consequently at the
exact `(PRF5)` Frobenius scale and may be removed. Existing literature is
still missing the coefficient-sensitive family large sieve on the smooth
complement; see `projective-incidence-discriminant.md`.

The 2024--2025 sharp finite-field cone extension papers were then checked
against this smooth-complement problem. They concern global `L^2->L^4`
extension and extremizers for four-dimensional quadratic cones. Even
granting an analogous theorem for the six-dimensional reciprocal cone,
Holder localization to a box of density `alpha=q^-4` loses
`alpha^-1/2=q^2` in squared energy. More generally fixed `p` loses
`q^(8/p)`. The actual fixed-tuple endpoint reduces this to the known
`q^(1/5)` squared-energy deficit but does not remove it. Hence no cited
global restriction theorem states the required box-local family estimate;
see `finite-field-cone-restriction-localization-audit.md`.
