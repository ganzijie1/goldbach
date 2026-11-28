# Goal Completion Audit, 26 November 2026

## 1. Audited objective

The requested objective is to use OpenAI's Euclidean tensor geometry and
Strassen's asymptotic tensor spectrum to prove the Li--Liu spectral
hypothesis, under the assumed Dirichlet GRH and with arbitrary mathematical
tools allowed.

A completion would require at least one of:

1. a proof of the original full Hypothesis R;
2. a proof of a surviving form of full Hypothesis S sufficient for the
   Li--Liu argument;
3. a rigorously justified replacement theorem that proves the same required
   Goldbach quadratic form without assuming an unproved arithmetic input.

## 2. Original Hypothesis R: contradicted

The original R statement is

`sqrt(N)||T_N||<=(log N)^(3/2)sqrt(S(N))`.              `(2.1)`

The reconstructed opposite-shift theorem gives, under the same Dirichlet GRH,
arbitrarily large even `N` with

`sqrt(N)||T_N||>(log N)^D`                             `(2.2)`

for every fixed `D`. Taking `D=2` contradicts (2.1), since
`S(N)<<log log N`. The operator, Hardy strip and normalization have been
matched in `original-hypothesis-r-impossibility-certificate.md`.

**Audit status:** contradicted, not an open proof obligation.

## 3. Ordinary OpenAI/Strassen spectrum: absolute-scale obstruction

Ordinary tensor restriction makes `cT` and `T` equivalent for every nonzero
scalar `c`. Every ordinary spectral point therefore satisfies

`F(cT)=F(T)`,                                           `(3.1)`

whereas `||cT||=|c|||T||`. The theorem is formalized in
`ScalarSpectrumInvariance.lean` and has compiled against the referenced
OpenAI source.

The contractive replacement retains scale, its Schatten prices are proved,
and their high-`p` limit recovers the operator norm. It faithfully translates
the arithmetic norm problem but supplies no arithmetic cancellation.

**Audit status:** ordinary spectrum cannot prove either absolute norm bound;
the norm-sensitive replacement is valid but not a proof of S.

## 4. Surviving slow S: exact unresolved requirement

Under Dirichlet GRH, full slow S is equivalent to

`||R_AT_NR_A||=o(S(N))`                                `(4.1)`

inside `X<N^(A log log N)`, with only `O(log log N)` blocks. Its critical
compression is exactly

`Q_<N T_N Q_<N=-H_N^G`.                               `(4.2)`

Thus (4.1) implies `||H_N^G||=o(S(N))`. Testing at the Li--Liu Riesz vector
gives the every-even-`N` weighted binary Goldbach asymptotic. GRH by itself
does not currently prove this theorem.

The package proves conditional projected slow S from the additional
Gou--Wang--Xu Ratios hypothesis `RC_D(omega_D)`, but that input is conjectural
and the implication does not cover the other finite-window blocks.

**Audit status:** incomplete; already blocked at the critical binary-prime
covariance.

## 5. Strongest reductions actually proved

The following reductions are verified and do not close the arithmetic core:

1. remote Hardy tails are `o(S(N))` under GRH;
2. period cells have exact joint Toeplitz--Hankel covariance;
3. all successful stopped paths, resolved labels, clean prime leaves,
   Popoviciu connectors, CRT and rank branches are controlled;
4. priority--Mobius collapse leaves only the zero-label failure/mixed state;
5. reflected dilation and Cauchy do not add a fifth certificate: their
   `N/sqrt(ze)` bound is dominated by the direct `N/max(z,e)` solution
   count;
6. the zero-label state recombines exactly to the original `Lambda` channel;
7. low Mellin Hardy amplification is an exact Volterra isometry;
8. marked high-frequency branches are handled by coefficient-uniform
   connectors;
9. the unresolved high-frequency opposite cone is the unmarked two-prime
   transform `(OMGC)`;
10. singular-value, Takagi-value and absolute Fourier spectral data cannot
    determine the remaining fixed-target square phase;
11. complete Crouzeix retains numerical-range phase, but its cyclic model is
    the worst Fourier frequency, its shift model is the Cauchy coefficient
    bound, and its tensor-regularized numerical radius equals the operator
    norm;
