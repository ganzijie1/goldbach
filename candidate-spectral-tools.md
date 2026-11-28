# Candidate Spectral Tools for the Li-Liu Operator

## Selection rule

A method is relevant only if it yields a rigorous inequality for the concrete
Hardy-space operator

`T_N = P_N - D_N - K_N`

or for its arithmetic vector `v_N`. A shared use of the word "spectrum" is not
enough.  Since the full R norm bound is now subject to a credible
counterexample, the surviving endpoints are

`||T_N|| <= S(N)/(2 h(N) sqrt(1-eta_N))`,

for one weak admissible `h`, or a direct bound for
`|<T_N v_N,v_N>|`.  Rows aimed at R are retained only to document why they
cannot repair a false full-operator target.

## Candidate matrix

| Method | Spectral object | Exact bridge still required | Potential gain | Main failure mode | Status |
|---|---|---|---|---|---|
| Contractive tensor asymptotic spectrum | Schatten moments `Tr(|T_N|^p)` | Extend Strassen's preorder from arbitrary maps to local contractions and identify the order-two spectral points | Retains tensor-product and direct-sum calculus while seeing amplitude | The abstract spectrum supplies no arithmetic cancellation by itself | framework verified for matrices; general theory open |
| Crofton--Schatten Euclidean energy | Crofton integral of `log Tr(|Flat_cut T|^p)` | Bound the connected residual network before replacing signed alternatives by direct sums | Retains OpenAI mean-width geometry, contraction monotonicity, tensor additivity, scalar size, and recovers the operator norm at high `p` | Direct sums incur log-sum-exp entropy; positive CRT factors grow after whitening | exact bridge proved; arithmetic connected energy open |
| Complete Crouzeix numerical range | Matrix-valued polynomial calculus on cyclic convolution or a nilpotent shift | Prove a matrix-valued `H^infinity` bound for the centered prime generating polynomial before operator evaluation | Retains complex phase and amplifies with constant two independently of Hardy-state dimension | Cyclic model reduces to the worst Fourier frequency; shift model is Cauchy coefficient extraction up to `2+o(1)` | exact no-gain audit; useful only after a new phase-sensitive arithmetic bound |
| Centered character-frame spectrum | `sup_(||h||=1) |C_N(h)|` for the odd-character Gram family | Prove a two-sided centered large-sieve estimate after subtracting `D_N+K_N` | This is exactly `||T_N||` and exposes the arithmetic covariance structure | Standard uncentered large sieve loses the Beta-model cancellation | exact equivalence verified; core inequality open |
| Cyclic trace-moment method | `rho_N(m)=Tr(T_N^(2m))^(1/(2m))` | Bound the signed cyclic kernel integral uniformly for growing `m` | Exact limit `rho_N(m) -> ||T_N||` | The opposite-shift lower bound indicates the R target is false; only a weak-S threshold can survive | exact reduction verified; R use abandoned |
| Goldbach-visible spectral measure | `mu_N^G(A)=<1_A(T_N)e_N,e_N>` | Bound its signed first moment, or prove decoupling from the large opposite-shift modes | Exactly matches the Goldbach quadratic form without controlling irrelevant large eigenvectors | Positive even moments may still overcount large modes; sign/overlap information is essential | exact surviving route in `goldbach-visible-spectrum.md` |
| Fredholm determinant / trace ideals | `det(I-z T_N^2)` and its logarithmic derivatives | Establish determinant bounds in a disk large enough to exclude the exceptional real zeros | Converts high trace moments and zero-free regions in either direction | Generic determinant inequalities depend only on `||T_N||_HS` and give no new scale | structural bridge verified; no gain yet |
| Automorphic trace formulas | Kuznetsov/Petersson sums and direct `SL_2(R)` Poincare-orbit expansions | Construct a reflected-prime orbit for the zero-label fixed-total kernel and preserve the `D_N+K_N` model | Grimmelt--Merikoski prove a fixed-modulus arbitrary-periodic-weight `l2` prototype for shifted divisor correlations | The determinant orbit is exposed by divisor variables and does not encode `Lambda(n)Lambda(N-n)` | concrete prime-orbit target `(PAO)` open |
| Zero-Cauchy pair spectrum | Operator covariance of the critical-line Cauchy transforms `z_chi` | Prove a fixed-modulus matrix-valued pair-correlation theorem whose model is exactly `D_N+K_N` | Uses the GRH zero expansion directly and exposes the missing family statistics | GRH gives location and counting, not covariance concentration | exact representation verified; estimate open |
| Damped zero-frame spectrum | Cauchy Gram matrix `1/(2alpha-i(gamma-gamma'))` of zero waves on the `log N` observation window | Control clusters and then identify the centered Beta covariance | Gives an exact gap-sensitive finite spectral diagnostic and supports certified truncation | Minimum-gap/frame bounds control `P_N`, not the small signed residual | new tool derived; core centering open |
| Goldbach reflected Gram spectrum | `G_N^(1/2) M_(epsilon_N)J_N G_N^(1/2)` on the critical block | Bound the top eigenvalue of the explicit signed atom-minus-continuum Gram operator | Isolates `n+m=N`, retains amplitude, and has a closed feature Gram kernel | It is only a compression of `T_N`; the required arithmetic cancellation is still binary Goldbach strength | exact necessary subproblem verified |
| Two-weight Hardy commutator | `[M_(F_N),A_N]`, where `F_N` is cumulative centered Goldbach mass | Develop an `N`-uniform two-weight testing/BMO theorem for the reflected measures and then prove the resulting oscillation estimate | Converts the critical spectral norm into a concrete weighted mean-oscillation problem | Classical one-weight central-BMO theorems give boundedness, not the shrinking `delta_N` scale, and do not cover this kernel verbatim | exact commutator identity verified; quantitative theorem open |
| Spectral large sieve | Gram matrix of character or automorphic coefficients | Prove `(CALS)` for the residual after subtracting both the exact diagonal and Beta model | A centered theorem would amplify to Hilbert-valued coefficients for free | `A tensor I` has exactly the scalar norm; vector-valued wording cannot improve an uncentered bound, and the critical scalar spectrum is nondegenerate | amplification no-gain proved; centered arithmetic form open |
| Asymptotic large sieve | Main term plus power-saving remainder for special character bilinear forms | Replace its average over moduli by a uniform fixed-modulus theorem and cover the entire Hardy unit ball | Its main-term-preserving philosophy matches the `D_N+K_N` subtraction | Existing theorem averages over moduli and does not imply every-`N` S/R | closest literature analogue; not directly applicable |
| Primitive-character ratios | Differentiated `2/2` Dirichlet ratios with the parity twist `chi(-1)` | Convert the scalar fixed-total estimate into a bound for the Goldbach-visible state | Already isolates `m+n=N` exactly and conditionally proves Goldbach | Ratios input is conjectural and does not control the full Hardy unit ball | closest conditional vector-state theorem |
| OpenAI centered-prime trace | High trace of centered prime-divisibility edge operators | Obtain effective uniformity when shifts/moduli grow with the cutoff, or rework the trace in folded reflection coordinates | Unconditionally proves ordinary two-point Chowla for fixed affine forms | Direct block geometry only supports subpolynomial shifts and gives logarithmic, not square-root, saving | parity breaking verified; Goldbach uniformity open |
| Reflection-local covariance tensor | Tensor product of local `2x2` covariance matrices for `(n,N-n) mod p` | Prove the reflected centered-prime trace bound through the full sieve range | Exactly reconstructs local singular-series factors and avoids a length-`N` translation edge | CRT tensorization stops when the prime product reaches the interval length; parity remains global | local spectrum verified; projective bound open |
| Connected CRT residue tensor | Interval residue law minus the independent CRT tensor, lifted by `e_r -> e_r tensor e_(N-r)` | Extend the `Q/L` decay past the CRT period threshold using a reflected high-trace argument | Exact `ell2` bound `Q/(2L)`, invariant under Goldbach reflection, gives negative Crofton--Schatten energy for `Q<L` | Full primality needs prime supplies with `Q>>L`; total-variation control then fails | small-prime component proved; large-prime parity layer open |
| Reflected connected-trace criterion | `Tr[(Q_jT_NQ_k Q_kT_NQ_j)^m]` after model centering | Adapt the centered-prime forest/high-trace method to reflection and grouped Mobius outer variables | Any fixed `log^(-c)N` block saving with polyloglog trace order proves slow S; no square-root saving is needed | Published Chowla fixes affine data and its final block transfer retains the long shift | exact sufficient theorem; large-prime trace estimate open |
| Ratios--Chowla grouped trace | Primitive orthogonality kernel `K_q(md-ne)` with affine Mobius weights | Prove `(UAMA)` without termwise absolute values and continue the Mellin shifts | Combines the Ratios route's growing conductor with OpenAI's integer parity cancellation | Existing Chowla uniformity and saving are far too weak for all growing outer variables | exact hybrid expansion verified; estimate open |
| Weighted spectral graph theory | Quadrature matrices for the boundary kernel; closed weighted walks | Prove operator-norm convergence of discretizations and deterministic cancellation for signed complex edge weights | Makes trace moments combinatorial and may isolate backtracking/model paths | Expander and nonbacktracking theorems usually assume sparse, nonnegative, or random edges absent here | exploratory |
| Equivariant spectral geometry / heat kernels | Parity involution `J=T_(-1)` on the residue group and the twirled covariance | Turn the zero mode into an antipodal heat-kernel/off-diagonal estimate | Exact group twirling preserves `Tr(JH)` and makes `H` convolutional, so `Tr(JH)=phi(N)h(-1)`; finite propagation or heat-kernel decay would prove the target | Twirling does not create locality; KLM smooths logarithmic prime ratios only after long-height averaging. OpenAI families 211/231 assume local geometry or determinantal structure not known here | exact equivariant reduction proved; arithmetic off-diagonal locality `(ESL0)` open |
| Birman-Schwinger / resolvent methods | Resolvent `(I-zT_N)^{-1}` | Factor `T_N` into a small perturbation of an explicitly invertible model | A resolvent disk would immediately give the desired norm/zero-free region | No small perturbation is known; the separate component norms are large | open |
| Noncommutative cumulants | Connected cyclic words in `P-D-K` | Show low-order cumulants cancel because `D_N+K_N` matches the correlation model | Delays absolute values until after model subtraction; compatible with tensor networks | Requires new uniform connected-correlation bounds for logarithmic derivatives | promising formulation, estimates open |
| Higher-order replica characters | Connected permutation contractions of multiple tensor copies | Retain square phase beyond every cut singular spectrum | Exact complex semiring characters; genuine nonreal four-party examples; organize OpenAI signed diagrams | Cannot be made nonnegative by modulus without losing direct-sum additivity; copied labels erase phase | useful internal coordinates; termwise `(RRP)` open |
| Multicopy injective hierarchy | Separate-party symmetric projections `F_k(T)` | Bound the injective tensor norm, hence the matrix operator norm after contraction | `||T||_sigma^2<=||F_k(T)||_2^(2/k)` and the squared norm is exactly a positive average of all replica contractions | Matrix case reduces to complete homogeneous singular-value moments and retains effective-rank loss | strongest genuine high-order opening; `(HIN)` open |
| Projective tensor norm | Higher-order tensor nuclear norm | Supply an intrinsic scale-sensitive positive contractive spectral point | Direct-sum additive, Kronecker multiplicative, contraction-monotone | Natural copy/coefficient/row lifts give `l1` or `l2,1`; any matrix extraction requires trace-norm-strength control | exact point proved; too strong for direct lifts |
| Quiver capacity / HN filtration | Operator scaling, semistability and determinant capacity of matrix tuples | Use the 2026 edge-spectrum structure to precondition a high-order tensor | Detects shrunk subspaces and admits algorithmic balanced forms | Single-matrix capacity is `|det A|^2`; fixed capacity allows unbounded operator norm, and zero capacity allows norm one | only viable with separate condition-number bound `(QCOND)` feeding `(HIN)` |
| Finite-abelian addition tensor | `A_G=sum_(x,y)e_x tensor e_y tensor e_(x+y)` | Expose the fixed total as a genuine third tensor mode | Local Fourier equivalence `A_G~=sqrt(q)Delta_3(q)` gives exact norms and replica structure | Bare addition is a copy tensor; endpoint weights are local maps and centered model subtraction restores the original problem | natural lift ruled out; jointly centered feature tensor remains |
| Centered auxiliary branch lift | `P tensor u-M tensor v` with a pointer recovering `P-M` | Keep arithmetic/model cancellation while adding a high-order leg | Gives an exact contraction to the residual | Exact centering forces `u=v` and a trivial pure leg; distinguishable labels leak a quantified main-sized norm even when `P=M` | ruled out; local coefficient centering required |
| Weighted addition injective norm | Supremum of weighted cyclic Hankel matrices `[c_(x,y)z_(x+y)]` | Use one high-order norm to control all fixed totals coherently | Exact injective-norm identity and complete multicopy hierarchy | Dominates individual spikes; `c_(x,y)=(-1)^x` cancels every target but leaves norm and all hierarchy levels maximal | ruled out before Hardy-feature compression |
| Tripartite replica chirality | Simultaneous-conjugacy classes of two permutations at copy order `m` | Find the first genuinely oriented phase invariant for a three-party Hardy lift | First chiral class occurs at `m=5`; explicit complex invariant verified | Positive projector pairs conjugates; real arithmetic tensors retain only signed real contractions | design threshold proved; five-copy arithmetic estimate open |
| Exterior/fermionic spectrum | Compound matrices `wedge^m A`, Plucker minors and `det(I+tA^*A)` | Remove repeated-label replica diagrams while retaining control of the leading singular value | `||wedge^m A||_HS^2=e_m(s_i^2)` exactly; with tail ratio `tau`, `s_1<=e_2^(1/4)/sqrt(tau)` | Every sector `m>=2` vanishes on arbitrary rank-one spikes; determinant generation restores the degree-one HS target | new dichotomy: antisymmetric four-prime bound plus quantitative Goldbach--Hankel low-rank rigidity |
| Volterra exterior rigidity | Triangular commutator `(F_i-F_j)1_(j<i)` and its selected Plucker minors | Convert the generic fermionic rank-one escape into arithmetic structure | Exact cluster algebra and assembly. Raw cells fail by factors 8.75, 66.7, 614.9; blocks near `sqrt(N)log^(1/4)N` give 0.12, 0.42, 0.86 and remain individually subthreshold | Single-cell stability grows about `2sqrt(n)`; the block mean square is still an every-target binary-prime theorem | balanced mesoscopic target `(BFM)`, `W_B=o(delta_N^2B/N)`, open |
| Low additive-mode character lift | Gauss transform of the `K=polylog(N)` path modes on the unit group | Import fixed-modulus Dirichlet fourth moments only on the surviving low-rank test space | Prime Gram is `qI_K-11^*`; general Gram is `c_N(m-l)`. Ramanujan's formula and Gershgorin give eigenvalues `phi(N)(1+o(1))` uniformly for polylogarithmic `K` | No dimensional collapse even for highly composite moduli; current moments have the wrong parity, length, logarithmic-derivative test and model | rank-`K` energy `(LC4)` isolated; fixed-target zero mode and covariance remain open |
| OpenAI Euclidean low-mode assembly | Hilbert placement, local restrictions and shared-label/direct-sum prices for the first `K=polylog(N)` modes | Turn low-mode tests into the missing covariance bound | Correctly organizes any mode estimates supplied in advance and charges only geometric/entropy overhead | Adaptive probes are network links, not operator measurements; restriction gives lower tests only; nonzero scalar rescaling leaves every spectral price unchanged; zero diagonal compressions can hide an arbitrary off-diagonal norm | valid post-estimate wrapper; cannot prove `(LC4)` |
| Sum-oriented zero correlation | Explicit formula for `S_N(alpha-m/N)S_N(alpha)` after pole, reflection and model subtraction | Use the assumed Dirichlet GRH plus zero statistics to bound all surviving low modes | Targets only `K=polylog(N)` modes and preserves the required square phase | The Goldbach square first produces `gamma+gamma'`; reflection turns it into a cross-character difference but transforms the Gauss, height and arc weights, which scalar Montgomery/GUE statistics do not control | precise new two-zero-chaos target; GRH alone gives only an exceptional-set bound |
| Reflected Dirichlet pair correlation | Conjugate the second character/zero family so `gamma+eta` becomes `gamma-eta'` | Connect the Goldbach zero chaos to existing two-sided cross-character pair-correlation theory | Reflection and diagonal mapping are exact; the 2024 family theory already uses upper/lower zeros and character pairs | Existing scalar residue-class weights do not cover centered even Gauss vectors, boundary log derivatives, exact model centering or fixed-target operator control; its conjecture implies EH, which still does not prove binary Goldbach | conditional connector `(RZPC)` isolated; weighted large-sieve extension open |
| Pair-correlation polarization | Character Fourier matrix and the dense additive vectors `v_m(a)=e(ma/q)` | Upgrade scalar residue-class pair correlation to the Gauss-mode compression required by `(RZPC)` | `O(K^2)` explicit polarized combinations suffice for a generic `K=polylog(N)` compression | Scalar tests determine only the residue-basis diagonal: `I` and `v_mv_m^*` are PSD with equal diagonal/trace but mode energies differing by `phi(q)` | exact generic tomography gap; full polarization bypassed by the structured root-number route |
| Even Gauss/root-number pair correlation | `d_m=c_m-c_0` on even characters; for even nonprincipal prime-modulus characters `c_m=sqrt(q)chi(m)epsilon(conjugate(chi))` | Reduce each nonzero `(LC4)` mode, after terminal separation, to a structured scalar zero statistic | Integration by parts gives `cos(2pi mu)-1`; even orthogonality reconstructs it exactly, and no cross-mode polarization is needed | The principal coefficient is the terminal channel; the large-height composite bookkeeping is now controlled, but the published statistic is not model-centered or fixed-height | corrected target `(ERPC)` open; old odd/sine statistic is auxiliary |
| Even-root-twisted KLM prime-side transfer | Cosine-weighted polynomial obtained from the even nonprincipal root twist | Prove the large-height prime-modulus part of `(ERPC)` without arbitrary-coefficient tomography | Montgomery--Vaughan evaluates the complete prime diagonal at `x=q` with `C_m^cos`; the exact principal-deletion correction is lower order | This is a positive large-height diagonal after terminal separation, not the centered fixed-window remainder | prime-modulus `(ERTKLM)` derived; centered and terminal transfer open |
| Composite-conductor Gauss layers | Hasse--Joris generalized Gauss sums for characters induced from conductor `f|N` | Extend the nonzero root-number connector from prime modulus to the actual even conductor | Exact formula selects `f|N/(N,m)` with explicit Mobius/Euler/root-number weights; `sum_chi|c_m|^2=phi(N)^2`; `m=0` leaves only the principal layer | Exact model cancellation and fixed-window covariance still require a joint estimate | algebraic lift plus corrected `R_4` conductor sum verified in 290,338 checks |
| Composite centered-even KLM transfer | Centered even vector `d_m=c_m-c_0` at the actual even conductor | Carry the corrected nonzero-mode theorem through all primitive/imprimitive layers | Exact synthesis gives `phi(N)(cos(2pi mn/N)-1)`; the principal pole is lower order. The printed `R_4=0` claim has finite counterexamples, but the corrected conductor sum is prime-power sparse and has mean square `<<phi(N)(T/N+1)log^2 N` | The resulting `(CEKLM)` is positive and height-averaged; it does not cancel the exact model or control the fixed coherent height | all-even-conductor large-height theorem corrected and derived; `(FWKLM)` remains open |
| Short-height KLM localization | Shifted mean values, large-value estimates and Carleson-box control for the centered cosine-minus-one polynomial | Descend the corrected even KLM law from height windows `H>>N` to the fixed Mellin window | Exact shifted MV scale has main `phi(N)Hlog N` and error `phi(N)Nlog N`; current large-value/short-interval papers are classified against the fixed parity target | The error floor is critical at `H=N`; exceptional-set or averaged variance results allow the prescribed `t=0` spike | fixed-window target `(FWKLM)` isolated; no current theorem proves it |
| Dirichlet local embedding / Bohr price | Unit-interval trace from `mathscr H^p`, `p>=2`, combined with contractive Schatten prices | Replace long-height KLM averaging by a dimension-free fixed-window theorem | The 2026 local embedding theorem solves the analytic trace problem for all `p>=2` | For the actual KLM head, `H^2` energy is `~A_m phi(N)Nlog N`, a factor `~(4A_m/3)N` above the KLM diagonal; `H^p>=H^2`, and tensor powers preserve the square-root localization cost | functional localization proved; a coefficientwise centered Bohr-moment saving `(DLE12)` is the remaining arithmetic input |
| Parity cross-residue KLM zero mode | Two-residue kernel `K_N(a,b)` and its reflection anti-diagonal `phi(N)^(-1)sum_a K_N(a,-a)` | Recover the terminal `chi(-1)` covariance that is the principal component of the centered even mode | Character orthogonality gives `sum_chi chi(-1)G_(chi,chi)` exactly; at even modulus the unit head imposes `n+m=N`; its real part is even-character energy minus odd-character energy; MV gives `O(phi(N)Nlog N)` long-height balance | Published KLM controls only `K_N(a,a)`; composite/imprimitive terms remain, equal diagonals can have different reflection traces, and long-height balance permits a coherent fixed `t=0` Goldbach peak | exact connector, polarization and leading-prime large-height balance proved; model-centered height-localized difference theorem open |
| de Branges / canonical systems | Entire determinant associated with `T_N^2` | Realize `X_N` as a de Branges function with positivity forcing the critical line | Would force the former R conclusion | The opposite-shift lower bound says such positivity cannot hold for the full operator; only a pointed/vector-state variant could survive | full-operator route ruled out pending rebuttal |
| Tropical or valuation spectrum | Leading exponents of tensor-network contributions | Prove that dominant valuations cannot cancel adversely and lift back to archimedean size | Useful for identifying candidate dominant diagrams | Tropicalization discards precisely the signed cancellation needed for the norm bound | reconnaissance only |

