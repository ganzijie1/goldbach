# Verification Report, 27 November 2026

## Scope

This report supersedes the executable-count summary in
`verification-report-2026-11-26.md`.  The earlier report remains a historical
record.

## 28 November continuation: punctured cumulant kernel

The new verifier passes 116 checks.  It certifies the ordered-distinct
fifth-product identity, its seven-term Newton/Mobius expansion, the positive
square-free Veronese Gram factorization and the exact punctured row-Gram
formula.  It also reproduces diagnostics in which the full kernel is
`10^3--10^4` smaller than the sum of the seven channel norms.

This proves `(PCE5)=(PRF5)` as an exact reformulation and rules out termwise
triangle inequality as a proof strategy.  It does not prove the uniform
cumulant large sieve `(PCE5)`.

- `punctured-fivefold-cumulant-kernel.md`:
  `BCB7055B76621812070D2A7853F30EBF2193585F2865E1C0103F8D66AECF1835`
- `verify_punctured_fivefold_cumulant_kernel.py`:
  `F44208B642D19B0C57F2895C95DD4BF139137B2B4FF4730624CE670EF8D1A85E`

## 28 November continuation: fivefold reciprocal-sum normal form

The new verifier passes 35,121 checks.  It directly expands the
Kloosterman rows, their five-dimensional additive Fourier transforms, the
zero and nonzero reciprocal-sum fibre counts, the all-`t` and nonzero-`t`
row Gram matrices, the coefficient extension factorization and both
collision budgets.

The exact transform is

`hat(Gamma_h)(xi)=q^(-1)+1_(S!=0)e_q(-h/S)`,
`S=sum_j xi_j^(-1)`,

on the dense frequency torus.  This proves the normal form and the one-way
reduction `(PRF5)=>(OCF6)`.  It does not prove the punctured short-box
large-sieve estimate `(PRF5)`; the unpunctured version is explicitly
excluded because Wick coordinates dominate it.

- `kloosterman-fivefold-reciprocal-sum-normal-form.md`:
  `7C46C4A0AACA7922A7DE101B0D5F99777EBBAD8A670C6AC3595CCC6EAD40E29F`
- `verify_kloosterman_fivefold_reciprocal_sum.py`:
  `CAF7C1AE2CADE1A9B9DE3C4B94B8601F25063B0295D8D0E89AD22616EFD4620B`

## 28 November continuation: one--five connected flattening

The new verifier passes 139 checks.  It certifies the one-leg versus
five-leg flattening inequality, the exact row-Gram identity, the Schur
implication from `(OFC5)` to `(OCF6)`, the endpoint exponent
`H^(5/2)q^(-5/2)=q^-2`, and four finite-field diagnostics through
`q=5003`.  The diagnostics support the normalization but do not prove the
uniform estimate.

The adjacent local-interface, Gauss diagonal-spreading, Kloosterman
`2->6`, and Mohammadi applicability verifiers were rerun.  Together the
five programs passed 1,629 checks.  The local implication graph now records

`(OFC5) => (OCF6) => (K26) => (TIF6)`

with no reverse edge and no ungated path to slow Hypothesis S.  `(OFC5)`,
`(OCF6)`, `(K26)`, all higher fixed-replica analytic estimates and the six
global assembly gates remain open.

- `connected-sixfold-one-five-flattening.md`:
  `D5021CBE6D7FA3A538A8100289742BF5B680B3CDE21E3AF1DE6E4D8193166855`
- `verify_connected_sixfold_one_five_flattening.py`:
  `448947DDDF514D83D0779EFDD1F812ED1E6074366DD64983CBD9B95ADBBF06B7`
- `local-tensor-to-slow-s-interface.md`:
  `6B6C158C0180EF8D2425D91178AC52588E5825287E16EC39B1F6C8F8C8A2016E`
- `verify_local_tensor_to_slow_s_interface.py`:
  `A83F778B3AD132FF8C13B390DA1EF65C7BB5CEA53E8DCE77D872C32C69A4D004`
- `README.md`:
  `324AE4ADF9C202A0BFC8EF2C00008A7FE4D1DF8015C9586B30ECB949FC202F25`
- `requirements-matrix.md`:
  `2D3142A2C49423866C52DA10576652E31D227B5B87FBC7AD1E733795E4A795F3`
- `proof-frontier-certificate.md`:
  `2844B4508B5ECC28437853D09B2B0E40F0EA35DD9ED490BCD5CD7402B87C152C`
- `current-2026-literature-audit.md`:
  `7BBC027A3532539452FE48AE0D77FC350A900A7F588817562FA0D3BFD56A5203`
- `mohammadi-small-box-kloosterman-applicability.md`:
  `6500C5EA240A8D1194963447690CA2295DB11EBD45291CD56D6A6B13402AB0AA`
- `verify_mohammadi_small_box_applicability.py`:
  `FFA70D270D03D15B64C9BD5D42E62CB1A070BA79F1CB31AFB289B68DB74C5B9B`

The current top-level package contains:

- 242 Markdown research documents, including this report;
- 161 Python programs;
- 154 `verify_*.py` programs.

## Fresh regression

The 116 programs then present were run in one fresh regression:

`116/116 verification programs passed`.

The two affected verifiers were rerun after the final exact-norm
strengthening and also passed.

The subsequently added weighted-Hardy, fixed-weight scaling, three
Campanato, Green--sine, fixed-mode, terminal-gauge, two-anchor,
semicircle--Bessel and reverse-norm verifiers passed separately. Thus every one of the 127 then-current verification programs passed in this fresh verification
sequence through the reverse-norm theorem. The subsequently added
fixed-pair character-supertrace verifier also passed, so every one of the
128 then-current verification programs had passed in this verification
sequence. The fixed cosine/root-number verifier subsequently passed all
145,702 checks. The two-ratios parity-inversion verifier then passed 216,000
checks. The primitive-projector and reciprocal-tradeoff verifiers then passed
794 and 812,730 checks respectively, so all 132 current verifiers have now
passed. The sequential-transfer expander verifier subsequently passed
57,816 checks. The non-abelian amplification range verifier then passed
4,142,739 checks. The reciprocal-Fourier, completion-polytope and
multiplier-barrier verifiers subsequently passed 965, 4,060,315 and 1,037
checks. The coefficient-sensitive Type-II verifier then passed 112,047
checks. The connected Schatten/alignment verifier subsequently passed 1,822
checks, and a full fresh package regression passed `139/139` programs in
588.7 seconds. The Mobius reciprocal Fourier-support verifier then passed 26
checks, so all 140 current verifiers have passed in this verification
sequence. The Mobius-frequency Gauss diagonalization verifier subsequently
passed 2,130 checks, so all 141 current verifiers have passed.
The Gauss-phase moment-range and perfect-autocorrelation verifiers then
passed 68 and 500 checks, so all 143 current verifiers have passed in this
verification sequence.
The Gauss-derivative Jacobi bridge verifier subsequently passed 7,339
checks, so all 144 current verifiers have passed in this verification
sequence.
The reciprocal-difference energy and Jacobi--Wiener--Khinchin verifiers then
passed 2,773 and 834 checks, so all 146 current verifiers have passed in this
verification sequence.
The character-shift zero-mode audit subsequently passed 2,016 checks, so all
147 current verifiers have passed in this verification sequence.
The Mobius--trace completion range verifier then passed 1,081 checks, so all
148 current verifiers have passed in this verification sequence.
The GRH progression ultra-long tail verifier subsequently passed 1,626
checks, so all 149 current verifiers have passed in this verification
sequence.
The toric four-variable Fourier-duality verifier then passed 14,020 checks,
so all 150 current verifiers have passed in this verification sequence.
The five-variable Kloosterman-activation verifier subsequently passed
12,804 checks, and the Heath--Brown hyper-Kloosterman verifier passed
89,469 checks, so all 152 current verifiers have passed in this verification
sequence.
The Heath--Brown Type-III range-polytope verifier then passed 659,214
checks, so all 153 current verifiers have passed in this verification
sequence.
The partial-completion incidence verifier subsequently passed 198,393
checks, so all 154 current verifiers have passed in this verification
sequence.

All 161 Python files compile with `py_compile`.  No Markdown or Python merge-
conflict marker was found.

The forty-four new verifiers add:

- 22,993 Feshbach, rank-one harmonic, trace-zero, calibration, chiral-
  dilation and relative-Hodge checks;
- 1,822 connected Schatten-cycle, prime-power polynomial-alignment,
  full-scale Kloosterman-correlation and `+ab`-shift exponent checks;
- 26 Mobius reciprocal Fourier-support, modulation, Parseval and full
  Kloosterman-matrix spectrum checks;
- 2,130 multiplicative-character, Gauss eigenvalue, exact bilinear assembly,
  product-convolution and tensor-phase checks;
- 68 root-number reconstruction, moment-error exponent and reciprocal-range
  checks;
- 500 Gauss perfect-autocorrelation, flat dual-transform, character-shift,
  tensor-factorization and aligned-saturation checks;
- 7,339 Gauss-derivative, fractional-linear Fourier, Jacobi-kernel,
  character-shift amplification and exceptional-spectrum checks;
- 2,773 reciprocal-difference, balanced-fiber, additive-Fourier and weighted
  multiplicative-energy checks;
- 834 fiber-autocorrelation, Wiener--Khinchin, double-Fourier flatness and
  extremizer checks;
- 2,016 complete character-shift, Fourier-filter, zero-mode, subgroup-
  annihilator and full-shift equality checks;
- 1,081 prime trace-function range, Mellin-budget and raw outer-normalization
  exponent checks;
- 1,626 all-modulus progression-tail, Mellin-threshold and persistent-short-
  block checks;
- 14,020 four-variable toric Fourier, exact dual-phase, intermediate-fiber
  and boundary-frequency checks;
- 12,804 five-variable Kloosterman activation, Weil-scale, exact Gram and
  boundary-frequency checks;
- 89,469 Heath--Brown Mobius identity, general monomial completion,
  hyper-Kloosterman, Mellin-spectrum and boundary-frequency checks;
- 659,214 Heath--Brown factor-simplex, Type-III side-region, central-core
  and `rho=3/4` threshold checks;
- 198,393 partial-completion product-incidence, intermediate-orthogonality
  and exact Mobius-reconstruction checks;
- 84,049 trace--exterior--entropy connector checks;
- 81,424 odd-trace--exterior connector checks at orders `3,5,7,9`;
- 28,400 cubic rank-one cycle, exterior Gram-determinant, reflection and
  arithmetic/model branch-cancellation checks;
- 13,780 finite-order stopped-word, exterior-polarization, priority-label and
  centered-projection checks;
- 37,025 reflected cumulative-path, cubic-simplex, terminal-ramp and
  low/high perturbation checks;
- 61,010 reflection-folded cubic and tail-product checks;
- 98,000 tail rank-two, exterior determinant, mean--variance and terminal-
  trace checks;
- 25,000 complete Volterra-minor order and one-dimensional collapse checks.
- 264,012 terminal-weight scaling, symmetry, positivity, convergence and
  quadrature checks.
- 133,269 Volterra block, cross-minor, upper-rank and trace--exterior norm
  checks.
- 884,952 three-channel, discrete Volterra factorization, min--max Gram and
  quantitative block-equivalence checks.
- 743,702 weighted Volterra commutator, skew-rank-two, density-domination and
  two-channel block checks.
- 1,007,584 normalized weighted-Hardy, prefix, adjoint-tail and singular-norm
  testing checks.
- 180,413 exact dilation, moving-cutoff convergence, discrete unitary scaling
  and fixed-prefix-mass checks.
- 222,541 fixed-shell mass, Campanato block and geometric Schur checks.
- 2,089,329 shell mean--variance, nearest-neighbor telescope and all-pairs
  collapse checks.
- 270,060 annular density-domination, mixture-variance and single-statistic
  checks.
- 134,008 Brownian-bridge Green, sine-spectrum, cumulative-variance and
  scale-sensitive total-variation-tail checks.
- 304,102 positive-mode, double-compactness, scaled-tail and stress-sequence
  checks.
- 120,028 terminal weighted-mean, variance-anchor, endpoint-tightness and
  gauge-stress checks.
- 180,040 endpoint/midpoint anchor, terminal-collapse and atom-stress checks.
- 40,380 beta-integral, Bessel-transform, Chebyshev, square-coefficient and
  exponent-gap checks.
- 42,060 shell-weight, rank-two block, skew-variance and reverse-norm checks.
- 125,514 even-modulus character-filter, polylog-height and covariance-tail
  checks.
- 145,702 reflection, Chebyshev/cosine synthesis, even-character Fourier and
  Gauss/root-number checks.
- 216,000 parity two-by-two inversion and gamma-determinant checks.
- 794 primitive-character Mobius-kernel, projector, parity-unitary and tensor-
  power checks.
- 812,730 reciprocal-tail, Mellin-cost and tensor-regularization exponent
  checks.
- 57,816 reflected convolution-trace, cyclic-gap, sequential-transfer,
  tensor-sector and entropy-gap checks.
- 4,142,739 Kloosterman phase-range, large-parameter obstruction,
  amplification-saving and Mellin-budget checks.
- 965 reciprocal-Fourier Gram, singular-spectrum, parity, centered-isometry
  and tensor-power checks.
- 4,060,315 completion, dual-block, multiplier-fiber and exact-polytope
  exponent checks.
- 1,037 Kloosterman multiplier second-moment, aligned-dual and tensor-
  witness checks.
- 112,047 multiplicative-convolution norm, Type-II/KMS exponent-face and exact
  Kloosterman conductor-descent checks.

## New proved components

### Terminal harmonic no-go

For a pointed self-adjoint operator

`A=[[a,b^*],[b,C]]`,

the Feshbach equation isolates but does not estimate `a`.  The family
`A=alpha e tensor e` has arbitrary terminal scalar and zero coupling, tail
and exterior sectors.  Exact trace zero plus any fixed collection of
exterior degrees also fails dimension-free control, as shown by
`diag(1,-1/n,...,-1/n)`.

Fixed calibration and chiral dilation see rank one only by inserting the
full Frobenius residual.  Relative Hodge estimates similarly require the
terminal boundary/gauge data.  These facts rule out formal closure of the
Goldbach terminal mode by Schur complements or exterior positivity alone.

### Trace--exterior--entropy connector

For trace-class self-adjoint `A`, let `R_1` be the nuclear effective rank of
the spectrum after the largest eigenvalue and let
`E_2=||wedge^2A||_HS^2`.  Then

`||A||<=1/2[|Tr A|+sqrt(|Tr A|^2+4sqrt(R_1)sqrt(E_2))]`.

The diffuse trace-zero family above saturates the `R_1^(1/4)` price.  This is
a valid assembly theorem but retains a terminal binary trace input.

### Odd-trace--exterior connector

For every self-adjoint Hilbert--Schmidt `A` and odd `q>=3`, put
`M_q=|Tr(A^q)|`.  The dimension-free inequality

`||A||<=[(M_q+sqrt(M_q^2+4E_2^(q/2)))/2]^(1/q)`

is proved.  It is exact on rank-one operators and on the sign-paired spectrum
`{lambda,-lambda}`.  The odd trace detects the harmonic terminal mode while
the exterior sector detects competing large directions.  No rank or nuclear
entropy factor remains.

### Exact arithmetic diagrams

For the critical Goldbach compression

`H_N^G=int a_t tensor a_(N-t) d sigma_N(t)`,

the cubic trace is the exact three-residual cycle

`int K(N-t,u)K(N-u,v)K(N-v,t)
 d sigma_N(t)d sigma_N(u)d sigma_N(v)`.

The second-exterior Hilbert energy is a four-residual integral of the product
of two reflected `2x2` Hardy Gram determinants.  The `2^3` and `2^4`
arithmetic/model branch expansions cancel exactly at perfect model agreement.

Consequently the explicit fixed-target estimates

`|Tr((H_N^G)^3)|=o(S(N)^3)`                           `(AT3)`

and

`||wedge^2H_N^G||_HS^2=o(S(N)^4)`                    `(AE4)`

imply projected slow S without a separate rank-one-rigidity theorem.

### Finite-order zero-label reduction

At orders three and four, every stopped word with a nonzero resolved label
has a unique first label and only constant diagram entropy.  The existing
boundary-Walsh, collision/rank, shared-cycle, heavy/light and small/large
label certificates therefore give marked remainders `o(S(N)^3)` and
`o(S(N)^4)`.  The exact remaining pair is

`|Tr((H_N^(0))^3)|=o(S(N)^3)`                         `(ZAT3)`

and

`||wedge^2H_N^(0)||_HS^2=o(S(N)^4)`.                 `(ZAE4)`

The all-zero failure/mixed state recombines to the original fixed-total
`Lambda` channel with its model retained.  It is not estimated by this
bookkeeping.  Moreover the centered rank-one projection
`1/2[[1,-1],[-1,1]]` has cubic trace one and zero exterior energy, so joint
centering cannot replace the missing arithmetic input.

### Cubic Volterra simplex and low modes

Let `F` be the cumulative weighted Goldbach discrepancy, `T=F(N-)`, and
`g=F-T/2`.  Reflection symmetry gives the exact kernel

`H(X,Y)=2pi[g(X)+g(Y)]/[XY] 1_(X+Y>=N)`.

Consequently the cubic trace is the weighted integral over
`X+Y,Y+Z,Z+X>=N` of

`(g(X)+g(Y))(g(Y)+g(Z))(g(Z)+g(X))`.

The path split writes `g` as a deterministic terminal ramp, low sine modes
and a high remainder.  The proved path-Laplacian energy and dimension-free
Schatten perturbation bounds remove the high modes after taking
`K=(log N)^B` with fixed sufficiently large `B`.  Thus `(ZAT3)/(ZAE4)` reduce
to the terminal mode and a polylogarithmic family of fixed-target weighted
Goldbach modes.

### Folded cubic and tail rank two

Ordering the cubic simplex and folding the smallest variable by
`X -> N-X` reduces the threefold trace to a one-dimensional identity in the
tail moments `M_0,M_1,M_2`. Every upper-tail compression is exactly

`H_Y=2pi(u tensor v+v tensor u)`,

so

`||wedge^2H_Y||_HS^2=(2pi)^4(M_0M_2-M_1^2)^2`.

The cubic identity splits into a boundary cube, a signed tail-mean Dirichlet
energy and an exterior-controlled variance term. The determinant derivative
and endpoint tightness show that, under `(ZAE4)`,

`Tr(H^3)=8(2pi)^3M_1(N/2)^3+o(S(N)^3)`.

Thus `(ZAT3)` is equivalent to the single linear trace law

`M_1(N/2)=Tr(P_[N/2,N]HP_[N/2,N])/(4pi)=o(S(N))`.

Fubini expresses it as one explicit symmetric macroscopic weight against the
centered `Lambda(n)Lambda(N-n)` measure. The raw six-von-Mangoldt cubic is no
longer an independent input once `(ZAE4)` is assumed.

### Complete Volterra exterior formula

For ordered Volterra rows and columns, only two minor interleavings survive:
separated increments and nested increments. Their complete energy collapses
to

`||wedge^2H||_HS^2/(2pi)^4=int rLU+int sQS`.

Both terms are nonnegative one-dimensional integrals of interval-discrepancy
energies. This removes all generic four-variable order geometry from
`(ZAE4)`, while retaining the exact fixed-target arithmetic centering.

### Terminal fixed weight

The upper-half trace has the exact arithmetic form

`M_1(N/2)=int W_N(t)d sigma_N(t)`.

After `t=Nu`, the scaled weights converge uniformly to

`w_infty(u)=exp(-2)/4 sqrt(u(1-u))
             [max(u,1-u)^(-2)-1]`.

This is a fixed symmetric continuous weight, positive in the interior, with
integral

`0.01575668997758997452049633088...`.

Thus the remaining trace law is exactly one fixed-weight binary Goldbach
asymptotic. It already implies Goldbach representations for all sufficiently
large even targets, and the endpoint Selberg bound upgrades this to balanced
representations. The terminal scalar is therefore a genuine pointwise
arithmetic theorem, not an unprocessed spectral normalization.

### Volterra block connector

Splitting at `N/2` gives the exact block form

`H=[[0,B],[B^*,C]]`, `rank(C)<=2`.

A cross-block singular vector supplies an exterior minor of modulus
`||B||^2`. The upper exterior compression controls the product of the two
possible eigenvalues of `C`, while `Tr(H)=Tr(C)` controls their sum. Hence

`||H||<=|Tr(H)|+2||wedge^2H||_op^(1/2)`

`<=|Tr(H)|+2||wedge^2H||_HS^(1/2)`.

This proves projected slow S directly from `(TW-G)` and the minimal exterior
input `(VE-OP)`, namely `s_1(H)s_2(H)=o(S(N)^2)`.  The explicit positive
one-dimensional law `(VE-SCALAR)` implies `(VE-OP)` but is stronger than
needed.  The cubic input `(AT3)` is likewise valid but nonminimal.

### Minimal three-channel equivalence

Writing `D=M_0M_2-M_1^2` for the upper-half variance determinant gives the
two-sided estimate

`max{||B||,4pi|M_1|,2pi sqrt(D)}<=||H||`

`<=||B||+4pi|M_1|+2pi sqrt(D)`.

Thus projected slow S is equivalent to `M_1=o(S)`, `D=o(S^2)` and
`||B||=o(S)`. After upper reflection, `B` is exactly a two-weight Volterra
commutator. It has a signed rank-one integral against the Goldbach
discrepancy measure and explicit prefix/tail min--max Gram kernels. This
identifies the cross channel as a fixed-target bilinear Carleson embedding;
it does not follow formally from the Euclidean factorization.

### Volterra commutator two-channel equivalence

In the natural lower-half weights, `B/(2pi)` is the commutator
`T=[M_g,V_s]:L2(s)->L2(r)`, with `r>=s`. On `L2(s)` its skew
symmetrization is exactly

`T-T^*=g tensor 1-1 tensor g`.

This rank-two operator has norm `sqrt(D)`, so `pi sqrt(D)<=||B||`. Therefore
the variance channel is redundant and

`max{||B||,4pi|M_1|}<=||H||<=3||B||+4pi|M_1|`.

Projected slow S is equivalent to exactly `(TW-G)` and the cross commutator
law `(VC-G)`. Adding opposite constants on the two halves preserves
reflection oddness and leaves the commutator unchanged, so the trace and
oscillation channels are deterministically independent.

### Weighted Hardy commutator testing interface

With `S_s(x)=int_0^x s` and normalized prefix Hardy operator `H_s`, the cross
channel is exactly

`B/(2pi)=S_s[M_g,H_s]`.

Thus `(VC-G)` is a two-weight Hardy commutator estimate from `L2(s)` to
`L2(rS_s^2)`. Normalized prefix tests and adjoint-tail tests give explicit
weighted central-oscillation functionals bounded by `||B||^2/(2pi)^2`.
Current Hardy-commutator/central-BMO theorems justify this reformulation but
do not estimate the fixed-target arithmetic symbol.

### Scaled fixed-weight commutator limit

Under `x=Nu`, the exact scaled weights are

`rhat_N=e^(-2)u^(-3-2/log N)+N^(-1/4)u^(-13/4)`,

`shat_N(u)=rhat_N(1-u)`.

The moving endpoint cutoff `eta_N=e^(-sqrt(log N))` costs `o(S)`, and on the
active range these converge uniformly to the fixed pair
`e^(-2)u^(-3)`, `e^(-2)(1-u)^(-3)`. Hence `(VC-G)` is exactly a fixed-weight
commutator decay problem for `g(Nu)/(N^2S(N))`; no moving analytic geometry
remains.

### Dyadic and annular Campanato collapse

For fixed dyadic shells, the critical RMS condition
`sup_(ell>=k)2^(k/2)Omega_(k,ell)=o(1)` gives summable shell-block decay and
therefore `(SC-G)` by block Schur. The exact identity
`Omega_(k,ell)^2=v_k+w_ell+|a_k-b_ell|^2` reduces all distant pairs to
diagonal and nearest-neighbor pairs. Uniform comparison of the two fixed
weights then compresses those pairs to one statistic per scale:

`Gamma(G)=sup_k2^(k/2)sqrt(Var_(M_k)G)`.

Thus `(AC-G): Gamma(G_N)=o(1)` is a proved sufficient scalar target for the
entire nonconstant commutator channel. It is a positive fixed-target
four-prime interval statistic, still not supplied by current GRH inputs.

### Annular Green--sine linearization

In annular probability coordinates the variance kernel is
`min(x,y)-xy`, with sine eigenvalues `2/(pi^2m^2)`. Thus every annular
four-prime variance is exactly a square sum of **linear** two-prime sine
coefficients. The local Selberg upper bound gives the scale-sensitive law
`||zeta_(N,k)||_TV<<2^(-3k/2)`, so the scaled high-frequency tail is
`O(2^(-2k)/L)`. This repairs the missing `2^k` factor in the earlier
compactness argument.

### Fixed-scale, fixed-mode double compactness

Deep shells have complete scaled energy `O(2^(-2k))`. On a fixed finite
set of shells, finitely many fixed sine modes converge and the remaining
tail is removed afterwards. Hence `(AC-G)` is equivalent to

`Z_(N,k)(m)->0 for every fixed pair (k,m)`              `(FSM-G)`.

It is also equivalent to the earlier uniform family `(FM-G)`, but `(FSM-G)`
is the minimal arithmetic interface. No number-theoretic estimate uniform
in a moving endpoint scale or growing sine frequency is required.

### Terminal mass--trace gauge equivalence

Let `tau_N=F_N(N-)/(N^2S(N))`.  Under `(VC-G)`, skew symmetrization forces
the lower-half normalized path to have vanishing variance in the fixed input
weight.  The local Selberg endpoint bound is `O(epsilon^(3/2))`, which anchors
the otherwise invisible constant at `-tau_N/2`.  Hence

`M_1(N/2)/S(N)=(s0_N/2)tau_N+o(1)`,

with `s0_N->3e^(-2)/2`.  Thus `(TW-G)` is equivalent, conditional on the
necessary nonconstant law `(VC-G)`, to `(TM0-G):tau_N=o(1)`.  This is the
fixed positive `sqrt(u(1-u))` weighted Goldbach asymptotic, with model
integral `pi/8`.

### Two-anchor commutator closure

The midpoint supplies the missing second anchor.  Reflection writes
`f_N(u)-tau_N/2` near `u=1/2` as half the discrepancy mass in a central
interval of length `O(epsilon N)`, whose normalized total variation is
`O(epsilon)` by the local Selberg upper bound.  Vanishing commutator variance
therefore gives both `c_N=-tau_N/2+o(1)` from the endpoint and `c_N=o(1)`
from the midpoint.  Hence `(VC-G)` alone forces `(TM0-G)` and `(TW-G)`.

For arbitrary symmetric measures this is false: shrinking endpoint atoms
defeat the first anchor, while a midpoint atom defeats the second.  The
Goldbach local-variation bounds exclude both exact escape mechanisms.

### Semicircle--Bessel interface

The terminal weight `q(u)=sqrt(u(1-u))` is the affine Wigner semicircle,
with transform `e^(-pi i xi)J_1(pi xi)/(4xi)` and exact Chebyshev-`U`
Bessel modes.  If `phi=q^(1/2)`, the weighted Goldbach sum is the selected
`N`-th coefficient of `(sum Lambda(n)phi(n/N)e(n alpha))^2`.  This gives a
clean major-arc basis but not a pointwise minor-arc estimate: the 2026
fourth-moment theorem yields `N^(5/4)log^50N`, still `N^(1/4)` above the
main-term scale.  Bessel decay does not convert target averages into the
prescribed target.

### Campanato--commutator norm equivalence

The prior Campanato route is also necessary.  Every adjacent shell block has
rank at most two, so its Hilbert--Schmidt price is controlled by the global
operator norm.  On a diagonal shell, normalized `r` and `s` laws differ by
only an absolute factor; skew symmetrization recovers the complete shell
variance.  Therefore

`||T_G||asymp delta(G)asymp Gamma(G)`.

Together with double compactness and the two anchors, this proves
`projected slow S <=> (VC-G) <=> (AC-G) <=> (FM-G) <=> (FSM-G)`.

### Fixed-pair character supertrace localization

For every fixed `(k,m)`, character orthogonality turns the remaining
weighted Goldbach coefficient into the exact fixed-conductor supertrace
`phi(N)^(-1)sum_chi chi(-1)A_chi(w)B_(bar chi)(v)`. Smooth approximation is
lossless by the fixed-scale Selberg bound. Under Dirichlet GRH, repeated
Mellin integration by parts truncates the explicit formula at any fixed
polylogarithmic height `T=(log N)^B` with `o(N)` tail. Hence `(FSM-G)` is
equivalent to the centered parity-twisted zero covariance `(PFZ-G)`.

