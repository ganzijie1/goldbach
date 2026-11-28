# Log-Derivative Critical-Boundary Audit

## 1. Why logarithmic derivatives are the right observable

For `Re(s)>1`,

`-L'/L(s,chi)=sum_(n>=1) Lambda(n)chi(n)n^(-s)`.       `(LDB1)`

This is closer to the prime field behind `(ZCAR)` than a moment of `L`
itself.  The relevant question is therefore whether known fixed-modulus
moments or GRH bounds for `L'/L` can be transported to the critical
prime weight and then localized in quotient frequency.

The answer from the audited literature is no, for two separate quantitative
reasons: the available moment is at `s=1`, and the available near-critical
GRH estimate stays outside a boundary layer much wider than the one allowed
by `(LL-FLAT)`.

## 2. The `s=1` fixed-modulus moment is too heavily damped

For prime modulus `m`, Ghosh proves moment asymptotics for
`P^(a,b)((L'/L)^(r)(1,chi))` averaged over all nonprincipal characters.
For `r=0` the limiting moment contains

`mu^(a,b)=sum_(n>=1)Lambda_a(n)Lambda_b(n)/n^2`.       `(LDB2)`

This is a genuine fixed-modulus logarithmic-derivative moment, but its
Euler coefficients carry the `s=1` weight.  On a shell `n asymp X`, moving
one prime-field factor from `n^(-1)` to the critical `n^(-1/2)` weight costs
`X^(1/2)`.  A fourth power therefore costs

`(X^(1/2))^4=X^2`.                                   `(LDB3)`

That is the same long-polynomial scale that the centered theorem must
remove.  The excellent `O(m^(-1+epsilon))` character-average error in the
`s=1` theorem does not compensate for `(LDB3)`, and the result has neither a
height aspect nor the exact Goldbach common-model subtraction.

## 3. The near-critical GRH strip is still too wide

Chirre--Simonic--Hagen prove pointwise bounds under GRH for primitive
characters in the range

`sigma>=1/2+1/log log q`.                             `(LDB4)`

Write `sigma=1/2+delta`.  On `n asymp X`, the off-critical prime field is
the critical field multiplied by `X^(-delta)`.  Removing that damping in a
fourth moment costs

`X^(4delta)`.                                         `(LDB5)`

If the target permits only `(log X)^A`, then necessarily

`delta<=A log log X/(4 log X)`.                       `(LDB6)`

For `q=N`, `X=N^j` and fixed `j`, the available boundary
`delta=1/log log N` produces

`X^(4delta)=exp(4j log N/log log N)`,                 `(LDB7)`

which exceeds every fixed power of `log X`.  Equivalently, the available
distance is larger than the polylog-compatible distance by order

`log N/(log log N)^2`.                               `(LDB-GAP)`

Moreover, the cited theorem is pointwise at real `s=sigma`; it is not a
character-height fourth moment.  It does not control the pole-sensitive
limit through critical zeros, cross-character connected combinations, or
low quotient-frequency mass.

## 4. What a viable boundary approach would require

A right-half-plane route remains logically possible only with a new theorem
having all of the following features:

1. `delta=O(log log X/log X)`, or a direct boundary-value formulation;
2. a fourth or connected second-chaos moment averaged over the prescribed
   character-height family;
3. exact subtraction of the `D_N+K_N` common/Wick model before taking norms;
4. uniform localization to quotient-frequency arcs, not merely total mass;
5. the Hilbert-valued target/split lift;
6. quantitative control uniform through the poles represented by the GRH
   zeros.

Such a theorem would be a boundary regularization of `(ZCAR)` and could
imply `(LL-FLAT)`.  Neither the `s=1` moment asymptotic nor the existing
pointwise GRH strip states it.

## 5. Sources and verification

- S. Ghosh,
  [Moments of Higher Logarithmic Derivatives and Exceptional Zeros in
  Cyclotomic Fields](https://arxiv.org/abs/2509.06390), especially Theorems
  1.2--1.3.
- A. Chirre, A. Simonic and M. Valas Hagen,
  [Conditional estimates for the logarithmic derivative of Dirichlet
  L-functions](https://arxiv.org/abs/2206.00819), especially Theorem 3.

`verify_log_derivative_critical_boundary_audit.py` checks the shell-weight
conversion, the fourth-power damping cost and the exact polylog-compatible
boundary condition on power blocks.