## Newly defined exact profiles

### Global Goldbach spectral profile

For `m >= 1`, define

`rho_N(m) = Tr(T_N^(2m))^(1/(2m)) = (sum_j |mu_j(N)|^(2m))^(1/(2m))`.

Because the eigenvalue sequence is in `ell^2`, `rho_N(m)` decreases to
`||T_N||`. Consequently

`Hypothesis R(N) <=> inf_m rho_N(m) <= delta_N`,

and Hypothesis S has the same equivalence with its larger threshold. This is
an exact reformulation, not an estimate.

If `k_N(s,z)` denotes the weighted residual kernel and
`z_(2m+1)=z_1`, then

`Tr(T_N^(2m)) = int_(Gamma_N^(2m)) prod_(j=1)^(2m) k_N(z_j,z_(j+1)) dz_1...dz_(2m)`.

This closed-path formula is the point at which character orthogonality,
automorphic trace formulas, or graph-walk methods must act.

### Local Goldbach spectral profile

Proposition 7.4 gives

`supp(U_H^(-1)v_N) subset [N/3,2N/3]`.

Let `w_N^G=U_H^(-1)v_N`, and let `nu_(N,G)` be the spectral measure of
`H_N^G` at `w_N^G`. Put

`rho_(N,G)(m)
 =(<((H_N^G)^(2m))w_N^G,w_N^G>/||w_N^G||^2)^(1/(2m))`.

Holder's inequality gives

`|<T_N v_N,v_N>|
 =|<H_N^G w_N^G,w_N^G>|
 <=||w_N^G||^2 rho_(N,G)(m)`.

This projected route removes the full operator's opposite-shift modes
exactly. It is strictly weaker than S/R and should not be advertised as a
proof of either full spectral hypothesis.

## Immediate proof obligation

For the surviving projected target, the first useful lemma would be a
uniform estimate of the form

`|Tr((H_N^G)^(2m))| <= C_m A_N^(2m)`

where `C_m^(1/(2m))` remains controlled for an explicit growing range of `m`
and `A_N=o(S(N))` (ideally `delta_N`). The hard part is an arithmetic estimate
for the grouped fixed-total closed words; the operator-theoretic and
tensor-semiring steps alone cannot provide it.

An equivalent variational target, developed in
`arithmetic-covariance-tool.md`, is the centered character covariance
inequality. Its full-operator form addresses S/R; its projected form is the
relevant surviving Goldbach target.