This does not follow from zero location alone. The exact remaining spectral
input is cancellation between the even and odd character sectors at the
prescribed conductor; ordinary one-level density and scalar pair correlation
do not retain this weighted supertrace.

### Fixed cosine/root-number bridge

Reflection symmetrizes every fixed-total test exactly. The Chebyshev identity
and uniform polynomial approximation then show that fixed cosine modes span
all continuous symmetric tests. Conversely `(FSM-G)`, the reverse
commutator theorem and the two anchors force central weak convergence of the
weighted discrepancy; dividing by `sqrt(u(1-u))` centrally and using the
unweighted `O(epsilon)` Selberg endpoint bound recovers global weak
convergence. Hence projected slow S is equivalent to `(FC-G)`, convergence
of every fixed additive cosine mode.

Finite-group Fourier inversion selects exactly the even characters. At a
primitive prime conductor the generalized Gauss coefficient is the
functional-equation root number times `sqrt(q)chi(r)`; actual even Goldbach
targets use the exact composite-conductor layer decomposition. A second
orthogonality expansion shows that the open statistic is a fixed-mode
centered root-number-weighted double character covariance, not a positive
one-character moment. This is an equivalence and a localization, not a proof
of the covariance.

### Two-ratios parity inversion

The conjugate numerator functional equations give a second untwisted
Dirichlet `2/2` ratio in which the root numbers cancel. The ordinary and
dual ratios form a two-by-two linear system for the even and odd sectors;
its determinant is an explicit nonzero gamma product. Thus the required
parity supertrace can be recovered from two standard untwisted Ratios
asymptotics, without a separate root-number randomness hypothesis.

Gou--Wang--Xu's power-saving primitive-character Ratios hypothesis supplies
these inputs and conditionally proves the every-target Goldbach asymptotic.
Current fixed-modulus positive moment bounds and GL(2) spectral reciprocity
do not provide the signed GL(1) `2/2` remainder. The bridge therefore gives
a serious sufficient route and a precise missing theorem, not an
unconditional completion.

### Primitive-character projector tensor

The primitive-character average has the exact residue kernel
`K_q=phi(q)P_q^*`, with `P_q^*` the orthogonal projector onto primitive
characters. Parity multiplies it by the commuting unitary reflection `J_q`.
The kernel is spectrally flat: all nonzero singular values equal `phi(q)`.
Consequently ordinary Strassen rank, every classified order-two contractive
spectral price and all tensor regularizations agree for the ordinary and
parity-twisted kernels.

The differentiated Ratios remainder is a distinguished matrix coefficient
between arithmetic boundary vectors. Its missing information is their
model-centered angle `(PCA-R)`, which is not determined by the projector
spectrum. Euclidean geometry can route a proved angular saving across
conductor layers; it cannot infer that saving from flatness.

### Short reciprocal/tensor tradeoff

Under GRH, a reciprocal polynomial of length `q^delta` on
`Re s=1/2+eta` gives only `q^(-delta eta)` tail decay. The two Mellin lines
in the Goldbach detector cost `q^(2eta)`, so a net Ratios saving needs
`delta>2`. Character orthogonality is diagonal merely from index size only
when `delta<1/2`. The two ranges do not meet.

Tensor powers add both exponents and return the same `(2-delta)eta` after
taking the Strassen root. For `delta>2`, polynomially many shifted
congruences and one-swap Kloosterman-fraction phases remain. This gives a
precise reason that GRH plus short Dirichlet polynomials and tensor
regularization do not prove the required Ratios error.

### Sequential-transfer expander interface

For a finite-group convolution, `Tr(JT_muT_mu^*)` is exactly the reflected
coefficient correlation, so a one-step spectral gap still pays the family
dimension. A sequential word of length `L` contracts a centered state by
`rho^L`; a parallel tensor power has norm `rho` on the full mean-zero tensor
sector and returns the one-copy price after taking the Strassen root.

The sufficient interface `(SERI)` asks for the centered Ratios remainder to
be represented by fractional-linear transfer words with `L>=c log q`,
alternative mass `A^L`, and `A rho<1` (or `A rho^2<1` for the reflected
quadratic form). This implies `(PCA-R)`. Congruence expansion supplies the
group gap once such a Zariski-dense word measure is present; deriving the
logarithmic word decomposition from the long reciprocal/Kloosterman
remainder is still open. The exposed phase `e(mnr bar(l)/q)` has only one
inversion and one modulation; a longer parameter range is not a longer
transfer word. The present expansion therefore fails the depth condition
of `(SERI)`, and formal generator factorization cannot help because one
unaveraged unitary word has norm one.

### Non-abelian amplification range audit

Pascadi's non-abelian `SL_2` amplification and the Blomer--Pascadi
quadratic-character method provide genuine polynomial savings for critical
complete Kloosterman bilinear forms. Pascadi's 25 November 2026 automorphic
fraction theorem also saves `X^(-1/12+o(1))` for a balanced fixed phase
uniformly through size `X^(4/3)`.

The reflected Popoviciu phase has size `hn asymp hX^2`, outside that clean
range. In the general theorem its normalized term
`sqrt(|theta|A)/X` is at least `sqrt(h)`, so it gives no replacement saving
for `(BBK)`. For the fixed-modulus Ratios one-swap term, non-abelian
amplification remains a serious local input. The missing `(NAA-R)` theorem
must allocate all four Dirichlet variables and every conductor layer so the
aggregate saving `omega` exceeds the `2eta` Mellin cost.

### Reciprocal-Fourier and multiplier barriers

At prime modulus the one-swap matrix `K_q(a,l)=e(a bar(l)/q)` satisfies
`K_qK_q^*=qI-J`. Its normalized restriction to the centered sector is
exactly unitary, and parity/tensor powers preserve the flat spectrum. Thus
the product variables cannot first be grouped into arbitrary residue
coefficients.

Pre-grouping Fourier completion gives an exact local frequency-block region. If
the inverse interval has exponent `lambda`, the outer multiplier set has
exponent `kappa`, and the complete Kloosterman theorem saves `sigma`, then
the net exponent is
`Omega=sigma-kappa/2-(1/2-lambda)_+/2`. Saving holds exactly in
`kappa+(1/2-lambda)_+<2sigma`, conditional on the full inverse coefficient
having the asserted short Fourier support.

That support assertion fails as a coefficient-free step. In the actual
one-swap term the inverse coefficient is `mu(l)l^(-t)W(l/L)`, not a smooth
sampled function. A smooth envelope can be modulated to move its Fourier
packet to any residue, and direct Mobius diagnostics place more than 96% of
the Parseval energy outside the nominal short window. The full completed
Kloosterman matrix has Gram matrix `q(qI-J)`, so after the completion factor
it is exactly unitary on the centered sector. The correction and 26 checks
are in `mobius-reciprocal-fourier-support-audit.md` and its verifier.

The signed full-frequency assembly was then diagonalized in the
multiplicative-character basis. The exact eigenvalue is
`tau(bar(chi))`, and the `u=mnr` transform factors into the two numerator and
two reciprocal Dirichlet polynomials. This identifies the remaining global
input as the Gauss/root-number phase covariance `(GPC-R)`. All
nonprincipal eigenvalues have modulus `sqrt(q)`, so arbitrary vectors
saturate the flat norm. The corresponding verifier passed 2,130 checks.

### Gauss-phase moment range and perfect autocorrelation

The closest published mean-value inputs were compared directly with
`(GPC-R)`. The asymptotic large sieve averages the conductor. The fixed-
general-modulus mollified fourth moment has no single root-number multiplier,
its pointwise twist remainder reconstructs to exponent `3/4` after summing
the Gauss expansion, and its asymptotic mollifier exponent `1/22` is
disjoint from the reciprocal/Mellin requirement `delta>2`. The 68-check
verifier confirms the exact Gauss reconstruction and exponent arithmetic.

The complete Gauss sequence was then diagonalized as a sequence on the
character group. Its cyclic autocorrelation is zero at every nonidentity
shift and its dual transform is exactly `(q-1)e(a/q)`. This rewrites
`(GPC-R)` as the phase-sensitive additive coefficient `(GAF-R)`. Tensor
powers factor, but aligned vectors saturate the natural norm, so no
coefficient-free contraction results. The verifier passed 500 checks.

The first legitimate character-shift amplification was then expanded
exactly. Its Gauss derivative has fractional-linear Fourier phase
`psi(a/(a-1))`, and the weighted Dirichlet correlation becomes
`psi(mn/(m-n))`. The resulting Jacobi operator is flat at scale `sqrt(q)`
outside two exceptional directions. This proves the bridge to a rational
trace-function high moment while ruling out an automatic one-step gain. The
new verifier passed 7,339 checks.

The character-shift/Cauchy step was then audited in the dual character
coordinates. Its right side is exactly the target zero-mode square plus
nonnegative filtered frequencies, and the full shift set gives equality.
Accordingly, the wording that this step itself supplies an `H^(-1/2)` gain
has been withdrawn. The Jacobi identities remain exact diagnostics, but an
independent signed off-diagonal estimate is target-strength information. The
zero-mode verifier passed 2,016 checks.

The fractional kernel was then rewritten as
`mn/(m-n)=(1/n-1/m)^(-1)`. Every nonzero fiber has exactly `q-2` points,
and its character moments are weighted multiplicative energies of reciprocal
differences. This also shows why the 2026 non-solvable trace-function theorem
does not apply: the kernel is a rank-one cyclic Kummer sheaf. The associated
verifier passed 2,773 checks.

Finally, the fiber weight was identified with an additive autocorrelation of
the reciprocal-permuted coefficient vector. Wiener--Khinchin converts every
Jacobi correlation into a multiplicative coefficient of the nonnegative
additive power spectrum, and the full nonprincipal mean square equals its
exact `L2` flatness variance. This isolates the open arithmetic target
`(APSF-R)`. The verifier passed 834 checks.

The recovered one-swap coefficient pattern was then tested directly at
`q=101,211,401` and reciprocal exponents through `delta=2`. The normalized
power-flatness ratio remains `0.555--1.112`, with no observed power decay.
Because the exact diagonal/one-swap projection is not included, this is a
diagnostic rather than a contradiction. It demotes `(APSF-R)` to a strong
sufficient condition and leaves signed `(JACM-R)` as the primary route.

The remaining `kappa/2` loss cannot be removed by an arbitrary-coefficient
multiplier mean square: `sum_(c nonzero)|S(c,1;q)|^2=q^2-q-1`. Hence the
new minimal non-abelian input is `(CSMA-R)`, a coefficient-sensitive
multiplier estimate retaining the Mobius/product structure and exact
diagonal/swapped subtraction.

### Coefficient-sensitive Type-II region

The product structure supplies more than the arbitrary-multiplier model.
For `A_u=sum_(zm=u)gamma_z alpha_m`, product-fiber Cauchy gives
`||A||_2<=q^o(1)||gamma||_2||alpha||_2`. Applying the all-modulus
Blomer--Pascadi theorem to `u` and one selected completed-frequency interval
proves the whole local grouped critical rectangle with saving
`q^(-1/32+o(1))`.

Their unbalanced Type-II theorem also proves a net flat-kernel saving
`min((1-rho)/2,(1/2-nu)/2)` on unit frequencies when
`1/2<rho<1` and `0<nu<1/2`. The full unequal-length theorem additionally
covers `nu=1/2` through `rho<3/5`; the limiting term is exactly
`(M^(1/3)+N^(1/3))/q^(1/5)`. Nonunit frequencies either vanish at a
squarefull prime or descend exactly to a unit-frequency Kloosterman sum at
a proper divisor of the conductor. The remaining long-product critical
face begins at `nu=1/2`, `rho=3/5`. A separate signed assembly of all
frequency intervals is required for the actual Mobius reciprocal vector;
Parseval alone loses the local saving.

The prime-modulus Kowalski--Michel--Sawin high-moment stratification bound
was also optimized on this face. Its available saving is at most
`(rho-1/4)/8`, below the required `(rho-1/2)/2` for every `rho>=3/5`, so it
does not extend the proved region.

The direct connected high-Schatten continuation was audited and corrected.
Its raw cycle contains `k` independent multiplicative edge variables, so it
does not directly have the common additive-shift form covered by the 2026
Milićević--Robinson--Shupe theorem. Their own prime-power example also shows
that deep polynomial alignment is strictly larger than exact pairing:
shifts `(p^m,-p^m,0,0)` modulo `p^(2m)` can give a full-size correlation.
The corrected target `(PACM-R)` therefore first requires the full signed
frequency assembly, followed by a legitimate amplified decomposition and a
weighted estimate for every `Delta^*` layer, including CRT and conductor
costs. The new verifier checks the exact Schatten-cycle identity and
full-scale correlations at `q=81` and `q=625`.

### Cubic completion and Mobius--trace range

The 2026 cubic toroidal moment method was compared with the exact one-swap
target.  Its multi-variable complete phase can have non-solvable geometric
monodromy and genuine power-saving bilinear estimates, but the published
family has three numerator values and no two long Mobius reciprocals or
single root-number covariance. The initial `(NSCR-R)` program was then
sharpened by the exact toric completion audit below.

The raw four-variable transform was evaluated exactly. On every nonzero
frequency at prime conductor,
`sum e_q(c m n r/l+h1m+h2n+h3r+h4l)` is
`q^2e_q(h1h2h3/(c h4))+q+1`. Thus the leading phase is torically
self-dual, flat after normalization and still rank-one/solvable. The naive
claim that multi-variable completion alone creates non-solvable monodromy
is withdrawn. The corrected `(BNSCR-R)` must display an additional
independent Laurent monomial or non-product incidence constraint before a
non-solvable trace theorem can be applied. The verifier passed 14,020
checks, including all 15 boundary-frequency support patterns.

The broken-toric mechanism was then made explicit. Splitting one numerator
factor gives a five-variable phase whose dense transform is exactly
`q^2Kl_2-q-1`; this activates the classical rank-two Kloosterman sheaf with
geometric monodromy `SL_2`. The exact Gram matrix
`CC^*=q^2I-(q+1)J` simultaneously shows that arbitrary full-frequency
vectors still attain the natural complete scale. The verifier passed
12,804 checks.

The factor split was upgraded to the exact `K=2` Heath--Brown identity for
the actual Mobius coefficient. On a dyadic block it produces two bounded
Mobius factors and one unrestricted divisor factor, and the resulting
six-variable completion is exactly `q^2Kl_3+q+1`. The rank-three
Kloosterman sheaf has geometric monodromy `SL_3`, while its normalized
Mellin eigenvalues have exact modulus `sqrt(q)` on all nonprincipal modes.
Thus the local non-solvable sheaf and the full-frequency saturation are
both explicit. The remaining target `(HBK-R)` is the weighted Type-I/II/III
range allocation through conductor descent and Ratios normalization. The
verifier passed 89,469 checks.

Finally, the published gallant-sheaf Type-II/III ranges were projected onto
the exact Heath--Brown exponent simplex. For `3/5<=rho<3/4`, Type III covers
the side regions where one factor exponent is below `rho-1/2`, but leaves
the central triangle `alpha,beta,gamma>=rho-1/2`; at `rho=3/5` it contains
the balanced point `(1/5,1/5,1/5)`. Type II reaches the balanced threshold
only above `rho=3/4`. This is conditional on a localization-preserving
`Kl_3` conversion. The resulting precise residual target is `(HBK-CORE)`.
The verifier passed 659,214 checks.

The naive localization bridge was then computed exactly. Completing only
`(m,n,l)` while retaining the three Heath--Brown factors gives
`q^2 1_(cabdh6=h1h2)-q-1`. The coefficient sum on the incidence fiber is
the same Heath--Brown convolution and reconstructs `-mu(r)` on the dyadic
block. Hence this partial completion is circular and does not expose the
`Kl_3` sheaf on localized intervals. A prior shift/amplification
`(SHIFT-HBK)` or a coefficient-sensitive full-frequency theorem is a new
independent prerequisite. The verifier passed 198,393 checks.

Fouvry--Kowalski--Michel's prime-modulus Mobius--trace theorem was then
matched to the actual inverse phase `e(a bar(l)/q)`.  It supplies relative
saving `q^(-theta)`, any `theta<1/24`, while Korolev--Shparlinski supplies
only a logarithmic saving in the shorter range.  The power would beat the
two-line Mellin cost for `eta_M<1/48` only after a norm-preserving outer
assembly.  Direct absolute summation instead has raw exponent
`1+delta-theta`, so it cannot reach a Ratios remainder.  Banks--Shparlinski's
additive ternary result has incompatible variables and weights.  The new
range verifier passed 1,081 checks; the remaining target is the signed,
composite-conductor double-Mobius estimate `(DMTC-R)`.

Ye's all-modulus progression theorem was then applied without converting it
to an unsupported individual character twist.  Weighted partial summation
gives `q^(-lambda eta+o(1))` in each unit residue class on a reciprocal block
`L=q^lambda`.  After exact residue grouping, the outer `l2` assembly and the
Gauss normalization, the Mellin-adjusted exponent is
`1-omega`, `omega=lambda eta-1/2-2eta`.  Hence all
`lambda>2+1/(2eta)` blocks are closed under GRH.  The verifier passed 1,626
checks and confirms that increasing the final cutoff retains every shorter
block; the bounded exponent window remains open.

### Uniform-Mertens source correction

Ye's progression theorem still cannot be Fourier-inverted into an
individual twist without a `phi(q)` loss.  The earlier withdrawal was too
broad, however: Gao--Zhao Lemma 2.6 gives under GRH the uniform inverse-`L`
bound `(q(1+|t|))^epsilon` on `Re(s)=1/2+epsilon`.  Smooth Perron inversion
therefore supplies a `q^epsilon X^(1/2+epsilon)` dyadic individual twist on
the fixed-polynomial ranges used by the five-variable bridge.  The old
scalar `(UHK)` summation consequence remains unused pending a separate
audit.  The independent DFI connectors are unaffected.

## Current frontier

Original full R remains contradicted under the assumed Dirichlet GRH. Full
slow S remains open. The marked stopped words, high path modes and free
cubic/exterior order geometry are now removed. The shortest exact projected
input is either the single cross-half Volterra commutator law `(VC-G)`,
`||B_N||=o(S(N))`, or equivalently the fixed-scale, fixed-mode family
`(FSM-G)`, `Z_(N,k)(m)=o(1)` for every fixed pair `(k,m)`.
Equivalently, it is the fixed-cosine law `(FC-G)` for every fixed additive
mode `r`.

The operator exterior law `(VE-OP)` and the positive Hilbert--Schmidt law
`(VE-SCALAR)` are stronger sufficient conditions, not the minimal frontier.
The exact remaining input is a countable family of fixed-profile linear
two-von-Mangoldt discrepancies, pointwise in the fixed pair `(k,m)`; local
Selberg decay recovers active-scale uniformity. Its operator form is the
signed Volterra commutator estimate, and its zero-spectral form is the
polylogarithmic-height parity covariance `(PFZ-G)`.
Current GRH,
target-averaged fourth moments, finite-complexity Gowers uniformity and the
audited OpenAI tensor tools do not supply them for every even `N`. OpenAI
Euclidean routing and signed diagram budgets assemble their savings after
they are proved; ordinary Strassen spectral points still erase absolute
scale.

This reduction has not evaded Goldbach strength: the positive `m=1` sine
profile on a fixed central annulus already forces a central representation.
Any claimed completion must therefore provide new every-target arithmetic
cancellation, not only another tensor norm or zero-location argument.

## SHA-256

- `terminal-harmonic-feshbach-no-go.md`:
  `F1D01A5BC4606CEDD8988165993766A24AFB82E32051AD2AB7A6F3E3458725E8`
- `verify_terminal_harmonic_no_go.py`:
  `2E766FB114E9E49968A0A320D1F9C2F6E528B54F3975F88AF94A2635628492B2`
- `trace-exterior-entropy-connector.md`:
  `1D03624362B07316736C90823F17E7A7F298322C782CA5D29825563BB089E03F`
- `verify_trace_exterior_entropy.py`:
  `19EE8A434E9A8380847E8B14F44A1101DA096185918C97DF8BDB9E93EFA31329`
- `odd-trace-exterior-terminal-connector.md`:
  `FF87DBC0F0AD730CCAFABE3A131DE800A3EF04123065CF7C1FC610A1676AE3E1`
- `verify_odd_trace_exterior_connector.py`:
  `6CAC9FD71FA8F567698FB36AB10EF5C9BB4A561929D4600E48D7255BFACE68B9`
- `odd-trace-exterior-arithmetic-diagrams.md`:
  `5780D0E8EF8869DADE1520D2CAFDB5C7EDC7BE0922C75112E4094DCCB3584728`
- `verify_odd_trace_exterior_diagrams.py`:
  `D5861FBA1BFCD01E64092A59932A70CFF7C8BE63C52624F1BE133FE0B4653C59`
- `finite-order-stopped-zero-label-reduction.md`:
  `1D50640FB1DDEC201B42AB0970D992095ED10FF9E91DF70A327D620B2173B633`
- `verify_finite_order_zero_label_reduction.py`:
  `03A99D09E1B10349E6DC99FFABBAD5FC8A27045C8483D4334086159C63384486`
- `cubic-volterra-simplex-low-mode-reduction.md`:
  `DC4F1578863EE9AB2A725BC0DA391B67A6A38D86F70DA73FABC8FE4CD1AD3D59`
- `verify_cubic_volterra_simplex.py`:
  `DAF9E88B387AB77B2C7716F5CCD382F9BFC3F0B9C96CDE80449E8D9534BCC4D1`
- `folded-cubic-volterra-moment-identity.md`:
  `E3E728FFBDDB2616080A5FDA5B02BBB4B2987C70554FABBD0B0F27D27217307C`
- `verify_folded_cubic_volterra.py`:
  `EB3B32DCB56B86F4018D5D176D2B32FF1F5E8241ED31DCC5591CB45DEE419D43`
- `tail-rank-two-mean-variance-connector.md`:
  `744F244DE16418317FD241F8F6C8764DDF32538C17FCC329242F94610C6DE9BB`
- `verify_tail_rank_two_connector.py`:
  `66D8C9BF9564746B914E68389D6F4C96A55B9B2F376DC910362277C64F4C0045`
- `complete-volterra-exterior-order-formula.md`:
  `6E9E2BA1BB0D7F3DCB4BCD3926E1518C1C2C181F7E9A0018EAFFEDF4EFF3CD36`
- `verify_complete_volterra_exterior.py`:
  `67B396CC9CF907220883E21BCBA0ECCEB9154D5841C6C4BCA5FB26A1BB2AFA6C`
- `terminal-trace-fixed-weight-interface.md`:
  `457AB968AE035002D60F69E876A27285E65B84B1E0DCD3A9967E45F2395E7267`
- `verify_terminal_trace_weight.py`:
  `F6EFB853AAC9A55F61353D809ED457C13ED0D5FB412FDA097E19F1481A1F30C7`
- `volterra-block-trace-exterior-connector.md`:
  `68B35108D865DD5946F52FE53CF654EEA7A85F830897D71B6DB9CB1A61E989AA`
- `verify_volterra_block_connector.py`:
  `14F233D09DC8CF81BE3888343805F5D4531436E7C276E098C431039C0F794FDD`
- `minimal-three-channel-equivalence.md`:
  `CCB357E4060E8D5B88AABC350347A8A29E4DD11E23BFCEB936714C918ADCA497`
- `verify_minimal_three_channel.py`:
  `3EE058A39504C53F985ABE4AC25C4D26461B6420865D18C85680E0852E3D033C`
- `volterra-commutator-two-channel-equivalence.md`:
  `5C051CC0A3C06918E71F629C6429B9FCCB2020509F2C94224ADCD5C533802FBE`
- `verify_volterra_commutator_two_channel.py`:
  `9260EAB817658455CDC2E3C8C04295055498DD41BCFF7412AA9BBF5DD0DBC03A`
- `weighted-hardy-commutator-testing-interface.md`:
  `2436C52EA32D3F17AEA448D07A87D21AAF291830DD50AD16A4EB6D1FD020D086`
- `verify_weighted_hardy_commutator_testing.py`:
  `764A7341F1DA60C38D68F478C4CFDA6A53D1FD128AC7C2425CC43AC625C11D60`
- `scaled-fixed-weight-commutator-limit.md`:
  `F83A416454FE7CDEABB62A3CE4CEE5D692EAEC5412FCAFB86E422AA3384BC2A0`
- `verify_scaled_fixed_weight_commutator.py`:
  `E86E0A936A0C1CC70951008FB19DF7B8D264123D2FD061DD0ACAA31C52F1E3AA`
- `dyadic-campanato-commutator-criterion.md`:
  `2C5BEBA8873D9B095185F5E260209AC5393059169B82A510B19E02D04752CEF8`
- `verify_dyadic_campanato_commutator.py`:
  `3E9AA32EE2D12B7747D8F41343E21E1F22BAB6D99C5729C82D7DD69379D55F9D`
- `nearest-shell-campanato-collapse.md`:
  `6A3B651943D1FE24AF7D0473A21DFC153F4DBEFF2F15298A9E40637A944601DA`
- `verify_nearest_shell_campanato.py`:
  `CAE8A7FFA862479AB93045CC9245C4233EC841FFCC6C773DAA35E4B9C65E9388`
- `annular-campanato-single-statistic.md`:
  `83956F1F179BF5CA8DA7B81E8C8760A2956370DDF3F1CF13BCF5AAEA49BDE71D`
- `verify_annular_campanato_single_statistic.py`:
  `69D9C3E2E5750219DF9C82201E9112E00BA678477DD0CC2F5049A48B8414B957`
- `annular-green-sine-linearization.md`:
  `340975C3C9FCF77DF1BE9050C8A65B21D16543FC94BDD2E8998356B1579C30F4`
- `verify_annular_green_sine.py`:
  `B148491BA050F12EF5AF0C7F3EBBF9A381168551728F900A79E3E0F735FF1FAB`
- `fixed-mode-diagonal-compactness.md`:
  `840E84F154CD88C7C9EB33C9B9422EC9495E96CD20A164263A74C7318D275B7F`
- `verify_fixed_mode_diagonal_compactness.py`:
  `1C59C50C53C7FCA706F19C9DF113110879A3ABE639D407DC17300E23DDB5BCA4`
- `terminal-mass-trace-gauge-equivalence.md`:
  `B459E35F05CE96E9F5DAB9A5F3BD2A0AA17A646ED1EE9145AF731195D9C057A6`
- `verify_terminal_mass_trace_gauge.py`:
  `85A0AFED12726879E6AA4D373CEC88B0AC28F7193850D781823E0443068B0ABF`
- `two-anchor-commutator-closure.md`:
  `DA9AA7980F18966F080F2523B10B035FCBEBC31AAE164FA668FF8FA41BEE52F8`
- `verify_two_anchor_commutator_closure.py`:
  `6ADDEF2ACD94DAC991EE5DE4C24A32DE36D963927B3D088D0B99922658DCE443`
- `semicircle-bessel-circle-interface.md`:
  `F22D1EB2B757C4EF93C7D4A2FA794037738646D794D4167C7C420207D5781D95`
- `verify_semicircle_bessel_interface.py`:
  `8FF222A9C9DF7BE7AE38AC4DA94600033666C1E45D0F7217821BAF704D2C13B3`
- `campanato-commutator-norm-equivalence.md`:
  `9E65F1E041B03854132BE588EA12FB5D60B4C21EB0D4CDD70C8263DD355B183A`
- `verify_campanato_commutator_equivalence.py`:
  `25A4A4EA917D3B998813D42F44A09A0D09E800B36464A00735BF169F4B1A71B5`
- `fixed-pair-character-supertrace-localization.md`:
  `914045F326E7B389A8B6B04B4CE4A59145E9E009536A305E3CAE67889D84982A`
- `verify_fixed_pair_character_supertrace.py`:
  `C54C4B9AD85D411FEA87EB09CEAE5CD1F936BF0553F2860C18108398619D4FA9`
- `fixed-cosine-root-number-bridge.md`:
  `743F4D4BE033E5EF7713052E986F38F2CF91699F5C87EB5CCB30181632E09447`
- `verify_fixed_cosine_root_number_bridge.py`:
  `4D68B3844BBA280549BB6706FEC4F665772810187902688C8A0AB99C4CF4E15E`
- `two-ratios-parity-inversion.md`:
  `9581B3A813753D89B39CDE7E4DC463E65FD8FE1090192E4E08D08D218D7B2A8D`
- `verify_two_ratios_parity_inversion.py`:
  `FE151834EA541A289A7C47CC5F34D402DE599AC8D91EF2494666052CDCC56E8B`
- `primitive-character-projector-tensor-audit.md`:
  `FC38359971DABE1FAAFA429191FFDF13DEAE442EE44303349301FEAEDD9AF157`
- `verify_primitive_character_projector_tensor.py`:
  `77001A7A52A5DF8A3D53ECC3AF60DD99AFE4330BCDE4EE26200F32AA2A77166B`
