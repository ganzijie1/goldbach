# Primary-Source Literature Map

## 2026 updates

- Pintz--Althofer, arXiv:2610.15559: under the common zero-location bound
  `Re rho<=theta`, the binary Goldbach exceptional set is
  `O(X^(g(theta)+epsilon))`; full Dirichlet GRH gives exponent `1/2`, not an
  every-target theorem and not an operator bound.
- Grimmelt--Bhowmik, arXiv:2607.27282: current survey and explicit major-arc
  formula; its mean-square/Chebyshev route makes the exceptional-target
  quantifier explicit.
- Qazaqzeh--Rawashdeh, arXiv:2611.09007: withdrawn after flaws were
  identified; its displayed Big-O upper bound never implied positivity.
- Slothouber, Hexagon 2611.00834v2: natural boundary for the Goldbach
  generating series under stated hypotheses; global analytic structure does
  not imply coefficientwise positivity.
- Vynohradov, Hexagon 2611.00885v1: under RH, a Goldbach number in every
  interval of length `2 log^2 x`; the positive zero-kernel energy is averaged
  and has no known single-site transport principle.
- Sawin--Shusterman, Annals of Mathematics 196 (2022), and Kowalski's
  Bourbaki survey: function-field parity is broken through polynomial Mobius
  identities, trace functions, and Frobenius cohomology, not by GRH alone.
- Lichtman--Drappeau, arXiv:2309.08522: level of distribution `66/107` gives
  the upper bound `G(a)<=(3.3907+o(1))Pi_a(a)`, not a positive lower bound.
- Gou--Wang--Xu, arXiv:2611.18825: Dirichlet GRH plus a primitive-character
  `2/2` Ratios Conjecture gives every-even-`N` Goldbach asymptotics with error
  `N^(1-omega_D+epsilon)`. At maximal `omega_D=1/2` this proves conditional
  Goldbach but not the polylogarithmic square-root Li-Liu operator bound.
  Their formulas (3.10)--(3.17) prove an asymptotic for every fixed compact
  product weight `f(m/N)g(n/N)`. This contains every central scalar Goldbach
  weight and, for any fixed `omega_D>0`, the compact Hardy feature bridge
  upgrades it to conditional projected slow S. Appendix A's qualitative
  ratios variants do not remove the positive saving from the Goldbach
  character argument.
  Their zeta-ratios prime-pair theorem is only for each fixed shift `h`.
  Full S requires the growing family `h=kN<=X`; even a hypothetical uniform
  square-root error summed absolutely over those shifts fails from scale
  `X=N^2` onward. A collective shift-covariance estimate is still required.
- OpenAI, *Ordinary two-point correlations of multiplicative functions*
  (2026): proves ordinary two-point Chowla with an absolute logarithmic-saving
  exponent for fixed affine forms; the source explicitly disclaims uniformity
  when affine coefficients grow with the cutoff.
- Jared Duker Lichtman, arXiv:2611.28392: improves ordinary binary Chowla to
  `X/(log X)^(1-epsilon)` for every fixed shift; no shift range growing to the
  Goldbach scale is stated.
- Jizhou Guo, arXiv:2608.23500: logarithmically averaged Chowla uniformly for
  polylogarithmic shifts, still far below shifts of order `X`.
- Scott D. Hughes, arXiv:2609.28526: effective affine-height dependence for
  logarithmic averages, with tower thresholds that do not reach determinant
  size `X`.
- Banks--Shparlinski, arXiv:2506.08787: ternary Mobius sums with arbitrary
  bounded weights on two variables. Under Dirichlet GRH their linear third
  variable gives an `H^(7/8+o(1))` factor, hence an `H^(-1/8+o(1))` gain
  over the trivial ternary mass. They explicitly identify `H=1` as the
  unresolved binary Chowla boundary.
- Mangerel, arXiv:2404.12117: proves the reflected Liouville convolution is
  strictly below its extremal trivial value for every sufficiently large
  target, but not the conjectural `o(N)` cancellation.
- Mangerel, arXiv:2412.17199: under Dirichlet GRH, every Liouville sign
  pattern occurs for the reflected pair `(n,N-n)` (quantitatively for prime
  targets) using Pierce expansions and modular dilation symmetry. The
  dilation does not preserve the sparse Li--Liu prime/semiprime certificate;
  the missing certificate-invariance estimate `(PCT)` is audited separately.