12. the natural scalar selected-target energy shadow is `(SRE)`;
13. full operator closure is `(FFM)/(PCB-RE)`;
14. AAK/balanced realization yields the sufficient system certificate
    `(SRAC)`, but exact centering and rank two do not suffice when the poles
    approach the unit circle at distance `1/N`;
15. complete bispectral data retain a translation gauge that moves the named
    fixed-total target;
16. the anti-diagonal Schur selector has sharp cb norm one, so complete
    boundedness transfers an arithmetic saving but does not create one;
17. a coherent pointed tensor character retains the exact complex phase,
    but additive inverses forbid a normalized nonnegative additive spectral
    point; absolute value is only subadditive and tensor powers do not
    improve it;
18. distinct prime-defect indicators on one conditioned interval obey the
    product-modulus-free boundary-Walsh estimate
    `|E prod(X_p-a_p)|<=(3^k-1)/L`, closing all rank-one fixed-interval
    marked leaves beyond the old CRT threshold;
19. after exact parity projection, the weakest zero statistic used by the
    Ratios route is the integrated parity-twisted zero-resolvent law
    `(PTZR)`; it is sufficient for projected slow S but is not implied by
    GRH, and full S requires its periodized `(PCB-RE)` extension;
20. Lee--Yang circle location, real-stable/strongly Rayleigh structure and
    Tauberian summatory asymptotics cannot force the named coefficient:
    real stability contradicts the internal zeros of `Lambda`, circle zeros
    permit sparse squares, and summatory main terms permit infinitely many
    coefficient holes. Hayman admissibility would require the same missing
    binary minor-arc square-phase estimate;
21. the jointly centered periodized source has an exact graph-divergence
    factorization. Transverse conductances make the normalized Hardy feature
    Dirichlet energy dimension-free, so the scalar cumulative condition
    `(P2H)` implies slow S without an `X/N` total-variation loss. This is a
    new sufficient bridge, not a proved arithmetic estimate: independent
    square-root target errors leave energy `X/N^2` above the quadratic scale;
22. variational BDH and prime `r`-variation do not fill this gap. The passage
    from interval 2-variation to path `H^-1` loses a sharp factor equal to the
    split length, while the prime operator theorem is normalized and only
    controls `r>2`;
23. the target cumulative energy has the exact Green-circle form `(TGK)`.
    Li--Liu's fourth moment supplies an unweighted target `L2` input and a
    high-mode bound, but not a sufficiently small block estimate, the
    singular trivial-character term `(TGL)`, or partial split convolutions;
24. optimized dyadic prefix decomposition proves `(MSH)`, reducing the target
    low modes to scale-dependent interval energies. This is strong
    one-dimensional hyperuniformity (`alpha>1` at zero frequency). Existing
    short-interval Goldbach exceptional-set theorems can still place every
    sampled multiple of a growing `N` inside their exception set;
25. the sine-kernel/GUE benchmark has only the critical ramp `alpha=1`, so
    its Green energy grows logarithmically. Thus GUE pair statistics alone do
    not imply P2H; the exact four-zero form must cancel the ramp, make its
    amplitude decay, or yield an `L2` coboundary transfer function;
26. the split coordinate has an additional exact reflection cancellation.
    Row centering plus endpoint symmetry gives a double zero `(1-z)^2`, so
    split `H^-1` becomes a second-primitive Dirichlet energy. Its first open
    mode is the quadratic Goldbach jet, not the generic target ramp;
27. a sample-covariance audit gives an independent quadratic-scale barrier.
    There are `M asymp phi(N)` odd characters and `R asymp X/N` target rows;
    generic covariance error is governed by `R/M`, and for `R>M` a rank
    defect forces operator error at least one;
28. the positive Hardy feature geometry itself has bounded effective rank on
    each factor-two box, so the dimension count is not a final no-go. But a
    common-mode subtraction can restore full rank. The viable route is the
    full arithmetic comparison `(HFC)+(ERC)` after exact `D_N+K_N`
    subtraction, not raw feature coherence;