- `short-reciprocal-tensor-tradeoff.md`:
  `334B1EAB037DBE2A7A9B66656456218E87600455234106083AFEAAAFB0EC68BE`
- `verify_short_reciprocal_tensor_tradeoff.py`:
  `1A8457AFC0E100406859BDA4CD555ABE6E63915E22737751AF012030D790637F`
- `sequential-transfer-expander-interface.md`:
  `86AB689AC5710CBD0B49AC4EE588BFA69EE96AF4847D03A97E3B13FFFE0C23DC`
- `verify_sequential_transfer_expander.py`:
  `2C41BBCECEFE9F790C87718A190AE3790064521F59D3A80CC54E781B1C5B96CC`
- `nonabelian-amplification-ratios-audit.md`:
  `0B1116574985805F96C9CC903E8D6664687137BE84DA1CD1804F448CD529A352`
- `verify_nonabelian_amplification_ranges.py`:
  `E82D39FB3BC4CB1D56898FB496EB0B31E815BB13B1836D2C2918634BC4856028`
- `fixed-modulus-reciprocal-fourier-spectrum.md`:
  `983B8DF0DE68FA655519D4E24D49ECB13630298C8AB76409BA95C9F154C65D58`
- `verify_fixed_modulus_reciprocal_fourier.py`:
  `EE143115F6058D9865BB49BBE423B17657677DBB5C110EA7CBAE12577B945222`
- `nonabelian-completion-polytope.md`:
  `35BC0275A6CD8E3EA4A5D6B8CCCD69FAEE450450664AF9ECCEE44F4E9EE502CC`
- `verify_nonabelian_completion_polytope.py`:
  `AC3C1BE90952F4B4A4ACEB71360DB9C3EB48747112BB88E02A6896AB5C7F1C74`
- `multiplier-averaged-kloosterman-barrier.md`:
  `69404EEAC250218AF60B1457152FB9D2BF9EC6FFF1D0E5C8632D08B81826D833`
- `verify_multiplier_averaged_kloosterman_barrier.py`:
  `DB622155331F1D44A04C988A934A20F450D42736864396EA8D98793C47942939`
- `coefficient-sensitive-typeii-convolution.md`:
  `1ED15B1E3FFBF9FAD841B5D1C0798A903E55A7C1A089FF32730600A913652F0E`
- `verify_coefficient_sensitive_typeii.py`:
  `A34D75A8A5B483BC7095F4F5B945BB3E409A50971031C76E176C79CE2C22B4F4`
- `connected-schatten-alignment-audit.md`:
  `243B55C492461EA454B1158B55BC26F4947FC31AB4A42B427F77EDD5C106FF7E`
- `verify_connected_schatten_alignment.py`:
  `11FCAA82BA33999938BF0BF50A5609DE1B73A6B52901969BC72705E64DB0E725`
- `mobius-reciprocal-fourier-support-audit.md`:
  `0595B4F19BA1CE1CF2A084D7060C564303670D74828457B61DD717BB94A7F8BB`
- `verify_mobius_reciprocal_fourier_support.py`:
  `BEE8F9D02542998B3A27FD9A6D84D1112825B3F9E3ED715E775C1633662D144B`
- `mobius-frequency-gauss-diagonalization.md`:
  `35E43CFD058CEF6FCD5E9F33A3E64A39AB1C33F6B477DCCD3E8901A33C2AE8FF`
- `verify_mobius_frequency_gauss_diagonalization.py`:
  `4F2EA64293646F02C617328D283D6417263C25FE25F49A0C1C167EF6D98FEE27`
- `gauss-phase-moment-range-audit.md`:
  `1081A576140A452FC6872FC25F41812797CD5FDE9E412FA61225C8910F76E4B2`
- `verify_gauss_phase_moment_range_audit.py`:
  `C20534E4E4182F8E5C89D17D480A8403319C321F820E932634AEB1542799D34C`
- `gauss-perfect-autocorrelation-route.md`:
  `CB9191E8FB83B5794970EC8813783C3F27BC5F427D6734D51216B9F585852423`
- `verify_gauss_perfect_autocorrelation.py`:
  `2C51EBE2B5FDA60CC0BCA172621B6F0EFF9113BF8DCA6D8890CBD0F02E9B8FC6`
- `gauss-derivative-jacobi-bridge.md`:
  `CAF21B2470ACE8D4C87596CD365C3D248D5CA388506414E3205D63CD94AB9E70`
- `verify_gauss_derivative_jacobi.py`:
  `1361356383FE8131BD0468B87A4FA77981DE499897A7503953FEDEE3A9B6995C`
- `jacobi-kernel-additive-energy-audit.md`:
  `38EDFBC2E73101F1A6BC00E85B7F78B446A3D57D2BD757AFE2469DE113B09D8F`
- `verify_jacobi_kernel_additive_energy.py`:
  `C9967E731985F2E0A857E2992A008115998E5C036C07A83EAFE064921A4A4C53`
- `jacobi-wiener-khinchin-factorization.md`:
  `A61A36801DCA62D7D2C5E725FE8F7DC0D59CCBC53CB10D92F14A01833193CB0B`
- `verify_jacobi_wiener_khinchin.py`:
  `000FB90773036B1FEFA511D5134BC63CC3CD449C56C8D98C2E25559DED2132B8`
- `actual-ratios-power-flatness-diagnostic.md`:
  `993013C21E47C5D460B6D45EA178224771A3C52ACF942FEA3A23D9B1F575A3E8`
- `diagnose_actual_ratios_power_flatness.py`:
  `F496AE4C861F2768166F2C6C253DE3325E42E8597B87BE5E58C576E8B7957A8E`
- `character-shift-zero-mode-audit.md`:
  `7F3014257F524D195BB7DE6199D23730F963AAC83A08BFE65B3774044B2241A9`
- `verify_character_shift_zero_mode.py`:
  `B0BC50365813088AD870359D017128F38D6E68543735175D354B1DA5A64E1332`
- `cubic-toroidal-ratios-audit.md`:
  `25CD2CEE6F55880F8E96E79C34CE074DC250F64E25D88A972434F7CAFCC18280`
- `mobius-trace-completion-range-audit.md`:
  `528EB92FB0A2E32E6D1110E56B20AE909226414B33B4AD6528A0921C29162510`
- `verify_mobius_trace_completion_range.py`:
  `420043D0015F3272C0772328449D76BC813716650616F66130146C862B766EE3`
- `grh-progression-ultralong-reciprocal-tail.md`:
  `37B6E163851B3D21082FC5BBAB41B1362D5D632368EE1D86B822E7F39F7998D7`
- `verify_grh_progression_ultralong_tail.py`:
  `747097BFC683E5893EB7F5DC8559700E92C5790B8F29AF6AD2B78060BF414466`
- `toric-four-variable-fourier-duality.md`:
  `26345B23890CCD88286F447B97BE118AC0F784C44FD756CFAC1E5D649D77D1BC`
- `verify_toric_fourier_duality.py`:
  `DF41B15D03B6ED573F4A1E8DB3F992C8A177A4AB18431C02F3015F84E8CEBA20`
- `five-variable-kloosterman-activation.md`:
  `7D095339947216F3E110C1EB56E347857E5F3984CBB34F8A329BF9C3C43B5431`
- `verify_five_variable_kloosterman_activation.py`:
  `5264B2F6371CA50AAB572D57E296786AB4BBDA08FEB1F1CA739BB7E897C7527E`
- `heath-brown-hyperkloosterman-activation.md`:
  `E084086A0AB7BE96E9AA84465E468EC3244FA8B233ED0C9D3702066A0B9B2C57`
- `verify_heath_brown_hyperkloosterman.py`:
  `BD671867246E14D7C7C1DE8A44209769DE69C45FD14898DC06F06FF55B4A977F`
- `heath-brown-typeiii-range-polytope.md`:
  `7579013731DC432D207CBD0CFAAEC2EA5FF54B47D95159E39288E423EEEAB33B`
- `verify_heath_brown_typeiii_polytope.py`:
  `2B45DFFDF4E303C4C2A8CBEBB2367026077EFDD6C2F33E77C51B0059E4D62809`
- `partial-completion-incidence-collapse.md`:
  `AE44C20E25D8B2C385B15C6F56431665C8C4B8D3BD0FE79700B357A198A830E8`
- `verify_partial_completion_incidence.py`:
  `BAF3D9E1BB7CC266332EDD3CE9E7AFED551EFF31628C738767F0746FB56D135A`

## Fourier-orbit and corrected five-variable continuation

The package now contains 247 Markdown files, 166 Python files and 159
`verify_*.py` programs.  All 166 Python files compile.  No merge-conflict
markers are present.

The new exact checks passed as follows:

- Fourier-orbit Strassen/hyper-Kloosterman identities: 2,598;
- five-variable Heath--Brown Type-I bridge: 1,700;
- all boundary-frequency support patterns: 4,713;
- divisor-axis multiplicative spectrum and exponent envelope: 1,344;
- primitive Gauss unitary-divisor decomposition: 10,309.

The normalization audit is part of the result.  The raw additive Type-I
bound at the balanced example has exponent `0.5875`, but primitive Gauss
reconstruction contributes `phi(q)/sqrt(q)=q^(1/2+o(1))`.  The actual
Ratios exponent is therefore `1.0875` before Mellin cost.  No proof of
`(GPC-R)` or the projected spectral hypothesis is claimed.  The verified
remaining prime deficit is more than `q^(-7/80+o(1))`, and current
Blomer--Pascadi critical saving `q^(-1/32)` is both too small and attached
to incompatible interval/Fourier-support hypotheses.

New file hashes:

- `fourier-orbit-strassen-hyperkloosterman-audit.md`:
  `DB226D3E62D38BF082656E8B75BBB94571B8BBE16D6B099C0C7943C5A2B220BF`
- `verify_fourier_orbit_strassen_hyperkl.py`:
  `A107714DEAA58D5BE0BB71C55A70DCE7CB786C651EA73C094F45DEDF8EB0F6E2`
- `heath-brown-typei-kloosterman-bridge.md`:
  `A05EA726A682A3207B572BDB3EBCC255DCF74FC768E0469BE439E1DF55635531`
- `verify_heath_brown_typei_kloosterman_bridge.py`:
  `6E20E5B319E7268C6546109D8F0474E7AF8F781AD0261F7C6043B0489195D297`
- `heath-brown-typei-boundary-frequency-closure.md`:
  `B65ABE2F8FFFAE7E4ED940AAD9B1BB23B9FDF65FF3929014B8D41E7A201305A1`
- `verify_heath_brown_typei_boundary_frequencies.py`:
  `997649CB25F0BC78D62AE76085583F66CA144B27A366644B26D98FE087848329`
- `heath-brown-divisor-spectrum-closure.md`:
  `DEF7828C54404D9F3A57C3DAC40AA19ACB9E986C654B00025836F82747F3C1F8`
- `verify_heath_brown_divisor_spectrum.py`:
  `952E45ACC9BA24487C6D6D73ED0CFF4340AEFE4C232790FD0D5130112885D090`
- `primitive-gauss-unitary-divisor-decomposition.md`:
  `121B8D522B06FB300B0C81A7770F023249E5CCDEF265F6C944DAB4E5703841DC`
- `verify_primitive_gauss_unitary_divisors.py`:
  `26A071881A1B13546EAAF886B34062A78EBB27CECC0F9A2B59AC3CB4F2AC950B`

## Single-functional-equation Gauss absorption

The package now contains 248 Markdown files, 167 Python files and 160
`verify_*.py` programs.  The new verifier passed 493 checks using actual
primitive characters modulo small primes, complex Dirichlet `L`-values,
Gauss sums, independent two-by-two elimination data and the exact gamma
determinant.

The verified identity is

`tau(bar(chi))/sqrt(q)=i^e overline(epsilon(chi))`.

One numerator functional equation therefore converts the complete
Gauss-weighted one-swap ratio into a parity-separated ordinary `2/2`
ratio.  The existing two-ratios parity inversion then expresses it through
two unweighted `2/2` ratios.  This corrects the theorem design: a new
root-number-weighted six-polynomial average is not logically necessary for
the restored full ratio.  No fixed-conductor `2/2` Ratios remainder is
proved, and no termwise transformation of the truncated Heath--Brown
blocks is claimed.

New file hashes:

- `single-functional-equation-gauss-absorption.md`:
  `E0F53CFBEF44D2574C79DDF85DC999CDE0C5CA5AEDFC3A0E9AC6848A95DC95F5`
- `verify_single_functional_equation_gauss_absorption.py`:
  `6894CD0D383732E74008D6A7C50DCD563756722A94C34F5D4F4D618DC00B815E`

## Linked ratio-coefficient compression

The package now contains 249 Markdown files, 168 Python files and 161
`verify_*.py` programs.  The new verifier passed 559 checks.

The exact one-sided ratio coefficient is

`c_(a,s)(n)=n^(-a)prod_(p|n)(1-p^(a-s))`.

Its truncated square energy on the critical numerator line is bounded by
`O((log(2X))^4)`.  For prime conductor, primitive-character orthogonality
is exactly diagonal below length `q`, apart from the explicit principal
rank-one subtraction.  The first nonzero off-diagonal layers are
`u-v=hq`.  No cancellation estimate for those wraparound layers is claimed;
they are the sharpened fixed-modulus `2/2` Ratios target.

New file hashes:

- `linked-ratio-coefficient-compression.md`:
  `67A0F85D9BBCE33991824287CBB21EB6AA59AF5235644BA65BFB0C4C7E804EA6`
- `verify_linked_ratio_coefficient_compression.py`:
  `09447B80A94AD7741667FC120F3170E247191278A380D4F5D96544561FFEA397`

## Marked-prime tensor continuation and first wraparound

The package now contains 258 Markdown files, 177 top-level Python files and
170 `verify_*.py` programs.  All 177 top-level Python files compile, and no
merge-conflict markers are present.

The new exact checks passed as follows:

- GRH marked-prime convolution and Strassen assembly interface: 190;
- below-conductor marked-prime replica moments: 14 large-enumeration checks;
- ACZ first product-wraparound tensor identities: 15;
- higher-replica wraparound range and exponent audit: 20;
- prime-replica bounded integer lifting: 26;
- balanced-lift shifted-convolution decomposition: 16;
- determinant-orbit and parity projection: 10.

The existing single-functional-equation absorption and linked
ratio-coefficient verifiers were also rerun and passed 493 and 559 checks,
respectively.

The replica theorem proves that below the conductor only equal-prime-multiset
pairings survive.  The Ayyad--Cochrane--Zheng interval-energy theorem then
controls the bare first product-wraparound after the conductor is crossed:
for linked prime weights in intervals of lengths `P,R`,

`E_chi |A(chi)B(chi)|^2<<PR/q+log^2 q`.

For every replica number, a stronger prime-specific repair is now proved:

`E|lambda|^(2k)<=H_k k!sigma^(2k)`,

where `H_k=1+floor(((2P)^k-P^k)/q)`.  At a balanced crossing this remains
on diagonal scale.  After the pairings are removed, the connected tensor is
exactly a finite sum of prescribed shifted correlations
`sum_m b_(m+hq)bar(b_m)`.

For two copies this correlation is exactly the fixed-determinant orbit
`det[[p_1,r_1],[r_2,p_2]]=hq`.  When `q` is odd and all marked primes exceed
`2`, every odd `h` layer vanishes identically.

No proof of the projected Li--Liu spectral hypothesis is claimed.  The
remaining fixed-modulus theorem is a coefficient-sensitive signed covariance
with the centered inverse-`L` cofactor inserted and both exact Ratios main
terms removed.  Absolute interval domination does not supply that statement.

New file hashes:

- `grh-marked-prime-strassen-mixer.md`:
  `4C2F3CB52BBE1674FA558C84229D2B450224B7D6496EE8F08791791B998B7DF5`
- `verify_grh_marked_prime_strassen_mixer.py`:
  `D1B880144F56C7B4724A94E3C88B25F5EB7562A22E5771FC98E2E01FDF766B83`
- `marked-prime-character-replica-moments.md`:
  `199E3272A40E00FAA6ADDECECEB1B1227BF23E3107180948C582D47A457FAE7A`
- `verify_marked_prime_character_replica_moments.py`:
  `430AF6617B440EAA01B115AE1CA9B44457E06D3F4648C98D3E91FDF1E406078E`
- `acz-product-wraparound-tensor-bound.md`:
  `72614BDB797EF11DD09CE90EC9384850B1C61E07CADB81776098505AA4E35D21`
- `verify_acz_product_wraparound_tensor.py`:
  `D8F2BD9BC06AFAC8A1A79D8AA87050EC8281227D20AA4832C04D000647D3AFE8`
- `higher-replica-wraparound-range-audit.md`:
  `9E627B584B530C65C3BB8DC9A77A4A013EC9C3D1607EDADC36829CBF62C839CD`
- `verify_higher_replica_wraparound_range.py`:
  `5F7A979950F74803294F2F2B1253FC5F4C760E1A9002A23578CFA0CB42192D51`
- `prime-replica-bounded-lift-theorem.md`:
  `1BBBB7EA7F9546098E9189499C55B9A0C1E8D96B82171119C2AAAC84EFB159DC`
- `verify_prime_replica_bounded_lift.py`:
  `6ED57DA15C93E7B516D74918BACA9494B85289A25329419A2D98E5CFEDBFCD48`
- `balanced-lift-shifted-convolution-frontier.md`:
  `0B93F3F6263CDE8F9B0B4517621D09998BECFF6A081FC47126638648CDF28036`
- `verify_balanced_lift_shifted_convolution.py`:
  `51FE32328C69A059688082B84F99D6F2068C5C0B13F669AA8B464EF403D3AD64`
- `determinant-orbit-prime-wraparound.md`:
  `83594772A1EC61ED5072BFF36EABCA0A258409B084C473B01A4884CD9A59C605`
- `verify_determinant_orbit_prime_wraparound.py`:
  `24336B8934B1980863D871A6E7800580BBD1BD0CF7C46885516E3D4CE03A69BE`

## Two-prime endpoint and newest spectral Kloosterman audit

The two new focused verifiers pass as follows:

- two-prime determinant endpoint, character moments and parity: 866 checks;
- Pascadi Kloosterman spectrum, determinant exponents and Fourier interface:
  26,888 checks.

The Guria proof audit distinguishes its stated theorem-level range
`|r|<<X^(2-eta)` from what follows from its displayed pre-optimization
propositions.  At `|r|asymp X^2`, the prescribed smoothing width is
`H=X^(19/20)`, still inside `sqrt(X)<=H<=X`, and every displayed error is at
most `X^(39/20+epsilon)`.  This derives a two-prime endpoint benchmark
`q^(-1/40)` in an interior box, but it does not insert primes on the other
two determinant coordinates.

Pascadi's 25 November 2026 theorem supplies an arbitrary-coefficient
Kloosterman-fraction bound `N^(11/12+o(1))`.  Its determinant application
has two arbitrary and two smooth legs.  At `Delta asymp N^2`, the explicit
large-Delta formula selects the older `N^(19/20)` branch; replacing either
smooth Poisson leg by a prime weight also removes the rapid dual-frequency
decay.  The remaining theorem is therefore a parity-sensitive prime
Fourier/Type-II estimate plus signed Ratios main-term matching.

No proof of `(BLS9)` or of the projected Li--Liu spectral hypothesis is
claimed.

New file hashes:

- `two-prime-determinant-critical-bridge.md`:
  `2FF32A9FC8B272B93CBA753868A710C3B568A0D00B5CA7835295E7F1A2B491DF`
- `verify_two_prime_determinant_critical_bridge.py`:
  `462EA31E81B8444BE15460EE5B36167B90FE077D2BA240619339180B0655E585`
- `pascadi-kloosterman-spectrum-prime-leg-barrier.md`:
  `595ADB238BD8CFDB8F6E8685E74BDDAA0C57154610238B693E1B5D5B8380F501`
- `verify_pascadi_kloosterman_spectrum_barrier.py`:
  `C6F61B2096C1B71E61CAF7FF77BCB9AAEBFB9436F8D87487B28A69F73A0AD262`

## Ratios determinant insertion and exact-Mellin extension

The package now contains 265 Markdown files, 184 top-level Python files and
177 `verify_*.py` programs.  All 184 top-level Python files compile and no
merge-conflict markers are present outside vendored dependencies.  A fully
recursive compile reaches `.lake/packages/mathlib`, whose benchmark script
uses Python 3.12 `type` alias syntax not accepted by the current interpreter;
this is outside the top-level research verifier set and is recorded rather
than hidden.

The seven new focused verifiers pass 74,979 checks in total:

- balanced ordinary-Ratios determinant insertion: 3,028;
- fixed-lift high-order phase retention: 13,515;
- full lift--Poisson-frequency saturation: 23,968;
- exact Mellin retention and unbalanced spectral strip: 30,051;
- rectangular Mobius--Kloosterman relative trace baseline: 601.
- zero-frequency gcd/Euler skeleton: 3,749.
- finite-prime swapped Ratios Euler matching: 67.

The balanced ordinary `2/2` Ratios block has two smooth numerator legs and
two Mobius coefficient legs, exactly matching Pascadi's determinant theorem.
The conservative stated-theorem insertion gives
`O(q^(1-1/40-eta+epsilon))`.

The proof-level audit then identifies `|vartheta|A^2` as a first-order
phase-dropping error, not an automorphic spectral diagonal.  Exact
seven-variable Mellin retention removes it without changing the level large
sieve norms.  Summing the complete determinant-lift and Poisson-frequency
product gives the improved local estimate

`O(q^((15+277rho)/158-2rho eta+epsilon))`,

which is power-saving through `rho<143/277`.  After the later `q^(2eta)`
cost the boundary is `(143-316eta)/(277-316eta)`.

Immediately beyond this strip, exact character diagonalization proves that
the rectangular product tensor and the standard large sieve reach only
`X^(1-2eta+o(1))`.  The unresolved centered theorem must gain exactly
`H=X/sqrt(q)` plus a fixed power while retaining both Mobius weights and the
Ratios main-term subtraction.  No full fixed-conductor `2/2` Ratios theorem
or projected Li--Liu spectral hypothesis is claimed.

New file hashes:

- `pascadi-balanced-ratios-determinant-block.md`:
  `70DDE764C3E7F48E5D2C4286191B8114BD652CA96624B19DC441C48797C937A9`
- `verify_pascadi_balanced_ratios_block.py`:
  `4CFD73D409F5F06391F89A3E4C21646739281C6E275DD42ED6A1B62794E8D875`
- `pascadi-phase-retention-refinement.md`:
  `B75E25D668A5D45BDA171ABE2985F2F59D4791813028465076D93CFCFF3B3C9C`
- `verify_pascadi_phase_retention_refinement.py`:
  `50205E98295DD1AA86DCAEBCE93401991875209C5F37DFCEEF83EF848D30BAF3`
- `pascadi-lift-frequency-saturation.md`:
  `FE5A0201FBF46539C968D09777A2E8077946266A15726345BD2A68F52BA3B69A`
- `verify_pascadi_lift_frequency_saturation.py`:
  `148088AFC52FB63B85E477CBFBD34FF5565022D4943B8C4760A91D81E375B9A4`
- `pascadi-exact-mellin-unbalanced-ratios-strip.md`:
  `99C0C301C86C6BBEB68CDF85FB7627A037916072E3D0E4EC02C600074BBF9D3B`
- `verify_pascadi_exact_mellin_unbalanced_strip.py`:
  `4FEF3F6DFD7D42629FCEF1A255AB5B03246367BA442E3096B162B4AE46A270A3`
- `rectangular-mobius-kloosterman-relative-trace.md`:
  `CF038D80F94068D38797CB15A66CE0151E2B6D6F8502222884F4E78C15CCFAB1`
- `verify_rectangular_mobius_kloosterman_trace.py`:
  `6A474CE25EBDD9D297C863CBD75078D4D32FED5220F350EA8BFC491B5286D637`
- `pascadi-zero-frequency-euler-skeleton.md`:
  `B3602501B7F65FE84877FCCFF21235A50CC33F0F5DFC6A937480BB0C91068D73`
- `verify_pascadi_zero_frequency_euler_skeleton.py`:
  `5C9D5FCBE668909ABECAE18E3E812F4A271215D9575BF1B2C2CC95C300DB787E`
- `zero-frequency-swapped-ratios-euler-match.md`:
  `D4BB5B0FDB0533C99063727BBD8ED149D87D3D476C498C3173B79F2AF5EB6A9D`
- `verify_zero_frequency_swapped_euler_match.py`:
  `D9F67F238D847E52D355261325FAD0F494DA3E6CC4A1A3257BEF4FF72CA16B28`

## Exact AFE main-term closure and inverse-L spectral route

The package now contains 267 Markdown files, 186 top-level Python files and
179 `verify_*.py` programs.  All 186 top-level Python files compile, and no
top-level merge-conflict markers are present.

The nine focused Ratios/Kloosterman verifiers pass 77,533 checks in total.
The two additions contribute:

- exact two-piece AFE diagonal and archimedean main-term closure: 2,278;
- automorphic inverse-L Euler factorization: 276.

The exact product AFE proves that its direct and dual true diagonals are
respectively `phi^*(q)Z_q(a,b;s,t)` and
`H_q(a,b)Z_q(1-b,1-a;s,t)`.  This closes the exact gamma quotients,
conductor powers, primitive parity counts and finite Euler factors in the
conjectured main term.  It does not bound the nonzero congruence classes.

The Mobius--Hecke transform on the Kuznetsov side factors as an inverse
GL(2) L-value times an absolutely convergent correction Euler product.  The
remaining special-coefficient target is therefore a centered negative-
moment relative trace, not an arbitrary-coefficient operator norm.
Pascadi's `207/389` zeta `t`-aspect result is recorded as non-transferable
without a new fixed-conductor primitive-character reduction.

No full primitive `2/2` Ratios asymptotic or projected Li--Liu spectral
hypothesis is claimed.

New file hashes:

- `exact-afe-two-diagonal-ratios-main.md`:
  `191544F6DFF511E355B6ED995C33784E119276B9A569D72427860F758224F126`
- `verify_exact_afe_two_diagonal_main.py`:
  `594201B46F2523DD8891FE2CE8607B317E8D7AA12E86B9F93B9EC068541A8861`
- `automorphic-inverse-l-relative-trace-route.md`:
  `89E1AA861D84D898195E64B5B90F98A6EC26DD205900004A7DCF31DFF3DFDE65`
- `verify_automorphic_inverse_l_factorization.py`:
  `B700C4EA8CFFE8785887C45AE07703981B80104B35CE96A6C2FC8CCFB19C1A2B`

## Mobius trace-function vectorization audit

The package now contains 268 Markdown files, 187 top-level Python files and
180 `verify_*.py` programs.  The new verifier passes 6,187 checks, bringing
the focused Ratios/Kloosterman total to 83,720 checks.

The audit separates two exponent ranges that must not be conflated.  Direct
use of the scalar Fouvry--Kowalski--Michel theorem pays the product-
frequency `l1` mass and reaches only `rho<24/47`, which is weaker than the
proved `143/277` Pascadi strip.  A vector-valued estimate preserving the
product register's `l2` energy would reach `rho<12/23`, but this is not a
published theorem and would also need a uniform squarefree-composite CRT
extension and the signed Ratios projection.

New file hashes:

- `mobius-trace-function-vectorization-barrier.md`:
  `C07532D6CA72FB3DAE18D09B82652C61895327AC8718B2046B5246FAF2F1AF3B`
- `verify_mobius_trace_function_vectorization.py`:
  `47A6D43F3ED6822DF2C1F1E286DDA29A38B214FFA8A104D2AAAE005F0FED7E29`

## Hecke linked-ratio and Pascadi variable-incidence audit

The package now contains 270 Markdown files, 189 top-level Python files and
182 `verify_*.py` programs.  The two new verifiers pass 83,645 checks,
bringing the focused Ratios/Kloosterman total to 167,365 checks.

The exact local quotient `L_p(a,f)/L_p(s,f)` has an exact linked factor
`1-p^(a-s)` in every nonconstant coefficient.  Rankin--Selberg comparison
then gives conductor-epsilon truncated square mass on
`Re(a)=1/2, Re(s)=1/2+eta`.  This is a valid design constraint for a new
relative trace, not a theorem about the existing determinant expansion.

The variable-incidence audit of Pascadi's Theorem 5.3 rejects the direct
assembly.  After `n1=du,n2=dv`, Poisson summation in `m2` absorbs both
smooth determinant variables into `K_(d,h)`.  Only the arbitrary
coefficient legs `alpha_(du),beta_(dv)` remain on the Kloosterman variables.
Consequently the original Dirichlet-character AFE cannot be relabelled as
an automorphic AFE for a later Kuznetsov form.  The earlier inverse-L trace
description has been downgraded to a target for a newly derived pre-Cauchy
formula; no projected Li--Liu hypothesis is claimed.

