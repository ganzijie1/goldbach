# Non-Abelian Amplification for the Ratios Off-Diagonal

## 1. A second route around the shallow-word obstruction

The sequential interface `(SERI)` asks for logarithmic transfer depth.  The
actual phase `e(mnr bar(l)/q)` is shallow, so that route is not present in
the raw long-reciprocal expansion.

Recent work of Pascadi gives a different mechanism.  It applies Fourier
analysis on `SL_2(Z/cZ)`, non-abelian character amplification and high-
dimensional representation theory directly to bounded-depth Kloosterman
kernels.  Blomer--Pascadi combine this with quadratic characters, while a
new paper of Pascadi applies automorphic spectral theory to Kloosterman
fractions.  These theorems can create a polynomial saving without first
exhibiting a `log c`-step Markov word.

This note audits whether their proved parameter ranges already supply the
Ratios angular law `(PCA-R)`.

## 2. What the new theorems provide

For bilinear complete Kloosterman sums of critical length about `sqrt(c)`,
non-abelian amplification gives power savings for composite moduli.  The
factorization-sensitive result can save `c^(-1/12+o(1))` for moduli such as
`p^2` or `p q` with comparable primes.  Combining complementary inputs
covers the general-modulus critical range.  Blomer--Pascadi obtain, by a
quadratic-character route, a critical-range saving `c^(-1/32+o(1))` valid
for all moduli.

For the varying-denominator Kloosterman fraction

`sum_(m,n<=X) alpha_m beta_n e(a bar(m)/n)`,           `(NA1)`

Pascadi's 2026 theorem gives a balanced fixed-`a` saving
`X^(-1/12+o(1))`, uniformly for

`|a| << X^(4/3)`.                                     `(NA2)`

The trilinear version averages `a<=A` and has its cleanest stated range

`A << X^(1/14)`.                                      `(NA3)`

The general bound goes farther, but contains the unavoidable normalized
term

`sqrt(|theta| A)/X`                                   `(NA4)`

for the phase `e(theta a bar(m)/n)`.  Thus the theorem itself records when
a large phase parameter has exhausted the available saving.

## 3. Direct audit of the reflected Popoviciu block

The balanced reflected-dilation block in
`mobius-kloosterman-balanced-block.md` has

`e(h n bar(b)/a)`, `a,b asymp X`, `n asymp X^2`,      `(NA5)`

with `h>=1`.  In the notation of `(NA1)`, its fixed numerator is

`a_phase=h n asymp h X^2`.                            `(NA6)`

This lies outside `(NA2)` by a factor `h X^(2/3)`.  Using the general
estimate does not repair the endpoint: set `theta=h n asymp hX^2` and
`A=1` in `(NA4)`.  Then

`sqrt(|theta|A)/X asymp sqrt(h)>=1`.                  `(NA7)`

Therefore the new fraction theorem does not improve `(BBK)` for this
specific Popoviciu phase.  The obstruction is not the coefficient sequence;
the theorem allows arbitrary complex `l2` coefficients.  It is the
quadratic-size phase parameter.

Grouping the Vaaler frequencies makes `A` or `theta` larger and cannot make
`(NA7)` smaller without an additional cancellation in `h` that is absent
from the theorem's absolute `l2` setup.

## 4. Audit of the primitive Ratios one-swap term

The Ratios one-swap phase

`e(m n r bar(l)/q)`                                   `(NA8)`

has fixed modulus `q`, unlike the varying denominator in `(NA1)`.  After
completion and Cauchy amplification it can generate complete Kloosterman
sums, so the non-abelian theorems are structurally relevant.  They improve
the local treatment of critical bilinear blocks and, unlike an abelian
spectral gap, retain composite-modulus representation structure.

But `(PCA-R)` requires more than one local bilinear estimate:

1. all four numerator/reciprocal variables must be allocated into theorem
   ranges after diagonal and swapped main terms are subtracted;
2. the polynomially many shifted congruences must be summed without losing
   the local power saving;
3. prime, prime-power and arbitrary composite conductor layers must be
   uniform;
4. the estimate must remain uniform on the logarithmic-height shift box;
5. the total saving must exceed the `q^(2 eta)` Mellin displacement cost.

The cited papers prove strong bilinear and trilinear theorems and several
moment applications, but they do not state this primitive GL(1) `2/2`
Ratios assembly.  In particular, an application to a zeta twisted second
moment averages a different spectral variable and does not imply an
individual fixed-conductor Ratios remainder.

## 5. A precise non-abelian assembly target

Define `(NAA-R)` to be the following statement.  After exact subtraction of
the diagonal and swapped Euler products, decompose every primitive-
conductor Ratios block into complete Kloosterman bilinear/trilinear forms
such that

`sum_blocks local_bound <= q^(1-omega+epsilon)`,       `(NA9)`

uniformly on the required shift box, with `omega>2eta`, and with the same
bound for the dual numerator placement used in parity inversion.

Then

`(NAA-R) -> parity-inverted Ratios error -> (PCA-R)`

`          -> (FC-G) -> projected slow S`.             `(NA10)`

This implication is immediate from the existing Ratios bridge.  The new
literature supplies candidate local estimates for `(NAA-R)`; the missing
work is the global coefficient/range allocation and individual-conductor
assembly.

The non-abelian route and `(SERI)` are complementary:

- `(SERI)` obtains saving from genuine sequential depth;
- `(NAA-R)` obtains saving from amplification and large non-abelian
  representation dimension at bounded depth.

The actual one-swap kernel is shallow, so `(NAA-R)` is presently the more
plausible of these two group-spectral programs.

## 6. Verdict

The 2025--2026 non-abelian and automorphic Kloosterman results materially
improve the local technology, but they do not yet prove the Li--Liu
projected spectral hypothesis.  Two conclusions are rigorous:

1. Pascadi's new fraction theorem does not cover the Popoviciu block
   `(NA5)` with a power saving because its phase is already of quadratic
   size, making `(NA4)` equal to at least one.
2. The complete-sum non-abelian amplification is a serious new input for
   the Ratios one-swap term, but a new `(NAA-R)` assembly theorem is still
   required before the parity inversion can be closed.

## 7. Primary sources

- A. Pascadi, *Non-abelian amplification and bilinear forms with
  Kloosterman sums*, arXiv:2511.08445.
- V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via
  quadratic characters*, arXiv:2607.24311.
- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917.

## 8. Verification

`verify_nonabelian_amplification_ranges.py` checks the exponent gap between
`X^2` and `X^(4/3)`, the endpoint obstruction `(NA7)`, the full
`theta=X^kappa`, `A=X^alpha` saving half-plane `kappa+alpha<2`, and the
local-saving versus Mellin-cost inequality required in `(NA9)`.
