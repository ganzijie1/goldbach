# Can the Dirichlet Ratios Hypothesis Prove Li--Liu S?

## 1. Why the question is plausible

Gou--Wang--Xu Hypothesis `RC_D(omega_D)` has a genuine conductor power saving

`O_(eta,epsilon)(q^(1-omega_D+epsilon)(1+T)^B)`

for primitive-character `2/2` ratios.  Differentiating in the numerator
shifts produces averaged logarithmic derivatives, and summing primitive
conductors with the functional-equation parity twist produces the same
negative congruence channel used by Li--Liu.  Any fixed `omega_D>0` is more
than enough for the scalar Goldbach asymptotic.

This makes ratios the closest current candidate for proving the slow version
of S, whose target is only `||T_N||/S(N)->0`.

## 2. Exact quantifiers in the primary source

Hypothesis 1.1 in arXiv:2611.18825 states the formula:

- for every **fixed** `0<eta<eta_0` and `epsilon>0`;
- with an implied constant allowed to depend on `eta,epsilon`;
- on denominator lines `Re(s)=Re(t)=1/2+eta`;
- only for heights `T<=100 log(2q)`.

The conductor saving is independent of fixed `eta`, but the constant is not
stated uniformly as `eta` tends to zero.

## 3. Mismatch with the Li--Liu Hardy operator

The left boundary of the Li--Liu strip is

`alpha_N=1/log N`,

so it moves to the critical line.  Its boundary space includes all heights
`t in R`, and the operator kernel is damped only by

`1/[(1+s)(1+conj(z))]`.

Therefore a ratios-to-S deduction needs both:

1. uniform control as `eta=1/log N ->0`, with quantitative dependence strong
   enough to preserve a term tending to zero;
2. control of the full height tail, or a proof that truncating beyond the
   ratios range has operator norm `o(S(N))`.

Neither follows from the published hypothesis.  The separate GRH bound for
the logarithmic derivatives gives only polylogarithmic growth.  After the
`1/(1+t)` damping, a tail beginning at `T=O(log N)` is not `o(1)` under those
separate bounds; cancellation between `P_N,D_N,K_N` would again be required.

## 4. Fixed tests versus the operator unit ball

The Goldbach proof integrates ratios errors against one specially chosen
double Mellin transform.  Rapid decay of that transform suppresses heights
outside `O(log N)`.  Hypothesis S instead takes a supremum over every unit
vector of `H^2(S_N)`.  Such a vector need not have rapid Mellin decay and can
concentrate at heights depending on `N`.

Consequently the scalar power-saving theorem, even for a dense list of fixed
Mellin tests, does not directly imply norm convergence for the **full**
operator `T_N`. A uniform bounded-extension or collective-compactness theorem
would be needed across all finite-window and cross-scale channels, and the
available GRH bound `||T_N||<<log^2 N` does not provide it.

There is now a proved exception for the projected Goldbach block. On every
fixed central interval, the normalized Goldbach measures have uniformly
bounded total variation and the scaled rank-one Hardy features are uniformly
trace-norm precompact. Therefore scalar convergence for every fixed smooth
weight does upgrade to trace-norm convergence. Gou--Wang--Xu's compact
product-weight formula (3.17) gives precisely this scalar convergence: choose
`f=1` on the support of the central weight and `g(v)=phi(1-v)`. See
`scalar-ratios-to-projected-s.md`.

Hence `GRH+RC_D(omega_D)` for any fixed `omega_D>0` proves projected slow S,
but the published scalar Ratios hypothesis still does not prove full slow S.

## 5. A genuinely sufficient ratios strengthening

An operator Ratios hypothesis sufficient for slow S would assert that the
differentiated, parity-projected primitive ratios main term equals the
Li--Liu diagonal-plus-Beta model and that the residual boundary kernel
`E_N(s,conj(z))/[(1+s)(1+conj(z))]` has operator norm `o(S(N))` on the full
two-boundary Hardy trace space.

A less tautological sufficient package would give:

- a power-saving pointwise ratios remainder uniformly for
  `eta in [1/log N,1/8]`;
- logarithmic, rather than polynomial, height growth up to a truncation
  `T_N` for which the integrated error is `o(S(N))`;
- a centered tail estimate beyond `T_N` in Hilbert--Schmidt or Schur norm;
- uniform primitive-to-imprimitive assembly over every divisor of composite
  `N`.

The published `RC_D` supplies none of the moving-line or full-height tail
clauses.  It conditionally proves the scalar Goldbach theorem but not
Hypothesis S.