New file hashes:

- `hecke-linked-ratio-coefficient-compression.md`:
  `DEB7264FBA81972E40CC5B4A97908D17BAEB21141955327155DB14FF0016E0E1`
- `verify_hecke_linked_ratio_compression.py`:
  `7D67B6499C3B532E09BC9CECE3D5BDF196FA56F5A9090188B8638A06AF67F03D`
- `pascadi-spectral-variable-incidence-audit.md`:
  `21A8EAF30431295C405916CC1B9C50FF795BC55B2D2BEBDF389C6BA6F39B74FE`
- `verify_pascadi_spectral_variable_incidence.py`:
  `4993BE5F11A2A52CE8A1CDE5DB61EA8A43D9866BE4EA21C00A68FCA84E3F138B`

## Symmetric reciprocity, Hecke tensor norm, and mollified-moment ranges

The package now contains 273 Markdown files, 192 top-level Python files and
185 `verify_*.py` programs.  The three additions pass 5,754 checks, bringing
the focused Ratios/Kloosterman total to 173,119 checks.

Yang's symmetric spectral reciprocity genuinely accepts a finite mollifier
square after exact Hecke linearization into modified eigenvalue weights.
However, the published weighted fourth-moment estimate is pointwise in the
twist ideal.  Absolute summation through the natural `X^2` support pays the
coefficient `l1` norm and produces a dual term too large at
`rho>=143/277`.  No vector-valued, signed, determinant-coupled version is
claimed.

The Hecke C-star audit proves that this vectorization cannot be obtained from
a purely local tensor norm.  The coefficient `l2` Euler product converges for
fixed positive shift, while a tempered Satake boundary evaluation makes the
operator norm product diverge.  Ordinary multiplicative Strassen spectral
points inherit this obstruction; only a global automorphic family average can
supply additional cancellation.

Finally, Zacharias's direct prime-modulus mollified fourth moment reaches only
`lambda<11/8064`.  Gao--Wu--Zhao's 2025 general-modulus theorem improves the
short polynomial to `lambda<1/22`.  This is still far below the full
reciprocal exponent `143/277`, but it exceeds the first residual rectangle
exponent `143/277-1/2=9/554`.  The overlap is only a conditional interface:
the theorem is a positive four-numerator moment with one mollifier square,
not the centered signed two-leg covariance, and no exact compression from
`X` to `H=X/sqrt(q)` is presently proved.  Function-field negative moments
remain a structural analogue, not a transferable number-field estimate.

New file hashes:

- `symmetric-spectral-reciprocity-mollifier-audit.md`:
  `7B0CA66EF88CCB90992DFB920E509A9841E31E14993D8E31D19C7B6D56E5A85D`
- `verify_symmetric_reciprocity_mollifier.py`:
  `974D9F9ADDA0EFCE9FDDB6EB8B326764488EA813D1D19095B38BA83797F37973`
- `hecke-cstar-tensor-norm-barrier.md`:
  `1851FF39882D1EA71206253F1522F207B32E66AC6B46FCF761278C077E46DF0B`
- `verify_hecke_cstar_tensor_barrier.py`:
  `7BEF71E617160865640761DF467525F8277B5B0413B213F06CC5037CBDE40642`
- `mollified-fourth-moment-range-audit.md`:
  `8B1FFF8010828046F6DE074FF2FA654F836EFD8AB2CC4315286AD872F47AC32B`
- `verify_mollified_fourth_moment_range.py`:
  `FAC754B3A7EA00D8743E75B623050F43D7359C35B4E0085BBFB5F942795DD7C3`

## Bilinear pre-collapse geometry and the FKMS rank-one audit

The package now contains 275 Markdown files, 194 top-level Python files and
187 `verify_*.py` programs.  The two additions pass 3,319 checks, bringing
the focused Ratios/Kloosterman total to 176,438 checks.

The single-Hecke-twist route is now rejected at the level of length geometry:
`X=sqrt(q)H` collapses to support `R=X^2=qH^2`, so a standard spectral large
sieve pays `H^2`, whereas the original centered rectangle lacks one `H` and
a fixed power.  The two Hecke legs must remain separate until after the
determinant-frequency estimate.

The latest general FKMS trace-function bilinear theorem is also inapplicable
to the needed fixed-modulus kernel.  Its non-solvable monodromy hypothesis
excludes the rank-one Artin--Schreier sheaf, and the exact punctured-Fourier
Gram matrix proves that arbitrary-coefficient `l2` analysis gives precisely
the already known flat bound.  No vector Mobius theorem or projected Li--Liu
hypothesis is claimed.

New file hashes:

- `bilinear-hecke-before-twist-collapse.md`:
  `47CDC1D2AEE6CED413718D4B278FA83821097F22DDEC20B62BF82B499D8DA9E4`
- `verify_bilinear_hecke_twist_collapse.py`:
  `F462B87AD0D42B1AAE82EBA006E4DE44EEAB6524B0854C2F163AD6EE417F6EB8`
- `fkms-rank-one-fourier-barrier.md`:
  `134AAAB044A82F685F8CD16D6FB7DCC62B7C41A3B4F0B64AEF1485B053E258E0`
- `verify_fkms_rank_one_fourier_barrier.py`:
  `01BD6A7BD26DB79C3233B209F92E3BB50F69367C3EA680644884B2C4194C37B9`

## Pointed Hankel--Schur matrix spectrum

The package now includes a positive matrix-valued extension of the pointed
operator spectrum.  The truncated moment matrix is additive under coherent
direct sums and multiplicative under tensor products through the Schur
product, while its first off-diagonal entry retains the signed
Goldbach-visible moment.  Exact two-point measures show that positivity at
all moment orders and asymptotic Schur powers cannot improve the Cauchy
bound without new arithmetic input.  No projected Li--Liu hypothesis is
claimed.

`verify_pointed_hankel_schur_spectrum.py` passes 30,282 exact integer and
rational checks.

## Two-leg canonical-correlation spectrum

The unresolved rectangular trace has been rewritten as a principal-angle
problem between two centered, separately whitened Hecke--Mobius synthesis
maps.  The resulting canonical correlation is tensor-multiplicative and
max-additive under orthogonal tagging.  On the critical line the exact target
is `kappa<<H^(-1)q^(-omega+epsilon)`; the flat large sieve gives only
`kappa<=1`.  This is a normalization of the open arithmetic theorem, not a
proof of it.

`verify_two_leg_canonical_correlation.py` passes 5,076 exact rational checks.

## Determinant incidence graph spectrum

The raw four-prime determinant graph has been exactly decomposed by
semiprime product fibers.  Every active adjacency block is all-ones and each
degree-normalized nonzero singular value is one.  Removing a single global
constant mode leaves unit singular values on the remaining product-label
space.  Direct expander mixing on this graph is therefore unavailable; any
useful spectral gap must arise after Poisson/Kuznetsov transformation and
main-term projection.

`verify_determinant_incidence_graph_spectrum.py` passes 4,479,062 exact
finite graph checks.

The package now contains 278 Markdown files, 197 top-level Python files and
190 `verify_*.py` programs.  All top-level Python files compile.

New file hashes:

- `pointed-hankel-schur-spectrum.md`:
  `8C0D6214364BE2A53DB4C0372508853AFD961BD656622C87782EB2CF32FE4338`
- `verify_pointed_hankel_schur_spectrum.py`:
  `C1DBA9D41AEE626BEF6EC64D149EDAF02E764FA22E7C932F63D3C3A40B7E099C`
- `two-leg-canonical-correlation-spectrum.md`:
  `FB1AE39CCEA816DD76F46166DF3900B693E4F7D7C2B2BA1545BE385FE73F63D6`
- `verify_two_leg_canonical_correlation.py`:
  `7BDB5712A9C430C4B3023709AAC1309EA23572C1BAB41F688F70C597521414A1`
- `determinant-incidence-graph-spectrum-barrier.md`:
  `CF67349E7923DF845896DA4246B47BCB2F3095EA4B5EA253E211AF8A233585FF`
- `verify_determinant_incidence_graph_spectrum.py`:
  `7079E47DC5F7AB07609C3112DC9711B25A20B44A1DD6A0D3B4D90206CA3946BA`

## Post-transform, PBK, and local-U2 continuation

The package now contains 283 Markdown files, 202 top-level Python files and
195 `verify_*.py` programs. All 202 top-level Python files compile. Recursive
compilation is intentionally not the package criterion: the vendored
`.lake/packages/mathlib` tree uses Python 3.12 type-alias syntax, while the
active interpreter is older.

The five focused verifiers pass 243,051 checks:

- post-transform THCC interfaces: 5,331;
- exact Mobius orbital PBK filter: 3,589;
- Mobius--PBK level/precision uncertainty: 7,852;
- product-shift Chowla principal angle: 213,981;
- local-U2 centered shift spectrum: 12,298.

The mathematical status is deliberately split. The PBK orbital multiplier,
its spectral trace, and its exponential exact-level cost are proved finite
local identities. The product-shift and centered-Gram calculations prove a
reduction and a sufficient exponent range `rho<2/3`; they do not prove the
required random-scale Mobius correlation estimate. No Li--Liu spectral
hypothesis is claimed.

New file hashes:

- `post-transform-thcc-interface-audit.md`:
  `ECE6228BD16BAC901D5F571093319B05C8958D3B2DDAB8CC03A5138559855076`
- `verify_post_transform_thcc_interfaces.py`:
  `AECD55CBAF6D442DCF1A2DD6EF03FF95B0570F67937A1861BC866AE9CCADA9B0`
- `mobius-orbital-pbk-filter.md`:
  `7C759B8DC7F01B78D2B832A7E7CCD2478ABF4F74E4B19E2282C8F49D925ACF65`
- `verify_mobius_orbital_pbk_filter.py`:
  `40A0BD87D9ACD05CC3619A020434929D7F511C2EDDF25E0893122E9EE2B0014C`
- `mobius-pbk-uncertainty-principle.md`:
  `8EE9B7282BAA31E4157AF8D8E5361BA621CD26598DE8337854A8359D904CE765`
- `verify_mobius_pbk_uncertainty.py`:
  `10E5F420170D334DA571041E1661821453AEE94132F446C246EEDEBF07B31181`
- `product-shift-chowla-principal-angle.md`:
  `38F0375F50813BCC040B1F95A6397A4DCB2812D97931309F7CF47BE9F47A3B74`
- `verify_product_shift_chowla_angle.py`:
  `5E94948F8D0A41A8D5D959F0B72486080308154A9E803DF07C30CE489DDB49B6`
- `local-u2-centered-shift-spectrum.md`:
  `CE9B89AB862C255509DE7420E8516EA1D667F89FCB113E5D84D565D2CE9C3F64`
- `verify_local_u2_centered_shift_spectrum.py`:
  `3F078617E8D56BE7711E069B9387FD971D68B08E2DDC9914D46F477DEF48F3DA`

## Mobius autocorrelation form factor

The package now contains 284 Markdown files, 203 top-level Python files and
196 `verify_*.py` programs. The previous 202 files compiled together and the
new verifier compiles separately, so all 203 top-level files compile.

The form-factor verifier passes 533 exact checks. It verifies the centered
Gram/form-factor identity, the Fejer representation in finite form, exact
tensor multiplicativity on product cyclic groups, the shift-orbit density
matrix purity, and the exhaustive Rademacher calibration through length ten.
The resulting `(MAQE)` statement is an open arithmetic estimate, not a
proved consequence of RH or the cited function-field theorems.

New file hashes:

- `mobius-autocorrelation-form-factor.md`:
  `65777526E9FCAEB0AAB4ADE4F9D447AE53C54C758107A2453BEE9BD055FE2656`
- `verify_mobius_autocorrelation_form_factor.py`:
  `DF70510F8292DBEB1EAFA3302FCAF898BE618CFA7F76B03B1B0F4E17A78D31CD`

## Mobius parallelogram mixing frontier

The package now contains 285 Markdown files, 204 top-level Python files and
197 `verify_*.py` programs. The new verifier passes 22,502 checks. It verifies
the exact opening of the triangular autocorrelation second moment, its
diagonal/off-diagonal split, the complete positive-shift collision
classification, pairwise independence of the four linear parts, the exact
block-Gram trace/pointer split and positive semidefiniteness, exhaustive
Rademacher calibration through length nine, and the Ratios-window exponent
endpoints `9/143` and `1/2`.

The audited 2026 short-interval theorem does not prove the new `(ADPM)`
interface: its interval threshold is `X^(3/5+epsilon)`. Almost-all-interval
uniformity reaches the required fixed-power lengths but controls only a
block-local trace, with qualitative precision; the coherent all-block
pointer still loses `X/A`. This section records a reduction and a precise
literature gap, not a proof of `(MAQE)` or either Li--Liu spectral hypothesis.

New file hashes:

- `mobius-parallelogram-mixing-frontier.md`:
  `EC37CB38766051DD59270DEEE08C19CC490D08750056A98F4FF44738B64EAFE0`
- `verify_mobius_parallelogram_mixing.py`:
  `7AFAEB06BABAE70FD9FCF74D2714DA635D340FFF2FC10BC010F5B4D13CDDD1B1`

## Quantitative Lebesgue-spectrum audit

The package now contains 286 Markdown files, 205 top-level Python files and
198 `verify_*.py` programs. The new verifier passes 170,925 exact checks. It
verifies the three Fourier coefficients of
`1+cos(2 pi k theta)`, the positive-semidefinite Toeplitz form by an exact
sum-of-squares decomposition along residue classes modulo `k`, its
normalization and `L^2` norm, fixed-window convergence to Lebesgue
coefficients, the connected Fejer form factor `1/4` at `A=2k`, and the
diverging factor `k^2/8` above the target when `X=k^3`.

This is an insufficiency theorem, not a Mobius estimate. It shows that a
Lebesgue weak limit, even unique and represented by uniformly bounded
densities, cannot supply the moving-frequency estimate `(MAQE)`. Current
qualitative Furstenberg-system statements therefore require a genuinely
quantitative mesoscopic strengthening before they can enter the proof.

New file hashes:

- `quantitative-lebesgue-spectrum-audit.md`:
  `E8CE4333B5EB0DEFBA8FA756C2A712F4B89783ACA71333B6602D9FF14613D073`
- `verify_quantitative_lebesgue_spectrum.py`:
  `DF08A9F87F7D133CBC8B039287FE92384FBB9E8F5C06591C6F69D34C5075E430`

## Graph-expansion random-scale barrier

The package now contains 287 Markdown files, 206 top-level Python files and
199 `verify_*.py` programs. The new verifier passes 789,663 exact checks. It
checks the triangular-energy envelope supplied by a uniform pointwise
correlation bound and an explicit periodic exceptional-set model, including
every shifted overlap, its closed energy formula and its ratio to random
scale.

The audit uses the exact theorem type stated in Lichtman's November 2026
paper: arbitrary fixed nonzero shift, with nearly one logarithm of saving.
It does not challenge that result. It proves that even adding growing-shift
uniformity to the same scalar bound would not yield `(MAQE)`, and that sieve
density without signed cancellation cannot control the exceptional sector's
square energy.

New file hashes:

- `graph-expansion-random-scale-barrier.md`:
  `9AC044DDE87488658185554B9DF8EF19A5594846E249CAD5EC4D6D8669DF75B1`
- `verify_graph_expansion_random_scale.py`:
  `DF8B09D71A78D2D2D19B875C5CC4195B65A3D91C58E79A60DEEC33B61FB398A7`

## Quantum-expander purity interface

The package now contains 288 Markdown files, 207 top-level Python files and
200 `verify_*.py` programs. The new verifier passes 9,511 exact checks. It
iterates rational depolarizing channels, verifies trace preservation and the
exact Hilbert--Schmidt purity contraction, and checks the generic
logarithmic-versus-polynomial mixing-depth separation. The comparison with
the arithmetic proof uses its stated `R asymp sqrt(log X)` moment and fixed
`E_0`: the bound `(log X)^(-2RE_0)` becomes only `(log X)^(-E_0)` after the
moment root, whereas random-scale amplitude needs an
`X^(-(1-o(1))R)` moment base.

This is a scale-correct sufficient interface, not a construction of the
needed arithmetic channel. It identifies the missing input that tensor
asymptotic spectra could propagate: centered contraction on the orthogonal
shift register plus high-replica collision control.

New file hashes:

- `quantum-expander-purity-interface.md`:
  `9AF5DF721BC4BB56B3D03086C31AEF513BDEF9561CEAE57B5D9BEC8BEC029C98`
- `verify_quantum_expander_purity.py`:
  `59921D79F3EE2693B44C0E8D09008F4D2BCBCE1F5EB62500FDB1DCFA68D5E6BF`

## Determinant-transfer parameter ceiling

The package now contains 289 Markdown files, 208 top-level Python files and
201 `verify_*.py` programs. The new verifier passes 15,789 exact checks. It
checks the high-moment root, the maximal prime-scale budget, the `k` needed
to turn the linked raw edge into an `X`-power saving, and the collision-rank
burden when the precision parameter is allowed to grow.

The source proof takes all accuracy parameters as fixed. This audit does not
alter its theorem; it shows that the displayed parameter mechanism cannot be
made polynomially accurate by allowing those parameters to depend on `X`.

New file hashes:

- `determinant-transfer-parameter-ceiling.md`:
  `1FF4D37C160FFBD6833A4FA6368480C3B2EADEAE47C63737F876D38E62D69B81`
- `verify_determinant_transfer_ceiling.py`:
  `3CE01DA59CED631496A63CF101B2D964981F96C3AECD55166D0008AEE9B966A9`

## Function-field monodromy transfer audit

The package now contains 290 Markdown files, 209 top-level Python files and
202 `verify_*.py` programs. The new verifier passes 10,698 exact checks. It
checks the conversion of the large-field fixed-degree error to an `N`
exponent and the deficit between the fixed-field pointwise Chowla exponent
and random second-moment scale for every tested odd characteristic.

The audit distinguishes theorem regimes and records the
positive-characteristic derivative identity used in the fixed-field proof.
It proposes a joint-family monodromy interface; it does not claim a
number-field transfer from Dirichlet GRH.

New file hashes:

- `function-field-monodromy-transfer-audit.md`:
  `8161C0D7577838AE59F0835D275FB4FB22A499DAA617435C87FC9E15F790DF1F`
- `verify_function_field_monodromy_transfer.py`:
  `F3C12C129ABE27545AA4D3F7CBBBFFD57A90A7A8FB53CE4EB67D3CDB36C50671`

## Consolidated validation after advanced-route audits

All 209 top-level Python files compile. The package contains 290 Markdown
files and 202 `verify_*.py` programs. The five newest verifiers were rerun
together and passed 170,925, 789,663, 9,511, 15,789 and 10,698 checks,
respectively, for a combined 996,586 exact checks. A package-wide text scan
found no merge markers or mojibake signatures.

## Motohashi reciprocity at the residual scale

The BHKM source was audited at the theorem and proof level.  Its exact
non-Archimedean Motohashi formula separates the polar term and exchanges a
twisted prime-conductor fourth moment for Maaß, holomorphic and Eisenstein
spectra of levels dividing `ab`.  After a squarefree polynomial is opened,
`a=m_1/(m_1,m_2)` and `b=m_2/(m_1,m_2)`, so the dual levels are at most
`M^2`.

The proof bounds the unnormalized spectral contribution by
`(q^(1/2)M^2)^(1+epsilon)(M+q^(1/4))`.  A dyadic critical Mobius coefficient
has size `M^(-1/2)`, giving normalized remainder
`q^(1/2+epsilon)M(M+q^(1/4))`.  At the first unresolved residual length
`M=H=q^(9/554)`, the dominant exponent is `3/4+9/554`, a saving
`259/1108` from the family scale.  This does not prove the Ratios target:
an exact `X -> H` reciprocity compression and equality of the Motohashi
polar term with the direct/swapped Ratios projections are still missing.

The new verifier passes 136,165 checks.  It confirms every exponent above
and exhaustively checks the squarefree gcd/dual-level geometry on finite
dyadic grids.

New file hashes:

- `motohashi-residual-scale-reciprocity-route.md`:
  `F6ABAF11AD1BA545EA81F49E2FF998A8E8CF45584709B3704CF25F721C912B18`
- `verify_motohashi_residual_scale.py`:
  `AE77358BC84C732C05599744180321EDE588AA101D187B81C3077BBB9C1C7475`

## Matrix-space Motohashi wraparound route

Han Wu's source was audited at the distribution and pre-trace levels.  The
matrix kernel is centered as `KK-NK-KN+NN` before spectral expansion, and
the main theorem gives `M_3+DS=M_4+DG` for every fixed test in
`S(Mat_2(A))`.  The `(GL_1)^3` action scales the determinant by
`t_1^(-1)t_2z^2`, so determinant-zero strata are stable degenerate orbits.

This supplies an exact architecture for the missing reciprocity compression
but no quantitative proof.  The new target `(MST)` is a local fundamental
lemma constructing `Psi_(q,H)` from the linked Ratios coefficients, matching
its geometric degeneracies to both Ratios main terms, and controlling its
adelic Schwartz norms uniformly in the growing conductor and truncation
set.  The published theorem does not state those properties.

The verifier passes 183,659 exact checks.  It confirms the determinant law,
the two-sided constant-term annihilation and idempotence of the finite
double-centering model.

New file hashes:

- `matrix-space-motohashi-wraparound-route.md`:
  `C17039F8286DCBC2B0A286F945799D9D81C60D23B8DB0CEAC1B8103868E6B17F`
- `verify_matrix_space_motohashi_route.py`:
  `8867DCAF608AF7CCCF284A96F0FCDD7FD8EB2B6611664C1A88C81FE490B7AE61`

## Finite matrix determinant Fourier spectrum

The good-prime unit-determinant local model of `(MST)` is now exactly diagonalized.  A
determinant Lagrange multiplier factors the four-entry Fourier sum into two
bilinear Gaussian sums.  The transform of a nonzero determinant fiber is
`p^3-p` at zero, `-p` on rank-one dual matrices and
`p Kl_p(delta,det Y)` on rank-two dual matrices.  Rank multiplicities, the
Kloosterman determinant second moment and four-dimensional Parseval all
match exactly.

The verifier passes 17,175 exact checks using cyclotomic coefficient
arithmetic for every determinant and dual matrix over the first four prime
fields, followed by wider prime-grid checks of all closed identities.  This
proves the flat good-prime spectral split.  It does not apply at the
conductor prime, because `det X=hq` reduces to the singular fiber modulo
`q`; the quotient `h` requires a valuation-one transform modulo `q^2` or a
`q`-adic shell.  The linked weighted extension and conductor-uniform adelic
test bound also remain open.

New file hashes:

- `finite-matrix-determinant-fourier-spectrum.md`:
  `4290C7D63502D0ABE744732A108202BEF2C518BCA4EF01EDD29FC8988186E1A8`
- `verify_finite_matrix_determinant_fourier.py`:
  `7B9F9CB984BF24A335FB0F879759D2764944AD40AAE0BE07B01B75D6FDB680AB`

## Valuation-one determinant shell spectrum

The actual conductor-local fiber `det X=ph (mod p^2)` is now exactly
diagonalized.  Splitting the determinant multiplier into zero, valuation-one
and unit classes shows that the transform vanishes on dual matrices
invertible modulo `p`, becomes `p^3 Kl_p(h,b)` on rank-one reductions with
`det Y=pb!=0`, equals `-p^3` on the remaining shallow rank-one branch, and
has an explicit Ramanujan formula at the deep frequencies `Y=pZ`.

Distinct `h` fibres are orthogonal for arbitrary fibre-supported weights.
The nonprincipal lift-label Mellin transform is exactly
`p^3 bar(chi)(b)tau(chi)^2` on the rank-one branch and annihilates every
flat deep channel.  The centered flat Kloosterman matrix has exact norm
`p`, giving normalized gain `p/[(p-1)(p+1)^2]`.  The original verifier
passes 23,075 exact checks by exhaustive cyclotomic enumeration
of all determinant shells and all dual matrices modulo 4 and 9, followed by
closed size and normalized-scale checks; the supplementary verifier passes
4,898 checks through `p=5`.  This closes the flat conductor
shell, not its linked weighted deformation or the global residue matching.

New file hashes:

- `valuation-one-determinant-shell-spectrum.md`:
  `7AAFF5EBE7C1B0012CE9BB20B8EE4BD123D597EC2189A4209910BC863ED2D5B9`
- `verify_valuation_one_determinant_shell.py`:
  `FBCBB362E91176F725E14603BF249DB88FEACAF9D9630B19B74688E7FB9E82C4`
- `verify_valuation_one_determinant_fourier_spectrum.py`:
  `2BEB2FAC9E7D84A5B43C4243103E163FF944CF5C928DFCDC731138863C3D57AE`

## Godement--Jacquet linked Hankel transfer audit

The good-prime ratio deformation in the matrix-space route is now encoded
exactly.  On the spherical Satake transform, the Godement--Jacquet basic
vector contributes `L_p(a,pi_p)` and the finite Hecke polynomial
`1-p^(-s)T_p+p^(-2s)` contributes `L_p(s,pi_p)^(-1)`.  Their product is the
exact quotient `L_p(a,pi_p)/L_p(s,pi_p)`, and every nonconstant local
coefficient retains the factor `1-p^(a-s)`.

Li's matrix-space Fourier transform gives the corresponding local
functional equation, but it is an `L2` isometry.  The audit therefore rules
out obtaining the missing `X -> H` norm gain from the local Hankel transform
alone.  The remaining target `(GJ-MST)` is a conductor-uniform centered
global relative-trace estimate after exact direct/swapped degenerate-term
matching.

The new verifier passes 18,366 checks.  It verifies the exact Hecke
recurrence and quotient multiplier on rational grids, finite tensor support
growth, and Fourier--Plancherel norm preservation.

New file hashes:

- `godement-jacquet-linked-hankel-transfer-audit.md`:
  `248E841BDDCBC154C237DE9F2D6807B057B78BB101A693C423DB8AE8FE891B05`
- `verify_godement_jacquet_linked_hankel.py`:
  `DF75ACF945D37950CE8F43CC115BC05E591668340833EBD12D5A7701D43D06D9`

## Consolidated validation after matrix-space local audits

All 214 top-level Python files compile.  The package contains 295 Markdown
files and 207 `verify_*.py` programs.  The Motohashi residual-scale,
matrix-space Motohashi, finite good-prime determinant, valuation-one
conductor shell and Godement--Jacquet Hankel verifiers were rerun together
and passed 136,165, 183,659, 17,175, 23,075 and 18,366 checks,
respectively, for a combined 378,440 exact checks.  A package-wide text scan
found no merge markers or mojibake signatures.

## Centered fourth-moment reciprocity at the residual scale

Yang's type-II Fourier reciprocity was audited at equations
`(15.10)--(15.15)`.  Subtracting the generic, degenerate and residual terms
before absolute values leaves the exact dual term and the bound

`C_q(n)<<q^(1/2+7/64+epsilon)n^(1/2+epsilon)`.

After Hecke multiplication, a critically normalized length-`M` polynomial
square costs `q^(1/2+7/64+epsilon)M^(2+epsilon)`.  At
`M=H=q^(9/554)` this is `q^(11379/17728+epsilon)`, saving
`6349/17728` from the family scale.  The theorem only saves for
`M<q^(25/128)`, so it cannot be applied at `M=X`; the exact two-leg
compression and residue matching `(YRC)` remain open.

The verifier passes 296,568 checks.

New file hashes:

- `centered-fourth-moment-residual-scale-route.md`:
  `398A3FAAAFB6AFEA65C17469ED856164386D57B665BEF766A24DD23B663CB604`
- `verify_centered_fourth_moment_residual_scale.py`:
  `7425D086C8E4B7117D3FCE373596B85607BE8ADA7C44326B7CCEDD96B8F70C7F`

## Fixed-multiplier Kloosterman-fraction route

The balanced Ratios block has `vartheta=q`, `A=H^2` and
`vartheta A=X^2`.  Bettin--Chandee's multiplier-uniform estimate gives the
active boundary `rho<17/33`.  Dong--Robles--Zeindler's 2026 theorem would
give `rho<14/27` if its `X^(15/16)A^(3/8)` bound were uniform in this fixed
multiplier.  At `rho=143/277` the hypothetical bound is
`q^(2199/4432)=q^(1/2-17/4432)`.

The proof audit shows why this is not a valid black-box insertion: the
completed Kuznetsov index becomes `q Delta`, violating both
`|Delta|<<PQk` and `Delta H_spec<<C^2`.  Literal numerator substitution has
size `qH^2=X^2`, outside the theorem's `A<=X^(1/10)` range.  A pointwise
Kim--Sarnak loss `q^(7/64)` is larger than the prospective saving.  The new
target `(FMT15/16)` is therefore a fixed-multiplier trilinear theorem or a
centered level--twist reciprocity, not a consequence claimed here.

