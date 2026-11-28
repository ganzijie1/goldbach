# GRH Exceptional-Set versus Slow-S Audit

## 1. Strongest nearby 2026 input

Pintz--Althofer, *The Goldbach exceptional set: an exponent 7/12 and
conditional refinement*, arXiv:2610.15559, prove under the zero-location
hypothesis `Re rho<=theta`, `1/2<=theta<=2/3`, that

`E(X)<<_(theta,epsilon) X^(g(theta)+epsilon)`,

`g(theta)=theta(5-4theta)/(2(2-theta))`.                `(1.1)`

Primary source:

`https://arxiv.org/abs/2610.15559`.

Under full Dirichlet GRH, `theta=1/2`, so (1.1) gives

`E(X)<<_epsilon X^(1/2+epsilon)`.                       `(1.2)`

The 2026 survey of Grimmelt--Bhowmik records the circle-method mechanism:
mean-square control followed by Chebyshev removes an exceptional set, but
does not give every individual target.

Primary source:

`https://arxiv.org/abs/2607.27282`.

## 2. Three quantifier gaps

The surviving slow spectral hypothesis is

`for every sufficiently large even N,
 ||T_N||/S(N)->0`.                                     `(2.1)`

Neither (1.1) nor (1.2) implies (2.1).

1. **Target quantifier.** An exceptional set of cardinality
   `X^(1/2+epsilon)` may contain infinitely many even integers. Slow S allows
   no exceptional target.
2. **Scalar versus operator.** Goldbach representation counts test one
   scalar weight. The norm in (2.1) is a supremum over an `N`-dependent
   Hardy unit ball.
3. **Full count versus partial discrepancy.** The Goldbach--Hankel kernel is
   governed by every cumulative cutoff

   `F_N(u)=int_(0,u]sqrt(t(N-t))d sigma_N(t)`,           `(2.2)`

   or equivalently by a two-weight commutator. A theorem only at `u=N` does
   not control the mean oscillation of (2.2).

These are logical, not merely numerical, losses. A sparse set of targets can
carry arbitrary operator spikes while every exceptional-set estimate remains
true.

## 3. What an exceptional-set route would need

A usable upgrade would have to be a maximal operator-valued estimate such as

`sum_(N<=X, N even)
 sup_(||f||=1)||T_N f||^2
 <<X S(X)^2 eta(X)^2`,                                 `(3.1)`

with `eta(X)->0`, together with a separate mechanism eliminating every
remaining target. Even (3.1) alone gives only density-one slow S.

Alternatively, a short-interval theorem must transport control from nearby
targets to a fixed `N`. The reflection `n -> N-n`, the modulus, and the
singular series all change with `N`; there is no known Lipschitz or monotone
transport which performs this step.

## 4. Consequence

Dirichlet GRH removes the zero-location obstruction but not the binary
minor-arc/parity obstruction. The current exceptional-set frontier is useful
evidence and may support an almost-all spectral theorem, but it cannot close
the every-even-`N` AFEC/RCTS implication.

