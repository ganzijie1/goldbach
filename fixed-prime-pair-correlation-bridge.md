# Fixed-Prime Pair Correlation and the Goldbach Operator

## 1. Audited source

Travor Zihao Liu, *Pair correlation of L-zeros and Hooley's conjecture*,
hexagon:2611.00509v1 (16 November 2026),
https://hexagonmath.org/2611.00509v1.

The complete 22-page preprint was inspected. Its relevant results are:

- Theorem 1 identifies a scalar form factor for zeros of primitive
  characters of one prime conductor `q` with a smoothed Hooley variance
  `G_W(x,q)`.
- Theorem 2 proves the CUE ramp for `|alpha|<1` unconditionally.
- Theorem 3 proves that the plateau for `1<=|alpha|<=B` is equivalent to
  Smooth Hooley in `x^(1/B)<=q<=x`.
- Theorem 4 obtains the range `1<=|alpha|<2` only after assuming GRH and a
  uniform smooth Hardy-Littlewood prime-pair conjecture.

This is substantially closer to the Li-Liu problem than a large-sieve result
averaged over moduli, because the modulus is fixed before the character
average.

## 2. Exact character-channel comparison

For an odd prime `q` and a smoothed prime sum

`Psi_chi(W;x)=sum_n Lambda(n) chi(n) W(n/x)`,

ordinary character orthogonality gives the Hooley variance as an average of
`|Psi_chi|^2` over all nonprincipal characters. After expansion, its
off-diagonal arithmetic channel is

`n=m (mod q)`.

The Li-Liu operator instead uses odd characters. For `(nm,q)=1`,

`(2/phi(q)) sum_(chi odd) chi(n) conjugate(chi(m))
 =1_(n=m mod q)-1_(n=-m mod q)`.

Consequently its positive character operator contains two channels:

1. the **difference channel** `n-m=kq`;
2. the **sum channel** `n+m=kq`, with the opposite sign.

The first is the channel occurring in Hooley's variance. The second is absent
from Liu's scalar variance. At the critical scale `x around q`, its `k=1`
piece is exactly the weighted Goldbach correlation

`sum_(n+m=q) Lambda(n)Lambda(m) W(n/x) conjugate(W(m/x))`.

Liu's Hardy-Littlewood input, equation (1.13), controls fixed differences
`Lambda(n)Lambda(n+k)`. It does not estimate a fixed-total sum
`Lambda(n)Lambda(q-n)`. Thus even the conditional plateau theorem in that
paper does not supply the missing Goldbach channel.

### Odd-family analogue of the form-factor/variance identity

The per-character explicit formula in Liu's proof can be averaged over odd
characters instead of all nonprincipal characters. Define

`G_W^odd(x,q)=(2/(q-1)) sum_(chi odd) |Psi_chi(W;x)|^2`

and define `K^odd(f,alpha,q)` by the same normalized average of the squared
zero sum. The identical calculation gives, with `x=q^alpha`,

`K^odd(f,alpha,q)
 =G_W^odd(x,q)/x
  +|W(1/x)|^2 (log q)^2/x
  +a Cauchy-Schwarz-controlled error`.

The error has the same structural dependence on
`1+sqrt(G_W^odd(x,q)/x)` as Liu's Theorem 1. Orthogonality expands the new
variance exactly as

`G_W^odd(x,q)
 =sum_(n,m) Lambda(n)Lambda(m)W(n/x)conjugate(W(m/x))
   [1_(n=m mod q)-1_(n=-m mod q)]`.

Thus an odd-family zero form factor is the correct scalar zero-side statistic
for the signed arithmetic channel. This is a derived correspondence, not a
new estimate for that statistic.

There is also a decisive scale loss. The plateau concerns a leading variance
of size `x log q`. Liu's strongest conditional prime-side formula has error
`O(x)`. At `x around q`, the `n+m=q` Goldbach correlation and its singular-
series model are themselves of size `x`. They are therefore invisible inside
that error term. Restricting to odd characters fixes the channel mismatch but
does not reach the centered precision needed for R.

## 3. Why the ramp is the easy region