- Cantarini--Gambini--Zaccagnini, arXiv:2603.10241: explicit formulas for
  weighted averages of additive Liouville/Mobius convolutions; no every-`N`
  binary estimate.

Only results with a concrete route to the Li-Liu residual are listed as active
candidates. The links are to author, journal, institutional, or arXiv sources.

## Smooth factors and upper-bound sieve

- Richard Arratia, A. D. Barbour, and Simon Tavare, *The
  Poisson--Dirichlet Distribution and the Scale-Invariant Poisson Process*,
  Combinatorics, Probability and Computing 8 (1999), 407--416:
  https://www.columbia.edu/cu/simontavare/STpapers-pdf/ABT99a.pdf

  For intensity `dx/x`, the sum of the points in `(0,1]` has density
  `exp(-gamma)rho`; Dickman's function satisfies `rho(u)=1` on `[0,1]`.
  These are the normalization facts used in
  `rough-channel-finite-scale-mean.md` and the low-frequency check in
  `mellin-dilation-spectrum.md`.

- Dimitris Koukoulopoulos, *The Distribution of Prime Numbers*, AMS
  preliminary author version, Chapters 17--21:
  https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf

  Chapter 21 gives the Selberg `Lambda^2` upper-bound sieve used for the two
  affine prime forms after parameterizing `rq+s ell=N`. The local root count
  is computed directly in `rough-smooth-coefficient-split.md`; the source is
  used only for the general upper-bound sieve mechanism, not for a Goldbach
  asymptotic. Chapter 25 supplies the multiplicative large-sieve theorem used
  in `extreme-aspect-large-sieve-connector.md`.

  Theorem 18.11(a), proved in Chapter 19, is also used in
  `long-line-pfree-fundamental-lemma.md`.  On a solution interval of length
  `L`, it removes an entire determinant-free prime batch up to `z` whenever
  `log L/log z` tends to infinity.  The note keeps the level remainder
  `O(D log D)` explicit and does not apply the theorem at the full
  `z asymp sqrt(N)` parity boundary.

## Tensor spectra

1. Volker Strassen, *The asymptotic spectrum of tensors*, J. reine angew.
   Math. 384 (1988), 102-152.
   The source of the preordered-semiring spectrum. Its restriction order
   permits arbitrary local linear maps, which causes the scalar-orbit
   obstruction proved in `ScalarSpectrumInvariance.lean`.

2. OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, source
   repository commit `3344da59991ed94f9ba711217b29c1d760badfa6`.
   The Euclidean price measures party placement and shared-label routing. It
   does not measure coefficient amplitude or singular values.

3. Jeroen Zuiddam, *The asymptotic spectrum of tensors and the exponent of
   matrix multiplication*, arXiv:1709.07851.
   Provides universal spectral points in the ordinary restriction theory;
   these inherit the same scale invariance and therefore cannot by themselves
   bound `||T_N||`.

## Character and automorphic averages

4. W. Duke, J. Friedlander, and H. Iwaniec, *Bilinear forms with
   Kloosterman fractions*, Inventiones Mathematicae 128 (1997), 23--43.
   Author PDF: https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf

   The arbitrary-coefficient estimate
   `(a+MN)^(3/8)(M+N)^(11/48+epsilon)` is the input for both the balanced
   and the new rectangular connector. Optimizing Vaaler's degree gives the
   normalized bound `A^(-1/11)B^(5/66+epsilon)` up to the aspect boundary
   `B=A^(6/5)`; see `moderately-unbalanced-dfi-connector.md`.

5. J. Friedlander and H. Iwaniec, *Asymptotic sieve for primes*, Annals of
   Mathematics 148 (1998), 1041--1065.
   https://arxiv.org/abs/math/9811186

   The paper's extra bilinear axiom `(B)` is the parity-breaking input, not a
   consequence of the fundamental lemma.  The authors explicitly note that
   the corresponding condition is unknown for the twin-prime sequence.  In
   the present problem it becomes a reflected Mobius--von Mangoldt sum; see
   `asymptotic-sieve-operator-audit.md`.

