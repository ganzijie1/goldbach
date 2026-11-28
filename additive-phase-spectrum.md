# Additive Phase Spectrum for the Fixed-Total Channel

## 1. Exact cyclic model

Fix `M>2N` and work on `G=Z/MZ`. Extend a sequence `a(n)` supported on
`1<=n<N` by zero to `G`, and use

`a_hat(k)=sum_(n in G) a(n) exp(-2 pi i kn/M)`.

There is no wraparound at the coefficient `N`, so Fourier inversion gives the
exact identity

`(a*a)(N)
 =1/M sum_(k in G) a_hat(k)^2 exp(2 pi i kN/M)`.                 `(1)`

For `a(n)=Lambda(n)`, the left side is the von-Mangoldt Goldbach count. For
the centered arithmetic-minus-local-model sequence or measure, `(1)` is the
fixed-total residual.

The square in `(1)` is not `|a_hat(k)|^2`. This is the essential distinction
between the sum channel and the usual autocorrelation/difference channel.

## 2. Why a usual Cayley spectrum is insufficient

The convolution operator `C_a f=a*f` has Fourier eigenvalues `a_hat(k)`.
Singular-value data records only `|a_hat(k)|`. But the coefficient `(1)`
depends on

`2 arg(a_hat(k)) + 2 pi kN/M`.

Consequently two kernels with the same convolution singular values can have
different fixed-total coefficients. For example, point masses and their
translations have identical singular values, while their convolution squares
are supported at different group elements; in the complex class multiplication
by `i` even negates every coefficient of the convolution square. Any method based only on
the spectral gap, heat trace, Schatten norms, or empirical eigenvalue
distribution of `C_a` loses precisely the phase data needed for Goldbach.

This is a rigorous exclusion criterion for naive spectral-graph arguments.
It does not exclude a method that retains eigenvectors or the signed Fourier
phases.

## 3. Phase-sensitive block certificate

Partition the nonzero frequencies into blocks `B_j`. Define

`Z_j(N)=sum_(k in B_j) a_hat(k)^2 exp(2 pi i kN/M)`.

Then

`(a*a)(N)=M^(-1)[a_hat(0)^2+sum_j Z_j(N)]`.

A phase-sensitive spectral certificate consists of:

1. a major block identity producing the singular-series main term;
2. a signed block estimate
   `|sum_(j in J_minor) Z_j(N)| <= M delta_N`;
3. the same estimate uniformly after inserting the feature multipliers that
   generate the Hardy-commutator unit ball.

The second condition is weaker than the phase-blind triangle estimate

`sum_(k in minor)|a_hat(k)|^2 <= M delta_N`,

which is impossible at the desired scale by Parseval for prime weights. A
successful proof must exploit cancellation between the complex block sums
`Z_j(N)`, not bound their absolute masses separately.

This explains in Fourier language why an ordinary large sieve or expander
gap is not enough: those tools naturally control positive quadratic energies,
whereas the fixed-total channel is a complex symmetric quadratic form.

## 4. Relation to the reflected Gram spectrum

For a real sequence, let `J_N a(n)=a(N-n)` in the nonwrapped range. Then

`(a*a)(N)=<a,J_N a>`.

After inserting the continuous singular-series subtraction and the Hardy
features, this reflection becomes the `J_N` in

`H_N^G=V_N M_(epsilon_N) J_N V_N^*`.

Thus the additive phase spectrum and the reflected Gram spectrum are two
realizations of the same obstruction:

- Fourier coordinates diagonalize translations and expose the phase blocks;
- feature coordinates diagonalize the cumulative Hardy geometry and expose
  the two-weight commutator.

Neither realization creates arithmetic cancellation, but together they show
exactly what a new trace formula must preserve: signed reflection phase, not
only eigenvalue magnitude.

## 5. Tropical and support limits

For a polynomial `P(z)=sum_n a(n)z^n` with nonnegative coefficients, the
support of `P(z)^2` is the Minkowski sum of the support of `P` with itself.
Hence a support/tropical statement can encode

`N in supp(P)+supp(P)`.

For the prime indicator this is exactly Goldbach, not a relaxation of it.
Passing to valuations also discards the centered signed cancellation needed
for the Li-Liu operator. Tropical geometry may organize support or local
degenerations, but without an independent theorem forcing the required
Minkowski-sum coverage it is logically equivalent to the missing conclusion.
