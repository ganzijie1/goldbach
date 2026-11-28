# Gauss-Phase Product-Fiber Equidistribution Audit

## 1. Question

The Mellin product-fiber normal form reduces the cubic Kloosterman projector
to Gauss-phase weighted sums on character triples.  Rojas-Leon's theorem on
independence of Gauss sums is a natural candidate for the needed
cancellation.  This note checks the match and its exponent.

The theorem applies to the generic complete Gauss-phase correlation, but
its published error and even a hypothetical square-root-in-two-variables
improvement do not prove `(DPA3)` after absolute summation of the interval
Mellin coefficients.

## 2. The exact correlation

Let `N=q-1` and replace the principal multiplier by a unit phase for this
generic calculation.  Write

`u_chi=tau(conjugate(chi))^2/q`, `|u_chi|=1`.          `(GE1)`

For `eta_1 eta_2 eta_3=rho conjugate(sigma)`, the row-Gram kernel from the
product-fiber normal form contains

`C_sigma(eta_1,eta_2,eta_3)`
` =sum_(psi_1psi_2psi_3=sigma)
       prod_(i=1)^3 u_(eta_i psi_i) conjugate(u_(psi_i))`. `(GE2)`

Taking `psi_1,psi_2` as free variables, the six Gauss sums in `(GE2)` have
primitive monomial directions

`(1,0), (0,1), (-1,-1)`,                            `(GE3)`

with a shifted and an unshifted character in each direction, and exponents
`+2,-2` because `u_chi` is a squared normalized Gauss sum.  If every
`eta_i!=1`, the two shift characters in each direction are distinct.  This
is exactly the linear-independence condition in Rojas-Leon's Theorem 1.
If an `eta_i` is principal, one pair cancels and lies on an explicit
degenerate stratum; for `eta_1=eta_2=eta_3=1`, `(GE2)=N^2`.

## 3. What the published theorem gives

For a fixed nonzero torus character of the Gauss-sum monodromy group,
Rojas-Leon's proof bounds the normalized average over `r` character
variables by `O(q^(-1/2))`; see the estimate immediately before the end of
the proof of Theorem 1.  With `r=2`, this gives

`|C_sigma(eta_1,eta_2,eta_3)| << q^(3/2)`             `(GE4)`

on the generic stratum, with a constant depending on the fixed six-term
Gauss word.  The result proves independence/equidistribution but not a
two-dimensional random bound `O(q)`.

Primary source: Antonio Rojas-Leon, *Equidistribution and independence of
Gauss sums*, arXiv:2207.12439, Theorem 1 and its quantitative proof.

## 4. The second absolute-value barrier

Let

`S_I(eta)=sum_(h in I) eta(h)`.

The off-diagonal polar row Gram has, up to `1+O(q^(-1))`, the exact shape

`G(rho,sigma)=N^(-5)
 sum_(eta_1eta_2eta_3=rho/sigma)
   S_I(eta_1)S_I(eta_2)S_I(eta_3) C_sigma(eta_1,eta_2,eta_3)`. `(GE5)`

Parseval and Cauchy give

`sum_(eta_1eta_2eta_3=omega)
 prod_i |S_I(eta_i)| <= N^2 H^(3/2)`,                `(GE6)`

where `H=|I|`.  Inserting `(GE4)` termwise yields only

`|G(rho,sigma)| << N^(-3/2)H^(3/2)`.                 `(GE7)`

At `H=q^(1/5)`, this is `q^(-6/5)`, far above the `q^(-2)` principal-angle
scale.  Even replacing `(GE4)` by the conjecturally ideal `O(q)` gives

`N^(-2)H^(3/2)=q^(-17/10)`,                          `(GE8)`

still short by `q^(3/10)`.

Therefore a successful use of Gauss-sum monodromy must keep cancellation
in the outer `eta` sum in `(GE5)`.  Complete equidistribution followed by
absolute values cannot prove `(DPA3)`.  This does not rule out a bilinear or
fourth-Schatten large sieve that treats `(GE5)` as one coupled sum, and it
does not address the weaker radial average `(RSB3)` directly.

## 5. Verification

`verify_gauss_phase_product_fiber_equidistribution.py` verifies the direct
and convolution forms of `(GE2)`, the fully degenerate value, the three
primitive monomial directions, Parseval, `(GE6)`, and the exponent ledger
`(GE7)--(GE8)` on sampled prime fields and intervals.  It does not prove a
new Gauss-sum estimate, `(DPA3)`, `(RSB3)` or slow Hypothesis S.