5. Brian Conrey, Henryk Iwaniec, and Kannan Soundararajan, *Asymptotic Large
   Sieve*, arXiv:1105.1176; J. reine angew. Math. 685 (2013), 209-244.
   Primary link: https://arxiv.org/abs/1105.1176

   This is the closest established philosophy to the centered character-frame
   inequality: it replaces a general large-sieve upper bound by an asymptotic
   formula for special bilinear forms in primitive characters. Its stated
   setup averages over a family of moduli. Li-Liu requires a fixed modulus
   `N`, every sufficiently large even `N`, and uniformity over the whole Hardy
   unit ball. Therefore the published theorem cannot be inserted directly.

6. Matthew P. Young, *The fourth moment of Dirichlet L-functions*, Annals of
   Mathematics 173 (2011), 1-50.
   Primary link:
   https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n1-p01-p.pdf

   The paper gives a concrete use of the Kuznetsov formula to obtain
   cancellation and separate variables in Kloosterman sums. Relevance to
   Li-Liu is conditional on first deriving Kloosterman sums from the three
   residual edge families. That transform has not been established.

7. Valentin Blomer, Etienne Fouvry, Emmanuel Kowalski, Philippe Michel, and
   Djordje Milicevic, *Bilinear forms with Kloosterman sums and applications*,
   Annals of Mathematics 186 (2017), 413-500.
   Primary link: https://annals.math.princeton.edu/2017/186-2/p02

   Supplies strong cancellation in bilinear Kloosterman forms. Again, the
   present gap is not the availability of a Kloosterman estimate but the
   derivation of a compatible bilinear form from the fixed-modulus Hardy
   residual.

8. Michael Rubinstein and Peter Sarnak, *Chebyshev's Bias*, Experimental
   Mathematics 3 (1994), 173-197,
   https://doi.org/10.1080/10586458.1994.10504289.
   Their Grand Simplicity Hypothesis is separate from GRH and controls linear
   relations among ordinates of Dirichlet `L`-zeros. Li-Liu's zero-pole lower
   bound likewise depends on aggregate multiplicities at a common ordinate.
   Full Grand Simplicity is not shown to be necessary or sufficient for R, but
   the comparison confirms that GRH alone contains no such family-level
   spacing information.

9. Travor Zihao Liu, *Pair correlation of L-zeros and Hooley's conjecture*,
   hexagon:2611.00509v1 (2026).
   Primary link: https://hexagonmath.org/2611.00509v1

   This is the closest fixed-modulus zero/prime correspondence found. For one
   prime conductor it identifies the scalar zero form factor with smooth
   Hooley variance, proves the ramp `|alpha|<1`, and shows that the plateau is
   equivalent to Smooth Hooley. Its extension to `|alpha|<2` assumes GRH plus
   smooth Hardy-Littlewood. It still does not imply Li-Liu R: it uses all
   primitive characters and the difference channel, whereas Li-Liu uses odd
   characters and hence a signed difference-minus-sum channel; the latter
   contains `n+m=N`. It also treats each fixed test weight rather than the
   largest eigenvalue over the Hardy unit ball. See
   `fixed-prime-pair-correlation-bridge.md`.

   Averaging the paper's per-character explicit formula only over odd
   characters does derive the correct signed scalar variance. However, the
   available `O(x)` precision cannot resolve the Goldbach channel, which is
   itself of order `x` at `x around q`.

10. Sun-Kai Leung, *Moments of primes in progressions to a large modulus*,
    Forum Mathematics 38 (2026), 555--574.
    Primary link: https://doi.org/10.1515/forum-2024-0292

    Under a uniform `q`-variant prime `k`-tuple conjecture, this computes
    scalar residue-class moments in the range
    `X^(1-2delta/(K+3))<=phi(q)<=X/log X`. Substituting `q=N`, `X=N^j`
    does not reach `j=2`, and the theorem has neither the reflected Hankel
    channel nor the functional Hardy cutoff process. See
    `periodized-toeplitz-hankel-covariance.md`.

11. Allison Lewko and Mark Lewko, *A variational
    Barban--Davenport--Halberstam theorem*, J. Number Theory 132 (2012),
    2020--2045.
    Primary link: https://doi.org/10.1016/j.jnt.2012.02.007

    The variational estimate controls multiple cutoff points and is therefore
    closer to the cumulative Hardy process than ordinary BDH. It still
    averages over moduli and does not give an every-`N` reflected fourth
    moment.

