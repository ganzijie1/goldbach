# Audit of a Reflected Adaptation of the OpenAI Trace Method

## 1. Reusable coefficient-uniform pieces

The proof of *Ordinary two-point correlations of multiplicative functions*
contains several ingredients that genuinely tolerate the growing Goldbach
constant.

1. Lemma 3.1 compares the integer residue law with the independent product
   law uniformly in the interval position and in every numerical offset used
   by the residue tests.
2. Lemma 6.1 is an abstract random-prime rank estimate.  Its affine term
   `f(c)` is arbitrary; numerical coefficients enter only through a bound on
   the size of the nonzero integers whose prime divisors are counted.
3. Lemma 7.2 gives a forest code for equality patterns whose code universe is
   independent of all numerical coefficients and padding choices.
4. Lemma 7.3 sums padding uniformly in the initial site and the fixed residue
   environment.

These facts support the connected CRT tensor and suggest that a grouped
coefficient-uniform trace theorem is possible.

## 2. The common-dilation identity that does not reflect

The published one-variable graph uses more than offset-uniform residue
comparison.  Its full-divisibility term is arranged so that

`qd|n`

and the second argument is

`n+hqd`.

After writing `n=qdm`, both multiplicative arguments contain the same factor:

`lambda(n)lambda(n+hqd)
 =lambda(qd)^2 lambda(m)lambda(m+h)
 =lambda(m)lambda(m+h)`.                                `(2.1)`

This exact common-dilation cancellation is the engine that compares the
dilated correlation with the original correlation at a nearby cutoff.

For the reflected pair `(n,N-n)`, the condition `qd|n` gives

`n=qdm`, `N-n=N-qdm`.

The second argument is divisible by `qd` only when `qd|N`.  In general there
is no analogue of (2.1).  Folding the interval removes an Archimedean edge of
length `N`, but it does not preserve the multiplicative dilation identity.

Thus the obstruction is earlier than the final block-to-prefix transfer.  A
proof cannot be obtained by replacing every translated site with its
reflected location inside the existing graph.

## 3. Required two-sided dilation network

Opening the two von Mangoldt weights or the corresponding reciprocal
`L`-factors introduces independent divisor labels `d,e`.  The reflected
constraint becomes

`d m+e ell=N`.                                          `(3.1)`

The appropriate graph is therefore bipartite:

- left dilation labels act on `d,m`;
- right dilation labels act on `e,ell`;
- every edge or factor node preserves the affine sum (3.1);
- primitive-character parity supplies the negative congruence version;
- `D_N+K_N` removes disconnected and local-density components before the
  trace is bounded.

This is the grouped Mobius network already visible in `(UAMA)`, but slow S
requires only the logarithmic-saving high-trace estimate `(RCTS)`.

## 4. What can be transferred

A reflected proof may reuse the OpenAI modules in the following order:

1. use the exact connected CRT tensor for all prime supplies below their
   joint period;
2. represent the remaining two-sided divisibility tests by bounded-depth
   circuits and use the offset-uniform finite-residue comparison;
3. generalize the random-prime rank lemma to the block matrix of the two
   coefficient families in (3.1);
4. encode equality patterns by a bipartite incidence forest; the existing
   coefficient-independent forest is the one-family special case;
5. retain the whole grouped sum over `d,e,m,ell` until after the trace saving,
   rather than invoking fixed-affine Chowla term by term;

The direct Hardy-dilation estimate for a nonempty partial-centering branch
has been audited. `reflected-dilation-cauchy-lemma.md` proves pointwise

`|sum_z c_z sum_(zm+ell=N)a_m b_ell|
 <=N D^(-1/2)sum_z|c_z|`

when every `z>=D`.  However, the direct count of solutions gives
`N sum_z|c_z|/max(z,e)`, which is termwise stronger.  The estimate removes
the explicit one-sided growing-shift factor but creates no cancellation and
does not replace the Popoviciu/rank/forest extraction.
6. use Crofton--Schatten energy to account for contractions and the entropy
   of the surviving pattern codes.

Items 1 and the local reflection isometry are proved in
`crt-connected-residue-tensor.md`.  Items 2 and the abstract ingredients of
3--4 exist in the OpenAI paper.  The two-family rank/forest assembly and its
analytic weights are not proved.

## 5. Parameter consequence

The published final transfer uses blocks of length `M=exp(103L)` and a
maximum translated displacement `h exp(100L)`, so it cannot directly take
`h` of order the cutoff.  Reflection does remove that particular boundary
comparison by pairing a block with its reflected block.

However, Section 2 shows that this removal is not sufficient: the original
block trace itself was built around common dilation.  The replacement must be
the two-sided network (3.1), not the old trace with a shorter geometric edge.

This audit narrows the missing theorem.  The finite-residue and combinatorial
coding technology need not be discarded, but the arithmetic graph at their
core must be rebuilt.

## 6. Uniform large-prime connector and the surviving core

The two-divisor graph `dm+e ell=N` is now analyzed in
`mobius-kloosterman-balanced-block.md`. Popoviciu's exact formula plus the
DFI Kloosterman-fraction estimate gives a power saving for balanced divisor
boxes. The rectangular DFI optimization and multiplicative large sieve now
give the arbitrary-coefficient bound `A^(-1/96+epsilon)` for every aspect
ratio throughout `2(A+B)<=n<<AB`, including divisor product far above the
target.

Thus the unrestricted scalar Popoviciu matrix no longer leaves `(GMC)` as a
separate large-divisor frontier. At the operator level one still must extract
that full matrix inside the coupled high trace: endpoint cutoffs, cofactor
restrictions, and exact model subtraction cannot be discarded before the
connector is identified. The surviving core is this extraction problem plus
the coupled stopping/model dependence. The small-product scale itself is
handled after normalization by the local area-matrix mass.

## 7. Exact two-sided Ramare identity

`two-sided-ramare-reflection.md` supplies the algebraic replacement for the
failed common dilation. Extracting a selected prime from each endpoint gives
exactly `pm+q ell=N`. The diagonal `p=q|N` descends to a weighted correlation
at target `N/p`; the off-diagonal `p!=q` is the grouped reflected incidence
network. Liouville and square-safe Mobius versions are exact and
machine-enumerated. The remaining task is a contraction estimate for the
centered off-diagonal prime-pair operator.

Choosing all selected primes in
`((log N)^K,exp((log N)^beta)]` and excluding `p|N` loses only
`O((log N)^(1-K))` reciprocal mass. The supply still has
`beta log log N+o(log log N)` mass, so endpoint exceptions have a power-log
density, while every diagonal `p=q` term vanishes. This reduces the reflected
trace problem to the determinant-coprime off-diagonal network `(ODR)`.
