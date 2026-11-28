# Zero Large-Sieve and Heat-Kernel Centering Audit

## 1. Three different zero statistics

The zero-side identity for the Li--Liu operator is

`T_N=(2/phi(N))sum_(chi odd)z_chi tensor z_chi-D_N-K_N`. `(1.1)`

Three standard tools see strictly weaker objects.

1. A hybrid large sieve bounds an uncentered average of squared Dirichlet
   polynomials over characters and height.
2. A scalar pair-correlation theorem evaluates one trace pairing of the zero
   covariance against one fixed test kernel.
3. An asymptotic large sieve evaluates such statistics after averaging the
   conductor over a family.

Slow S requires the largest absolute eigenvalue of (1.1) for every fixed
even `N`. Neither an upper bound before subtracting `D_N+K_N` nor a scalar
trace pairing determines that eigenvalue.

## 2. Why the hybrid large sieve does not center the model

In its schematic fixed-modulus form, the hybrid large sieve gives

`sum_(chi mod N)int_(-T)^T
 |sum_(n<=M)a_n chi(n)n^(-it)|^2dt
 <<(M+NT)polylog(NMT)sum_n|a_n|^2`.                    `(2.1)`

Opening the character average shows that (2.1) bounds the complete
congruence Gram matrix. It does not give a two-sided asymptotic after the
literal diagonal and the three singular-series channels are removed. In
particular, subtracting `D_N+K_N` from an upper bound for `P_N` is invalid:
the model is main-sized and signed.

The same issue persists for a nonharmonic Fourier large sieve applied to the
zero waves `exp(i gamma t)`. A frame upper bound controls zero clustering in
the uncentered positive operator. It does not identify the arithmetic
covariance represented by `D_N+K_N`.

## 3. Heat flow gives scalar tests, not the operator norm

Let `H_tau=exp(tau Delta)` be heat smoothing in the logarithmic coordinate
`t=log X`. For fixed `tau>0`, a scalar heat form factor has the shape

`Tr(H_tau T_N H_tau)`                                      `(3.1)`

or, after choosing one vector `f`,

`<T_N H_tau f,H_tau f>`.                                  `(3.2)`

Knowing (3.2) for every fixed `f,tau` is weak convergence. The maximizing
vector and the smoothing scale may depend on `N`; therefore it does not imply
`||T_N||=o(S(N))` without uniform compactness. Such compactness is available
for the central projected Goldbach feature family, but the high period
blocks have coefficient variation `>>X/N` and fail the same argument.

A valid heat-kernel route would need the matrix estimate

`sup_(tau>=tau_N)||H_tau T_N H_tau||=o(S(N))`            `(ZHK)`

plus a quantitative high-log-frequency remainder

`||(I-H_tau)T_N||+||T_N(I-H_tau)||=o(S(N))`             `(ZHF)`

for some `tau_N->0`. The second clause cannot be obtained by replacing the
atomic prime measure with total variation; that loses the joint model
cancellation. `(ZHK)+(ZHF)` is a useful two-band formulation, but neither
clause follows from GRH.

## 4. Audit of the closest pair-correlation results

Chandee--Lee--Liu--Radziwill use the asymptotic large sieve to compute a
`q`-analogue of pair correlation after averaging primitive Dirichlet
families. This supplies family-average scalar statistics, not an every-`N`
operator estimate.

Travor Zihao Liu's 2026 fixed-prime-conductor form factor is fixed-modulus,
but its proved ramp is a scalar test and its conditional plateau concerns
the difference channel. The odd-character analogue restores the reflected
sum channel, yet its `O(X)` remainder is the same size as the centered
Goldbach term at `X around N`.

Banks--Loftus prove that distinct Dirichlet `L`-functions cannot share all
zeros, using a twisted first discrete moment. Nonsharing is qualitative and
does not bound the centered covariance or its largest eigenvalue.

Primary sources:

- https://arxiv.org/abs/1211.6725
- https://hexagonmath.org/2611.00509v1
- https://arxiv.org/abs/2607.22930

## 5. Exact remaining spectral-geometric input

The required new theorem can be stated without primes: for every sufficiently
large even `N`, the odd-character Cauchy-wave covariance, including the
Gamma and imprimitive corrections, must approximate `D_N+K_N` in operator
norm on the moving Hardy strip:

`||(2/phi(N))sum_(chi odd)z_chi tensor z_chi-D_N-K_N||
 =o(S(N))`.                                             `(MZC)`

This is equivalent to slow S, so it is not itself a proof. The audit narrows
what a genuinely new spectral-geometry theorem must contribute: fixed
conductor, matrix-valued centering, the odd reflected channel, and uniformity
as the observation length grows like `log N`. Ordinary zero spacing, scalar
heat traces, and uncentered large-sieve bounds each omit at least one of
these four clauses.