The verifier passes 478,089 checks.

New file hashes:

- `fixed-multiplier-kloosterman-fraction-route.md`:
  `B8622BD1A5DE3071EFFAA3F5597AC69EC43D7C592EA656F2E106C50F9C6338C0`
- `verify_fixed_multiplier_kloosterman_route.py`:
  `6990F06DE3D68F5328B474A6CDFB796CE362C8B020CBED652A5C8AE90F9BF076`

## Consolidated validation after reciprocity audits

All 216 top-level Python files compile.  The package contains 297 Markdown
files and 209 `verify_*.py` programs.  The two new verifiers passed 296,568
and 478,089 checks, respectively, for a combined 774,657 exact checks.  A
package-wide scan found no merge markers or mojibake signatures.

## Level--twist reciprocity coefficient interface

Blomer--Khan's source was audited at the completed-moment definition and
main reciprocity theorem.  It exactly exchanges spectral level and Hecke
twist, including Maa{ss}, holomorphic, Eisenstein, ramified-local and polar
terms.  Divisor recombination converts their modified central twist back to
`lambda_pi(l)`.

The completed fixed-multiplier Kloosterman block has the different weight
`lambda_pi(q)lambda_pi(Delta)sum_h gamma_h lambda_pi(h)`.  The last two
factors linearize exactly to twists `Delta h/d^2`, but they replace the
completed `L(1/2,pi)^4` vector required by the reciprocity theorem.  Thus
the large `lambda_pi(q)` factor cannot be exchanged by invoking the
published formula termwise.  The missing statement `(LTRC)` is a
coefficient-compatible, two-leg level--twist reciprocity with `l2` norm
control and exact Ratios polar matching.

The verifier passes 166,652 checks.

New file hashes:

- `level-twist-reciprocity-coefficient-interface.md`:
  `E4EE13E5F3B207DBF54DF33ADAB40C16E52DECB6D20BAC0775ED050D9C7718AE`
- `verify_level_twist_coefficient_interface.py`:
  `63342C1A354D47B66281979516E869B9447801B4F57BC75449B72324ED74DD7B`

All 217 top-level Python files compile.  The package now contains 298
Markdown files and 210 `verify_*.py` programs.

## Singular determinant-cone self-duality

The direct conductor-level alternative was diagonalized exactly.  For the
singular cone in `Mat_2(F_q)`, its additive Fourier transform is

`q^3 1_(Y=0)+q^2 1_(det Y=0)-q`.

Consequently every four-leg test supported on nonzero residues satisfies
`S=q^(-1)prod_i sum a_i+q^(-2)S^vee`, while the reverse identity is
`S^vee=q^2S-q prod_i sum a_i`.  The apparent `q^(-2)` local multiplier is
therefore exactly saturated by the self-dual singular cone and supplies no
standalone Ratios saving.  Multiplicative character orthogonality identifies
the same object with the original four-factor Dirichlet-character moment.

`verify_singular_determinant_cone_self_duality.py` checks the complete
cyclotomic Fourier transform for every dual matrix over the first four prime
fields and thousands of signed four-leg functional equations.

## Finite Motohashi crossing spectrum

The conductor-one local transform of Balkanova--Frolenkov--Wu was rewritten
as a finite discriminant-incidence operator.  Its kernel is the double
multiplicative Fourier transform of

`eta([r(s+1)-s-2]^2-4(s+1))`.

The direct fiber count, the conic discriminant `16r`, the exact parity null
vector, BFW's row-square identity and the partial-Fourier Mellin reversal
were checked.  The companion Steinberg--Kloosterman module below now proves
the full operator target, so this earlier row diagnostic is no longer the
terminal status.

## Steinberg--Kloosterman convolution bound

The regular projective crossing block is

`M_q(a,b)=1_(a!=b)psi(-b^2/(b-a))`.

After inversion and diagonal phase conjugation, its Gram matrix is exactly
the compression of `L_q-jj^*-aa^*`, where `L_q` is additive convolution by

`B_q(0)=q`, `B_q(h)=psi(2/h)Kl_q(1/h^2)`.

The additive Fourier multipliers of `L_q` are `q+1` at zero and
`|Kl_q(k)|^2` for `k!=0`.  Hence `0<=M_q^*M_q<=4qI` by Weil, proving
`||M_q||<=2sqrt(q)`.  The centered discriminant operator is a compression
of this block, and the unnormalized double Mellin transform contributes the
factor `q-1`.  Therefore

`||P_0R_qP_0||<=2sqrt(q)`,

`||P_0K_qP_0||<=2(q-1)sqrt(q)`.

`verify_steinberg_kloosterman_convolution_bound.py` passed 297,120 checks
through odd prime 101.  The maximal sampled block and centered-crossing
ratios were `1.945613` and `1.936274`, respectively.  The remaining open
work is the global Motohashi/Ratios residue and coefficient assembly, not
the local `(FMCT)` norm.

New file hashes:

- `steinberg-kloosterman-convolution-bound.md`:
  `9F3C95BEE6642E76F0738B17297DF9A71B958F72F528DF7864F874B4D483D88F`
- `verify_steinberg_kloosterman_convolution_bound.py`:
  `9C1D01C1ED3AEE06A5BE251BCA30366BFE93082F128467BEBAC1DD53432DE017`

All 220 top-level Python files compile.  The package now contains 301
Markdown files and 213 `verify_*.py` programs.  The old and new crossing
verifiers pass 78,224 and 297,120 checks, respectively.

## Corrected Motohashi crossing global budget

The actual output-dependent local block has normalized norm
`q^(-1/4+o(1))` by the fourth-Schatten sheaf theorem.  For any exact
centered factorization `C=A^*T_qB`, Gram whitening turns the two outer maps
into contractions.  If the local-to-global wrappers cost `H^c`, the
surviving endpoint exponent is

`omega_c=[277-18(c+1)]/1108`.

Thus `c<=14` remains sufficient (`omega_14=7/1108`), whereas `c=15` loses
the power saving.  The older `2sqrt(q)` discriminant-kernel theorem remains
correct but does not include the output-dependent shell modulation.

`verify_motohashi_crossing_global_budget.py` passed 40 checks.

New file hashes:

- `motohashi-crossing-global-budget.md`:
  `18600AB1FBEFCDB9BBC34572A1BF3B18E88D66D589B02F98DF8D386C7C848BC1`
- `verify_motohashi_crossing_global_budget.py`:
  `CD83B432A65DCA7BB279D3C9570278DDB5A1489284F5387A92E32FEDC4BE8520`

## BFW--Han Wu local-test compatibility

BFW's conductor selector is a positive-type test in the same
`S(Mat_2)` used by Han Wu.  At conductor exponents `n=m=1`, its local dual
weight is exactly `K_q(chi,chi_0)`, so the proved crossing norm applies to
all superpositions of selectors.  The continuous spectral degenerate term
vanishes at a ramified conductor place because the relevant twisted
principal series has conductor `2n>n` and is killed by the selector.

`verify_bfw_han_wu_local_test_compatibility.py` passed 14,724 checks; the
largest sampled regular norm ratio was `1.794045` after division by
`q^(3/2)`.

New file hashes:

- `bfw-han-wu-local-test-compatibility.md`:
  `AC2761BC93CB18D51D61575685A5FEA90382ED6E34E0F2B85879765C0F592724`
- `verify_bfw-han-wu-local-test-compatibility.py`:
  `E9C4D1033AEA39C100665EA4F7DC7F3A8D11836E7B777006D1FA952DDD328384`

## Arbitrary-selector global Motohashi factorization

The conductor-one BFW tests are mutually orthogonal because their
characters are evaluated on the uniform `K_0(varpi)` diagonal quotient;
the two unipotent translations preserve this Gram matrix.  Han Wu's
Euler-factorized fourth-moment projection then sends any selector
superposition through the exact conductor matrix `K_q(chi,chi_0)`.
Archimedean factors, good-prime Euler factors and global fourth `L`-values
occur outside this matrix.  Whitening their natural Grams turns them into
partial isometries, so the global regular correlation retains the local
bound `2sqrt(q)/(q-1)` without `l1` summation.

The continuous degenerate distribution remains zero for every
superposition.  The remaining work is the explicit embedding of the two
Ratios coefficient legs and determinant register, plus equality of the two
geometric residues with the direct/swapped projections.

`verify_arbitrary_selector_global_motohashi_factorization.py` passed
74,828 checks; the largest ratio of the sampled normalized crossing norm
to its proved ceiling was `0.968137`.

New file hashes:

- `arbitrary-selector-global-motohashi-factorization.md`:
  `7C5EBC5C5C9CA8FFC9804F56E91F8BB8704F1E31864F89639A5D9B81D3C66629`
- `verify_arbitrary_selector_global_motohashi_factorization.py`:
  `DE1E99EC4F7145D851ADA958036535032DA8D38196A8FA24A9AEACEE82EC5192`

All 224 top-level Python files compile.  The package now contains 305
top-level Markdown files and 217 `verify_*.py` programs.

## Squarefree Motohashi crossing tensor

For odd squarefree `v`, the corrected output-dependent crossing is the CRT
tensor of its prime components.  Its pointed fourth price is
`F_4(T_v)<<v^(-1+o(1))`, hence its normalized norm gain is
`v^(-1/4+o(1))`.  Unit multipliers preserve the norm.  At the endpoint
`v~q^(143/277)`, the resulting power budget is `125/1108`, or
`999/17728` after the unconditional `theta=7/64` completion loss.

This theorem is not inserted into the rectangular target by fiat.  The
current Mellin expression is a diagonal one-character pairing; `(CSMC-RT)`
must first turn it into the two-character crossing and identify all local
degenerate CRT subsets with the already specified main projections.

`verify_squarefree_motohashi_crossing_tensor.py` passed 63,752 checks, and
`verify_corrected_squarefree_pointed_spectrum_budget.py` passed 16 checks.

New file hashes:

- `squarefree-motohashi-crossing-tensor.md`:
  `25663D60DC868F447360B17F72B15240FEB0E18D3552480B378427D3F66201B6`
- `verify_squarefree_motohashi-crossing-tensor.py`:
  `3A86FA9C3FCD8F371CC6BDE568C3DC483A7C382A903336ADE9C050F8C2EC5598`

## Crossing-inverse budget barrier

For the actual output-dependent block
`T_q=(q-1)^(-1)PB_1P`, the proved fourth-Schatten bound gives
`||T_q||<=q^(-1/4+o(1))`.  Every attempted pullback `V=T_qb` therefore
costs at least `q^(1/4-o(1))=H^(277/18-o(1))` at the endpoint,
which exceeds the admissible wrapper exponent `H^14`.  Equivalently, the
endpoint ledger gives `omega=-9/554`.  The calculation applies even to the
largest-singular-value direction, so better conditioning on a regular
quotient cannot rescue the inverse route.

`verify_crossing_inverse_budget_barrier.py` passed 100 checks; the smallest
sampled ratio of best-direction inverse cost to the universal lower bound
was `1.000000`.

New file hashes:

- `crossing-inverse-budget-barrier.md`:
  `7B0C58DE474479994A189AF50E4A79C97BDFEF51EB999013D6D2282EF15F259C`
- `verify_crossing_inverse_budget_barrier.py`:
  `D30CBB63D5C8E235EE447BD49C81A6DC5888E1CA2305E96B3409666DCA30A342`

## BHKM--Yang forward phase embedding

The substitution `Q=u`, `a=b=1`, `m=v`, `r=qj`, `n=k` in BHKM's
post-Poisson formula gives the exact target phase `e_v(qjk bar(u))`.
Before additive reciprocity it gives `e_u(-qjk bar(v))`; the small phase
`e(qjk/(uv))` completes the equality.  This is a balanced finite test and
places the two linked coordinates in the two-variable Whittaker input of
Yang's arbitrary-vector type-I identity.

The missing theorem `(YMWV)` is now explicit: assemble the squarefree
conductor direct sum before absolute values, prove continuity of the
regularized type-I periods on the explicit translate span, and match all
singular, dual, degenerate and residual terms.  The local vector
interpolation and spherical Hilbert-Gram norm are closed in later modules.

`verify_bhkm_yang_forward_phase_embedding.py` passed 187,804 checks; the
largest phase discrepancy was `6.437e-14`.

New file hashes:

- `bhkm-yang-forward-phase-embedding.md`:
  `8897AFD457BCE8E2E4C5638F07657A84EE5B4A4B3994A6AEEC5079950CB0ABE0`
- `verify_bhkm_yang_forward_phase_embedding.py`:
  `701E6DBDEF7F308B8C57BCD52360108C57A24C3C65C782474C82296B4781F130`

## Tempered spherical translate Gram bound

Macdonald's rank-one recurrence gives
`|phi_p(k)|<=(k+1)p^(-k/2)` for every tempered Satake parameter.  The
global translate Gram kernel is consequently bounded by
`tau(r)/sqrt(r)`, `r=mn/(m,n)^2`.  The gcd divisor identity and Schur's
test prove an `X^(o(1))` dyadic synthesis norm.  Therefore a primorial
common stabilizer does not itself force pointwise or `l1` assembly.

`verify_tempered_spherical_translate_gram.py` passed 38,508 checks.  The
largest local bound ratio was `1.000000`; the largest sampled operator
norm/absolute-row-sum ratio was `0.813527`.

New file hashes:

- `tempered-spherical-translate-gram.md`:
  `EEF8D8DCFCD9ACDDF0EA6B7044F6C3071A3AE01C0703205B499153B1A51A6549`
- `verify_tempered_spherical_translate_gram.py`:
  `EF6FCC5FC74D1396547A80138B3D85FA517ECCFF2B46BDDE1616E091549B2706`

All 227 top-level Python files compile.  The package now contains 308
top-level Markdown files and 220 `verify_*.py` programs.

## GL(3) two-cocharacter Gram bound

For `t(m,n)=diag(mn,n,1)`, relative valuations have the form
`(A+B,B,0)`.  Their dominant Cartan span is at least
`(|A|+|B|)/2`.  Harish--Chandra majorization and two gcd--Schur estimates
therefore prove a tempered spherical synthesis norm `(XH)^(o(1))`.  The
external prime in `(m,n)=(v,qj)` cancels from every relative coordinate.

`verify_gl3_two_cocharacter_gram_bound.py` passed 84,329 checks; the
largest sampled operator norm/absolute-row-sum ratio was `0.880379`.

New file hashes:

- `gl3-two-cocharacter-gram-bound.md`:
  `425CA922A6AD90D938FE08797A89CB2D5E8D9E93B918BEDBDE5AC78F9C3BD76B`
- `verify_gl3_two_cocharacter_gram_bound.py`:
  `B7314C4AE0745138A16AF04529E558E674CA4A0804F0B40240BF0B57FF40DEA0`

## GL(3) Casselman--Shalika interpolation

The `A_2` spherical Whittaker generating function is exactly

`(1-XY)/(P_std(X)P_dual(Y))`.

The two finite cubic Hecke filters therefore leave only the linked
difference `delta_(0,0)-delta_(1,1)`.  Any diagonal inverse is common-
divisor lifting and has only divisor-function complexity.  Yang's equation
(14.104) contains the same local numerator `1-AB`.

`verify_gl3_casselman_shalika_interpolation.py` passed 25,373 checks; the
largest filtered numerical error was `9.502e-13`.

New file hashes:

- `gl3-casselman-shalika-interpolation.md`:
  `658E5911B12ECA93F96BAF51C2E4D4B2DCC6E06C73E008898547AE91E10D3C9F`
- `verify_gl3_casselman_shalika_interpolation.py`:
  `F9FAF721647E334967B3D3AEFFA488B53522C92C969221171175FF5F9007B5BD`

All 229 top-level Python files compile.  The package now contains 310
top-level Markdown files and 222 `verify_*.py` programs.

## Squarefree selector direct sum

Distinct squarefree conductor supports differ at a prime where a ramified
BFW selector is orthogonal to the principal local direction.  The full
Mobius-signed regular assembly is therefore an orthogonal direct sum, and
its corrected normalized operator norm is `X^(-1/4+o(1))`.  After the
mandatory `H^(-1)` factor, the endpoint room is `omega<125/1108`, or
`omega<999/17728` after the `theta=7/64` completion loss.

This result is deliberately limited to the regular unit channel.  No
nonunit CRT layer or Type-I singular, degenerate or residual distribution
has been discarded or declared negligible.

`verify_squarefree_selector_direct_sum.py` passed 271 checks over 101
sampled direct-sum blocks.

New file hashes:

- `squarefree-selector-direct-sum.md`:
  `A4E2F0FBA2F0140BBD31F32664CBB7EEF4863259A04A890E0F33C21216170AAD`
- `verify_squarefree_selector_direct_sum.py`:
  `2C6A1D752139F6434461A707B95C003840E8AC927DE51B4D893F8F2644ADE441`

All 230 top-level Python files compile.  The package now contains 311
top-level Markdown files and 223 `verify_*.py` programs.

## BHKM local completion tensor

The exact three-block prime correction tensors into only `U^o(1)` states.
With the corrected pointed norm and `theta=7/64`, the endpoint room is
`999/17728`.
`verify_bhkm_local_completion_tensor.py` passed 2,483 checks.

- `bhkm-local-completion-tensor.md`: `6B86D68D0C7B12845ECE2337FD7D3D36A188C7EF1DB05E7457FF238F1C18D87F`
- `verify_bhkm_local_completion_tensor.py`: `6B0ECFABCA60B4CF82A5D44595936D249F91DBBFC3B774304CCE2FFA6FD5CC77`

## Maximal Eisenstein residue compression

For `pi=1 boxplus f`, regular dual matching is equivalent to the complete
combined residue identity.  The verifier passed 13,203 checks.

- `maximal-eisenstein-residue-compression.md`: `60BA67E2BC4D987677342D83FD4D951DB21A66B933CE13F4E1A28AE0977E0F00`
- `verify_maximal_eisenstein_residue_compression.py`: `23B136F9E0C061461C976EB34F2216DDB9CF11205E7D872752C3983D4137CA2D`

## Dual functional-equation bridge

The good-place factors match BHKM after one unitary `GL(1)` functional
equation.  The verifier passed 1,477 checks over 465 characters.

- `dual-functional-equation-bridge.md`: `A95F25FA6459F4814AC0FFBA9AE28C59EBFA486284127BC5BAF4479850D84949`
- `verify_dual_functional_equation_bridge.py`: `D94DF0573C56129E91DEC4654C5EA24CFCFFFF9990987C8AA276C40AC6695FE2`

## Yang ramified Mellin projector

Compact-torus idempotents give orthogonal conductor-one dual selectors;
the published Yang cutoff itself only sees unramified dual characters.
The verifier passed 2,904 checks.

- `yang-ramified-mellin-projector.md`: `6AC52201965DCBB3D486BD0CFB5B2399CEA00D0F2787C5BFE128B9A90F4D8D9B`
- `verify_yang_ramified_mellin_projector.py`: `330B4F7732A40A356C3CBCFAEED54E25384DD51430A4778FEB3557ACD42C0345`

## Maximal Godement matrix embedding

The BFW `Mat_2` test embeds isometrically in Yang's maximal-Eisenstein
`Mat_(2x3)` section and agrees exactly on the Levi.  The verifier passed
4,832 checks.

- `maximal-godement-matrix-embedding.md`: `FCB9A8E2174F31F400D0352B8DC6450EF06E708B97AD764D68234E24DA9AB4BE`
- `verify_maximal_godement_matrix_embedding.py`: `A99D83A154C4CA52CE23DD4EC78B924D3613446AC29718A8AD377F6E4CB86C71`

All 235 top-level Python files compile.  The package now contains 316
top-level Markdown files and 228 `verify_*.py` programs.

## Ramified and Archimedean whitening

Natural Gram whitening removes arbitrary nonzero diagonal local constants,
and the same polar-decomposition statement holds fiberwise in the
Archimedean Mellin direct integral.  The verifiers passed 2,376 and 60
checks, respectively.

- `ramified-normalization-whitening.md`: `22B50EFDE713122938B9CE0F38668A6B9C6B7DAB64E0C98307862675CC920348`
- `verify_ramified_normalization_whitening.py`: `60395F45F5090341112F97BF03651873AA96E11E013086B03644748EB68AE900`
- `archimedean-mellin-whitening.md`: `1A59B81DBE7B31593EAF467F7B29F2E43DEED96A8FF44A26AE7530926B499F05`
- `verify_archimedean_mellin_whitening.py`: `ED92652E23815593A1B5CF021767598D0FBDF95BECEE196B65B6CC29F2863F76`

## Yang dual-slice Gauss selector

This section is superseded by the source-convention correction below.
Yang's printed equation (1.9) uses a non-homomorphic `n_13` coordinate;
the actual Whittaker definition (2.5) gives the standard simple-root
character and changes the phase from `psi(r(y+z))` to `psi(ry)`.

- `yang-dual-slice-gauss-selector.md`: `E894CF05A7BBFD94699322CA5A751FB03DA15C29882D32D34CB515EA50043177`
- `verify_yang_dual_slice_gauss_selector.py`: `99E99DDEE8FFBBFD71C2406A3839B0B58DD4B6FCA5C7EFD3DBE5EC217E9CD538`

## Maximal-Eisenstein Hankel reduction

Yang's inverse-transposed long-Weyl slice reduces the **section-level**
Godement matrix variable exactly.  The generic type-I Whittaker function
has an additional maximal-parabolic Jacquet layer, recorded below.  The
section-level verifier passed 6,155 checks.

- `maximal-eisenstein-hankel-reduction.md`: `45621DE7D6C669D185B63AE0BF646B4D5775674E3FDE93FB62FEB12E8D5872CB`
- `verify_maximal_eisenstein_hankel_reduction.py`: `CCD848BD2D584AE958E5F8C598140549DC141BB1DADF5CCEE2D97230C07853D7`

## BFW--Jacquet open-cell map

An explicit birational map identifies the two regular matrix charts and
has Jacobian `-z/(ux^2)`.  The verifier passed 29,713 checks.

- `bfw-jacquet-open-cell-map.md`: `B9E51047CCBF1C95C7F969B5DF957F3F988F729EB87B4C4E62CF2ABCDAADF0DF`
- `verify_bfw_jacquet_open_cell_map.py`: `18F9B5E9281FF724A18A7EEA28D9CA31825AEBF717FFAF471EC89CDB371A3A0C`

## Conductor-one unit-shell normalization

BFW ramification leaves only the regular unit shell, where all coordinate
Jacobians, determinant powers and modulus characters have absolute value
one.  The verifier passed 533,427 checks.

- `conductor-one-unit-shell-normalization.md`: `B3B2156C8D7DB26BC1C2FBC1350D5C3B13312F2874DEF3A69FBC823FBA4EA88F`
- `verify_conductor_one_unit_shell_normalization.py`: `5B8066E4A0CD1D7DF01AC37EB94BE35F9363571698DEE4F6C449C9C4F0458AEA`

All 241 top-level Python files compile.  The package now contains 322
top-level Markdown files and 234 `verify_*.py` programs.

## BFW two-Fourier normal form

The exact conductor-one BFW kernel is a Gauss-normalized composition of
the shifted-character vector, one additive Fourier transform, incidence
dilation, a second shifted-character pairing and a multiplicative Mellin
transform.  The verifier passed 2,625 checks.

- `bfw-kernel-two-fourier-normal-form.md`:
  `6FB97D07E622F57A54746BF1546473CF8FB9350EF727EA02FE23B8DFC81B8FEA`
- `verify_bfw_kernel_two_fourier_normal_form.py`:
  `18DFB7860D0A6DD8730CF2FC0A306145BE51C7C272326DBE19CFFA08F33C8D3F`

## Ramified Whittaker Gauss shell

A conductor-one character localizes a spherical Whittaker/Mellin integral
to the unique shell `v(c)+n=-1`.  Representation independence requires
the concrete unfolding to force `n=0`; this is not assumed.  The verifier
passed 3,309 checks.

- `ramified-whittaker-gauss-shell.md`:
  `AF4651A0909A0021C1419F0AE819E538CC23A29456AE477D8EA8BF7079A7C4DA`
- `verify_ramified_whittaker_gauss_shell.py`:
  `E85D50F78416332C472DDE13F383008E6FB13AC2C6CD3BA4598F8B0B334CCB50`

## Yang full-group correction

Applying the Whittaker functional to Yang (6.1) preserves the full
`GL_2` integration domain.  The quotient printed in (6.3) cannot be
literal because its displayed integrand is not right-`N_2`-invariant.
The exact full-group change `C=g'h` was verified in 26,361 checks.

- `yang-godement-full-group-correction.md`:
  `0028C11F978E173F0B2B35F39C9C36C676B26BE0E8F36A6727BD4EFE8FA01569`
- `verify_yang_godement_full_group_correction.py`:
  `0B0505164A4C1EEB936ED9E2757FBFF87CB68E4DC2C8863420FD10688AF87C52`

## Generic-character correction

Yang (1.9)'s `psi(n_12+n_13)` is not a character of `N_3`.  The paper's
Whittaker definition (2.5) gives `psi(n_12+n_23)`, changing the
`u_13`-translation phase to `psi(ry)`.  Gauss projection therefore gives
`bar(chi)(y)` and kills `y=0`; it does not yet prove a BFW shifted factor.
The corrected verifier passed 1,132,853 checks.

- `yang-dual-slice-gauss-selector.md`:
  `03B6B2A39883F81223F58A137621DD36FD460A5C9533603DA8A028A98C5DCA03`
- `verify_yang_dual_slice_gauss_selector.py`:
  `27E5F785664D02A37DC493661223A6884F6C9EB92F199FD86A931D710C4C462A`

## Maximal-parabolic Jacquet matrix

This section corrects the first version below.  The open representative is
`w_1w_2`, but its stabilizer must be computed against the maximal
parabolic `Q`, not against `N`.  It is `N_12`, so the quotient variables
are `(beta,gamma)` in `u_13,u_23`, with phase `bar(psi)(gamma)`.  The
correct matrix has
`H=[[-beta y,beta],[rho-gamma y,gamma]]`; after `C=g'H`, its first column
is `C(-gamma/beta,(rho-gamma y)/beta)^t`.  The corrected verifier passed
248,284 checks.

- `maximal-parabolic-jacquet-matrix-reduction.md`:
  `6996A9D861EA3A6666EC7843B4D5450DD177D364379FA00DFF877C28582C6A52`
- `verify_maximal_parabolic_jacquet_matrix_reduction.py`:
  `D0864D3DB9E5E4EDF5096B62B3034FACC2BBBDA83D83578DC2CB28D3DAAB547A`

## BFW first-column lattice audit

The BFW regular chart still has entry valuations `(0,-1,1,0)` and unit
determinant, but the corrected Jacquet cutoff is membership in the moving
lattice `C^(-1)O^2`.  A `Q_5` example with fixed `rho/beta` and two
different `gamma` values gives opposite cutoff outcomes.  This disproves
the earlier radial-collapse claim.  The corrected verifier passed 885,604
checks over 59,040 regular lifts.

- `bfw-first-column-cutoff-collapse.md`:
  `8F81492C4F28DD37CB0E20F4D1CC84050F0B9C3CC71DE5F87DCBD3E99233331A`
- `verify_bfw_first_column_cutoff_collapse.py`:
  `1199B50A03A194D0DC3A340484214582389284CE2FCB9B9A62E982CFED9B86B6`

Corrected supporting hashes:

- `maximal-eisenstein-hankel-reduction.md`:
  `45621DE7D6C669D185B63AE0BF646B4D5775674E3FDE93FB62FEB12E8D5872CB`
- `maximal-godement-matrix-embedding.md`:
  `8EFA8C3B46C791ABC1428240C3BCC4189F4249590F25AD6BBF12EB4EA656CA0F`

## BFW--Jacquet lattice incidence

On the first ramified shell `gamma=varpi^(-1)a,y=varpi Y`, the corrected
moving-lattice cutoff becomes the finite-field incidence
`a(c_11+b_12Y)=b_12rho`.  It selects one unit outside one denominator
divisor and produces the Jacquet phase `e_p(-a)`.  The verifier passed
382,056 checks over 856 regular matrices.

- `bfw-jacquet-lattice-incidence.md`:
  `91BB4F6854EA2403C34C9E7C5577BEE8BCFC5F408424D453D5803445CCB4F0E1`
- `verify_bfw_jacquet_lattice_incidence.py`:
  `E322B16070C7CE28F8FB346677DBD3409071D224E134AD86887236B635F90D38`

## BFW--Jacquet projective coordinate

BFW Section 4.2.1 was checked against the rendered arXiv source.  Its
rational character factor becomes `A_chi(x)A_chi(y)`, while the translated
matrix has `c_11/b_12=(1+x)/y`; the incidence therefore selects
`a=rho y/(1+x+yY)`.  The verifier passed 201,584 checks over 2,624 tuples.

