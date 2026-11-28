# Graph-Expansion Barrier at Random Correlation Scale

## 1. The input being audited

Lichtman's 2026 binary Chowla theorem proves, for every fixed nonzero shift
and every fixed `epsilon>0`,

`C_X(h)=sum_(n<=X) mu(n)mu(n+h) << X/(log X)^(1-epsilon)`. `(GER1)`

The paper works with `h=1` and states that the method applies to an
arbitrary fixed shift.  It does not state uniformity for a growing family
`1<=h<=A`.  Its proof decomposes integers into typical and exceptional
sets.  The typical contribution has arbitrary logarithmic saving, while
the final rate comes from sieve-density bounds for pairs of exceptional
integers.

This is a deep fixed-shift theorem.  The issue below is only whether its
present output type can imply the random-scale form factor required by the
Goldbach spectral reduction.

## 2. Uniform pointwise logarithmic saving is still too weak

Suppose, more strongly than `(GER1)`, that uniformly for every `h<A`,

`|C_X(h)| <= B_X`, `B_X=X/(log X)^c`.                 `(GER2)`

Then the triangular energy is bounded only by

`P_A <= B_X^2 sum_(h=1)^(A-1)(A-h)`

`     = A(A-1)X^2/[2(log X)^(2c)]`.                  `(GER3)`

The needed estimate is `P_A<<A^2 X^(1+epsilon)`.  The ratio between
`(GER3)` and the target is essentially `X/(log X)^(2c)`, independently of
the size of `A`.  Arbitrary fixed logarithmic saving cannot replace the
square-root scale in a second moment.

Thus even a hypothetical growing-shift-uniform version of the published
pointwise theorem would not prove `(MAQE)`.

## 3. Why sieve sparsity of the exceptional set cannot close the gap

Write schematically

`C_X(h)=T_X(h)+R_X(h)`,                               `(GER4)`

where graph expansion controls the typical term `T_X(h)`, while absolute
values bound the remainder by an exceptional-pair count

`|R_X(h)| <= J_E(h)=sum_n E(n)E(n+h)`.               `(GER5)`

Knowing only that `E` has density `delta` does not put `J_E(h)` at random
sign scale.  Even under an optimistic independent-density model,
`J_E(h)~delta^2 X`, so its triangular energy is of order

`A^2 delta^4 X^2`.                                   `(GER6)`

To reach `A^2 X`, density alone would require `delta<<X^(-1/4)`.  The
actual sieve density is a negative power of `log X`, which cannot meet
this requirement.

There is also an exact structured obstruction.  Let `E(n)=1_(q|n)`, take
`A=qR`, and restrict base points to a common interval of length `qT` so
that all shifts remain inside the ambient interval.  Then

`J_E(h)=T` if `q|h`, and `J_E(h)=0` otherwise.         `(GER7)`

Consequently

`sum_(h=1)^(A-1)(A-h)J_E(h)^2`

`  = q T^2 R(R-1)/2`.                                `(GER8)`

With ambient length `X=q(T+R)`, the ratio of `(GER8)` to `A^2X` is

`T^2(R-1)/[2q^2 R(T+R)]`,                            `(GER9)`

which is asymptotic to `X/(2q^3)` when `T` dominates `R`.  A set of
polylogarithmic reciprocal density can therefore carry polynomially too
much low-shift energy.  Sieve sparsity without signed cancellation is not
a substitute for a correlation estimate on the exceptional sector.

## 4. A viable graph-expansion upgrade

The useful strengthening is not another pointwise logarithmic exponent.
It must be a Hilbert-valued or square-function statement of the shape

`sum_(h<A)(A-h)|C_X(h)|^2 << A^2 X^(1+epsilon)`,      `(GER10)`

or an operator estimate that proves `(GER10)` before taking absolute
values and that treats the exceptional sector with cancellation.  The
paper's scalar uniformity in an auxiliary one-bounded weight does not by
itself state such a vector-valued growing-shift theorem.

For the determinant graph mechanism, a plausible new interface would keep
the shift as an orthogonal output register through the transition operator
and prove a square-function spectral gap after projecting away both the
constant mode and the exceptional-pair subspace.  This is materially
stronger than applying the fixed-shift result one shift at a time.

## 5. Status and source

This audit does not weaken the published fixed-shift result.  It proves a
norm mismatch between its scalar logarithmic output and the random-scale
second moment required here.

Primary source:

- J. D. Lichtman, *Improved bounds for the binary Chowla conjecture*,
  arXiv:2611.28392, `https://arxiv.org/abs/2611.28392`.

`verify_graph_expansion_random_scale.py` checks `(GER3)` and the structured
exceptional-set identities `(GER7)--(GER9)` exactly over finite ranges.
