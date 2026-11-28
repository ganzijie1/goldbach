# Fixed-Modulus Fourth-Moment Audit

## Primary source

Peng Gao, Xiaosheng Wu, and Liangyi Zhao, *The mollified fourth moment of
Dirichlet L-functions*, arXiv:2509.24690 (2025),
https://arxiv.org/abs/2509.24690.

Theorem 1.1 treats primitive even characters modulo a fixed general modulus
`q`.  For shifted twisted fourth moments it gives a normalized asymptotic with
error

`O(q^(-1/20+epsilon)(|h|+|k|)^(3/10) Delta^O(1))`.

The shifts lie in a fixed multiple of `1/log q`.  Theorem 1.2 permits a
mollifier of length at most `q^(1/22-epsilon)`.  These are genuine
fixed-modulus power-saving results and their proof uses generalized Esterman
functions, Voronoi summation, Kloosterman sums, and the spectral large sieve.

## Comparison with the projected zero target

The exact quantity `(Z4_N)` in `projected-zero-fourth-moment.md` is not the
same-character fourth moment at one point.  It is the squared Hilbert--Schmidt
distance between

`(2/phi(N))sum_(chi odd) w_chi tensor w_chi`

and the full projected diagonal-plus-Beta covariance.  Equivalently, it is
the `L2` error of a two-variable covariance kernel over the entire
`N`-dependent Hardy projection.

There are four independent mismatches:

1. `(Z4_N)` uses all odd characters, including imprimitive corrections,
   whereas the cited theorem sums primitive even characters.
2. The test object is an infinite-dimensional projected Cauchy kernel, not a
   fixed finite list of shifted central values.
3. The model to be subtracted is the exact operator `B_N`, including the
   parity sum channel; it is not the ordinary fourth-moment diagonal.
4. The required error is
   `delta_N^2=S(N)(log N)^3/N`, i.e. essentially a full factor `N^(-1)` at
   the squared-covariance level.  The published generic remainder is only
   `N^(-1/20+epsilon)` before growth from twists and shifts.

Differentiating a shifted `L`-value formula can create logarithmic
derivatives only where the formula is uniform and analytic in the shifts. It
does not improve `N^(-1/20)` to `N^(-1)`, extend a mollifier from
`N^(1/22-epsilon)` to the full projection, or manufacture the missing odd
sum-channel model.  Thus this theorem supplies relevant spectral machinery,
but not the inequality `(Z4_N)<=delta_N^2`.

## Reusable route

The most plausible import is methodological: apply the generalized Esterman
and Kuznetsov treatment after deriving a finite-rank approximation to
`Q_N z_chi` whose tail is `o(delta_N)` in Hilbert--Schmidt norm.  The cited
mollifier range shows that current theorems do not permit such an
approximation at length comparable with `N`.  A successful proof would need
a new boundary-length twisted covariance theorem, not a routine invocation
of Theorem 1.1.

For the later Vaughan checkerboard reduction the mismatch is sharper.  The
published mollified error `q^(-1/20+epsilon)y^(11/10)` permits
`y<=q^(1/22-epsilon)`, while the required short product reaches `q^(4/15)`.
At that length the error exponent is `73/300>0`.  The surviving Type-II hard
core is also the coefficient sequence of `(1/L)'`, not a positive central
`L`-value moment.  See `vaughan-typeii-reciprocal-derivative.md`.

## Addendum: prime exponential-sum fourth moments

Li--Liu's 2026 minor-arc theorem gives
`int_minor |S_w|^4<<X^(5/2)(log X)^100` under a hypothesis weaker than GRH.
By Parseval this is an unweighted `L2` estimate for all smoothed Goldbach and
prime-difference coefficients. It controls high target-frequency pieces of
the new graph `H^-1` source, but not the singular lowest modes, partial split
convolutions, or the exact Toeplitz--Hankel centering. See
`fourth-moment-minor-arcs-to-p2h-audit.md` for the exact comparison.