- `bfw-jacquet-projective-coordinate.md`:
  `1F9E0D8848446D667B285BD2BB9F5D859C4671CD5C96A7A78FD9E02E5A0F05E2`
- `verify_bfw_jacquet_projective_coordinate.py`:
  `A5B60FDFA5C6491F74E1DE570497995F3DE8F4C0435DBA2D6ED6E4CBA174CDB5`

## Jacquet Whittaker compact shell

The incidence congruence forces `HC^(-1) in GL_2(O)` on every regular
first-ramified fiber.  Thus a normalized spherical Whittaker vector is
exactly `1` and no Satake coefficient survives.  The verifier passed
354,024 checks over 39,336 fibers.

- `jacquet-whittaker-compact-shell.md`:
  `61160E78BEC80672771435BA42EBDCA0A99C52841A38FACFB7EC2D56A2700FAD`
- `verify_jacquet_whittaker_compact_shell.py`:
  `4802954341D188849EBFB78AA327FF5531E7A022394225F5E67A78FD22D3B514`

## Jacquet lattice shell classification

The Smith bounds for `C^(-1)O^2` are `v(q_1)>=-1,v(q_2)>=0`.  Hence no
regular normalized shell with `v(alpha)<-1` exists, and `v(alpha)=-1` is the entire
negative conductor direction.  The verifier passed 6,517,058 checks over
10,111 regular matrices.

- `jacquet-lattice-shell-classification.md`:
  `5F43E2FAA93EBB30E7F895F085842E66DBE00772A3B9BB2EA13D8F68BE40E3A5`
- `verify_jacquet_lattice_shell_classification.py`:
  `794A8811A6FA87AD02C0893FA8AE9DC350D121842F77FC7ED5743DFB28FFFF68`

## Higher integral-shell vanishings

For `v(alpha)=g>=1`, unit slack gives a depth-`g+1` additive Whittaker
phase and exact conductor-one Gauss cancellation.  Nonunit slack gives an
anti-dominant right-Iwasawa diagonal and zero spherical Whittaker support.
The verifiers passed 35,061 checks over 3,886 fibers and 202,090 checks
over 28,870 fibers.

- `integral-jacquet-generic-gauss-vanishing.md`:
  `61F93906186BEB05E7708A36A1640995331233F32E4E986088E6E7F19B3C88B7`
- `verify_integral_jacquet_generic_gauss_vanishing.py`:
  `33E80711D9AC299C75226E2D274601FE78743C44EB385BFCBF95ECDD4906ED58`
- `integral-jacquet-nonunit-support-vanishing.md`:
  `EA8F144EEF249BFD719D8E7EFB29725B9CC58339FD349AF5F711A405406E7B26`
- `verify_integral_jacquet_nonunit_support_vanishing.py`:
  `2EDE801ABDCFBD5AAA13149489DA3811EAB0A13E7F01A4D5D0E7B89A3D205404`

## Conductor-matched Jacquet Fourier coordinate

At `g=0`, the divisor `E=a c_11-rb_12=0` has zero spherical support.  Off
it, `t=b_12/E` is a bijective projective coordinate and the Whittaker
phase is exactly `e_p(beta Yt)`.  The verifier passed 203,696 checks over
26,042 fibers.

- `integral-jacquet-conductor-matched-fourier.md`:
  `FA208B745D9FD6889FD38CB72EB8481DDEF12928A8885F1B4F496913E4ACC868`
- `verify_integral_jacquet_conductor_matched_fourier.py`:
  `D5CF65EE1BED13AC0A7265ABF6F468080604B860D7C1A349D804572BFA1A6817`

## Yang--Jacquet scalar ledger

Yang (6.1), the corrected full-group (6.3), and (7.4) give the exact
character factor `chi(-1)^(-1)chi(det C)chi(rho/beta)` together with the
outer Tate characters and determinant powers.  The verifier passed
200,013 checks.

- `yang-jacquet-character-ledger.md`:
  `0C56C772577DC563B7673BB4B6766D22B8B0E90C60E9E95735705C50076DE2E5`
- `verify_yang_jacquet_character_ledger.py`:
  `E00C27C85B3CA7FB4A44B721C427059CA020DC1F3C90860E11CD658E375E40FE`

## Jacquet central-beta normalization

With `alpha=gamma/beta` and `R=rho/beta`, the cutoff is beta-independent
and the beta radial direction is an exact one-dimensional Tate--Gauss
factor.  The shell results are therefore scale-free in `alpha` on the
sector `R in O^x`.  The verifier passed 500,002 checks.

- `jacquet-central-beta-normalization.md`:
  `E26852B9BD31AB963157D919B3C89B52503CA5973139DE1B2C58FA38368165AE`
- `verify_jacquet_central_beta_normalization.py`:
  `B42D080C55B127DF36D2BE89EBA48ABE8CADCFB1E0136C3FDA398A7F3C1A86B3`

## Negative-R spherical-support vanishing

For `u=Cq`, the bottom row identity
`bottom(H_0C^(-1))=Delta^(-1)(u_2,-u_1)` makes every cutoff-admitted
`v(R)<0` sector anti-dominant.  Its spherical Whittaker value is zero.
The verifier passed 135,930 checks over 22,655 fibers.

- `negative-R-spherical-support-vanishing.md`:
  `90D139AB3DA382E0AC9C4566CFF97CE9E2484909A89499CF6E5FFE7B80012D6E`
- `verify_negative_R_spherical_support_vanishing.py`:
  `844DE9A33F63FAD55554E117AF5BDEE89B465C94F3C00B23A6A482F46A4E6AA3`

## Positive-R boundary Satake channel

On `v(R)=m>0,v(alpha)=-1`, the cutoff selects the unique residue
`c_11+b_12Y=0`; the Whittaker matrix lies in the dominant radial cell and
contributes `W_sigma(diag(varpi^m,1))`.  Its infinite radial series is now
resummed below.  The verifier passed 267,887 checks over 32,292 fibers.

- `positive-R-boundary-satake-channel.md`:
  `A97A3ECB135C7F7B9199FAF56D51EB1C70D612812171A6074F88F733E289CA10`
- `verify_positive_R_boundary_satake_channel.py`:
  `98E44031EF4C84D114A1BBC44D86786C2AF3E5FC0EDED44C967F5AF0F777D809`

## Positive-R integral-alpha classification

The exact bottom-row depth is generic `min(g,v(z))`, with one one-step
jump on the leading-coefficient incidence.  The verifier passed 231,215
checks over 46,243 fibers.

- `positive-R-integral-alpha-classification.md`:
  `898C8E00A6ACFA8772A68A3B5F125F01FA0F45BA7B296A69C4B0ACEF87058C63`
- `verify_positive_R_integral_alpha_classification.py`:
  `679E6F8CAE610F92E5005C6423E17D2FC52A8D26DB33518413DD71C4ECFC683B`

## Positive-R resonant-plane reduction

Only `m=g+1` contains a shifted residue factor, and spherical support
leaves exactly `(g,m)=(0,1),(1,2)`.  The verifier passed 2,642,753 checks.

- `positive-R-resonant-plane-reduction.md`:
  `C9461009A4B92D74098F09DE16164DDFE0D3FC8CB64483AE7FD5F43681532F2E`
- `verify_positive_R_resonant_plane_reduction.py`:
  `B7724166AA8D775A1907C66860938C87AEB4C95AA5D9A5400DEED01FCD0600DF`

## Shell character modulations

The positive resonances, positive-R negative-alpha boundary and the two
unit-R shells reduce to scalars or single projective multiplicative
modulations.  These are Mellin-label translations rather than global
scalar diagonals.  The three verifiers passed 64,608, 293,520 and 38,336
checks.

- `positive-R-resonant-character-diagonalization.md`:
  `A738F16B17FF7A6FAEA247DABB4D2BC4C9E962494B66C39D6689020255F9765B`
- `verify_positive_R_resonant_character_diagonalization.py`:
  `F306E23B4E148A0BC1A7783CEA16FF1169C1BBDDCCE0069F9F03A507BB77FDD6`
- `positive-R-negative-alpha-diagonalization.md`:
  `9E0B1C57B256895B28792961F377541E0FBA30482DAE177A1C182A792D10446C`
- `verify_positive_R_negative_alpha_diagonalization.py`:
  `8ADB8BA459FD5ABA17897423FE106FCDCA44BAE2C50BB0A3E7707C223453EDE3`
- `unit-R-shell-character-diagonalization.md`:
  `23FB4691D5AD69656F511C24F4C3357F5958F477C897A6351CB9D9F10ECC63D8`
- `verify_unit_R_shell_character_diagonalization.py`:
  `CA6F934852C32BB107A2652549DDE1C86709023DDDE33E44FE8E723C21E8AC70`

## Twisted BFW projective-modulation kernel

The determinant character shifts the BFW selector, and the complete
projective modulation factors into two Jacobi--Gauss transforms with an
explicit principal-selector zero mode.  The verifier passed 47,384 checks.

- `twisted-bfw-projective-modulation-kernel.md`:
  `C2FB221B8CB59B8C3A6EF8FFBAC96F228939F39CEDBEA7C45AAF9A887BF7D43B`
- `verify_twisted_bfw_projective_modulation_kernel.py`:
  `73FAA1FA7C2E753BE67ABC34504B2A1FEFA06FE1A3E806DCEC4D47997ED8F8AA`

## Twisted BFW incidence correspondence

Double Mellin transform identifies the output-dependent family with the
Kummer-weighted rational correspondence `B_delta`; singular values scale
exactly by `q-1`.  The verifier passed 3,408 checks over 98 regular pairs.
The corrected character dictionary gives
`Phi=r^3(r+1+s)/(rs-r-1)`.  The later exact `q=113` certificate refutes
the proposed `2sqrt(q)` endpoint without affecting this reduction.

- `twisted-bfw-incidence-correspondence.md`:
  `644565534F9DD68C43E59A8B745F49BE6C0D4DD6BAA6D049E31190475586E5D2`
- `verify_twisted_bfw_incidence_correspondence.py`:
  `5DEC79D36DEEE393E46B170B619125805E8EE494246B44FEA4A21045EDB7D0C3`
- `diagnose_twisted_bfw_spectrum.py`:
  `7F22136A0FE16CC87B541060ADCA875D6CC191D35D1275256904763A704BC0FB`

## Twisted BFW `PGL_2`--Steinberg reduction

For fixed `r`, the corrected incidence is the projective transformation
represented by `G_r=[[r^3,r^3(r+1)],[r,-(r+1)]]`.  The kernel is exactly
a boundary compression of `sum_r delta(r)St(G_r)`.  The verifier passed
6,840 checks.

- `twisted-bfw-pgl2-steinberg-reduction.md`:
  `8ED2BD6CBA7B4C04A1D3B7ADB8DC58A71C7B3998F9D266ACF11F85EE8A934F87`
- `verify_twisted_bfw_pgl2_steinberg_reduction.py`:
  `B5320C6018A5B4ADCC7E5A96ADCA86BC1AE2E88353F6EE465B5361CF26531996`

## Twisted Steinberg tensor--Euclidean interface

The projective permutations form a three-party incidence tensor with
flat left and right cut Grams `(q-2)I`.  Character twists are label-leg
unitary gauges, although their pointed Steinberg contraction norms vary.
The verifier passed 2,311 checks.

- `twisted-steinberg-tensor-euclidean-interface.md`:
  `EB7448F5AFD5D10E4768B08791B2831A74DE31EC311136BC59139A58D1846989`
- `verify_twisted_steinberg_tensor_euclidean_interface.py`:
  `6CA1FAA9EF2017D5C71750870FB5A14C195035CB9A5B296F576AA9EDED017988`

## Twisted Steinberg second-moment discriminant

The first connected word moment is `q(q-2)` plus a two-variable Kummer
sum.  The relative discriminant factors as
`(r-u)^2(r^2+ru+u^2)Q_6(r,u)`.  The verifier passed 241 checks.

- `twisted-steinberg-second-moment-discriminant.md`:
  `910C4EC4EA546B99E8A79399DDA89E095EA01CAA4A601459E1891C1645C678CE`
- `verify_twisted_steinberg_second_moment_discriminant.py`:
  `490EA7FC82CA2236D53629E0397ED9ACEF206D5C5C9D9C1B02CB9DC6B6122DEC`

## Twisted Steinberg fourth-moment word variety

The fourth identity-word locus has only the two full-dimensional pairing
components.  All additional projective collisions lie on explicit
bounded-degree exceptional curves, so they number `O(q)`.  The verifier
passed 1,621 checks.

- `twisted-steinberg-fourth-moment-word-variety.md`:
  `4C3CA31E15FF48B346F4BBADA0243944C290DBFE8B0E845061C8DB065998AE1C`
- `verify_twisted_steinberg_fourth_moment_word_variety.py`:
  `18461B5C64823987433F035B0C613BD3512DAFCF125770D09D67A365803DBD08`

## Twisted Steinberg Ihara--Bass reduction

The Hermitian bipartite lift satisfies the weighted Bass determinant
identity.  The proposed endpoint is equivalent to reduced radius
`sqrt(q)+sqrt(3)` and is now exactly refuted at `q=113`; the conversion
remains valid for corrected constants.  The verifier passed 17,025 checks.

- `twisted-steinberg-ihara-bass-reduction.md`:
  `B02EE687F7A936C0BDE7EBCF9D3159E31C99856953EE7F4CF147BB9D7C89FBC3`
- `verify_twisted_steinberg_ihara_bass_reduction.py`:
  `88E123864B63D9C21496BB22A7A0EF51145DCA06E3B58687982F0520204C3473`

## Twisted BFW Ramanujan counterexample

An explicit mean-zero integer vector over `F_113^x` gives squared Rayleigh
quotient `4380417887/9655744>452`.  This exactly refutes `(TBIC-R)` and
its Steinberg strengthening, without refuting a global Li--Liu hypothesis.
The verifier passed 12,444 integer checks.

- `twisted-bfw-ramanujan-counterexample.md`:
  `07BC6101214324A5FC3CA4FCDC8F7CF3E10FE72E7D215428553C3F7DDC6CBFFE`
- `verify_twisted_bfw_ramanujan_counterexample.py`:
  `2FD6E2FF6FCDE2E7DE290B0902CE4A07CE62CF8D3E2A1AD1905274D04D8AA697`

## Twisted Steinberg Kirillov--Kloosterman form

The Steinberg curve coefficient is expressed exactly as a chirped
Kloosterman transport plus two Gauss/Kummer boundary vectors.  The
untwisted zero-frequency column has energy `q+1-9/q`, so it cannot be
discarded when optimizing constants.  The verifier passed 3,684 checks.

- `twisted-steinberg-kirillov-kloosterman-normal-form.md`:
  `6EA40D2BD5E3C3065C315EF6B4E0DB32EF103A2AC9B25254C0BE0FE1181D6052`
- `verify_twisted_steinberg_kirillov_kloosterman_normal_form.py`:
  `3499D223F87D2E1E021F5439EA2F204C2328C82B772A8EB39EB9C77166368C3D`

## Twisted BFW quartic cover and monodromy

The centered incidence compression is exactly the centered root-count
kernel of a quartic cover with generic arithmetic monodromy `S_4`; the
excluded `r=-1` label is only a projected-out rank-one row.  The verifier
passed 8,768 checks.

- `twisted-bfw-quartic-cover-monodromy.md`:
  `16F51DD735DEC48B085C2A207A70D2049AC66E45852EC1FA1294D722847B6993`
- `verify_twisted_bfw_quartic_cover_monodromy.py`:
  `1ECD3F63F89B13CFFFB0AF32763C3DF04B13FC2B8B6B375D8298D6350FC5C9A1`

## Twisted BFW fourth-Schatten sheaf bound

The fixed-parameter quartic cover has geometric monodromy `S_4`.  Its
moving branch-support map has fibres of size at most four, so only `O(q)`
parameter pairs are exceptional.  Deligne correlation on all other pairs
gives
`||PB_1P||_(S^4)^4<<q^3` and therefore `||PB_1P||<<q^(3/4)`.
The verifier passed 47,556 checks.

- `twisted-bfw-fourth-schatten-sheaf-bound.md`:
  `9166CDC5475571AF5AB9C454C65F062F1DC2DF7853CAD78C6E53D4727D57AA06`
- `verify_twisted_bfw_fourth_schatten_sheaf_bound.py`:
  `4D29427AAF60F93B0BD8C505AEC35BA570713CA9AB0E88C1E2DC30152810F6C7`

## Corrected Motohashi wrapper-loss ledger

Known diagonal, Mellin, selector and tempered-translate operations cost
only `H^o(1)` in natural Gram norms.  Han Wu's fixed-test distributional
 estimate uses an unspecified Schwartz-seminorm order, so it does not by
 itself prove `c<=14`.  The generic Rankin--Selberg channel is now bounded
 with `c=1/2`; exact non-generic matching remains.  The verifier passed 48
 checks.

- `corrected-motohashi-wrapper-loss-ledger.md`:
  `69DB3AE7C0FE52F3E3DF11967E0D6D9F4EAC589E77C9E531C3475C2FF388A4FE`
- `verify_corrected_motohashi_wrapper_loss_ledger.py`:
  `C3298818F239B22F4761CA6E05FBFEB81C988BCD39FEF7CEE59172659CC786EF`

## Strongly tempered relative-Plancherel audit

The canonical relative period form is positive and convergent on tempered
fibres, but published strong-temperedness and family-meromorphy theorems do
not state a uniform operator norm on the growing torus-translate span.  The
audit isolates the required generalized-Gram comparison and passes 28
checks.

- `strongly-tempered-relative-plancherel-wrapper-audit.md`:
  `C094DE743789C506704E6C552852BB756DD88F79157A04642EF1901331D062A3`
- `verify_strongly_tempered_relative_plancherel_wrapper_audit.py`:
  `B320FFED0F74200F8F4486623EFA8A745E77515111C34B74EC8460E18B14CF08`

## Rank-one Rankin--Selberg period reduction

The arbitrary-vector open-orbit formula factors the generic relative form
as one Rankin--Selberg functional times its dual.  Thus
`G_rel=kappa bb^*` and the exact missing norm is
`kappa b^*G_std^dagger b`.  The zero-translate spherical density is
uniformly bounded; the translated Whittaker-energy theorem now bounds the
non-spherical restriction with `c=1/2`.  The verifier passed 2,274 checks.

- `rank-one-rankin-selberg-period-reduction.md`:
  `96CAA1029A91A6D8A8063B1BB94C421C12768649D566C288326B37BBD600C221`
- `verify_rank_one_rankin_selberg_period_reduction.py`:
  `E4C8461FD9653705763D7B4B98C2EEA19386D4398A5F0EC001F8441E56E5A5B5`

## Torus Riesz frame from Fourier positivity

The Fourier density of a spherical matrix coefficient on the full split
torus is strictly positive.  Harish--Chandra decay makes it `1+O(1/p)` at
all sufficiently large primes, while the finitely many small primes have a
fixed positive minimum.  Hence the adelic translate Gram has two-sided
`(XH)^o(1)` frame bounds and its pseudoinverse adds no power loss.  The
verifier passed 1,584 checks.

- `torus-riesz-frame-from-fourier-positivity.md`:
  `3EBFF674DB589482AC9CC0F8E3070B1E3090C21E1AEE946B657D9D3094AF6136`
- `verify_torus_riesz_frame_from_fourier_positivity.py`:
  `92FC9D8FD3403B407C9E71CD1B700AE2CD44AB36CC19FD604D13F9B2912C0F2A`

## Rankin--Selberg relative Cartan coordinate

The quotient `Delta GL_2\(GL_3 x GL_2)` is explicitly reduced to `GL_3`,
and the target translate becomes `diag(vqj/k,qj,1)`.  Its local signature
`(V+J-K,J,0)` has three Weyl chambers with Cartan lengths `V+J-K`, `J`, and
`K-V`.  The geometry is correct, while the exact central Whittaker
reindexing shows that `J` costs only a unit phase in the functional used by
the wrapper.  The verifier passed 272,642 checks.

- `rankin-selberg-relative-cartan-coordinate.md`:
  `C9011BBF051FF0009617AA3FECD676075E6D59455F8B8F31F5F3B55E18B12344`
- `verify_rankin_selberg_relative_cartan_coordinate.py`:
  `4AE821160B9A999FB5E637387C38A676E3A116F53EEA7298A4E87ECACF9C4A91`

## Pointed contractive incidence spectrum

The pointed label covector is now part of the tensor object and is pulled
back exactly by contractive local maps.  Pointed contraction is therefore a
semiring functor to matrices, and every Schatten power pulls back to a
scale-sensitive pointed spectral point.  Applied to the centered BFW
incidence tensor, its fourth point is the proved `S_4` sheaf moment and gives
the normalized local gain `q^(-1/4)`.  The verifier passed 458 checks.

- `pointed-contractive-incidence-spectrum.md`:
  `53942DBC240D74DC0543F6579D4A8B193B9525B5AAA4BB00FA31A8AA0150AE9D`
- `verify_pointed_contractive_incidence_spectrum.py`:
  `D3CE6E8534D9EAD012CE6E076E8CAC203657618897CEA0614B4E96E833AD4509`

## Translated Rankin--Selberg Whittaker energy

The local central Rankin--Selberg integral has an exact two-quadrant
Casselman--Shalika expansion.  Reindexing the central Iwasawa coordinate
turns `J=nu_p(qj)` into a unit phase and gives at least
`p^(-(V+K)/2)` decay, strengthened to `p^(-V)` when `V>=K`.  The global
squared sample energy is `H^(1+o(1))`, so the generic wrapper has `c=1/2`
and leaves exponent `125/554`.  The verifier passed 143,798 checks.

- `rankin-selberg-translated-whittaker-energy.md`:
  `324EB06FDDEF856E538A4C3F7CE63207332F70EB85660CAD331E95AC8BF638A5`
- `verify_rankin_selberg_translated_whittaker_energy.py`:
  `BD19FBFCFCC80FAD0B685E5D29246135E54AA05DB9DA3E9768C16BB4541C49E8`

## Positive-R boundary Satake resummation

The complete positive radial boundary is an exact standard local factor:
`sum_(m>=1)z^m W_m=L_p(1/2+a,sigma tensor theta)-1`.  On the unitary line
the multiplier and its inverse have squarefree subpower cost, while the
remaining projective modulation is unitary.  The radial size problem is
closed; fixed scalar and residue assignment remain.  The verifier passed
1,100 checks.

- `positive-R-boundary-satake-resummation.md`:
  `AF2594942F2F960C6281D73E2911B0C53CF39357D1FAC2A9C45995CD5EE914FD`
- `verify_positive_R_boundary_satake_resummation.py`:
  `92C3C739D19F19552B06A733205DA399EA0495A7F650E1A39F0F4415C9765572`

All 283 top-level Python files compile.  The package now contains 362
top-level Markdown files and 275 `verify_*.py` programs.  A recursive
`compileall` also entered the cached Lean/mathlib tree and found one
Python-version-specific benchmark script; that cache is not part of the
top-level research package.

## Global compensated assembly audit

The conductor identity `(CMEU_q)` is no longer the frontier.  The audit
isolates the missing global commutative square `(GATI)`: one correlated
adelic matrix test must have both the centered determinant orbital expansion
and the translated Rankin--Selberg spectral expansion.  It also separates
the fixed-prime Han Wu route from the variable-squarefree BHKM route.  The
verifier passed 48 normalization, endpoint, Mellin-zero and tensor-rank
checks while deliberately leaving `(GATI)` false in its status guard.

- `global-compensated-assembly-audit.md`:
  `AA5E0E28239EF6F7278A59ACF81A8EDB4F1D6C0BF987AD771FE5DC916B354C7B`
- `verify_global_compensated_assembly_audit.py`:
  `8B579D13BF693001FF964B613E016F7FAB1A04B2F94425DD58D4DB9A98C28C2A`

## Yang Type-I minimal-Eisenstein host

Yang's Type-I Theorem A, rather than the maximal-Eisenstein BHKM formula or
Yang's Type-II theorem, is the correct global host for Han Wu's cubic/fourth
architecture.  At `E_3=1 boxplus 1 boxplus 1` its regular side has the
cubic `GL(2)` weight and its dual side has four `GL(1)` factors.  The
central residual loci are exactly `+/-1/2`.  Exact equality of Yang's and
Han Wu's complete distributions for the same test is isolated as `(YHCI)`.
The verifier passed 49 checks.

- `yang-minimal-eisenstein-global-host-audit.md`:
  `0231B6E8F4E54CBE3BACDC1DC8C6E7CB4FDC6D4BDFEE6D2987F5CBBB853F958C`
- `verify_yang_minimal_eisenstein_global_host_audit.py`:
  `7200922A2269149C8EE437561AFE4D3404E7921B6E999E70C7D05670E05FBE31`

## Minimal Godement nesting reduction

Yang's minimal section is a nested maximal Godement convolution.  Inserting
the BFW matrix test in the final two columns gives the same full-`GL(2)`
local convolution with an inner unramified principal series.  This transfers
the closed conductor block and the good-prime `E_3` Satake dictionary to the
minimal Type-I host.  The remaining `(YHCI)` obligations are Archimedean and
global-distributional.  The verifier passed 121 checks.

- `minimal-godement-nesting-reduction.md`:
  `DA4397F8E5E573C09A933B064D11A8ABB4BA980A6F40CAD96071BB0B33D7D0ED`
- `verify_minimal_godement_nesting_reduction.py`:
  `34D15F1C346A4CEB2CB596B3F0C56FA8BCCF8E5EBCD55642E9C0B29A7D8457CA`

## Archimedean minimal-Godement multiplier target

The remaining infinity-place comparison is reduced to the explicit parity
multiplier identity `(AMGM)`.  Once the normalized multipliers are
holomorphic and nonzero on the center strip with at-most-exponential inverse
growth, the Gaussian BHKM Mellin weight absorbs their inverses inside the
existing Schwartz right inverse.  The verifier passed 1,057 Gaussian
domination and endpoint-zero checks; it does not compute the multiplier.

- `archimedean-minimal-godement-multiplier-target.md`:
  `49C36AB8B45F6B15431A2DCC68F691D866E104E3DDF000C0EFF57E95512C294E`
- `verify_archimedean_minimal_godement_multiplier_target.py`:
  `224906CA593815CD12AC3310F63CF368E53719F33A9D83B494058D5DC47075BF`

The focused regression suite for the global assembly, conductor transfer,
good-prime dictionary, central residues, Archimedean right inverse and
Rankin--Selberg sample energy now passes 3,205,593 checks.  These checks do
not certify `(AMGM)`, `(YHCI)` or `(GATI)`.

## Yang direct Type-I rerouting

The source audit found that the minimal-Eisenstein collision is already
regularized in Yang's Type-I construction.  The degenerate and
dagger-degenerate terms are defined by three nested Cauchy integrals on
distinct radii, while the initially holomorphic terms are specialized at
zero before meromorphic continuation.  The former open label `(YCOLL)` is
therefore withdrawn.  The updated verifier passes 15 checks.  After the
later Gram modules it records analytic `(YUCT-AN)` as closed and retains
exact same-test `(YUCT-EX)` and `(YDRT)` as false status guards.

## Shrinking Cauchy collision stability

The abstract exponent audit uses collision radii
`epsilon_U asymp 1/log(2U)`.  Fixed-order poles contribute only a power of
`log U`, and all conductor-prime twists multiply to a bounded factor.
Consequently the `U^(-1/4+o(1))` operator norm,
`F_4(T_U)<<U^(-1+o(1))`, and endpoint room `999/17728` survive the
collision regularization.  The verifier passes 20 checks.  The later finite
and Archimedean modules verify application to the exact BFW-inserted family;
the full boundary match remains `(YDRT)`.

## Minimal-collision conductor shells

The regular conductor block is exactly independent of the inner minimal
principal-series parameters.  The first negative shell has compact
Whittaker argument and value `1`; the conductor-matched integral shell has
unit Iwasawa diagonal and a Satake-free additive phase; all deeper shells
vanish uniformly.  This avoids the invalid inference that a small
entrywise perturbation must preserve the fourth-Schatten cancellation.
The verifier passes 7,648 checks.  This module left global boundary and
Archimedean uniformity to the later Gram modules; the full operator
identification is still `(YDRT)`.

## Type-I collision pole order

All six minimal degenerate Weyl channels were audited from Yang's source.
Five normalized local products are explicitly holomorphic; only the
`w_2` factor is stated meromorphic.  The source inventory verifier passes
24 checks.

The finite-place `w_2` exception is removed by Yang's own Kirillov
factorization and the JPSS local zeta-ideal theorem: after division by the
four printed pair factors, the local Rankin--Selberg integral is Laurent
polynomial, and the fifth inverse local factor is polynomial.  The verifier
passes 18 checks.  Thus the collision pole order cannot grow with
`omega(U)`.  This closes the pole-order part of `(YUCT)` while leaving the
complete boundary Gram and `(YDRT)` open.