29. pair statistics are not the final random-matrix test. Exact Haar-unitary
    moments give a quadratic ramp for the centered square trace field, so a
    properly connected four-zero statistic is Green-integrable. The missing
    step is the fixed-modulus, moving-frequency transfer `(C4RC)/(C4E)` with
    exact odd-character and `D_N+K_N` model subtraction;
30. function-field theorems rigorously realize the proposed ingredients, but
    separately: every-target additive Goldbach follows from geometric
    Chebotarev only when the field size dominates exponential degree
    complexity, while Frobenius-to-unitary second-chaos variance concerns a
    multiplicative convolution and averaged targets. They validate the
    blueprint but not the required fixed-modulus uniformity;
31. the odd-character family is an exact Fourier design rather than an
    independent sample. A single-character fourth average is the signed
    collision form `1_(ab=cd)-1_(ab=-cd)`, but `(Z4_N)` contains independent
    `chi,psi` sums and therefore a product of two order-two projectors. Replacing
    the latter by `(SP4)` is invalid;
32. the auxiliary `(SP4)` form does collapse on a fixed-total line to the CRT
    root orbits `(y/x)^2=+1` and `(y/x)^2=-1`, of total cardinality `N^(o(1))`.
    The identity and root counts are proved, but this does not reduce the exact
    cross-character projected norm without a new comparison theorem;
33. odd-character completeness gives the exact deterministic factorization
    `A_N=2V_NP_-V_N^*`, and the nonzero spectrum is the compressed Gram
    spectrum of `2P_-V_N^*V_NP_-`. This removes the independent-sample
    interpretation; the new notation `(DFG)` is the same missing arithmetic
    model approximation in its correct linear-algebraic form. Moreover every
    PSD operator of admissible rank has such a factorization, so positivity and
    projection geometry alone impose no decay;
34. the newly reported very small KL entropy of prime residue counts is an
    empirical reason to reject iid/Wishart modeling, not yet a spectral
    theorem. Explicit distributions have `D_KL->0` while normalized character
    `chi^2` energy tends to one, and equal zero-KL terminal histograms can have
    prefix Green energies `asymp B^3` versus `B`. Quantum Pinsker gives a valid
    implication from the much stronger matrix entropy target `(QRE)` to
    `(DFG)`, but no audited arithmetic source proves `(QRE)` or the multiscale
    block law `(MEI)`.
35. a sharp block-Schur reduction proves that summable covariance decay in
    the separation of the `O(log log N)` scale blocks would imply `(DFG)` with
    no scale-count loss. Uniform block bounds lose a factor `J` sharply; a
    Cotlar proof needs fourth-order cross-products, while matrix Carleson
    embeddings carry dimension growth or additional scalar/conditioning
    hypotheses. The assembly theorem `(BAS)` is proved, but its arithmetic
    off-diagonal input and boundary transfer `(BMC)` remain open;
36. the existing prime-scattering literature conditionally gives class-II
    hyperuniformity, effectively `S(k)~|k|`, from Hardy--Littlewood prime-pair
    asymptotics. This is Green-critical and logarithmically divergent, and it
    concerns the difference spectrum `|F|^2` rather than the phase-sensitive
    Goldbach coefficient of `F^2`. It motivates subtracting rational Bragg
    atoms and seeking a connected quadratic ramp, but does not prove it.
37. the direct `SL_2(R)` Poincare-series method proves a fixed-modulus
    arbitrary-periodic-weight estimate for shifted divisor correlations; its
    `||t||_2` norm is exactly the dual form needed for residue-vector control.
    A prime analogue `(PAO)` with summable scale separation would feed `(BAS)`.
    The published determinant orbit is created by divisor variables, however,
    and no orbit identity presently encodes the zero-label fixed-sum
    `Lambda(n)Lambda(N-n)` covariance;
38. Hilbert/operator-valued amplification of a scalar large-sieve matrix is
    norm-neutral: `||A tensor I||=||A||`, with singular values only repeated,
    and centered Gram residuals behave identically. Together with the known
    nondegenerate critical large-sieve spectrum, this rules out a formal
    vector-valued gain. The active target is the genuinely arithmetic
    centered large sieve `(CALS)`, equivalently a form of `(DFG)/(BAS)`.