12. Wren Aquila, *Conditional results at N-p: higher divisor sums,
    band-prime cofactors, and a conditional reduction* (2026).
    Primary link: https://hexagonmath.org/pdf/2611.00959v1

    Hypothesis RE controls an `l2` square over reflected cofactors in
    `N-mn=ah`, with arbitrary bounded scalar outer coefficients in the
    minor-arc comparison and a rough Mobius coefficient in the major-arc
    bound. It is explicitly unproved. Conditional on RE, direct duality gives
    the scalar clean-edge Type-II estimate recorded in
    `reflected-re-to-spectral-audit.md`. The paper does not provide the
    dimension-free, periodized matrix amplification required for slow S and
    retains a second unproved input `(I'_a)` in its scalar Goldbach reduction.

## Expansion and graph spectra

13. Jean Bourgain, Alex Gamburd, and Peter Sarnak, *Affine linear sieve,
   expanders, and sum-product*, Inventiones Mathematicae 179 (2010), 559-644.
   Li-Liu cite this source. Expansion can provide spectral gaps for suitable
   finite group actions, but the congruence graph extracted from `T_N` still
   has unbounded scale, signed complex weights, and a continuous Beta-model
   subtraction. A group-action representation preserving those features is
   not yet known.

14. Omer Angel, Joel Friedman, and Shlomo Hoory, *The non-backtracking spectrum
   of the universal cover of a graph*, arXiv:0712.0192.
   Primary link: https://arxiv.org/abs/0712.0192

   Nonbacktracking operators organize closed walks and can reduce immediate
   reversals. Their spectral-radius theorems do not apply directly to the
   dense deterministic complex-weighted congruence kernel. The useful part is
   the walk bookkeeping, not an off-the-shelf radius bound.

## Hardy commutators

15. Shaoguang Shi, Zunwei Fu, and Shanzhen Lu, *On the compactness of
    commutators of Hardy operators*, Pacific J. Math. 307 (2020), 239-256.
    Primary link: https://doi.org/10.2140/pjm.2020.307.239

    This paper characterizes compact commutators of the classical Hardy
    operator using central VMO, building on boundedness characterizations by
    central BMO. The exact Goldbach compression is also a Hardy commutator,
    but with two reflected `N`-dependent weights and a different kernel.
    Therefore the published theorem is a structural guide, not an applicable
    estimate. The required extension must be quantitative at the shrinking
    `delta_N` scale; see `goldbach-hankel-compression.md`.

## Operator determinants

Li-Liu already realize `X_N` as the Fredholm determinant of `T_N^2`. Generic
trace-ideal determinant bounds only reuse `Tr(T_N^2)=||T_N||_HS^2`; they cannot
create the missing cancellation. Fredholm theory is therefore a conversion
tool, not the source of the required arithmetic estimate.

## Hankel approximation, systems, and phase invariants

16. V. M. Adamyan, D. Z. Arov, and M. G. Krein, finite-rank approximation of
    Hankel operators; accessible theorem account in *Hankel operators, best
    approximations, and stationary Gaussian processes*.
    Primary link:
    https://www.mathnet.ru/links/9aa1933411d304fb2517f97284987b36/rm3464_eng.pdf

    AAK identifies Hankel singular numbers with best finite-rank Hankel or
    meromorphic approximation errors.  For the Goldbach target this becomes
    useful only after adding a uniform stable realization.  Exact Hankel
    rank two is not enough: poles at distance `1/N` from the unit circle can
    retain a main-sized coefficient of the squared transfer function.

17. Keith Glover, Ruth F. Curtain, and Jonathan R. Partington, *Realisation
    and Approximation of Linear Infinite-Dimensional Systems with Error
    Bounds*, SIAM J. Control Optim. 26 (1988), 863--898.
    Primary link: https://doi.org/10.1137/0326049

    Balanced realization controls transfer and impulse-response errors from
    Hankel data.  It reduces state complexity but does not force a delayed
    cascade output to cancel.  The exact sufficient pole-gap certificate is
    `(SRAC)` in `cross-disciplinary-system-phase-operator-audit.md`.

18. H. Bartelt, A. W. Lohmann, and B. Wirnitzer, *Phase and amplitude
    recovery from bispectra*, Applied Optics 23 (1984), 3121--3129.
    Primary link: https://doi.org/10.1364/AO.23.003121

    Bispectral recovery preserves third-order phase information but is
    translation invariant.  Translation changes a named fixed-total
    convolution from `R_f(N)` to `R_f(N-2a)`.  An arithmetic origin anchor
    is therefore indispensable, after which estimating the bispectrum is a
    new third-order prime-correlation problem rather than an automatic route
    to cancellation.