## Finite-boundary Cauchy Gram control

The six degenerate channels and the singular/residual finite-place factors
are normalized local zeta integrals with uniformly bounded Laurent support.
For a fixed Laurent coefficient of their squarefree product, the exact
multinomial Leibniz sum is bounded by `(sum_(p|U)log p)^k`, so the nested
Cauchy extraction costs only a power of `log U`.  Combined with the exact
regular-shell independence, this closes the complete finite-place part of
`(YUCT)`.  The verifier passes 131 exact and numerical guards.  This module
alone leaves Archimedean natural-Gram uniformity and `(YDRT)` open.

## Archimedean Cauchy Gram whitening

For every polynomially sized determinant dilation, Mellin covariance gives
the diagonal factor `a^z`.  It is unitary on the central line, uniformly
conditioned on the shrinking collision polydisc, and its fixed derivatives
cost only powers of `log U`.  Fiberwise Moore--Penrose whitening removes the
fixed Gamma and test multipliers, including multiplier zeros.  The verifier
passes 166 checks.  Combined with the regular-shell and finite-boundary
modules, this proves `(YUCT-AN)`.  It does not construct the actual
correlated same-test family `(YUCT-EX)`, prove pointwise `(AMGM)`, or prove
the distribution identity `(YDRT)`.

## YDRT boundary by subtraction

The complete Yang identity and the exact AFE are grouped respectively as
`Y_tot=Y_open+Y_bd` and `R_tot=R_ctr+R_bd`.  Equality of the total moments
and of the regular open orbits forces equality of the complete boundary
germs; linear Cauchy extraction automatically retains collision
derivatives.  The verifier passes 1,202 exact rational checks.  This removes
the need for six termwise Weyl matches, but does not prove the same-test
global identities `(YTOT)` and `(YOPEN)`; their content is the open
`(GATI)`/`(ADRC11)` intertwiner.

## OpenAI exact/crossing phase-scope audit

The complete manuscript source was checked beyond `prices.tex`.  Exact
descent/compression preserves tensor-network values, signed protocol marks
are Euclidean directions, and the free-fermion crossing signs reduce via
CAR and compound Cauchy--Binet to an identity block of norm one.  The
verifier passes 95 source and exact-integer checks.  No theorem in these
chapters supplies the fixed-target arithmetic negative energy required by
`(FFM)/(PCB-RE)`.

- `finite-boundary-cauchy-gram-control.md`:
  `B9CC95F0D95BEF180C7EF81A44106F6790B1F62CE670352FCC6C67DB7BBA9CAD`
- `verify_finite_boundary_cauchy_gram_control.py`:
  `452C5C64EF19A8A8EFAAA77CC03CD08BA950A99074451F23597CD53B1BDA7640`
- `archimedean-cauchy-gram-whitening.md`:
  `08EFBACD3B6BCD0F885674F527B2B303FEE2DC7BBBCADFBA82D7692B56E1CD2E`
- `verify_archimedean_cauchy_gram_whitening.py`:
  `0A94105A484680EC89C1D3272329330D7426625876BDC99DDE9E79900FCA2C1E`
- `ydrt-boundary-by-subtraction.md`:
  `E249579285696CD703045490DC36A82D058BBD6CF7E85834E413EFE136242A9B`
- `verify_ydrt_boundary_by_subtraction.py`:
  `8FD940228A82CFBC90F8DA99E0BDD26BDCD7B29D35E3D1F9AA4866A0A5002A68`

The focused direct-Type-I regression suite passes 9,224 checks.  It proves
`(YUCT-AN)` and the boundary-subtraction reduction, but not `(YUCT-EX)`,
`(YTOT)`, `(YOPEN)`, `(YDRT)`, the projected Li--Liu hypothesis or Goldbach.

## Critical Cauchy transport bridge

The nearest-neighbor `(P2H)` graph was replaced by complete coordinate paths
with conductance `|i-j|^(-2)`.  For `1/2`-Holder Hardy features the price is
only harmonic, `O(log R)`, whereas the graph spectral gap is of order
`R^(-1)`.  This yields a deterministic `sqrt(R log R)` coefficient-`L2`
bound and the new sufficient condition `(C2H)`.  The chordal periodization
has the exact Cauchy spectrum `2k(R-k)/R^2`.  The verifier passes 788 checks,
including pseudoinverse energies and the two-dimensional row-mass identity.
The result weakens the required arithmetic input but does not prove its
exact model-matched split-cell form or the critical Goldbach mass.

The associated Li--Liu range audit passes 1,301 exact-rational checks.  Even
with an optimistic full `1/N` fixed-modulus sampling gain, the published
`X^(5/2)` energy yields `X^(3/4)/N` up to logarithms and stops at the exact
power boundary `X=N^(4/3)`.  It therefore does not reach any integer block
`X=N^j` with `j>=2` in the finite-window theorem.

## OpenAI/Cauchy tensor and shifted-arc interfaces

The graph Beckmann connector was factored into a scalar flow Hilbert leg and
a Hilbert--Schmidt operator-increment leg.  Source and feature energies
multiply exactly under tensor products; OpenAI Hilbert placements realize
them as asymptotic wire prices, and Crofton--Schatten `H_2` retains absolute
scale.  The verifier passes 1,667 checks.  A same-magnitude opposite-phase
test confirms that the ordinary positive price does not create the missing
cancellation.

Roots-of-unity downsampling then converts the chordal Cauchy source norm into
the shifted-arc identity `(RU-C)`.  A second exact character transform gives
the parity-twisted covariance `(RU-PT)`.  The verifier passes 8,154 checks,
including arbitrary complex cyclic sequences, convolutions, zero-mode
separation and finite-prime character orthogonality.  The resulting `(LSA4)`
is sufficient for `(C2H)` but remains an unproved arithmetic estimate.

The positive shifted-arc barrier passes 1,428 checks.  It constructs aligned
and balanced rational-cell arrays with identical pointwise magnitudes,
positive moments, singular values and tensor-power data, but constant versus
zero Cauchy shell energy.  This rules out any completion based solely on a
sharper phase-blind fourth moment; `(RU-PT)` must retain coherent parity.

- `positive-shifted-arc-fourth-moment-barrier.md`:
  `CAB32301B048F85F5999296D0CFF8F10E307757062E09104C047E1DCD4866493`
- `verify_positive_shifted_arc_fourth_moment_barrier.py`:
  `A2188BDFC2CC84097ADE90818DF5789EA473E1FCFD1D40A2BFE63BE5A121DBF0`

- `openai-cauchy-beckmann-tensor-interface.md`:
  `734B335819709E1159F4BFE21E64C4F8BE1B7C1FBB312E63D9FFE87948290F20`
- `verify_openai_cauchy_beckmann_tensor_interface.py`:
  `C562841941017F33BC47A478F48131B0A2E1A37EE0CDB8FC6AB27D0E60BE33E4`
- `cauchy-root-of-unity-shifted-arc-bridge.md`:
  `8DCE31FBFB4328A581C53E9879A7E1703B6131F6061540A040FCCFD15136F9E7`
- `verify_cauchy_root_of_unity_shifted_arc_bridge.py`:
  `C8B7C9435A55D6C7236E540CBF02C5430FA9688757DA18865332CA24B0535EDE`

- `critical-cauchy-transport-bridge.md`:
  `93E8A860FAC84BC6944FD28E13761CE059E7EA81B35569CDD850AD8ABC60FC2A`
- `verify_critical_cauchy_transport_bridge.py`:
  `9454D9A367136AB526349143165C31D6725C1815F4936E22294D503C0F99EEF7`
- `cauchy-li-liu-fourth-moment-range-audit.md`:
  `2A7BFEDA79E0924135AF4D4C25FFDA9CAC85CC70DE582B9A9D27CB25D1A5485E`
- `verify_cauchy_li_liu_range_audit.py`:
  `4500B723C8D9E258019A076106F8BA9A173D55F63784E7BBCC9F1FE5EFD08585`

## Cauchy sparse capacity and frequency hybrid

The exact physical-space inverse of the chordal Cauchy Laplacian is the
finite logarithmic kernel `G_R(d)=sum_(k<R)cos(2pi kd/R)/k`. One spike costs
exactly `H_(R-1)`, while a coherent interval of `B` spikes has energy
`asymp B^2[1+log(R/B)]`. The sparse-capacity verifier passes 9,310 checks.
This proves that the GRH exceptional-set cardinality cannot substitute for
phase or capacity control.

The frequency-hybrid verifier passes 40,982 checks. It proves the exact
high-mode inequality `E_>=K<=(R/K)||r||_2^2`, recovers the `X=N^2`
cutoff boundary for the published fourth-moment exponent, and verifies that
a diagonal-scale fixed-progression energy leaves only a `1/N`
polylogarithmic fraction of low modes and an additive-shift window of width
`polylog(N)/N^2`. The resulting implication remains conditional on
`(OPT-L2)`, `(HLSA)`, split-cell matching and anchored masses.

- `cauchy-sparse-exception-capacity-audit.md`:
  `E4BEFB75E54044C620FC7A8A1235C7B7B09FA3E62101D07F2F3DD4EF39F86B8B`
- `verify_cauchy_sparse_exception_capacity.py`:
  `1966211B492AA686A5867F02624EE40B90F82F7E8435F7949F035CDB25AB9410`
- `cauchy-frequency-hybrid-criterion.md`:
  `B9F2B882A651F85734A87E0EC3C417A1EA5F608C807B741B139603F1149E41A9`
- `verify_cauchy_frequency_hybrid.py`:
  `7C3E3B972F3394A45635FB8E331295777FFF21CCCBFCCE6EE7939B6A63AED32D`

## Homometric prime phase retrieval

A crystallographic homometry test supplies a nonnegative prime-supported
version of the phase barrier. Two four-point sets have identical ordered
difference multisets and therefore identical Fourier magnitudes, but their
ordered sum multiplicities differ. The affine copy used in the verifier is
supported on six certified primes near `1225087`; the selected subsets give
target counts `2` and `1`. With exact Lambda weights their magnitude gap is
uniformly at most `144/1225087`, while their target coefficient difference
is within `0.001` relative error of `(log 1225087)^2`. The verifier passes
31,520 checks, including exact combinatorics, primality, 10,001 phaseless
samples and 20,001 weighted perturbation samples.

- `homometric-prime-phase-retrieval-barrier.md`:
  `96E4D7C9E90281F00F40A190EAF5A9D7FBE3497B29AD9246847095A111A41CBB`
- `verify_homometric_prime_phase_retrieval.py`:
  `D380E786742E3A3392BD09FCCA4E68F80E49E32204C4C48A318A67200A67E046`

## Fixed-progression energy and GRH multiple averages

The fixed-progression verifier passes 5,128 checks. It verifies for scalar
and Hilbert-valued coefficients that roots-of-unity projection, zero-residue
energy allocation and the coherent rational-shift correlation are identical.
For quadratic coefficient polynomials it also checks the direct four-index
equal-total expansion. The vector form makes the split-prefix obligation
exact, while an alternating selected-target sequence confirms that bounded
first moments do not control second moments.

The GRH multiple-average audit passes 10,136 checks. It verifies the exact
change-of-centering decomposition, dyadic differencing and the scale algebra.
The published error relative to `G(X)/phi(N)` has normalized budget
`e^(-2j)log^3X`, but the unclosed Fujii-wave budget relative to the Li--Liu
model is `e^(-2j)N^(j/2-1)polylog(N)` on `X=N^j`. This is an applicability
audit, not a numerical test of GRH or Goldbach.

- `fixed-progression-error-energy-interface.md`:
  `B70E03F409B7DBF50B001C5C3C435922680A8D87E3A7F794A2FCA209FA7D1D62`
- `verify_fixed_progression_error_energy.py`:
  `41AACB77B55B863EBFBB23119D46E66BC65D93205FB552156B5B82AF328466CE`
- `grh-goldbach-multiple-average-audit.md`:
  `C23F30C3613C6FF40D6DC4A47F40AE743E0F8F245F8399F62558D6C07EEF77E8`
- `verify_grh_goldbach_multiple_average_audit.py`:
  `2D3A92560951342E5C2A4809184AEE37ED04C3A64D2DE42C2103CEAF9C22BED3`

## Quotient-character second chaos

The quotient-character verifier passes 4,340 checks. For random endpoint
sequences at seven prime moduli it compares the direct ordered convolution at
targets `qN` with both the reflected residue-fiber product and the complete
multiplicative-character transform. It then checks the double-character Gram
formula `(QC8)` and quotient-circle Parseval. A coherent synthetic family
verifies that Cauchy is larger than the character-diagonal prediction by the
exact factor `phi(N)`.

- `quotient-character-second-chaos-interface.md`:
  `F6EA91A9A4E26590F261796D7D1F8597B68BE6A2321F153B3A684305D41F739A`
- `verify_quotient_character_second_chaos.py`:
  `4E4588DDC4E35DDC161D92E6460DCD49D929AFCBC5EC374CB4EC70B6DB3A38CE`

## Low-band sliding variance

The low-band verifier passes 3,596 checks. It checks the Dirichlet-kernel Parseval identity, the
pointwise domination of every normalized cyclic window variance by the
chordal Cauchy energy, and the dyadic window upper bound for every retained
low shell. New nonzero-mode tests verify the exact orthogonal decomposition
`V_H(r)=H|sum r|^2/R+V_H(r^0)` and the long-block anchor bound
`|sum r|^2<=16V_(floor(R/8))(r)`. Pure Fourier waves verify that zero block
mass alone does not control the low-band variance. The scale checks confirm
that the shortest physical target interval at the hybrid cutoff is
`N^2 omega_N^2/polylog(X)`. These anchor tests apply for `R>=16`; they do not
replace the finite short-block fixed-target laws.

- `low-band-sliding-goldbach-variance.md`:
  `CBB812184BE8A48EEA7458CAA47011ADE5EEF8A7D4F6CBFA280DBBE17092EA88`
- `verify_low_band_sliding_goldbach_variance.py`:
  `5204E5BAF99D2222A388D5DF222616424D5962033DFB2BC5FA5147A108E43B03`

## Ratio-character energy allocation

The ratio-character verifier passes 11,256 checks. It reconstructs
`P_chi P_(bar chi)` from multiplicative-ratio fibers for random polynomial
data, applies arbitrary exact model subtraction, and verifies the selected
`u=-1` identity, character Parseval, the full signed double-character Gram
and its off-diagonal subtraction. Coherent one-fiber data saturate the lost
`phi(N)` factor; equal-energy fibers make the allocation law exact.

- `ratio-character-energy-allocation-equivalence.md`:
  `BE35208E193562158151E47047B1AA804DEAB01E010FE3360CC456A2A0C77996`
- `verify_ratio_character_energy_allocation.py`:
  `A9B88E288A81E21E255C68BE43ADA58265586372AAEBAF8C256005581AAE2C15`

## Goldbach BDH applicability

The applicability verifier passes 81 checks. Prescribed-modulus spike arrays
show that a nonnegative BDH average cannot be divided by the number of
modulus/residue classes at a fixed `(N,0)`. Alternating residuals separate
bounded first moments from square energy, sparse high-amplitude residuals
separate exceptional-set cardinality from weighted energy, and the scale
ledger verifies that the hybrid target width on `X=N^j` has exponent `2/j`.
The associated document audits the relevant Goldbach-in-progressions,
general BDH and variational BDH quantifiers and states the new fixed-modulus
target `(PFBDH)`.

- `goldbach-bdh-applicability-audit.md`:
  `409D3803EB1E1F8F062F552FDC9266F2FA805F99C42A4D4A5358CA7A5CC8066D`
- `verify_goldbach_bdh_applicability.py`:
  `84E594A0A4F2232B6DA5BCFAC35CE5FEFC72D05EC0D40417B95681EEACF05841`

## Fejer--Carleson PFBDH interface

The Fejer--Carleson verifier passes 9,005 checks. Random cyclic rows verify
the shifted-correlation expansion, Fourier correlation identity and positive
Fejer spectral form. It checks the explicit local-mass consequence
`M(1/(2H))<=pi^2V_H/(4H)` and the converse dyadic Carleson bound
`V_H<=2A`. Pure first-mode rows retain fixed total Parseval mass while
inflating the retained sliding variance, confirming that total `(OPT-L2*)`
energy does not imply the low-frequency density law.

- `fejer-carleson-pfbdh-interface.md`:
  `E861E0C171760DA316A29095AB19BB52ACB67F5DCFA55643563033575D9BDAB0`
- `verify_fejer_carleson_pfbdh.py`:
  `0FA41457C72DA05742DA51492746BE05087774AD8F1E8D6F2EC0C2163A46EA39`

## Mellin-zero quotient frequency

The optimized radix-2 verifier passes 35,891 checks. For positive and
negative Mellin heights on factor-two blocks it locates the largest additive
Fourier coefficient inside the stationary interval up to a fixed endpoint
allowance. It verifies pointwise that height products add, including high
opposite heights with fixed low effective height, and checks the quadratic
energy amplification of coherent equal-height waves. The module therefore
tests the exact spectral mechanism and the logical insufficiency of GRH
alone, not any empirical claim about actual zero statistics.

- `mellin-zero-quotient-frequency-interface.md`:
  `3E7879B7A479CF30A3B96F0049DE30CA065345D223D4E737C3C9E3EF178ABE5D`
- `verify_mellin_zero_quotient_frequency.py`:
  `E10971FCA4F026612F1B9C4B4ED526FBE21F6724497D181FEBB6DFAD00FA1E21`

## Equivariant label erasure and fixed-modulus fourth moments

The equivariant Carleson verifier passes 7,064 checks. It verifies cyclic
interval-density contraction under convolution, the exact tagged second-
chaos energy identity, the `sqrt(R)` label-erasure norm and saturation by
coherent fibers. The label-erasure rigidity verifier passes 355 checks and
confirms the principal-angle formula, coordinate/Fourier extremizers and
unchanged tensor-power roots.

The Li--Liu terminal-gap verifier passes 207 checks. It checks
`T=X/N^2`, `B=NT=X/N`, the rational-cell measure and the exact `B^2` gap
between the published fixed-shell reconstruction and `(LL-FLAT)`. The
fixed-modulus hybrid-fourth-moment verifier passes 429 checks. It verifies
the squared-polynomial support length, the `sqrt(qT)` threshold and the
Goldbach mismatch `X^2/(qT)=NX` on all tested power blocks, together with
the Gao--Zhao exponents `1/4032` and `1/8064` for total twist and balanced
mollifier length.

The accompanying source audit now records Gao--Zhao's `o(q)` power-saving
twisted fourth moment for primitive parity sectors at high odd prime-power
modulus.  That theorem is not included in the finite check count: the audit
uses its printed hypotheses to identify the nontransferable step from
shift-differentiated `L^(r)` moments to the reciprocal observable `L'/L`.

These are deterministic identity and applicability checks. They do not
verify an unproved zero-correlation law, `(LL-FLAT)`, `(ECTC)`, `(ZCAR)` or
the surviving spectral hypothesis.

- `equivariant-carleson-tensor-price.md`:
  `C742EC8CEE86147431D3B2C4292E60B9A93BCAFEC5C2CF013B154B3CAE2AD9E5`
- `verify_equivariant_carleson_tensor_price.py`:
  `93EB624DAD4B3242EB94D63B4153D0E77A5F20B4F8A482F620524B6DD076C0B6`
- `label-erasure-strassen-rigidity.md`:
  `A0C91C667A8D52C9E1EDA249DB4AF4908CD900DA10248C060396F9D99A2C86A6`
- `verify_label_erasure_strassen_rigidity.py`:
  `CF1B56E39D832A634A170A92E06FB22BC4C5F1AE9ECAE2D22449935F55EBFAA3`
- `li-liu-fixed-denominator-terminal-gap.md`:
  `ED2D0E2D059E3FBF9A967513D44CE5341E2A2BD8EE6B24C5C3EDDDA5C4E0AA50`
- `verify_li_liu_fixed_denominator_terminal_gap.py`:
  `50DEAC5248623A7B74913CE55B2E6E1A2B7EB7E7D04E1705FA6EE15BBF613E93`
- `fixed-modulus-hybrid-fourth-moment-audit.md`:
  `1B58F82E8B805845A8E3768F98C78345E67E4BA7F532116B5154052FCCA890CA`
- `verify_fixed_modulus_hybrid_fourth_moment_audit.py`:
  `A3E8D2F29BBF36A770252CC10A336AFA010448954AB6E690F10012AD81B0FD43`

## Log-derivative critical boundary

The boundary verifier passes 159 checks. It confirms the `X^2` fourth-power
cost of converting `s=1` prime weights to critical weights, the exact
condition `delta=A log log X/(4 log X)` for an allowed `(log X)^A` loss, and
the asymptotic gap from the available `delta=1/log log q` GRH strip. The
checks compare logarithms directly so that the statement has the correct
"for every fixed polylog power, eventually" quantifier without floating-
point overflow.

- `log-derivative-critical-boundary-audit.md`:
  `1F3A666E8903CE71816B5C54C36DFDCBE5B674BCF81FB3E6A5D3D22E2B3CF9C9`
- `verify_log_derivative_critical_boundary_audit.py`:
  `92ADBCC93905842FA6CBBB465DE6CD2DA55A929F69FB3E17BE002A17693C5725`

## Centered character-height saturation

The verifier passes 147,423 checks.  It proves the exact interval and
product-group additive-energy formulas, verifies zero first-chaos mean for
every tested nontrivial character, and checks that all fixed-sum pair
products remain coherent.  Direct convolution, tagged/erased energy and
tensor-power identities confirm a `B^3` fourth-energy extremizer and exact
`B` label-erasure loss despite first-chaos centering.  This is a structural
no-go theorem for mean subtraction and finite scalar Wick subtraction; it
does not prove `(LL-FLAT)`, `(ECTC)`, `(ZCAR)` or slow S.

- `centered-character-height-energy-saturation.md`:
  `C8FF406E36C62AAA4B897552EFF0B30AB9C4491EB2BBBA01820383E32ACA3EAE`
- `verify_centered_character_height_energy_saturation.py`:
  `912E7E604CDF9C545AFAEF38EDCFFD2ADAFE6D803D06B44503BD3B2BA042937E`

## Critical model second-chaos projection

The verifier passes 377,564 checks.  It evaluates every continuous model
Fourier integral in the tested range, verifies the reflected-product
convolution formula for arbitrary complex cyclic data, and checks both the
zero-mean character obstruction and coherent nonzero pair modes.  The result
identifies exactly where the critical `K_N` model acts, but proves no bound
for the surviving Goldbach coefficients or the Hardy operator.

- `critical-model-second-chaos-projection.md`:
  `A2DB1FCD6076E09F93BD697D4911EDF19B3FA73B66E705A553B20ADE0738E7E6`
- `verify_critical_model_second_chaos_projection.py`:
  `83133D58A781400452141E873686282CC622078F8393F7997A555527EF1BD6C4`

## KLM residue-Gram operator extension

The source-level audit confirms that KLM's statistic uses one residue
evaluation vector at a time.  The verifier passes 7,256 checks: it verifies
the centered cosine/Gauss synthesis, the exact prime-modulus norm `3q/2`,
rank-one PSD matrices with bounded diagonals and order-`q` operator norm, the
same extremizer after zero-sum projection, and persistence under tensor
powers.  These checks prove only a quantifier separation for the auxiliary
positive Gram.  They do not identify it with the signed Goldbach reflection
anti-diagonal or prove the missing arithmetic estimate.

- `klm-residue-gram-operator-extension.md`:
  `C71D30EABD4217140BE8AF3C77019607B83C338658711753A3F199C23F8B75B8`
- `verify_klm_residue_gram_operator_extension.py`:
  `AB1DB04BFAD301A677C889381F13F57A7E34DBE030A264E9E0E327E3B0708301`

## KLM long-height operator lift

The verifier passes 854 checks.  It verifies the arbitrary-coefficient
residue-energy decomposition, exact finite Dirichlet-polynomial mean-square
kernel, principal-mode projection and the `H+x` versus `H` scale ledger.
The accompanying proof applies the standard Montgomery--Vaughan theorem and
uniform progression bounds to obtain `(KLM-R1-OP)` at long observation
height.  It keeps this height distinct from the polylogarithmic zero cutoff
and does not cover the fixed-window reflection anti-diagonal, complete zero
truncation or composite conductor-layer operator estimate.

- `klm-long-height-operator-lift.md`:
  `BBB2B9E4B147C0C678BD2FB766D802DEE7C981CEA869E0E0BE1F2009C3D933B7`
- `verify_klm_long_height_operator_lift.py`:
  `A42283A10398275DDC18AD44B2140E1FDB79588CFDC5393EB01D715929A02F06`

## KLM Fejer reflection anti-diagonal

The verifier passes 7,165 checks.  It verifies the triangle-kernel/local-
overlap identity, character and residue reflection formulas, the critical
congruence `n+m=N`, the exact weighted Goldbach head, the diagonal-versus-
anti-diagonal counterexample, coherent-cluster Rayleigh lower bounds and
tensor-root persistence.  The accompanying note separates fixed observation
height from polylogarithmic zero cutoff and identifies `(PFZ-G)`, rather than
a positive fixed-cosine Gram compression, as the exact projected target.

- `klm-fejer-local-covariance-equivalence.md`:
  `6B028739094B33005B2560A9DBA0E65F7E5DAF28C7FD0585AF0454959D7FB932`
- `verify_klm_fejer_local_covariance.py`:
  `FA81709317683A16E11F2D4BA20BD266B250ED00AFBCF56E67C5EF7CAAA7ABE2`

## Graded parity-supertrace rigidity

The verifier passes 1,901 checks.  Random positive covariances in balanced
even/odd spaces confirm that parity swap preserves eigenvalues, Schatten
norms and ordinary trace moments while reversing the graded supertrace.  It
also checks exact sector-energy exchange, tensor-product multiplicativity,
the hyperbolic sector product law and persistence through tensor powers.
These are finite-dimensional no-go identities, not an estimate of the
arithmetic parity difference.

- `graded-parity-supertrace-rigidity.md`:
  `2939730BE01EF5D72D5609A71A23419A3B5EF2752FA5BF02AF10259277B7FBAE`
- `verify_graded_parity_supertrace_rigidity.py`:
  `348FA56D298CC6B7849AB3861D004C02A5CA5C1798A597EEF8797575FE9BC026`

## Odd-twist matching Laplacian

The verifier passes 778 checks across prime moduli.  It checks character
parity, exact pairing of even and odd sectors, equality with the reflected
residue sum, the twist-energy Cauchy criterion and the eigenvalue-two parity
mode of the perfect-matching Laplacian.  The identities isolate a possible
twist-stability input but do not prove that arithmetic estimate.

- `odd-twist-matching-laplacian.md`:
  `B408CD33D90EB9B3F8001903979E4C483EBDF177921689C7A4968B973B80043B`
- `verify_odd_twist_matching_laplacian.py`:
  `C56E6AF6FC8E200B1A46FCBDBA48454D9AC25483E09ED4771FB411E86A804C02`

## Supersymmetric parity-pairing defect

The verifier passes 1,358 checks.  It checks anticommutation of grading and
odd swap, the exact supertrace-defect identity, trace/Schatten norm bounds,
the diagonal matching-energy formula, vanishing for exactly paired blocks
and the tensor-product commutator Leibniz rule.  These are operator
identities; the required arithmetic smallness of the commutator remains
unproved.

- `supersymmetric-parity-pairing-defect.md`:
  `FAB56C7E0DC84DC4F60AF6B15D457B3B007C88177A9FDD499CB266C674D8B3AE`
- `verify_supersymmetric_parity_pairing_defect.py`:
  `A1CA795F681E14CEF6BD2101330482B65F68EC149CF8D537FCC0E64DB2D5C9EF`

## Von Mangoldt twist-energy Kuznetsov reduction

The verifier passes 168 checks at prime moduli.  It directly expands random
paired prime covariances, verifies the reflected supertrace, checks equality
between character energy and the four-variable determinant-congruence sum,
and confirms the exact Cauchy threshold.  The proposed Heath--Brown/delta/
Kuznetsov power saving is a research target, not part of the finite checks.

- `von-mangoldt-twist-energy-kuznetsov-reduction.md`:
  `9C9B50C9C425291D84D68BABCA773210A4B9420026275472F1618948C5FDA26E`
- `verify_von_mangoldt_twist_energy_kuznetsov.py`:
  `A124C366B59419C08DF0087773DC3418F110C77B2B988BDB69074E978F2347A8`

## Heath--Brown/Kloosterman length polytope

The verifier passes 1,091 checks.  It checks the exact rational endpoints
`13/28`, `7/12` and `5/42`, randomized greedy grouping of fully short
partitions, two explicit Type-III subset-sum counterexamples, the `1/32`
critical saving and loss of improvement outside the equal-length window.
It does not verify the still-missing transformed von Mangoldt polytope cover.

