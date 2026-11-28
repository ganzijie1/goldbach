# OpenAI Euclidean probe/covariance audit

## Question

Can the Euclidean geometry in the asymptotic spectrum of tensors turn the
rank-polylogarithmic low-mode target `(LC4)` into the missing Goldbach
estimate?

The answer is precise:

- it can organize placements, shared labels, direct sums and already-proved
  local restrictions;
- it does not supply an upper bound for the unproved arithmetic covariance;
- its `probe` construction is a wire-network protocol, not a theorem saying
  that finitely many operator probes determine the full operator.

Thus this framework remains a useful wrapper, but not the missing analytic
input.

## 1. What the OpenAI theorem actually controls

The local source audited here is commit
`3344da59991ed94f9ba711217b29c1d760badfa6` of the repository
`openai/tensor-euclidean-geometry`, preprint *Euclidean geometry in the
asymptotic spectrum of tensors* (24 November 2026).

In `prices.tex`, a spectral point `F` satisfies

`F(X tensor Y)=F(X)F(Y)`, `F(X direct-sum Y)=F(X)+F(Y)`,

and is monotone under local restriction. Its price is `H(T)=log_2 F(T)`.
The Hilbert-space theorem constructs an isometry-invariant compatible price
system whose wire distance is Hilbert distance; tensor prices are jointly
convex in leg positions and homogeneous in the placement scale.

These statements concern tensor restriction complexity and geometric
placement. They do not assert a norm estimate for a target-dependent
arithmetic operator.

The paper's `probe` has a separate, concrete meaning. In `protocol.tex`, a
probe is an additional bounded-degree wire link purchased by the adaptive
network protocol. Proposition `prop:adaptive-probing` compares its capacity
fee with a Bregman discrepancy in a routing inventory. The iterated
compressor theorem then shrinks total final wire width under the hypotheses
of that network construction. Neither theorem identifies these probes with
Fourier modes, Dirichlet characters, compressions `PAP`, or measurements of
the Goldbach covariance.

## 2. The monotonicity direction is one-sided

If `X` is a local restriction of `Y`, spectral monotonicity gives

`F(X) <= F(Y)` and `H(X) <= H(Y)`.

Consequently, a small value on a compressed or tested object is only a lower
test on the possible complexity of the full object. There is no reverse
inequality without an independent reconstruction or complement estimate.

This is already visible for ordinary self-adjoint operators. Let `P` and
`Q=I-P` be nonzero complementary projections and let `U:QH -> PH` be an
isometry on equal-dimensional subspaces. For any `M>0`, set

`A_M = [[0, M U], [M U^*, 0]]`.

Then

`P A_M P = 0`, `Q A_M Q = 0`, but `||A_M|| = M`.

Thus even exact knowledge of both diagonal compressions does not control the
off-diagonal block. With only the first `K` tested directions, the still
simpler diagonal example `diag(0_K,M)` is invisible to those tests while its
operator norm is `M`.

This does not refute the path-frequency reduction in this package. That
reduction uses an exact orthogonal energy decomposition plus the separate
high-frequency hypothesis `(PLHF)`. It does refute an attempted shortcut in
which spectral restriction monotonicity alone is asked to recover the full
covariance from the low-mode restriction.

## 3. Spectral prices cannot see the required amplitude

For every nonzero scalar `a`, the tensors `T` and `aT` mutually restrict to
one another by an invertible local scalar map. Hence every spectral point
satisfies

`F(aT)=F(T)` for `a != 0`.

The paper also uses this invariance explicitly in the amplification argument.
Therefore a spectral price cannot distinguish a residual of norm `1` from a
residual of norm `delta_N`, as long as both are nonzero and differ only by a
global scalar.

The missing statement `(LC4)` is precisely an amplitude statement: after
the exact diagonal and continuous Beta model are subtracted, the terminal
mode and the first `K=polylog(N)` reflected Goldbach modes must have energy
`o(delta_N^2)` at the specified normalization. Scale-invariant prices cannot
create this decay. An analytic estimate must enter before the spectral
calculus can propagate it.

## 4. What Euclidean placement still contributes

The framework is not irrelevant. Once estimates for individual low modes or
blocks are known, it offers three legitimate bookkeeping operations:

1. Local restrictions encode the chosen mode maps without increasing price.
2. Tensor products add log-prices and direct sums combine alternatives.
3. Hilbert placement and the mean-width law quantify the geometric cost of a
   finite shared-label family.

For `K=polylog(N)` modes, any logarithmic or Gaussian-width entropy overhead
is modest compared with a genuine power saving. But an overhead estimate is
not a source of cancellation: multiplying `K` unknown mode bounds by an
entropy factor still leaves them unknown.

The exact division of labor is therefore

`arithmetic LC4 estimate -> Euclidean/spectral assembly -> global path bound`,

not

`Euclidean/spectral geometry -> arithmetic LC4 estimate`.

## 5. Relation to the character lift

The preceding low-mode reduction is exact. Reflection removes the odd path
modes; on the full symmetric `N`-cell path the surviving cumulative mode is
`sin(2pi mn/N)`. Integration by parts makes its test on the split measure
`cos(2pi mn/N)-1`, which lies in the even character frame. On the unit group
this additive character has the exact Dirichlet-character expansion recorded in
`low-additive-mode-character-lift.md`. The first `K` modes remain uniformly
well conditioned: their Gram matrix is `NI_K-11^*` for prime `N`, and a
Ramanujan-sum matrix with normalized row error
`O(K^2 loglog(N)/N)` for general `N`.

Hence there is no geometric rank collapse for the Euclidean framework to
exploit. It receives a genuinely `K`-dimensional arithmetic test family. The
continuous model must also be subtracted by its explicit Fourier integral;
it is not a character on the unit group.

## 6. Result of the audit

The OpenAI theory does not close `(LC4)`. The exact remaining input is still
a fixed-target, parity-sensitive, model-centered estimate for the terminal
Goldbach mass and the first `polylog(N)` smooth reflected modes. Current
fixed-modulus fourth moments have the wrong test functions, length, parity
family and model, as documented in `low-additive-mode-character-lift.md`.

The negative conclusion is limited and useful: it removes a false geometric
shortcut while preserving the Euclidean price system as an assembly layer
after the arithmetic estimate is proved.

## Reproducibility

`verify_euclidean_probe_covariance_barrier.py` checks the two compression
counterexamples, scale invariance for representative matrix-rank spectral
points, and monotonicity of rank under two-sided linear restrictions.
