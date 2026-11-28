# Central Maier--Buchstab Signal Barrier

## 1. Scope

This note does not prove projected Hypothesis `R_G`.  It proves that the
specific Buchstab oscillation which refutes full Hypothesis R cannot, with
the same parameter mechanism, reach the central square-root scale demanded
by `R_G`.

Let

`Q=prod_(p<=z) p`, `H=z^u`, `M=zH`,

up to deletion of at most one exceptional prime.  The Maier matrix calculation
in the full-R counterexample has signed principal term

`H [omega(u)-omega(u+1)]`,

after averaging over the target residue class and using
`Q/phi(Q) asymp log z`.  Here `omega` is Buchstab's function.

## 2. Factorial decay

The delay differential equation for `omega` gives the classical bound

`|omega(u)-exp(-gamma)| << 1/Gamma(u)` for `u>=2`.

One direct proof bounds successive suprema of `|omega'|` using

`|omega'(v)| <= v^(-1) sup_(x in [v-1,v]) |omega'(x)|`

and then integrates the derivative tail.  Consequently

`|omega(u)-omega(u+1)| << 1/Gamma(u)`.                 `(2.1)`

This is stronger than the often quoted `O(u^(-u/2))` estimate and is the
correct scale for the following parameter audit.

## 3. Moving the short variable to a power of N

Suppose the short variable is moved to a genuinely central polynomial scale

`H=N^(theta+o(1))`, `theta>0`,

while the primorial modulus remains polynomially bounded:

`Q<=N^C`.

The prime number theorem for the Chebyshev function gives

`z<= (C+o(1)) log N`.                                  `(3.1)`

Since `H=z^u`, equations (3.1) and `theta>0` imply

`u=(theta+o(1)) log N/log z -> infinity`.

Stirling's formula and (2.1) yield

`log(H |omega(u)-omega(u+1)|)
 <=u log z-u log u+O(u)
 =u log(z/u)+O(u)`.                                    `(3.2)`

The right side is maximized, up to lower-order terms, when `z` is of order
`log N`.  In that case `u` is of order `log N/log log N`, and (3.2) is

`O(log N log log log N/log log N)=o(log N)`.

For smaller `z` it is no larger.  Therefore, uniformly in this parameter
range,

`H |omega(u)-omega(u+1)|=N^(o(1))`.                    `(3.3)`

## 4. Comparison with the projected threshold

On a fixed central proportion of `(0,N)`, the feature-pair norm is of order
`1/N`.  To force

`||H_N^G|| > delta_N`,

a signed weighted Goldbach discrepancy must consequently have size at least

`N delta_N
 =sqrt(S(N)N) (log N)^(3/2)
 =N^(1/2+o(1))`.                                       `(4.1)`

The controlled Maier--Buchstab principal signal (3.3) is smaller than (4.1)
by `N^(1/2-o(1))`.  Thus the oscillatory main term used against full R cannot
refute `R_G` after being moved to a polynomial central scale.

## 5. Limitation

This is a method barrier, not a truth proof.  Uniform rough-number error terms
are much larger than the factorially small difference in (2.1), so they
cannot be promoted to a signed counterexample.  Conversely, their lack of a
known sign means this calculation does not rule out a different central
construction.  It only removes the identifiable principal mechanism of the
published full-R counterexample.
