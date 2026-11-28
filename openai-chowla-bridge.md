# OpenAI Two-Point Chowla Bridge

## 1. New parity-breaking input over the integers

OpenAI's 2026 preprint *Ordinary two-point correlations of multiplicative
functions* proves that there is an absolute `c>0` such that, for every fixed
pair of nonproportional affine forms,

`sum_(n<=X) lambda(a_1 n+b_1)lambda(a_2 n+b_2)
 <<_(a_1,a_2,b_1,b_2) X/(log X)^c`.

It also proves the ordinary binary corrected Elliott conjecture qualitatively
when one multiplicative factor is uniformly nonpretentious. This is stronger
than a logarithmically averaged Chowla theorem and supplies genuine integer
parity cancellation.

The proof uses centered prime divisibility coordinates, finite-residue
comparison, bounded-independence/circuit-fooling estimates, a trace estimate,
and overlapping-block averaging. It is therefore a new combinatorial-spectral
tool, not a consequence of GRH.

## 2. Quantifier obstruction for Goldbach

The theorem explicitly fixes the affine coefficients before `X` tends to
infinity and states that no uniformity is asserted when those coefficients
grow with `X`. The implied constants may also be ineffective.

The fixed-total Goldbach channel at target `N` is

`sum_(n<N) Lambda(n)Lambda(N-n)`.

Here the second affine form contains the growing constant term `N`, and the
evaluation point is `X` of the same order as `N`. Likewise, after expanding
one von Mangoldt function by Mobius inversion, the relevant progression
moduli and affine coefficients range up to powers of `N`. A theorem whose
threshold and constant may depend arbitrarily on the fixed shift gives no
bound when the shift is set equal to the current cutoff.

Therefore the new Chowla theorem cannot be inserted into the integer
Frobenius surrogate `(IFS)` as stated.

## 3. Exact uniform strengthening that would become relevant

A useful Goldbach-scale version would require, for some explicit ranges
`H(X)` and `L(X)`,

`sup_(|h|<=H(X), l<=L(X), r mod l)
 |sum_(n<=X,n=r mod l) lambda(n)lambda(n+h)|
 <= X (log X)^(-A)`                                                   `(UC)`

with effective constants, where `H(X)` reaches order `X` or the Mobius
decomposition is reorganized so that only a proved smaller range is needed.
To reach Li-Liu R rather than mere positivity, `(UC)` would also need
square-root rather than logarithmic cancellation after the von Mangoldt
assembly and uniformity over the Hardy test family.

The current theorem has fixed `h,l`; it does not establish any growing
`H(X),L(X)`. This is a clean research target for adapting its centered-prime
trace method.

The published parameter choice makes the scale loss visible. It sets
`L=(log X)^(1/A)` with `A>=1000`, uses blocks of length `M=exp(103L)`, and has
maximum edge displacement `R_L=h exp(100L)`. The transfer from block traces to
the prefix correlation requires `M>>R_L`, so even an optimistic uniform audit
of the same proof naturally stops around `h<<exp(3L)`, far below `h asymp X`.
The reflected coordinate system in `reflection-local-covariance-spectrum.md`
removes this long-edge geometry but still needs a new trace estimate.

The full parameter audit in `openai-growing-shift-window.md` proves a smaller
but genuine uniform window from the existing argument. Reoptimizing the
rough-shift Fourier split gives the ordinary power-logarithmic bound uniformly
for `h<=L^(1/7)` (and, with adjusted constants, `h<=L^beta` for every
`beta<1/6`). The limiting step is not the final block overlap: it is the
`sqrt(h)`/`h` loss in the one-sided rough-shift convolution. This advances the
stated fixed-shift theorem to an explicit growing polylogarithmic window, but
still falls far short of the reflected scale `h asymp X`.

## 4. Relation to other routes

- Function fields obtain the required growing-parameter uniformity from
  trace functions and Frobenius cohomology.
- The Dirichlet Ratios Conjecture reaches the growing modulus `q=N` and the
  exact negative congruence channel, but is conjectural and has
  `N^(1/2+epsilon)` rather than a proved polylogarithmic square-root error.
- The OpenAI Chowla theorem is unconditional and breaks parity, but only for
  fixed affine data.

These two advances are complementary. A hybrid theorem combining the Ratios
route's modulus uniformity with the centered-prime method's unconditional
parity cancellation would directly address the remaining arithmetic
covariance; neither source currently supplies that hybrid.

## 5. Threshold audit after endpoint removal

The exact endpoint estimate in `projected-rg-endpoint-block-lemma.md` removes
`min(t,N-t)<=sqrt(N)` at a cost `o(delta_N)`.  On the remaining central
interval, `projected-rg-sobolev-equivalence.md` shows that projected R_G is
exactly the bilinear inequality `(PSC_N)`.

Even a successful reflected-coordinate adaptation of the published centered
prime trace would retain its power-of-logarithm cancellation.  At the scalar
Goldbach level this has the shape

`N/(log N)^c`,

whereas `(PSC_N)` requires the square-root scale

`sqrt(S(N)N)(log N)^(3/2)`.

Their ratio grows like `sqrt(N)/(log N)^(c+3/2)`.  Thus removing the long-edge
boundary loss is necessary for growing reflection, but it is not sufficient
for R_G: the high-trace estimate itself would need a qualitatively stronger
square-root saving.  The existing OpenAI theorem cannot close the central
projected norm even after the new endpoint reduction.

## 6. November 2026 quantitative updates

Lichtman, *Improved bounds for the binary Chowla conjecture*,
arXiv:2611.28392, proves for every fixed `epsilon>0`

`sum_(n<=X) mu(n)mu(n+1)
 <<_epsilon X/(log X)^(1-epsilon)`.                      `(6.1)`

The paper states that the same method handles an arbitrary fixed nonzero
shift. This nearly optimal logarithmic exponent is more than enough for the
amount of saving sought by slow S, but it does not change the quantifier:
the shift is fixed before `X` tends to infinity. It therefore does not apply
to the reflected determinant of size `N asymp X` or to `(GMC)` in
`mobius-kloosterman-balanced-block.md`.

Guo, arXiv:2608.23500, gives quantitative logarithmically averaged Chowla
uniformly for shifts up to `(log X)^kappa`, `kappa<1/700`. Hughes,
arXiv:2609.28526, gives effective affine-form bounds with a fourfold-
exponential threshold in the affine height and obtains only iterated-
logarithmic growing shifts in its translation corollary. Both are useful
uniformity advances, but neither reaches a shift or affine determinant of
order `X`, and neither is an ordinary high-trace estimate.

Primary-source links:

- `https://arxiv.org/abs/2611.28392`
- `https://arxiv.org/abs/2608.23500`
- `https://arxiv.org/abs/2609.28526`
