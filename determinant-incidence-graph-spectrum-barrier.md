# Determinant Incidence Graph: Exact Spectral Barrier

## 1. The raw four-prime graph

Let `I` be a finite prime interval and let

`Omega=I x I`, `pi(p_1,p_2)=p_1p_2`.                 `(DIG1)`

For a nonzero integer shift `Delta=hq`, define the bipartite adjacency
operator from a right copy of `ell^2(Omega)` to a left copy by

`A_Delta(x,y)=1_(pi(x)-pi(y)=Delta)`.                 `(DIG2)`

The four-prime determinant sum is a matrix coefficient of this operator:

`W_h=<A_Delta(a tensor a),a tensor a>`,               `(DIG3)`

up to the chosen convention for which side carries the conjugate.  It is
therefore tempting to seek an expander-mixing estimate for `A_Delta`.

## 2. Exact fiber decomposition

For each product label `n`, put

`Omega_n={x in Omega:pi(x)=n}`, `r(n)=|Omega_n|`.      `(DIG4)`

After ordering both copies of `Omega` by product, `(DIG2)` is the orthogonal
block sum

`A_Delta=direct_sum_n J_(r(n+Delta),r(n)),`           `(DIG5)`

where absent fibers contribute no block and `J_(a,b)` is the `a` by `b`
all-ones matrix.  Hence every active block has rank one and its sole nonzero
singular value is

`sigma_n=sqrt(r(n+Delta)r(n)).`                       `(DIG6)`

Equivalently,

`A_Delta^*A_Delta|_(ell^2(Omega_n))
 =r(n+Delta)J_(r(n),r(n)).`                           `(DIG7)`

This is not a heuristic sparsity statement; it is the complete singular
spectrum of the raw determinant incidence graph.

For ordered pairs of primes, unique factorization makes `r(n)=2` when `n`
is a product of two distinct primes in `I`, and `r(n)=1` for a prime square.
Thus the graph is a collection of tiny complete bipartite components between
semiprime product fibers.

## 3. Degree normalization has no spectral gap

Normalize each active block on both sides by its degrees:

`N_Delta|_(n)=J_(r(n+Delta),r(n))
 /sqrt(r(n+Delta)r(n)).`                              `(DIG8)`

Every block in `(DIG8)` has singular value exactly one.  On the fiber-
constant subspaces, `N_Delta` is simply the partial permutation

`e_n -> e_(n+Delta)`                                  `(DIG9)`

between active product labels.  If there are `L` active labels, all `L`
singular values are one.  Removing one global constant vector leaves
singular value one with multiplicity `L-1`; there is no second-eigenvalue
saving.

The fiber-orthogonal subspaces lie in the kernel, but that does not help the
linked multiplicative weights.  If the pair coefficient factors through the
product label, as it does for a completely multiplicative local model, then
it lies entirely in the fiber-constant sector where `(DIG9)` is isometric.

Therefore neither an ordinary normalized-adjacency bound nor property
`tau` applied directly to `(DIG2)` can produce the missing factor `H` or a
fixed power of `q`.  The graph has exact local bottlenecks indexed by the
integer product, not a hidden expander gap.

## 4. Relation to the canonical-correlation target

The trivial canonical-correlation bound `kappa<=1` from
`two-leg-canonical-correlation-spectrum.md` is sharp on the raw graph.  Each
active product block supplies aligned left and right constant vectors with
correlation one.  This explains why whitening the untransformed determinant
incidence operator cannot prove `(THCC)`.

The useful spectral transform must first couple different product fibers.
Poisson summation turns the smooth determinant legs into a frequency
register; Kuznetsov then replaces the raw fiber decomposition by automorphic
Kloosterman modes.  Only after subtracting the zero, diagonal, Eisenstein and
swapped components in that transformed space can a principal-angle saving
be possible.  In other words, the viable homogeneous-space route is a
relative trace formula, not expander mixing on the prime-pair graph itself.

This also clarifies the role of the two-prime determinant theorems.  Their
power saving comes from Poisson/Kloosterman analysis on smooth or unrestricted
legs, not from a spectral gap of `(DIG2)`.  Replacing the remaining smooth
legs by primes removes the frequency decay that created the coupling.

## 5. Verdict

The raw determinant graph reformulation is exact but spectrally degenerate.
It should be used to identify local factors, parity and main projections,
not as the final expander.  A proof beyond `rho=143/277` must establish the
post-transform near-orthogonality `(THCC)` or an equivalent centered relative
trace estimate.  No such estimate is proved here.

## 6. Verification

`verify_determinant_incidence_graph_spectrum.py` checks for many finite prime
intervals and shifts:

- the determinant adjacency/fiber-block identity `(DIG5)`;
- the exact Gram law `(DIG7)` and rank-one block spectrum `(DIG6)`;
- the `r(n)=1,2` unique-factorization multiplicities;
- the unit normalized singular value for every active block and persistence
  of multiplicity `L-1` after the global constant mode is removed.

