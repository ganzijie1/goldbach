# Short-Interval Energy Bridge

## 1. The available RH mechanism

The 2026 short-interval preprint of Vynohradov uses a positive-definite
logarithmic kernel `W`, the RH explicit formula, and a Schur estimate for a
double sum over zeta zeros. If `(x,x+H]` contains no Goldbach number, paired
relative intervals force a lower bound for a weighted Selberg integral. The
zero-side calculation supplies an upper bound. Comparing them excludes an
empty interval once `H` is about `2 log^2 x`.

This is genuinely spectral: positivity of the Fourier transform of `W` makes
the zero kernel positive semidefinite, and Schur's test bounds the associated
operator. But its conclusion is a covering radius for the support of the
Goldbach coefficients, not a coefficientwise lower bound.

## 2. Exact missing anti-concentration step

Let

`R(N)=sum_(n<N) Lambda(n)Lambda(N-n)`

and let `G={N even:R(N)>0}`. The short-interval theorem says, conditionally
on RH, that the covering radius of `G` near `x` is at most `2 log^2 x`.

To deduce Goldbach from this statement one would need a transport principle
of the form

`R(M)>0 and |M-N|<=2 log^2 N  ==>  R(N)>0`,

or a local anti-concentration inequality forcing a positive coefficient at
every site from the averaged Selberg energy. No such principle is true for a
general nonnegative sequence, and prime representations do not transport:
from `M=p+q`, replacing one summand by `p-(M-N)` need not preserve primality.

In spectral language, the interval theorem controls a positive averaged
energy of many coefficients. The Li-Liu compression tests the single
reflection phase `n -> N-n`. Passing from the former to the latter requires
a new inverse/unique-continuation theorem for the arithmetic sequence
`Lambda*Lambda`; RH supplies no such theorem.

## 3. A falsifiable strengthening

One possible new target is a discrete uncertainty inequality. For an even
interval `I` of length `L=O(log^2 x)`, let `r_I` be the vector of centered
Goldbach coefficients on `I`, and let `Q_I` be the positive zero-kernel
quadratic form arising in the Selberg calculation. A pointwise upgrade would
need constants `c_x>0` and `epsilon_x=o(x)` such that

`Q_I(r_I) <= epsilon_x` and the singular-series constraints
`imply min_(N in I) R(N) >= c_x`.

Positive-energy upper bounds alone cannot imply this: they permit a vector
with one zero coordinate and small compensating changes elsewhere. The
missing hypothesis must couple adjacent coefficients with rigidity stronger
than an `L2` or Sobolev bound. Establishing such rigidity for
`Lambda*Lambda` would itself be a new binary prime-correlation theorem.

## 4. Consequence for the research program

The positive-definite-kernel technology is useful for controlling averaged
zero spectra and may furnish auxiliary bounds for smoothed tests. It does
not replace the signed phase-sensitive estimate in
`additive-phase-spectrum.md` or the adjacent-interval commutator tests in
`goldbach-hankel-compression.md`. The route remains active only if an
arithmetic anti-concentration/unique-continuation input is found.