39. connected higher-order replica contractions are exact complex semiring
    characters and can retain phase beyond every flattening spectrum. At two
    copies they reduce to cut Schatten-fourth moments; at three copies an
    explicit connected four-party contraction is nonreal. Positivity is the
    obstruction: modulus is only subadditive, while copied arithmetic labels
    give `sum |a_s|^(2k)` and erase phase at every order;
40. ordinary quantum functionals cannot be repaired by adjoining Hilbert
    amplitude. Every normalized monotone scalarization of the product
    semiring is a coordinate projection, so an exact positive fusion discards
    either entanglement information or scale. This rules out the most natural
    high-order quantum/amplitude construction, not all contractive points;
41. the projective tensor norm is a genuine intrinsic higher-order
    contractive spectral point, but on copied, coefficient-orthogonal and
    row-copy lifts it is exactly `l1`, `l1`, and `l2,1`, respectively; any
    contraction recovering the matrix also forces a trace-norm-strength
    target. The injective dual is more relevant. Its complete multicopy
    symmetric-projector hierarchy yields `(MC2)--(MC4)` and the sufficient
    condition `(HIN)`, a positive average of phase-sensitive replica diagrams.
    For matrices it is exactly the complete-homogeneous singular-value moment
    hierarchy and retains the effective-rank loss. A nontrivial high-order
    Goldbach encoding satisfying `(HIN)` is not currently proved.
42. the Harder--Narasimhan and quiver-capacity structure behind the 2026
    edge-spectrum theorem is scale-sensitive before normalization but points
    in the wrong spectral direction. For one Kraus matrix its capacity is
    `|det A|^2`; `diag(M,M^-1)` keeps capacity one with norm `M`, and a
    projection has capacity zero with norm one. It can only serve as a
    preconditioner for `(HIN)` after a separate uniform condition-number
    estimate `(QCOND)`, which current operator-scaling theorems do not give
    for the Goldbach tensor.
43. the canonical three-party addition tensor supplies no hidden
    entanglement. On a finite abelian group, local Fourier transforms send
    `1_(x+y=t)` exactly to `sqrt(q)Delta_3(q)`. Its injective and projective
    norms are therefore `sqrt(q)` and `q^(3/2)`, and every connected replica
    invariant reduces to a copy moment. Prime weights become local nonunitary
    maps, while model subtraction restores the original signed arithmetic
    correlation. Orthogonal target labels pay an exact `sqrt(q)` recovery
    factor. A useful `(HIN)` tensor must jointly encode arithmetic and model
    centering before symmetrization.
44. a linear auxiliary branch lift cannot preserve model cancellation and
    create nontrivial multipartite geometry simultaneously. The lift
    `P tensor u-M tensor v` vanishes for every exact model equality `P=M`
    only if `u=v`, when it factors as `(P-M) tensor u`. For branch overlap
    `rho<1`, the pointer-normalized leakage at `P=M` is exactly
    `2sqrt((1-rho)/(1+rho))||P||`; orthogonal labels leak twice the main norm.
    Hence a useful `(HIN)` encoding must center individual arithmetic/model
    coefficients before introducing shared labels.
45. the full weighted addition tensor is also too strong. Its injective norm
    is exactly the supremum of the weighted cyclic Hankel matrices
    `[c_(x,y)z_(x+y)]` and therefore dominates every coefficient spike. For
    every even `q`, `c_(x,y)=(-1)^x` makes all fixed-target coherent sums
    vanish identically, while the injective norm remains `sqrt(q)` and every
    multicopy symmetric-projector value equals the unweighted one by local-
    unitary invariance. Hence the high-order norm must be imposed only after
    nonorthogonal Hardy-feature compression; the resulting two-copy and
    higher-copy targets are exactly `(Z4_N)` and `(RRP)/(HIN)`.
