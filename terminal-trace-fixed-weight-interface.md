# Terminal Trace as One Fixed Goldbach Weight

## 1. Exact arithmetic test

The terminal scalar from `(TM-SCALAR)` is

`M_1(N/2)=int_(N/2)^N rho_N(X)g(X)dX`.

Let

`R_N(t)=int_t^N rho_N(X)dX`

`=sum_(a in {alpha_N,beta})
 [t^(-2-2a)-N^(-2-2a)]/(2+2a)`,                      `(TW1)`

where `alpha_N=1/log N`, `beta=1/8`.  Reflection and Fubini give

`M_1(N/2)=int_0^N W_N(t)d sigma_N(t)`,                `(TW2)`

with the symmetric weight

`W_N(t)=1/2 sqrt(t(N-t))R_N(max(t,N-t))`.             `(TW3)`

Therefore

`M_1(N/2)`

`=1/N sum_(n<N,(n(N-n),N)=1)
 Lambda(n)Lambda(N-n) w_N(n/N)`

` -S(N)int_0^1 w_N(u)du`,                             `(TW4)`

where `w_N(u)=N W_N(Nu)`.

## 2. Fixed limiting weight

Put `m(u)=max(u,1-u)`.  Scaling `(TW1)--(TW3)` gives

`w_N(u)=1/2 sqrt(u(1-u)) sum_(a in {alpha_N,beta})
 N^(-2a)[m(u)^(-2-2a)-1]/(2+2a)`.                    `(TW5)`

Since `N^(-2alpha_N)=exp(-2)` and `N^(-2beta)=N^(-1/4)`, uniformly on
`0<=u<=1`,

`w_N(u)=w_infty(u)+O(1/log N+N^(-1/4))`,             `(TW6)`

where

`w_infty(u)=exp(-2)/4 sqrt(u(1-u))[m(u)^(-2)-1]`.     `(TW7)`

The function `w_infty` is symmetric, continuous on `[0,1]`, vanishes only
at the endpoints, and is strictly positive in the interior.  Numerically,

`int_0^1 w_infty(u)du
 =0.01575668997758997452049633088...`.                `(TW8)`

The Selberg upper bound makes the error in replacing `w_N` by `w_infty`
`o(S(N))` on both the arithmetic and model sides of `(TW4)`.  Hence
`(TM-SCALAR)` is equivalent to the fixed-weight asymptotic

`1/N sum_(n<N,(n(N-n),N)=1)
 Lambda(n)Lambda(N-n)w_infty(n/N)`

`=S(N)int_0^1w_infty(u)du+o(S(N))`.                  `(TW-G)`

## 3. Logical strength

The right side of `(TW-G)` is positive for every admissible even `N`.
Because every arithmetic summand is nonnegative, `(TW-G)` implies that all
sufficiently large admissible even `N` have a Goldbach representation. Using
the standard local Selberg endpoint bound and then fixing a small endpoint
cutoff shows that both primes may be taken in a fixed central proportional
range. More quantitatively `(TW-G)` gives the expected weighted
representation asymptotic.

Thus the terminal trace is not a formal corollary of the assumed Dirichlet
GRH.  It is already a pointwise binary Goldbach theorem.  Exceptional-set
results, target averages and zero-location statements cannot prove `(TW-G)`
unless they also remove every exceptional target.

This identifies the exact boundary of the tensor/spectral work:

- the Volterra block connector reduces the operator problem to `(TW-G)` and
  the minimal operator exterior law `(VE-OP)`; `(VE-SCALAR)` is a stronger
  explicit sufficient condition;
- ordinary Strassen spectral points cannot prove `(TW-G)` because scalar
  rescaling leaves them unchanged;
- a completion requires new fixed-target arithmetic cancellation, such as a
  proved weighted reflected zero-correlation law or an equivalent direct
  circle-method estimate.

### Current literature boundary

The 2026 literature does not supply `(TW-G)`.

- Li--Liu, [*Fourth moments of prime exponential sums and exceptional sets
  for sums and differences of primes*](https://arxiv.org/abs/2610.26756),
  obtain a square-root-size exceptional set under quasi RH.  The selected
  even target may still be exceptional.
- Pintz--Althofer, [*The Goldbach exceptional set: an exponent of 7/12 and
  conditional refinements*](https://arxiv.org/abs/2610.15559), give under a
  zero boundary `Re rho<=theta` the exponent
  `theta(5-4theta)/(2(2-theta))`; at Dirichlet GRH, `theta=1/2`, this is
  still `1/2`, not zero exceptions.
- Grimmelt--Bhowmik, [*The exceptional set of the Goldbach
  problem*](https://arxiv.org/abs/2607.27282), record the pointwise binary
  problem as open and explain that the circle-method information remains an
  exceptional-set theorem.

All three are compatible with the fixed-weight reduction above, but none
proves it for every sufficiently large even `N`.

## 4. Verification

`verify_terminal_trace_weight.py` checks the scaled formula `(TW5)`, symmetry,
positivity, uniform convergence on fine grids and the numerical constant
`(TW8)`.
