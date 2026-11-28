# Tool-route matrix for the Goldbach Type-II bottleneck

## Target being assessed

All routes in this note are measured against the same concrete quantity from
`goldbach-parity-typeii-interface.md`:

\[
 \mathcal B_N(M,C)=\sum_m\left|
   \sum_{M<n\le2M,\ mn\le N-2}
     \gamma_C(n)\mu(mn)\Lambda_1(N-mn)W(mn/(N-2))
 \right|.                                                \tag{T}
\]

The required result is a strong logarithmic saving relative to the main mass,
uniformly in every sufficiently large even `N` and throughout the prescribed
`M,C` ranges.  A method that controls a different average is not counted as a
solution.

## Assessment matrix

| Route | Component it can plausibly supply | Exact mismatch with (T) | Status |
|---|---|---|---|
| Friedlander--Iwaniec asymptotic sieve | Converts high-level Type I plus (T) into a prime-detecting asymptotic | It assumes rather than proves the shifted-prime Type-II bound and needs a Type-I level beyond `x^(2/3)` in its stated form | Exact framework; highest-priority reduction |
| Dirichlet GRH | Square-root control for one character/progression; explicit prime progression errors | Summing after the outer absolute value loses the Moebius cancellation; the available level is also below the asymptotic-sieve threshold after absolute aggregation | Necessary background input, insufficient alone |
| Kuznetsov / spectral large sieve | Cancellation in bilinear sums of classical Kloosterman sums over moduli and spectral parameters | A dispersion/Vaughan decomposition must first turn (T) into the required Kloosterman family without losing the `mu(mn)` saving or uniformity in `N` | Plausible core tool; reduction not yet established |
| Bilinear hyper-Kloosterman bounds and l-adic sheaves | Strong cancellation for complete trace functions over a fixed finite field, including below the Polya--Vinogradov range | (T) has varying, often composite moduli, incomplete archimedean ranges, and an outer `m`-absolute value.  No direct fixed-sheaf model currently matches all parameters | Possible post-completion input, not a direct theorem |
| Gowers uniformity of `mu` and `Lambda` | Quantitative cancellation for finite-complexity systems of linear forms | The binary forms `n` and `N-n` are affinely dependent; binary Goldbach is the standard degenerate case excluded by finite-complexity prime-pattern theorems | Does not close the pointwise binary case |
| Mangerel Liouville rigidity | Rules out exact extremality of the full convolution `sum lambda(n)lambda(N-n)` for large `N` | A Goldbach exception imposes a sign only on the sparse Chen support, not on all `1<=n<N`; the theorem gives no support-stability estimate | Inspires a stability route; current theorem insufficient |
| Explicit formulas for Liouville/Moebius convolutions | Formulas for Cesaro or other weighted averages over the target variable | Averaging in `N` permits a sparse exceptional set and does not prove the every-even-`N` inequality (T) | Useful for averages and diagnostics only |
| Langlands / automorphic functoriality | Spectral interpretation and bounds for coefficients once a suitable automorphic object is identified | The shifted product-prime kernel in (T) is not presently a standard automorphic coefficient or Rankin--Selberg convolution; an explicit trace/reciprocity transformation is missing | Long-range structural option, no current bridge |
| Arithmetic geometry / Deligne bounds | Square-root bounds for algebraic complete sums after reduction modulo a prime | Completion must preserve the varying target `N`, composite conductor structure, and ranges; exceptional parameter subvarieties must be controlled uniformly | Candidate local estimate after a valid reduction |
| Stepanov method | Bounds for rational points or character sums over finite fields in algebraic families | It applies only after producing a finite-field algebraic family; it does not by itself handle the analytic outer sum or prime weight | Secondary finite-field tool |
| Tropical or condensed mathematics | May reorganize degenerations, completions, or derived functional-analytic objects | No known quantitative mechanism yields cancellation in (T), and no candidate norm inequality has been derived | No operative route at present |

## Most plausible analytic decomposition

The route with the shortest missing chain is:

1. Smooth all variables in (T) and dualize the outer absolute value by phases
   `alpha_m` with `|alpha_m|<=1`.
2. Decompose `Lambda_1(N-mn)` with a prime-detecting identity, keeping the
   Moebius factor coupled to `mn`.
3. Apply dispersion in `m`; isolate the diagonal explicitly.
4. Use Poisson summation in a long variable.  The off-diagonal should produce
   incomplete Kloosterman fractions or classical Kloosterman sums with target
   `N` in one argument.
5. Apply a Kuznetsov/spectral large-sieve estimate before taking absolute
   values term by term.
6. Treat short or prime-modulus subfamilies by completion and, only where the
   resulting trace function is geometrically nondegenerate, apply l-adic
   square-root cancellation.

Steps 1 and 2 are formal.  Step 3 is where a loss can already destroy the
needed logarithmic saving.  The unresolved mathematical work is to derive a
post-dispersion form whose parameter ranges fall inside a known spectral
large-sieve theorem, while retaining uniformity for each `N`.

## A second, independent route

A stability strengthening of Liouville rigidity would have the form:

> If `lambda(N-p)=+1` on a weighted set of shifted primes of Chen mass at least
> `c N/(log N)^2`, then `lambda` agrees with a real Dirichlet character on an
> interval long enough to contradict an effective GRH character bound.

This would convert the semiprime-saturation consequence of a Goldbach
exception into a character-rigidity contradiction.  Existing rigidity results
start from complete or near-complete saturation of the full Liouville
convolution, so a new sparse-support inverse theorem is required.  This route is
logically independent of the asymptotic sieve and is worth retaining as a
fallback, but it currently has a larger conceptual gap.

## Research decision

The next calculation should attack the spectral route, not introduce another
abstract spectral hypothesis.  The immediate deliverable is an exact smoothed
dispersion identity for (T), including diagonal, gcd, and endpoint terms.  Only
after that identity is available can the ranges be compared honestly with
Kuznetsov, Deshouillers--Iwaniec, or modern trace-function bounds.

## Primary references used for this assessment

- J. Friedlander and H. Iwaniec, *Asymptotic sieve for primes*, Annals of
  Mathematics 148 (1998), 1041--1065.
- J. B. Friedlander and H. Iwaniec, *Incomplete Kloosterman sums and a divisor
  problem*, Annals of Mathematics 121 (1985), 319--350.
- E. Kowalski, P. Michel, and W. Sawin, *Bilinear forms with Kloosterman sums
  and applications*, Annals of Mathematics 186 (2017), 413--500.
- T. Tao and J. Teravainen, *Quantitative bounds for Gowers uniformity of the
  Moebius and von Mangoldt functions*, Journal of the European Mathematical
  Society 26 (2024), 1865--1972; arXiv:2107.02158.
- A. P. Mangerel, *On a Goldbach-type problem for the Liouville function*,
  arXiv:2404.12117.
- M. Cantarini, A. Gambini, and A. Zaccagnini, *On the discrete convolution of
  the Liouville and Moebius functions*, arXiv:2603.10241.