46. three-party replica orientation begins only at five copies. Every
    transitive pair of permutations in `S_m x S_m` is simultaneously
    conjugate to its inverse for `m<=4`. At `m=5` the explicit pair
    `p=(0,2,1,4,3)`, `q=(1,2,3,0,4)` is chiral, and a `3x3x3` tensor gives
    the invariant `414213541-139776i`. The positive symmetric-projector sum
    includes the inverse diagram and keeps only twice the real part. Thus a
    three-party high-order Goldbach attempt gains no genuinely oriented
    complex invariant before five copies, and the naturally real tensor
    still needs a signed five-copy arithmetic correlation estimate.
47. the centered Goldbach--Hankel finite sections pass the exact matrix
    multicopy normalization test. An independently constructed symmetric
    projector agrees with `U_k=h_k(s_i^2)^(1/(2k))` in 960 checks. At 120
    nodes, `U_20/||H_N^G||` is 1.0444, 1.0078 and 1.0124 for
    `N=10^3,10^4,10^5`. Orthogonal arithmetic/model branch lifts instead
    lose factors 11.91, 9.71 and 37.01 over the centered residual and remain
    nonzero when `P_N=M_N`. Thus the viable hierarchy must be applied after
    centering; proving its every-target `2k`-prime bound remains exactly the
    unresolved arithmetic step.
48. exterior/fermionic powers remove repeated replica directions exactly:
    `||wedge^m A||_HS^2=e_m(s_i^2)`. They do not universally control the top
    singular value, because every `m>=2` sector vanishes on an arbitrary
    rank-one spike. The exact surviving dichotomy is
    `s_1<=e_2^(1/4)/sqrt(tau)` when the normalized Frobenius tail is at least
    `tau`. In the 120-node centered sections the tail ratios are 1.220, 0.550
    and 0.688 and the resulting bound factors are 1.128, 1.030 and 1.046.
    This isolates two new proof obligations: an antisymmetric four-prime
    minor estimate and a uniform low-rank-rigidity theorem for the reflected
    Hardy kernel. Neither is currently proved.
49. the generic fermionic rank-one escape has been classified for the exact
    reflected triangular kernel. After diagonal conjugation,
    `C_F(i,j)=(F_i-F_j)1_(j<i)=sum_k d_k u_kv_k^*`, and the selected minor at
    rows `(l-1,l)`, columns `(k-1,k)` is exactly `d_kd_l`. Consequently
    `rank C_F<=1` iff at most one centered increment is nonzero; small exterior
    energy forces the remaining increments to be `l2`-small. The sole
    one-cell Goldbach spike has norm `O(log^2 N/N)=o(delta_N)`. A dimension-
    free approximation by one cell is false, with adjacent spikes producing
    growth about `2sqrt(n)`. The corrected concentration lemma localizes all
    but `2E_L/W` of squared increment mass to `2L-1` cells, and normalized
    assembly gives `(VFC)`. However, the direct unit-cell arithmetic audit at
    `N=10^3,10^4,10^5` exceeds that target by factors 8.75, 66.7 and 614.9;
    96.6--99.7 percent of pair energy remains far separated. Thus raw
    increment exteriorization is rejected. A surviving version must first
    apply Hardy/Mellin/wavelet aggregation and then take exterior powers,
    which restores the unresolved centered interval-prime estimate.
50. mesoscopic aggregation makes that surviving version scale-compatible.
    For `B_N=sqrt(N)(log N)^theta`, `0<theta<1/2`, Brun--Titchmarsh and the
    prime-power count bound each central block by `O(B_N log N/N)=o(delta_N)`.
    Aggregating before exteriorization changes the raw failure ratios to
    0.120, 0.417 and 0.858 at representative blocks 32, 128 and 512 for
    `N=10^3,10^4,10^5`. The resulting candidate is
    `(BFM)`, `W_B=o(delta_N^2B_N/N)`, a fixed-target mesoscopic Goldbach mean
    square not presently implied by GRH or the audited literature. One scale
    does not control intrablock zero-sum terms; it must be model-matched and
    combined with `(PLHF)`, and its Fejer window is stronger than the minimal
    polylogarithmic low-mode requirement.
