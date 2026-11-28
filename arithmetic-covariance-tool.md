# The Centered Character-Frame Formulation

## 1. Exact frame operator

For each odd character modulo `N`, put

`u_chi(s) = (L'/L)(1/2+s,chi)/(1+s)`

as a vector in the Li-Liu Hardy trace space. Their Gram formula gives the
finite-rank positive operator

`P_N = (2/phi(N)) sum_(chi odd) u_chi tensor u_chi`.

Therefore, for every `h` in the Hardy space,

`<P_N h,h> = (2/phi(N)) sum_(chi odd) |<h,u_chi>|^2`.

Since `T_N=P_N-D_N-K_N`, define the centered character-frame discrepancy

`C_N(h) = (2/phi(N)) sum_(chi odd) |<h,u_chi>|^2
          - <D_N h,h> - <K_N h,h>`.

Then exactly

`C_N(h)=<T_N h,h>`.

Self-adjointness gives the variational identity

`||T_N|| = sup_(||h||=1) |C_N(h)|`.

Thus Li-Liu Hypothesis R at `N` is equivalent to the deterministic uniform
frame inequality

`|C_N(h)| <= delta_N ||h||^2` for every `h`.

Hypothesis S is the same inequality with threshold
`S(N)/(2h(N)sqrt(1-eta_N))`. This formulation contains no new assumption and
is a better entry point for large-sieve and spectral-graph methods than the
Fredholm zero product.

## 2. Congruence-graph expansion

On the half-plane of absolute convergence,

`(L'/L)(1/2+s,chi) = -sum_n Lambda(n) chi(n) n^(-1/2-s)`.

For a Hardy vector `h`, define its coefficient transform formally by

`b_h(n) = <h, n^(-s)/(1+s)>`.

After the justified limiting procedure already used by Li-Liu, character
orthogonality yields

`(2/phi(N)) sum_(chi odd) |<h,u_chi>|^2`

as a double sum with edge kernel

`1_(n=m mod N) - 1_(n=-m mod N)`

and vertex weights built from `Lambda(n)b_h(n)/sqrt(n)`. The exact diagonal
`n=m` is `D_N`. The remaining edges split into

- `m=n+kN`,
- `n=m+kN`,
- `n+m=kN`, with a negative sign.

The Beta operator `K_N` is Li-Liu's continuous local-density model for these
three off-diagonal edge families. Consequently `C_N(h)` is the signed,
model-centered edge energy of a weighted congruence graph.

This is the precise spectral-graph bridge. Ordinary expander theorems do not
yet apply: the graph is infinite before smoothing, dense across scales,
deterministic, and has complex Hardy-dependent vertex weights. A usable graph
theorem must preserve the Beta-model subtraction and hold uniformly over the
coefficient transforms arising from the Hardy unit ball.

## 3. Core new inequality

Call the following the centered character covariance inequality at scale
`A_N`:

`CCCI(A_N): |C_N(h)| <= A_N ||h||^2` for every Hardy vector `h`.

Then

`CCCI(A_N) <=> ||T_N|| <= A_N`.

The desired endpoints are:

- `A_N=delta_N` for Hypothesis R;
- `A_N=S(N)/(2h(N)sqrt(1-eta_N))` for Hypothesis S.

This name is only shorthand for an exact operator inequality. It is not a new
hypothesis that can be assumed in place of R or S.

## 4. Three possible proof mechanisms

### A. Centered spectral large sieve

Standard large-sieve bounds control the uncentered first term from above. The
required strengthening is a two-sided estimate after subtracting `D_N+K_N`.
It must exploit the local-density model rather than discard it by positivity.

### B. Connected trace moments

Apply the moment method to the centered operator. The expansion of
`Tr(T_N^(2m))` becomes a sum over closed walks in the congruence graph. Group
walks into connected diagrams after the diagonal and Beta pairings are
removed. A bound for the connected diagrams with controlled growth in `m`
would imply CCCI through the global spectral profile.

### C. Automorphic transform

Poisson/Voronoi transformation of the three edge families may produce
Kloosterman or shifted-convolution sums. If so, a Kuznetsov/Petersson formula
could supply cancellation. The missing bridge is an explicit transform that
keeps the joint Hardy weights and the `K_N` subtraction intact.

## 5. What would count as progress

The first nontrivial theorem should improve the separate-component estimate

`||T_N|| << (log N)^2`.

Even a bound `||T_N|| << (log N)^2 N^(-epsilon)` for a fixed `epsilon>0`
would demonstrate genuine residual cancellation, though it would still be
far from R unless the exponent and logarithms reach the `delta_N` scale.
Numerical eigenvalues at `N=30030` are evidence for investigation only; the
paper explicitly states that its truncation does not certify the full
operator norm.

The exact coefficient expansion and the long-range consequence of the Hardy
left boundary are developed in `coefficient-space-reduction.md`.