- `heath-brown-kloosterman-length-polytope.md`:
  `BE6C34204511988680D76B6AC249817AE8B448468162E144AD29A86D78622391`
- `verify_heath_brown_kloosterman_length_polytope.py`:
  `A2B22DEFF04810082909CBD2844DECD91C580F5E11B6FBD26608DCA33DCB8406`

## Type-III shifted-convolution gap

The verifier passes seven exact rational checks.  It substitutes the
`(1/3,2/3)` face into the unequal Kloosterman factors, confirms the bad
`1/45` exponent, and verifies the three shifted-convolution exponents
`-1/6,-1/3,-9/32`.  It does not prove the required von-Mangoldt analogue.

- `type-iii-shifted-convolution-gap.md`:
  `CB93BAE6425099D3DAD089CE8952AD8C61222E10B971977B2E381F1CC3EC4BF8`
- `verify_type_iii_shifted_convolution_gap.py`:
  `7B17175F3763C7B4338F06A85405C7E5AFC487A711000F07F32C277CEAECC865`

## Pascadi fixed-determinant Type-I bridge

The verifier passes 28,421 checks.  It confirms the exact reduction of the
four-variable odd-twist multiplier on both determinant signs, the total
`3-1/20` exponent from the full fixed-determinant support, and the naive
`1/40` and idealized `1/20` short-factor thresholds.  The source-level
theorem supplies two smooth legs only; the verifier does not promote it to a
four-arbitrary-coefficient estimate.

- `pascadi-determinant-type-i-bridge.md`:
  `3B325F593E1660E57E6332362E22F82D64E0564498B800939F37F35664A52467`
- `verify_pascadi_determinant_type_i_bridge.py`:
  `D096A03D619BB1D3C8B9CB95AA127C5C10E20021B7A329BA594208B9C030882B`

## Determinant-progression trilinear gain

The verifier passes 17 rational checks.  It recomputes both
Bettin--Chandee terms after cross-grouping the short factors and combining
the forced determinant progression with the Poisson frequency.  The two
thresholds are `4/33` and `1/15`, so the latter is decisive.  This verifies
the exponent ledger, not the full arbitrary-even-modulus main-term match.

- `determinant-progression-trilinear-gain.md`:
  `3745FAEAA90F84AD15B9CE0E036B0E393A3F62CFAC266D656ECE285CC284F2B1`
- `verify_determinant_progression_trilinear_gain.py`:
  `CA7F46BF6DE43539AECA96D84A893E82C5EC67C47435EF76DC08CC80B3EB4D5C`

## Vaughan four-leg face reduction

The verifier passes 968 checks.  It checks the exact two-cutoff Vaughan
identity on finite integer ranges, the unequal Type-I exponent boundary,
and all 16 four-cycle type patterns.  Exactly seven lack an adjacent Type-I
pair: one four-Type-II, four three-Type-II, and two checkerboards.

- `vaughan-four-leg-face-reduction.md`:
  `8D365D9D08FD98C473D6FA0C83F026A8976AE23037351EDB59533111EB98CFFA`
- `verify_vaughan_four_leg_face_reduction.py`:
  `FEDDC57069435279572447F8C7A5F1DFB13226649C64334221D173C1542946BE`

## Vaughan Type-II reciprocal-derivative normal form

The verifier passes 8,102 checks.  In the free prime-log basis it confirms
`mu*Lambda=-mu log`, then checks the two-cutoff inclusion-exclusion identity
for `mu_>U*Lambda_>V`.  Exhaustive four-cycle expansion confirms that after
all adjacent-Type-I terms are removed, the surviving Type-I sets are exactly
the seven independent sets and every complementary vertex carries
`-mu(n)log n`.  It also checks the mollifier thresholds
`4/15>1/4>1/22` and the published-error exponent `73/300` at length
`q^(4/15)`.  These identities sharpen the remaining coefficient class to
dyadic `(1/L)'` blocks; they do not prove their connected character moment.

- `vaughan-typeii-reciprocal-derivative.md`:
  `A5E2505696752E940310B9BC0470E7E79D2EDA4816147D67E69A633C60285B9C`
- `verify_vaughan_typeii_reciprocal_derivative.py`:
  `DDAF0CF513792F974685322DE49714F54BBB0D3705E9077375CDFCB2F8B02D5B`
- updated `fixed-modulus-fourth-moment-audit.md`:
  `5F8BAB35B882ED9DDD06F1E70B0AD953A22D125972E85ED6B6F0E3CF1FD7B89B`

## Mobius--Eisenstein Mellin locking

The verifier passes 592 checks.  Formal prime-log coefficients confirm
`(-mu log)*(-mu log)*d_2=Lambda*Lambda` through `n=400`, and arbitrary
product-only scalar weights preserve the identity.  Exact rational
counterexamples show that a nonzero ratio weight `(m/A)^z` does not preserve
it.  The Dirichlet-series ledger independently verifies
`((1/L)')^2L^2=(L'/L)^2` and the product/ratio exponents `s+z,s-z`.
This certifies the locked algebra, not product-only behavior of the actual
Bessel kernel or a bound for the linked shifted-ratio modes.

- `mobius-eisenstein-mellin-locking.md`:
  `222327179D0EAAC45D877E60ACE65F25E9DDAA75C078B42916371D3271FDA147`
- `verify_mobius_eisenstein_mellin_locking.py`:
  `4F2AE936D93ECC80FFABFB8FAA21F1EB0ECC19283319ECE28C87374ADED4AF93`

## Voronoi ratio-kernel amplified-Ratios bridge

The verifier passes 2,858 checks.  Rational exponent grids confirm that a
block of length `q^2/A` at reduced modulus `q/r` has dual length `A/r^2`
and Bessel argument `mr^2/A`.  Fixed-product finite deformations verify that
this is a genuine ratio kernel.  Formal differentiation checks the mixed
denominator derivative, while the functional-equation ledger confirms exact
root-number cancellation after converting one quotient to the ordinary
`2/2` Ratios orientation.  Cauchy's formula costs only `(log q)^2`; the
unproved part is the centered `(AD2R)` remainder with a linear amplifier of
length `q^(4/15)` and all unbalanced/conductor layers.

- `voronoi-ratio-kernel-amplified-ratios.md`:
  `5075E1C61B2DFDABDCE1DF95A424A0F5CC3AC49661D76AD617EB173783F5E63D`
- `verify_voronoi_ratio_kernel_amplified_ratios.py`:
  `96ACB1F223A639544CFE7F7971474BFB8456C5DE7A5A8811376A6A5FF6150AED`

## Amplifier absorption and the balanced edge

The verifier passes 10,938 checks.  Random finite coefficient arrays verify
the divisor-multiplicity `l2` bound for absorbing the linear amplifier into
one arbitrary determinant leg.  The complete rational grid
`0<=beta<=2/15` confirms that balanced length `q^(1/2)` forces
`alpha=1-2beta`, so `alpha+beta<1` for every `beta>0`; the distance to the
extreme edge `alpha=1-beta` is exactly `beta`.  Pascadi's balanced theorem
therefore newly closes only the local point `(alpha,beta)=(1,0)`, subject to
the already stated local main-term subtraction.

- `amplifier-absorption-balanced-edge.md`:
  `2D90820A6CC41010B89469DF9B472EA05571867B60AAA74BDD75661EDE033F20`
- `verify_amplifier_absorption_balanced_edge.py`:
  `B229C9B54F47A9BD582E0EECEC2371CD5CA93FCD81497123AD520FC7D9476F2D`

## Pascadi trilinear-amplifier routing

The verifier passes 444,159 checks.  Exhaustive unit grids confirm the
Poisson residue class for `mz-nlh=Delta`, multiplicative inversion inside
`lh`, and the additive reciprocity identity.  Thousands of explicit
counterexamples rule out the false replacement
`inverse(lh)=h inverse(l)`.  Therefore the external variable in Pascadi's
trilinear phase is the Poisson frequency, not the character amplifier; the
published `A<=N^(1/14)` range does not prove a `beta<=1/56` checkerboard
strip.  The remaining valid route uses the absorbed coefficient `u=lh` in
the full unbalanced theorem.

- `pascadi-trilinear-amplifier-routing.md`:
  `C9CA82A51DD3CECC29C01ABA32BB86CF2E1B29036C0C389ACA1D36C8A0B967E2`
- `verify_pascadi_trilinear_amplifier_routing.py`:
  `2252EDBFA4C94F7D1B8D5F7AC77C8DAF029659417E47E86A742B1017F6D5F6BA`

## Unbalanced Pascadi maximal-shift saturation

The verifier passes 10,979 checks.  Rational grids for unequal arbitrary
legs `q^x,q^y` confirm the Poisson length `q^(x-1/2)`, maximal determinant
`q^(x+1/2)`, and the exact excess `x-y` of Pascadi's
`|vartheta|A^2` term over the trivial squared scale.  On the first extreme
amplified edge this excess is exactly `beta`.  The same ledger locates the
small-shift threshold `|Delta|<q^(y+1/2)`.  Thus the published unbalanced
spectral theorem alone does not control the maximal forced shifts; a joint
determinant-progression estimate saving at least `q^beta` remains.

- `unbalanced-pascadi-maxshift-saturation.md`:
  `174DFF2675D1FE4E429D426885E70BC03FD997A50E934C0E2D0D872044CB3A87`
- `verify_unbalanced_pascadi_maxshift_saturation.py`:
  `B402D5CC848C37E6A451A42679B8F18A521D2A3C8A39621A04CE4AE9C0BB85C3`

## Unbalanced Bettin--Chandee extreme strip

The verifier passes 61,106 checks.  Direct exponent expansion of both
Bettin--Chandee terms confirms
`E_1=(9x-13y)/20+3/40` and `E_2=x/2-5y/8`, including the maximal-shift
prefactor.  In total-length/gap coordinates the grids verify
`E_1=(-4S+22gamma+3)/40`, `E_2=(-S+9gamma)/16` and the full near-balanced
cone `gamma<(4S-3)/22`.  The `y=1/2` slice gives
`alpha+2beta<19/18`, while balanced splits remain power-saving deeper into
the extreme region.  Main-term matching, composite layers, the highly
unbalanced cone and the rest of the seven Vaughan faces remain open.

- `unbalanced-bettin-chandee-extreme-strip.md`:
  `31B67878AE2E4292846E983E071B078222BB09197107ECA0F5DD0ECC8FF8C62F`
- `verify_unbalanced_bettin_chandee_extreme_strip.py`:
  `95AB2717132746E642BD64C18A789A41D33CC0E53A907CD25296932D8742EBCD`

## Differentiated Ratios zero-mode bridge

The verifier passes 64 checks.  Mock functional-equation data confirm the
exact conversion from the unamplified long quotient to the ordinary `2/2`
Ratios orientation and its mixed denominator derivative, including the
conductor/gamma quotient.  Independent local Euler calculations confirm
that the Poisson-zero/swapped-Ratios identity remains valid after mixed
denominator differentiation.  The added parity checks confirm that the
parity-dependent quotient `G_e` must multiply `M_(q,e)` before summation;
it cannot be pulled outside the combined main function.  Radius checks
record the `(log q)^2` Cauchy cost.  This verifies the algebraic and analytic
AFE equality-diagonal target at fixed right-half-plane regularization.  It
does not prove the signed assembly of Poisson zero frequencies from the
disjoint nonzero determinant layers, bound reciprocal tails, pass through
critical zeros or handle imprimitive layers.

- `differentiated-ratios-zero-mode.md`:
  `749A5DAB3A233D0DCFE80477C348E93D0100FE6F953658EC7761FA5FDAB68655`
- `verify_differentiated_ratios_zero_mode.py`:
  `B937BE0182D822D5E79EEB435C1B77A62C48B639D2B0CD2B23C342391BB2F5A4`

## Amplified Ratios diagonal deformation

The verifier passes 549 exact checks.  It sums all four reciprocal Mobius
states for valuations `0<=v_p(h)<=7`, proves the closed prime-power
deformation, checks finite multiplicative assembly for arbitrary signed
amplifier coefficients, repeats the law after the swapped numerator
placement and confirms that amplifier labels sharing a prime with the
conductor are omitted.  This identifies the two amplified AFE diagonals and
their good-prime factors.  It does not prove the centered amplified
off-diagonal estimate or the full transformed zero-frequency match.

- `amplified-ratios-diagonal-deformation.md`:
  `C494CD9D55ACE99AAA4F413ED67A27D5F9DEC5BB03D79687ABEAEA619DA5CDFE`
- `verify_amplified_ratios_diagonal_deformation.py`:
  `42E7569C18CA134EDAB0C400C63C9260A1E26A2DBD30655F8E76B917608B7F6F`

## Amplified zero-frequency Euler match

The verifier passes 6,697 exact checks.  It enumerates the two squarefree
Mobius valuations after `u=lh`, confirms that the amplifier contributes
`h^(-r)` rather than the spurious `h^(-t-r)`, verifies the closed
prime-power factor and its equality with the amplified Ratios deformation,
checks the Barnes exponent translation and swapped residue, and removes all
nonunit amplifier labels.  Added central-factor and Laurent checks prove
that the apparent relative denominator cancels and a fixed amplifier
inherits, rather than changes, the unamplified residue poles.  This closes
the good-prime Euler matching and amplifier-specific residue algebra, not
the unamplified two-sign contour assembly, conductor layers, residual
contours or centered amplified remainder.

- `amplified-zero-frequency-euler-match.md`:
  `7F8E8240CCE99E507ABA630DEDE1FFA2B575F2074CA862200B9D87558D7BF55F`
- `verify_amplified_zero_frequency_euler_match.py`:
  `5811ACF64A2F7FF14CBEC74A889F01624C463A816E4C72AB6907F09D421E6CD8`

## Two-piece AFE / Poisson assembly audit

The verifier passes 1,908 exact checks.  Finite prime-modulus ledgers split
character congruences into the equality diagonal and disjoint nonzero
determinant lifts in both AFE orientations.  Abstract main-term checks show
that adding a zero mode with swapped local shape to the already present
direct-plus-swapped AFE diagonals duplicates the swapped term unless a
signed reflected sector cancels it.  Four-sector checks record the required
assembly constraint.  This is a bookkeeping theorem and obstruction, not a
proof of the signed analytic identity `(TPA-Z)`.

- `two-piece-afe-poisson-assembly-audit.md`:
  `8388296CEBD385C2E24AD648807497EEAF7DE3CF96610CE765B2E859E04C6C54`
- `verify_two_piece_afe_poisson_assembly.py`:
  `EF685AA2C2D0C94DF1CD15345D7E439F5B74737117504E45AAD0C0584CCA3172`

## Primitive-projector additive zero annihilation

The verifier passes 77,304 checks.  Primitive inclusion--exclusion is
tested for every modulus through 120; row sums vanish exactly in the full,
even, odd and amplifier-twisted kernels.  Prime-modulus character sums
independently reproduce the kernel.  Matrix products verify
`K_q^2=phi(q)K_q`, symmetry and annihilation of the constant vector.  This
proves exact removal of the additive zero mode when primitive projection is
performed first; it does not identify zero terms created by a different
fixed-determinant decomposition.

- `primitive-projector-additive-zero-annihilation.md`:
  `21800984D88D2184966305533D6E2FF263877DAFAF66E076C5CC4884636251D3`
- `verify_primitive_projector_additive_zero.py`:
  `E81292657CA3706DCD8F0BE18646AFA7F4A151861E2F3F653DC48262216E4FCD`

## Primitive Gauss--Fourier support

The verifier passes 29,295 checks.  Direct additive transforms of the
composite primitive kernel vanish at zero and every nonunit frequency.
Prime-modulus calculations independently verify the primitive Gauss-sum
formula in every character and frequency, while exact row energy and
numerical Parseval checks give `q phi(q)phi^*(q)`.  This closes frequency
support, not cancellation within the surviving unit spectrum.

- `primitive-gauss-fourier-support.md`:
  `EBBCA8E12DD6E6AE0FBDAF4E0BD381B7AFFA36D42105BE5977C217F03F46F4F9`
- `verify_primitive_gauss_fourier_support.py`:
  `AB7241B4A25679233404519755A9F11C751093A61F18E98C7541DE6EA1D5F633`

## Checkerboard Eisenstein-oldform frontier

The verifier passes 40,001 checks.  It confirms the exact regrouping of the
opposite Vaughan legs into `Au-Bv=jq` and exhibits a finite witness showing
that variable dilations cannot be replaced by the fixed `+/-` Hecke
selector.  It does not prove the proposed variable-dilation oldform large
sieve.

- `checkerboard-eisenstein-oldform-frontier.md`:
  `2F5D3A65A4CA0D3369C05B837FFC8501427046280BDDCE3B5476EA6F31BBC1FE`
- `verify_checkerboard_eisenstein_oldform.py`:
  `8DD3F42DA931EA47064507370289E87FB91F9BFD52E945C00FE9D97204CEB95B`

## Double-Voronoi Ramanujan resonance

The verifier passes 56,848 checks.  Direct Kloosterman expansion confirms
both complete-frequency Ramanujan identities, the zero-frequency
subtraction, and the empty positive-resonance criterion on finite prime
grids.  Restricted-divisor transform constants and composite conductor
layers are analytic obligations outside these finite checks.

- `double-voronoi-ramanujan-resonance.md`:
  `E57F9971AE9B8E94C8FF84FE5B050096F05F793548AC33AA0008398855A5E31A`
- `verify_double_voronoi_ramanujan_resonance.py`:
  `C167E5C6E7BD8A5E1F9A011D1634A05DDF6C8CBAF12FE2B9256FC7AB4E3941FD`

## Dual-resonance divisor bound

The verifier passes 1,866 checks.  It confirms that resonant and
nonresonant contributions have the same exponent `2+alpha+beta`, the
boundary `alpha+beta=1`, and the maximal-short-factor threshold
`alpha=13/15`.  Finite factor counts agree exactly with the divisor-count
bound.  Together with the additive-conductor descent below, the result holds
for the unit-variable part at arbitrary modulus.

- `dual-resonance-divisor-bound.md`:
  `655E11226D651F75186B0E6022CE417D7447760E5C8C3363DE1BE6C0A9178814`
- `verify_dual_resonance_divisor_bound.py`:
  `B106D2979EFA41DCF9516AFDD4BB84BCCC29D469A5526A55DE92B18270E618B2`

## Composite additive-conductor descent

The verifier passes 3,587 checks.  Direct finite expansion at moduli
`8,9,10,12,15,16,18` confirms the reduced-conductor Kloosterman correlation
on every unit layer.  Rational exponent checks confirm the dual lengths,
the transform normalization, and the summable layer
`q^(2+alpha+beta+o(1))r^(-3)`.  This certifies the nonzero-frequency
unit-variable descent, not the nonunit prime-power terms or exact
zero-frequency/imprimitive main-term matching.

- `composite-additive-conductor-descent.md`:
  `9F9B83E0E9E3143A6C87FE188093B005A66F7E29407A1104A95895F2ABFA9C9E`
- `verify_composite_additive_conductor_descent.py`:
  `F4B37477ACCB4EFB5B749DC1C048995F0A7EDAFCD894DE6216068511363ECEA4`

## Extreme-resonance character moment

The verifier passes 82 checks.  It confirms the exact multiplicative-
character representation of the four-variable product congruence on random
prime-field data and checks that the GRH square-root character scale restores
to exponent exactly `3` at `(alpha,beta)=(13/15,2/15)`.  It proves the
orthogonality identity and criticality calculation, not the required
little-oh correlation `(ERCM)`.

- `extreme-resonance-character-moment.md`:
  `83437C78E664F7D20E28116A04A129CE7D7F4E6E6760D4B3774C1E5054734DEE`
- `verify_extreme_resonance_character_moment.py`:
  `EC5E4F0E0EB8E943463D60C9DA8B29DD2BB0D235E9F24457819D81F05E021E06`

## Large-numerator / fixed-factor source audit

The verifier passes 29,150 exact rational and finite-grid checks.  It
recomputes the Wright-I substitution, including the fixed-factor
normalization and all five relative exponents, and confirms that even a
free separation of the reciprocity correction gives only `beta<1/42` on
the first extreme boundary.  It also verifies the actual-numerator scale
`A_D=X_D^2` for Dong--Robles--Zeindler and the net loss from artificially
partitioning full dyadic supports for Wright II.  This is a source-range
exclusion audit, not an estimate beyond the existing Bettin--Chandee cone.

- `large-numerator-fixed-factor-source-audit.md`:
  `B0FD2DF6BAAB73F2DDFA76E83E03AD92D859AF98E3BD5631A030F9683B770F7D`
- `verify_large_numerator_fixed_factor_source_audit.py`:
  `10D3B81B7674832CF0E248B43E1AE9AE0C36E8C22CD4DB360695F4167B8DC263`

## Langlands / arithmetic-geometry constrained Kloosterman route

The verifier passes 18,291 checks.  Additive orthogonality is checked
directly for the linearly constrained inverse family, including the exact
common-parameter product formula and the explicit two-variable reduction.
Finite-field fourth moments and rational exponent comparisons confirm that
the published natural-scale moment gives no improvement for arbitrary
weighted short boxes.  The resulting target `(LCG-A)` is therefore a new
separated-weight incomplete-sum theorem after invariant and lower-weight
terms are removed; it is not a consequence of large geometric monodromy
alone and has not been proved here.

- `langlands-arithmetic-geometry-constrained-kloosterman-route.md`:
  `9D76420405D12C5F29F475C0F22ED5EE1389DEA45C78031A42F522E65157F8AB`
- `verify_langlands_arithmetic_geometry_constrained_kloosterman.py`:
  `52B4AB272F18D1B1D383A1344027536F7D677D0EA7132EB3A523CDE1EF94ED20`

## Focused cross-regression

The two new verifiers and nine adjacent primitive-projector,
Kloosterman-activation, Type-III, incidence and coefficient-sensitive
modules pass 1,298,052 checks in total.  The initial combined invocation
exceeded its wall-clock limit; rerunning every verifier separately completed
without a failed assertion.  Integration-document hashes after the update
are:

- `README.md`:
  `062255B5334EC610BDE8FD0DCDACE259639433D75765AB56F248AC352FB04DCC`
- `requirements-matrix.md`:
  `8EF8CFFBCDA22A20FE55F2929AF1C5198999CEE5A84B69BF31ADE70AF0AF4F19`
- `proof-frontier-certificate.md`:
  `416FF69448D567A6652C2C42C79CCC96D271689ECFD2ED286EB67138B9371271`

## Constrained-Kloosterman additive dual

The verifier passes 538 checks.  It confirms the full coordinate Fourier
transform, including mixed zero patterns, the exact reciprocal-hypersurface
cardinality and the Parseval energy ledger.  The result proves that ordinary
completion produces a codimension-one peak rather than uniformly small
Fourier coefficients.  It does not disprove the separated-weight target
`(LCG-A)`.

- `constrained-kloosterman-additive-dual-incidence.md`:
  `D2AD59E6A312377BECAACCB96B40539BF943EB11E7F8A4206B83EE89A89D825F`
- `verify_constrained_kloosterman_additive_dual.py`:
  `C87AE2599C7A0B3E3341A17F8D5D3B3E0A28A1A2884587D60301C630FBA9DC67`

## Condensed/profinite conductor tower

The optimized verifier passes 1,166,842 checks.  Exact rational matrices
verify conditional-expectation commutation, exact-conductor orthogonal
idempotence and rank on small moduli; broad quotient-partition checks cover
moduli through 120; prime-power differences and CRT tensor products are
also checked.  This certifies the categorical conductor bookkeeping, not an
analytic contraction.

- `condensed-profinite-conductor-route.md`:
  `D7DF27B49B3F3DE9C31F4D2D08820AB71825F5F04C08D3C4F5FBCDCEEF34D3B4`
- `verify_condensed_profinite_conductor.py`:
  `6054111ABAB52C07EC808AC66E88748A31978006E16AE4166FC6E78279EB9BB3`

## Stepanov extension to Mobius/Fourier weights

The verifier passes 247,918 checks.  It confirms that clearing denominators
and reciprocal inversion identify the torus hypersurface with an additive
hyperplane, that every proper interval indicator has interpolation degree
`p-1`, and that reciprocal Fourier moments equal the modular additive
energy in `(SMF9)`.  It also checks the Kloosterman-transform identity and
the six-axis exponent ceiling `omega<1/10` implied by `(WSK6)`.  `(WSK6)`
and its equivalent sparse restriction form `(KSR6)` are checked against the
`q^(1/6)` scalar range and `q^(1/3)` row-concentration ceiling.  The theorem
itself remains a proposed coefficient-sensitive estimate and is not proved
by the finite checks.  A separate FFT diagnostic through prime `200003`
finds normalized sixth-moment ratios between `9.7` and `13.9` for Mobius,
constant, random-sign and row-aligned weights at `H=round(q^(1/5))`; this is
numerical plausibility evidence only.

- `stepanov-mobius-fourier-weight-extension.md`:
  `66675DD5BCDDAFDF89F4CC5F2AC7407B4776D570C5128AA18A85C0EE25F37862`
- `verify_stepanov_mobius_fourier_extension.py`:
  `9E9DBD44EF8E08DCF5F189118741FE375D3082F9D604AD0A1D45C10B6A0498FC`
- `diagnose_stepanov_wsk6.py`:
  `5C78F980C9DF0468F85DEC1AA24A6CCDA824A8A4157B5931522983A1ED43922B`

## Weighted-Stepanov cross-regression

The three new verifiers and eight adjacent Langlands, Type-III,
partial-completion, Mobius-vectorization, primitive-support, Strassen,
hyper-Kloosterman and trace-completion verifiers pass 2,419,826 checks in
total.  All processes completed with exit code zero.  Integration-document
hashes after the update are:

- `README.md`:
  `78AEDEC1CD1DCC2C2DFBC6DAB5F082D9ECE1908AB0CF0DA0E9B3A041E3C07671`
- `requirements-matrix.md`:
  `72F28F2E9E5788BD8A7EE051F990046BFC7FDA6291FAE828BED250DDB66798DC`
- `proof-frontier-certificate.md`:
  `82DA56BE8BFFED78A8658CB49F8A7088FBB52857B5C6E81E6E5EA2E7C7A25D2D`
- `current-2026-literature-audit.md`:
  `917614DB4D2FB9075B4924AA93FC1F49B7BCE9D0F27B26268D1C15138B5CA67B`

## 28 November continuation: GHZ price and reciprocal-cone geometry

Three new verifiers passed:

- `verify_reciprocal_hypersurface_ghz_network.py`: 189,842 checks of the
  complete six-axis Fourier support, reciprocal-to-zero-sum permutation,
  GHZ decomposition, local Gram spectrum and Kloosterman recovery;
- `verify_openai_euclidean_reciprocal_ghz_price.py`: 214 checks of every
  complete flattening singular-value ledger, Schatten price, local
  contraction and the exact `2log q` endpoint gap;
- `verify_reciprocal_cone_geometry.py`: 258,486 checks of homogeneity,
  surface membership, scale-invariant normals, radial Hessian kernel and
  generic rank four.

These programs verify exact identities and applicability boundaries. They
do not prove the punctured connected estimate
`(PCE5)=(PRF5)=(RHG14)`, K26 or slow Hypothesis S.

The revision-24 arithmetic-geometry follow-up added
`verify_configuration_space_cumulant.py`. Its 29,020 checks certify the
configuration-space indicator, all partition-lattice Mobius coefficients
and the weighted ordered-distinct/Newton identity. This verifies the
categorical packaging `(AGC3)--(AGC5)`, not the open family large sieve
`(CSLS5)=(PCE5)`.

`verify_projective_reciprocal_cone_incidence.py` then passed 29,564 checks.
It verifies the projective orbit count, the reciprocal-cone parametrization,
the exact phase-residue distribution and the identity
`sum_(xi in V)e_q(x dot xi)=qN_x-n_5`. The resulting point-count family is
exact; its interval-box operator large sieve is not proved.

`verify_projective_incidence_discriminant.py` passed 8,651 checks. It
certifies the signed-root norm, sign invariance, degree-16 homogeneity,
Jacobian singularity criterion, a fully distinct singular example over
`F_13`, and the singular-submatrix exponent ledger. Together with the
standard fixed-tuple Katz--Deligne theorem this proves that the entire
discriminant stratum is bounded at the `(PRF5)` Frobenius target scale.

`verify_finite_field_cone_localization.py` passed 25 exact exponent checks.
It certifies the box density `q^-4`, the `q^(8/p)` Holder loss for every
fixed global `L^2->L^p` theorem, the `q^2` loss at `p=4`, and the exact
`q^(1/10)` operator deficit at the Katz--Deligne/Cauchy endpoint.