51. the surviving low additive modes admit an exact Gauss lift to Dirichlet
    characters, but no further dimensional collapse. For prime `q`, the
    first `K<q` restricted additive modes have Gram matrix `qI_K-11^*` and
    eigenvalues `q` and `q-K`. For general `N`, the Gram entries are
    Ramanujan sums and normalized off-diagonal row mass is
    `O(K^2loglog N/N)=o(1)`; 36,082 checks verify reflection parity,
    reconstruction, Gauss sums, composite Gram matrices and rank. Thus
    `K=polylog(N)` makes a power-saving moment error
    summable, but it does not repair the boundary-length, all-even-with-
    principal-term,
    logarithmic-derivative and exact-model mismatches. The reduced theorem is
    `(LC4)`, the parity-sensitive energy of the terminal mode and the first
    `K` smooth Goldbach modes; no audited source proves it.
52. OpenAI's Euclidean spectral-price and adaptive-probing results do not
    turn this low mode count into an estimate. The paper's probes are added
    wire-network links; restriction monotonicity only says that a compression
    has no larger spectral value, and nonzero scalar rescaling is invisible.
    Moreover `A=[[0,MU],[MU^*,0]]` has both diagonal compressions zero and
    norm `M`. Thus the framework can assemble already-bounded modes, but an
    arithmetic amplitude estimate for `(LC4)` must still be supplied.
53. the assumed Dirichlet GRH sharpens the binary Goldbach exceptional set to
    `E(X)<<X^(1/2+epsilon)` in the audited 2026 theorem, but does not make it
    empty. The standard Montgomery statistic controls differences
    `gamma-gamma'` from conjugated variances; the fixed Goldbach product
    `S(alpha-m/N)S(alpha)` instead produces a model-centered sum phase
    `gamma+gamma'`. Thus the narrowed zero-based target is a signed,
    sum-oriented two-zero correlation uniformly over the first
    `polylog(N)` modes, characters and relevant denominators.
54. the sum/difference orientation is not an absolute barrier. Conjugating the
    second character maps `(psi,eta)` to `(conjugate(psi),-eta)`, so
    `gamma+eta` becomes `gamma-eta'` and its zero diagonal is preserved. This
    exact reflection was checked 21,815 times. The closest two-sided
    cross-character pair-correlation theorem still uses scalar residue-class
    weights, not the centered even Gauss vectors, boundary logarithmic derivatives and
    exact model centering of `(LC4)`. The resulting conditional target is the
    weighted reflected pair-correlation large sieve `(RZPC)`.
55. diagonal scalar residue-class data alone still cannot control generic
    Gauss modes after reflection. In the residue Fourier basis it reveals only
    `diag(H)`. The PSD matrices `I` and `v_mv_m^*` have the same diagonal and
    trace, while their quadratic energies on `v_m` differ by `phi(N)`; 7,513
    checks include actual cyclic Dirichlet character tables for prime and
    composite moduli. `O(K^2)` polarization is a sufficient generic repair,
    but not necessary for the actual `(LC4)` energy.
56. a parity audit corrects the earlier nonzero-mode connector. The surviving
    sine is a cumulative-path basis function; integration by parts applies
    `cos(2pi m u)-1` to the split measure. Hence the exact vector is
    `d_m=c_m-c_0` on even characters. For even nonprincipal prime characters,
    `c_m(chi)=sqrt(q)chi(m)epsilon(conjugate(chi))`, so one structured scalar
    statistic per mode still suffices after terminal separation. Even
    orthogonality reconstructs the cosine-minus-one mode, while the old
    odd/sine identity is only an auxiliary side theorem. The corrected target
    is `(ERPC)`. The expanded verifier now passes 65,324 identities.
57. the corrected prime-modulus nonprincipal KLM polynomial is
    `cos(2pi mn/q)+1/(q-1)`. Its `n<=q` diagonal still tends to
    `(1/4)log q`; the tail contributes
    `J_m^cos log q`, where
    `J_m^cos=int_1^infinity cos^2(2pi m u)u^(-3)du`. Carrying the auxiliary
    terms and the KLM zero-tail estimate through gives, under Dirichlet GRH,
    `(ERTKLM)` in the same large-height range. This is a positive zero-pair
    asymptotic after terminal separation, not the needed centered Goldbach
    decay: the terminal mode, exact model matching and fixed-window cross-term
    saving remain open.