With `x=q^alpha` and fixed `alpha<1`, compact support forces the prime
variables to be smaller than `q` for sufficiently large `q`. Then
`n=m (mod q)` implies `n=m`, and also `n+m=q` is impossible away from the
transition `alpha=1`. This is the arithmetic reason the ramp can be proved
without a prime-pair conjecture.

In the exact Fourier-Laplace kernel for Li-Liu, the same observation appears
as

`A_N(X,Y)=0` when `X+Y<N` and `X,Y<N`,

after the literal diagonal is removed. The first nontrivial boundary is
`X+Y=N`, precisely the Goldbach line. The spectral transition and the
Goldbach transition are therefore the same boundary, not two independent
phenomena.

## 4. Scalar form factor versus operator norm

Liu's theorem fixes one band-limited Schwartz function `f` (equivalently one
compactly supported prime weight `W`) and obtains a scalar asymptotic whose
implicit constants may depend on that weight. Li-Liu Hypothesis R requires

`sup_(||h||_H=1) |<T_N h,h>| <= delta_N`,

where the maximizing Hardy vector may depend on `N`. Pointwise convergence
for every fixed test function does not imply this supremum bound: a sequence
of maximizing vectors can escape every fixed compact test family.

There are therefore three strict upgrades from the 2026 scalar theorem to R:

1. all sufficiently large even composite `N`, including imprimitive-character
   corrections, rather than prime `q`;
2. the signed difference-minus-sum channel rather than the difference channel;
3. a uniform largest-eigenvalue estimate over the Hardy unit ball rather than
   an asymptotic for each fixed weight.

## 5. A useful new spectral object

Define the **odd operator form factor** by the sesquilinear form

`FF_N^odd(h,k)=<P_N h,k>-<D_N h,k>-<K_N h,k>`.

Here `P_N` is the odd-character covariance, `D_N` the literal diagonal, and
`K_N` the continuous three-family singular-series model. Its finite test-frame
matrix on an orthonormal frame `E=(e_1,...,e_d)` is

`M_N(E)_(ij)=FF_N^odd(e_j,e_i)`.

The associated frame spectrum is the collection of eigenvalues of `M_N(E)`
over all finite orthonormal frames. Since finite-dimensional compressions of
a compact self-adjoint operator recover its spectrum,

`sup_E max_(lambda in spectrum(M_N(E))) |lambda|=||T_N||`.

This object is not a claimed proof. It is a compatibility test for proposed
spectral tools:

- a scalar pair-correlation theorem controls selected `1 x 1` compressions;
- a trace theorem controls sums of powers of compression eigenvalues;
- a graph-expansion theorem must control the signed sum channel as well as the
  difference channel;
- Hypothesis R is exactly the uniform bound of the full frame spectrum by
  `delta_N`.

Call the required arithmetic estimate the **signed operator
Hooley-Goldbach covariance theorem**. In the exact notation of
`fourier-laplace-residual.md`, it is the assertion that the integral operator
with kernel `2pi A_N(X,Y)/(XY)` has norm at most `delta_N` for every
sufficiently large even `N`. The name exposes the two missing upgrades but
does not hide that this assertion is equivalent to R.

## 6. Consequences for other spectral theories

- Spectral graph theory may organize the two congruence channels as a signed
  weighted graph, but an expander result must survive the continuous model
  subtraction and the unbounded prime scales.
- Spectral geometry may encode trace powers as a heat trace or closed-walk
  expansion, but it must yield moments uniform in the moment order to recover
  the top eigenvalue.
- Nonharmonic Fourier-frame theory directly diagnoses clusters of zero
  ordinates, but GRH alone gives no separation hypothesis at scale
  `1/log N`.
- Tropical or max-plus cycle spectra can locate potentially coherent cycles;
  because they discard phase cancellation, they are diagnostics or lower-bound
  tools, not an upper bound for the centered operator by themselves.
- Positive-measure Laplace-Carleson and Hankel embedding theorems give useful
  boundedness criteria after replacing the centered signed measure by its
  total variation. That replacement destroys the discrete-minus-continuous
  cancellation and is therefore far too coarse for the R scale.

The 2026 fixed-prime result therefore validates the location of the proof
frontier: the missing step is not a generic tensor-spectrum identity. It is a
new signed, fixed-modulus, operator-uniform prime covariance theorem whose
critical sum channel already contains Goldbach.