## Information theory and hyperuniformity

19. Alex Cowan, *The relative entropy of primes in arithmetic progressions is
    really small*, arXiv:2504.20691.
    Primary link: https://arxiv.org/abs/2504.20691

    The paper gives strong finite-range evidence that prime residue counts
    have much smaller terminal KL entropy than an iid uniform multinomial.
    The proved result is a left-tail theorem for the multinomial comparison,
    not a growing-modulus arithmetic entropy bound. Scalar KL also does not
    control the normalized character `chi^2` energy or correlations between
    cutoffs; see `prime-residue-entropy-to-gram-audit.md`.

20. Salvatore Torquato and Frank H. Stillinger, *Local density fluctuations,
    hyperuniformity, and order metrics*, arXiv:cond-mat/0311532.
    Primary link: https://arxiv.org/abs/cond-mat/0311532

    Hyperuniformity correctly identifies the needed type of suppressed
    long-wave fluctuation. The slow-S bridge needs the stronger class with
    Green-integrable structure factor, together with a matrix-valued and
    fixed-modulus arithmetic transfer; a terminal count statistic does not
    provide it.

21. Eric A. Carlen, *A remainder term for Holder's inequality for matrices
    and quantum entropy inequalities*, arXiv:1605.04581.
    Primary link: https://arxiv.org/abs/1605.04581

    Quantum Pinsker gives a valid sufficient implication from normalized
    matrix relative entropy to trace norm and hence operator norm. Applied to
    `A_N,B_N`, it yields `(QRE)=>(DFG)`, but proving `(QRE)` is a new
    operator-valued binary-prime theorem rather than a consequence of scalar
    residue entropy.

22. Diala Hawat, Guillaume Gautier, Remi Bardenet and Raphael
    Lachieze-Rey, *On estimating the structure factor of a point process,
    with applications to hyperuniformity*, arXiv:2203.08749.
    Primary link: https://arxiv.org/abs/2203.08749

    The paper clarifies what finite-data structure-factor diagnostics can
    establish statistically. It reinforces the distinction between an
    empirical low-frequency diagnostic and a uniform arithmetic theorem at
    the moving Green scale.

23. Salvatore Torquato, Ge Zhang and Matthew de Courcy-Ireland, *Hidden
    multiscale order in the primes*, arXiv:1804.06279.
    Primary link: https://arxiv.org/abs/1804.06279

    Conditional on Hardy--Littlewood prime-pair asymptotics, primes in
    dyadic-scale intervals have dense rational Bragg peaks and class-II
    hyperuniformity. The effective linear ramp is Green-critical, and the
    statistic is `|F|^2` rather than the fixed-total complex square `F^2`.
    The paper itself identifies unresolved minor-arc control and notes the
    sum-versus-difference distinction.

24. Amalia Culiuc and Sergei Treil, *The Carleson embedding theorem with
    matrix weights*, arXiv:1508.01716; Stefanie Petermichl, Sandra Pott and
    Maria Carmen Reguera, *A matrix weighted bilinear Carleson lemma and
    maximal function*, arXiv:1811.05838; Komla Domelevo, Stefanie Petermichl
    and Kristina Ana Skreb, *Failure of the matrix weighted bilinear Carleson
    embedding theorem*, arXiv:1906.08715.

    These works provide matrix testing/embedding machinery but also show why
    its dimension and conditioning cannot be suppressed. For slow S the
    dimension-free useful statement is the scalar block majorant `(BAS)`,
    whose summable off-diagonal decay remains arithmetic.

25. Lasse Grimmelt and Jori Merikoski, *Twisted correlations of the divisor
    function via discrete averages of `SL_2(R)` Poincare series*,
    arXiv:2404.08502; Zongkun Zheng, *Primes in simultaneous arithmetic
    progressions*, arXiv:2512.22798.

    The first source gives a fixed-modulus arbitrary-periodic-weight
    `l2` estimate for shifted divisor correlations using determinant orbits;
    the second applies automorphic/Kloosterman dispersion to primes under
    averaged, factorable modulus weights. Together they give a concrete model
    for `(PAO)`, but neither provides the fixed-sum zero-label prime orbit or
    an every-modulus matrix-valued theorem.