58. the terminal mode has an exact KLM-side realization, but it is a
    cross-residue rather than same-residue statistic. If `K_q(a,b)` is the
    two-residue zero-pair matrix, then
    `phi(N)^(-1)sum_a K_N(a,-a)=sum_chi chi(-1)G_(chi,chi)`. At even modulus,
    its unit head is exactly `n+m=N`, and its real part is the even-character
    energy minus the odd-character energy. Same-residue KLM data cannot
    recover this anti-diagonal: `I` and `11^*` have identical diagonals and
    reflection traces zero and one. Large-height averaging also suppresses
    the coherent `t=0` Goldbach head. Therefore the exact remaining zero-mode
    input is a model-centered, height-localized parity-difference law;
    3,456 checks on even cyclic unit groups verify the algebra and support
    identities. The leading-prime long-height difference is
    `O(phi(N)Nlog N)`; composite/imprimitive explicit-formula terms remain.
59. the same zero mode has an exact equivariant spectral-geometric form.
    With `J=T_(-1)` on the residue group and
    `Tw(H)=phi(N)^(-1)sum_b T_bHT_b^*`, cyclicity gives
    `Tr(JTw(H))=Tr(JH)`. The twirl is convolutional, hence
    `Tr(JH)=phi(N)h(-1)`. A finite-propagation or heat-kernel envelope would
    suppress this fixed-point-free antipodal value. But twirling creates
    invariance, not locality: neither GRH nor long-height KLM gives fixed-
    height off-diagonal decay, and OpenAI families 211/231 assume geometric
    or determinantal structure not present here. Thus `(ESL0)` is a new exact
    sufficient interface, not a proof; 7,944 finite checks verify the group,
    heat-trace and propagation identities.
60. the prime-modulus nonzero-mode connector extends algebraically to every
    even composite conductor. For `g=(N,m)`, `N_0=N/g`, a character induced
    from primitive conductor `f` has `c_m=0` unless `f|N_0`; otherwise the
    Hasse--Joris formula expresses `c_m` as an explicit
    `phi(N)/phi(N_0)`, Mobius and primitive-root-number product. Plancherel
    gives `sum_chi|c_m|^2=phi(N)^2`, so the layer split is energy-lossless.
    At `m=0`, only `f=1` survives. The expanded 290,338 checks cover all
    characters for even moduli through 64, including noncyclic unit groups,
    centered-even synthesis and imprimitive conductor sums.
61. the correct path weight is `d_m=c_m-c_0` on even characters, with
    synthesis `phi(N)(cos(2pi mn/N)-1)`. Its principal coefficient is
    main-sized but its pole mean square is lower order. The printed KLM claim
    `R_4=0` is false at `q=4` and `q=6`. Primitive-conductor Mobius inversion
    gives the exact replacement
    `A_N(a;n)=sum_(d|(N,n-a),rad(N/d)|rad(n))phi(d)`. On `n=p^k` this
    collapses to one residue fiber and yields
    `int|R_4|^2<<phi(N)(T/N+1)log^2 N`. Hence Dirichlet GRH does prove the
    corrected all-even-conductor large-height asymptotic `(CEKLM)`. It is
    still positive and uncentered, so it does not imply `(LC4)`.
62. the height descent has a sharp current-method barrier. On every shifted
    window of length `H`, Montgomery--Vaughan gives main
    `phi(N)Hlog N` and error `phi(N)Nlog N` for the corrected
    cosine-minus-one polynomial, so relative control stops at
    `H/N->infinity`. A Dirichlet-kernel example has a coherent point value a
    factor equal to the frequency count above its long mean. Guth--Maynard
    large-value counts, Choi--Kumchev family means, the 2026 conditional long
    `(zeta'/zeta)^k` variance and Banks--Loftus short zero windows all permit
    the selected fixed-height spike or average the wrong family. The missing
    interface is the fixed-window model-centered parity law `(FWKLM)`,
    equivalently a vanishing Carleson-box estimate.
