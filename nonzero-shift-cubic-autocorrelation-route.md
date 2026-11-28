# Nonzero-Shift Cubic Autocorrelation Route

## 1. The exact target is a restricted numerical radius

Let `G=F_q`, let `F^-` be the unitary negative additive Fourier
transform, and put

`V_I=Inv(F^- l^2(I))`,

where `Inv(b)(0)=0` and `Inv(b)(x)=b(x^(-1))` for `x!=0`.  For
`c in V_I`, define

`d=c*c*c`.

Associativity gives the exact identity

`(c^(star 6))(lambda)=sum_(s in G)d(s)d(lambda-s)`.    `(NS1)`

If `R_lambda d(s)=d(lambda-s)`, then the right side is the bilinear
pairing `d^T R_lambda d`, without complex conjugation.  Thus `(TIF6)`
is the nonzero-shift estimate

`|d^T R_lambda d| << q^epsilon ||a||_2^6`,
`d=(Inv(F^-a))^(star 3)`, `lambda!=0`.                 `(NS2)`

This is a Veronese numerical-radius problem.  It tests only tensors
`a^(tensor 3)` and not arbitrary vectors in the triple tensor product.
The positive estimate `(KSR6)` replaces `(NS2)` by `||d||_2^2`; the
full Schur-cube operator estimate also admits entangled tensors.  Both
are strictly stronger relaxations.

## 2. A global cancellation identity is not pointwise flattening

Summing `(NS1)` over all shifts gives

`sum_lambda (c^(star 6))(lambda)=(sum_x c(x))^6`.      `(NS3)`

The exact Kloosterman/Fourier factorization gives

`sum_x c(x)=-q^(-1/2)sum_(h in I)a(h)`.                `(NS4)`

For `H=q^(1/5)` and `||a||_2=1`, the right side of `(NS4)` is at most
`q^(-2/5)`.  Hence the signed total in `(NS3)` is at most `q^(-12/5)`.
This explains why the nonzero twist can be much smaller than the
positive energy, but it does not bound any individual nonzero shift.
A proof still needs a mechanism preventing concentration at one
`lambda`.

## 3. Why reciprocal-interval energy does not transfer directly

Bourgain--Garaev, Theorem 1 of arXiv:1211.4184, proves for an interval
`I` and fixed `k` that

`J_(2k)(I^(-1))`
` <<(H^(2k^2/(k+1))+H^(2k)/q)H^o(1)`.                 `(NS5)`

At `k=3` and `H=q^(1/5)`, its two terms have `q`-exponents `9/10`
and `1/5`; the first is larger than the diagonal scale `H^3=q^(3/5)`
by `q^(3/10)`.  Their optimal `J_6<<H^(3+o(1))` theorem assumes
`H<q^(1/18)`, and their fixed ternary-fiber theorem assumes
`H<q^(3/46)`.  Neither range reaches `q^(1/5)`.

More fundamentally, `(NS5)` concerns a function supported on
`I^(-1)`.  The function in `(NS2)` is

`c(x)=q^(-1/2)sum_(h in I)a(h)e_q(-h/x)`, `x!=0`,     `(NS6)`

and is generally supported on all of `F_q^*`.  For the legal coefficient
vector `a=delta_(h_0)`, every value in `(NS6)` has magnitude `q^(-1/2)`.
This is an exact support witness: reciprocal-set energy cannot be applied
to `c` merely because inversion occurs in its definition.

## 4. The plausible next estimate

Return to the label-side tensor

`A_lambda(h_1,...,h_6)`
` =sum_t e_q(lambda t)prod_(j=1)^6 U_q(t,h_j)`.        `(NS7)`

Pointwise Deligne cancellation and `l^1` summation miss `(NS2)` by only
`q^(1/10)`.  A sufficient new input is therefore a coefficient-sensitive
short-box estimate that saves `H^(1/2)=q^(1/10)` over absolute summation:

`|sum_(h_1,...,h_6 in I) prod_j a(h_j) A_lambda(h)|`
` <<q^(-5/2+epsilon)H^(5/2)||a||_2^6`.                `(NS8)`

Since `H^(5/2)=q^(1/2)`, `(NS8)` is exactly `q^(-2+epsilon)`.
This formulation identifies the missing input as a six-parameter,
weighted short-box trace estimate.  Standard one-dimensional short-sum
theorems near the Polya--Vinogradov range do not cover arbitrary `l^2`
weights at length `q^(1/5)`.  A viable proof would need either:

1. a multidimensional Burgess/van der Corput differencing argument whose
   exceptional strata are controlled by the known monodromy; or
2. a weighted large-sieve theorem for the linearly constrained
   Kloosterman family, restricted to symmetric rank-one tensors.

The available arithmetic-geometry results describe complete correlations
and their exceptional invariant strata.  They do not presently supply the
short-box saving `(NS8)`.

## 5. Verification scope

`verify_nonzero_shift_cubic_autocorrelation.py` checks `(NS1)` and `(NS3)`
exactly over finite cyclic groups, verifies the exponent ledger in `(NS5)`,
and checks the `H^(1/2)` saving required in `(NS8)`.  It does not prove
`(NS8)` or `(TIF6)`.