26. Florin P. Boca and Maksym Radziwill, *Limiting distribution of
    eigenvalues in the large sieve matrix*, arXiv:1609.05843; Alexandre de
    Faveri, *Optimal large sieve for fixed order characters*,
    arXiv:2610.04045.

    The first source shows that the classical Gram spectrum remains
    nondegenerate at critical aspect ratio. The second improves conductor-
    averaged fixed-order character sieves. Neither is a centered every-fixed-
    modulus approximation. Hilbert amplification preserves the scalar norm
    exactly, so the required strengthening is `(CALS)`, not a formal
    operator-valued version.

27. Matthias Christandl, Peter Vrana and Jeroen Zuiddam, *Universal points
    in the asymptotic spectrum of tensors*, arXiv:1709.07851; Keiya Sakabe,
    Mahmut Levent Dogan and Michael Walter, *Strassen's support functionals
    coincide with the quantum functionals*, arXiv:2601.21553.

    The first constructs universal quantum spectral points from marginal
    entropy and entanglement polytopes; the second proves the support and
    quantum functionals coincide. All are ordinary restriction points and
    therefore invariant under nonzero scalar multiplication. The
    quantum/amplitude product-semiring audit proves that exact positive
    scalarization cannot restore scale without discarding the quantum
    coordinate.

28. Alonso Botero, Matthias Christandl, Thomas C. Fraser, Itai Leigh and
    Harold Nieuwboer, *On quantum functionals for higher-order tensors*,
    arXiv:2604.18283; Josh Alman, Baitian Li and Kevin Pratt, *The edge of the
    asymptotic spectrum of tensors*, arXiv:2604.01386.

    These papers prove that additional higher-mode spectral points exist and
    connect edge functionals to quiver Harder--Narasimhan filtrations. The new
    points remain scalar-invariant. Raw quiver capacity retains scale but is
    determinant-like and fails to upper-bound operator norm.

29. Robert Cochrane, *Nuclear Norm Under Tensor Kronecker Products*,
    arXiv:2001.07202; Shmuel Friedland and Lek-Heng Lim, *Nuclear Norm of
    Higher-Order Tensors*, arXiv:1410.6072.

    Tensor nuclear norm is a genuine scale-sensitive contractive spectral
    point: it is additive on direct sums and multiplicative on vertical
    tensor products. On the natural Goldbach lifts it reduces exactly to
    `l1`, `l2,1`, or trace norm, so it asks for a stronger estimate than the
    desired operator bound.

30. Lisa T. Weinbrenner, Albert Rico, Kenneth Goodenough, Xiao-Dong Yu and
    Otfried Guehne, *Complete Hierarchies for the Geometric Measure of
    Entanglement*, arXiv:2601.23243.

    Their multicopy symmetric-projector hierarchy converges to the injective
    tensor norm. Expanding the projectors gives the exact positive replica
    average `(MC4)`, producing the sufficient high-order condition `(HIN)`.
    Growing dimensions prevent use of convergence without explicit bounds.

31. Calin Chindris and Harm Derksen, *The capacity of quiver
    representations and Brascamp--Lieb constants*, arXiv:1905.04783.

    Quiver capacity detects semistability and factorizes along appropriate
    decompositions. For one square Kraus operator it is `|det A|^2`, so it
    cannot control the top singular value. A useful scaling route would need
    the additional condition-number theorem `(QCOND)`.

## Current ranking

1. Fixed-modulus connected four-zero covariance with a quadratic ramp,
   organized locally as `(MEI)/(BAS)`.
2. A genuine higher-order Goldbach encoding satisfying the multicopy
   injective estimate `(HIN)`, preferably through cancellation in `(MC4)`.
3. A reflected-prime `SL_2`/Poincare orbit identity leading to `(PAO)`.
4. A parity-projected, moving-frequency Ratios theorem for the complete Hardy
   window.
5. A genuinely centered fixed-modulus large sieve `(CALS)`, not a formal
   Hilbert amplification.
6. AAK/balanced realization only if one can prove `(SRAC)` with a uniform
   pole gap and controlled residues for the centered prime transfer function.
7. Weighted graph and nonbacktracking language for diagram organization.
8. Spectral geometry, de Branges theory, tropical spectra, translation-free
   bispectra and bare operator-space projections remain inactive
   until they produce a concrete inequality for `C_N(h)` or the cyclic kernel
   integral.