63. the 2026 solution of the Dirichlet-series local embedding problem closes
    the generic unit-window trace inequality for every `p>=2`, but it does not
    remove the arithmetic scale. For the corrected KLM head,
    `||P||_(mathscr H^2)^2~A_m phi(N)Nlog N`, whereas the long-height diagonal
    is `~(3/4)phi(N)log N`. Thus the local Hardy route loses a factor
    `(4A_m/3)N`. Monotonicity `H^p>=H^2` and tensor multiplicativity show that
    neither higher moments nor Strassen regularization lower this per-copy
    cost. The sharpened positive target is a coefficientwise model-centered
    Bohr high-moment saving `(DLE12)`, after which the new embedding theorem
    would transfer the saving to `(FWKLM)`.

These are reductions of the missing theorem, not substitutes for it.

## 6. Latest-source audit

The 22 November 2026 preprint *The mean square of the Goldbach error at every
large endpoint* proves a global lower bound of natural order
`X^2 log^2 X`. It neither disproves slow S nor proves the fixed-growing-modulus
upper allocation `(SRE)`.

The additive fourth-moment theorem gives `X^(5/2)log^100X`. Parseval and the
path spectral split make this a genuine unweighted/high-mode input, but its
scale remains too large for the selected-target threshold and it has no
Green-resolvent or split-prefix weight. The recent claimed elementary Goldbach proof
was rejected because of an invalid subtraction of asymptotics and circular
induction. The reflected-energy preprint assumes unproved `RE` and `(I'_a)`.
OpenAI family 325 supplies dimension-free complete Crouzeix amplification,
but no additive prime estimate on the relevant numerical range. No audited
source proves the fixed-`N`, Hardy-valued, jointly centered covariance.

The OpenAI corpus coverage is reproducible at repository commit
`3344da59991ed94f9ba711217b29c1d760badfa6`: direct parsing gives 730
manuscripts and 375 result families. All catalogue abstracts were screened,
and 21 candidate families involving primes, Fourier/Hilbert analysis,
tensor methods, Euclidean prices, random diagram budgets, or numerical
ranges were classified at theorem/scope level. The coverage certificate is
`openai-corpus-coverage-certificate.md`; it identifies no additional theorem
with the required every-target covariance.

The additional AAK, balanced-realization, bispectral and operator-space
audit is recorded in `cross-disciplinary-system-phase-operator-audit.md`.
It gives a concrete rational-approximation sufficient condition, but no
published theorem supplies its uniform prime-transfer approximation, pole
gap and residue estimates.  The accompanying rank-two family and
translation/cb identities rule out three weaker shortcuts exactly.

The final unclassified suggestion from the order-two audit, a pointed or
vector-state spectral point, is resolved in
`pointed-phase-spectrum-obstruction.md`.  It preserves `(GVS)` as a complex
semiring character, but cannot place it inside Strassen's positive ordered
semiring without discarding coherent cancellation.  This removes a
structural ambiguity; it does not prove the remaining arithmetic estimate.

The higher-order literature changes that structural picture but not the
arithmetic verdict. Christandl--Vrana--Zuiddam and the 2026 higher-order
quantum-functional work provide nontrivial ordinary spectral points, all
scalar-invariant. Cochrane's projective-norm theorem supplies a true
scale-sensitive contractive point, while the 2026 Weinbrenner--Rico--
Goodenough--Yu--Guehne hierarchy identifies the injective norm as a limit of
Euclidean multicopy projection norms. The exact permutation expansion is now
proved in `projective-injective-multicopy-audit.md`; it isolates `(HIN)` but
does not provide its fixed-target prime estimate.

**Audit status:** no external theorem fills the missing input.

## 7. Final verdict

The full requested objective is not achieved:

- R cannot be proved because it is contradicted under the assumed GRH;
- slow S remains logically possible but requires a new every-target binary
  prime covariance theorem not implied by GRH or current tensor spectra;
- ordinary OpenAI/Strassen spectral points cannot recover the required
  absolute scale;
- the contractive spectrum reduces the norm correctly but does not create
  the missing arithmetic estimate.

Further completion requires an external mathematical advance proving at
least one of `(SRE)` with its Hardy-valued lift, `(OMGC)` plus the low and
same-sign frequency estimates, or directly `(FFM)/(PCB-RE)`. Without such an
advance, claiming a proof would be false.
