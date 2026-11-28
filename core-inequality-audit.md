# Audit of the Core Fixed-Modulus Inequality

## 1. Exact statement

For the centered quadratic form

`C_N(h)=<T_Nh,h>`, define

`A_N = sup_(||h||=1) |C_N(h)|`.

The self-adjoint variational principle gives the identity

`A_N=||T_N||`.

Therefore there is no gap between the following new arithmetic statement and
Li-Liu's spectral hypotheses:

- R is exactly `A_N<=delta_N` for every sufficiently large even `N`;
- S is exactly `A_N<=S(N)/(2h(N)sqrt(1-eta_N))`.

Calling the statement a centered large sieve, covariance theorem, graph
mixing bound, or tensor moment estimate does not weaken what must be proved.

## 2. Operator BDH interpretation

After the coefficient-space reduction, `C_N(h)` is the model-centered second
moment of prime coefficients over odd characters modulo one fixed `N`.
Accordingly, the missing theorem is an operator-norm refinement of a
Barban-Davenport-Halberstam type variance estimate:

1. it is **fixed modulus**, not averaged over `q<=Q`;
2. it is **uniform over a structured infinite-dimensional coefficient ball**,
   not one prescribed Dirichlet polynomial;
3. it is **two-sided and model-centered**, not a positive upper bound;
4. it needs the **largest eigenvalue**, not the trace or average variance;
5. it must hold for **every sufficiently large even N**, not almost all `N`.

Known large-sieve and asymptotic-large-sieve results fail at least one of these
requirements. They motivate techniques but do not imply S or R.

The 2026 fixed-prime form-factor theorem of Travor Zihao Liu removes the first
objection for one scalar statistic and prime moduli, but not the other four.
Moreover, its Hooley variance sees `n-m=kq`; the odd-character Li-Liu operator
also has the opposite-sign channel `n+m=kN`. At the critical scale the first
new sum edge is `n+m=N`, so this extra channel is already the Goldbach
correlation being sought. The exact comparison is in
`fixed-prime-pair-correlation-bridge.md`.

The exact critical compression sharpens the scale of the missing theorem.
Indicator testing of its two-weight Hardy commutator forces smoothed
fixed-total estimates of the form

`sum_n Lambda(n)Lambda(N-n)w(n/N)
 =S(N)N int w + O(sqrt(S(N)N)(log N)^(3/2))`

for an explicit macroscopic weight family. Thus even the necessary tests are
every-`N` binary Goldbach estimates at square-root scale. The derivation is in
`goldbach-hankel-compression.md`.

## 3. Why average-over-moduli results are insufficient

Suppose one proves an averaged estimate

`sum_(N in [X,2X]) A_N^2 <= X B_X^2`.

Markov's inequality only shows that most `N` satisfy `A_N` of order `B_X`.
It permits an infinite sparse set of exceptional even moduli. Since the
Goldbach conclusion is pointwise in each even `N`, such a result cannot cover
the exceptions by a finite computation.

The same issue persists for averaged high moments. An every-`N` theorem needs
either a pointwise fixed-modulus estimate or an additional rigidity argument
that transfers control from nearby good moduli to a bad one. No such transfer
is currently known for the Goldbach residual.

## 4. Why trace control is insufficient

The proved baseline is

`Tr(T_N^2)^(1/2)=||T_N||_HS << (log N)^2`.

Even a sharp average estimate for `Tr(T_N^2)` may count many small
eigenvalues and say little about the largest one. The high-moment profile

`rho_N(m)=Tr(T_N^(2m))^(1/(2m))`

removes this problem only when `m` grows far enough and the constants remain
controlled. Expanding the `2m`th moment produces connected prime-correlation
diagrams of increasing order. A fixed-`m` theorem alone cannot be passed to
`m=infinity` without uniform dependence on `m`.

## 5. Simple zero-spike lower bound

Li-Liu's Appendix A gives a point-evaluation lower bound from a zero
`1/2+i gamma` of an odd character. Adapting its displayed leading term to the
main boundary `alpha_N=1/log N`, a single simple zero contributes at the rough
scale

`(log N)^2/phi(N)`

to a pointwise norm lower bound, up to height factors and controlled regular
terms. For typical `phi(N)` this is smaller than

`delta_N around (log N)^(3/2)/sqrt(N)`.

Thus the most immediate pole obstruction does not disprove R. A rigorous
counterexample from this mechanism would need substantial zero sharing,
multiplicity, or coherent accumulation beyond the single-zero term. None is
currently established.

This statement concerns only the single-zero mechanism.  It has been
superseded as a verdict on R by a different obstruction: Hexagon
`2611.00788v1` uses a cross-scale arithmetic matrix entry comparing the two
opposite shifts `N-m` and `N+m`.  That construction does not require zero
sharing or multiplicity.  Its operator-theoretic audit is in
`hypothesis-r-counterexample-audit.md`.

This also shows why GRH is not a family-statistics hypothesis. GRH fixes the
real parts of zeros but does not impose simplicity, separation, or linear
independence of ordinates across characters. Rubinstein-Sarnak's Grand
Simplicity Hypothesis is a well-known separate conjecture of that type. R is
not claimed here to imply full Grand Simplicity, but any point-evaluation proof
must control the aggregate multiplicity term appearing in Li-Liu Appendix A.

## 6. Former sufficient theorem for R

The blockwise statement below remains mathematically sufficient, but should
not be pursued as a conjectural theorem unless the opposite-shift
counterexample is first rebutted.

A blockwise theorem would suffice. Let `Q_j` denote the coefficient blocks in
`coefficient-space-reduction.md`. Prove explicit bounds

`||Q_j T_N Q_k|| <= delta_N a_(j,k)`

with

`sum_(j,k) a_(j,k) <= 1`

or an appropriate Schur/Cotlar-Stein almost-orthogonality condition. The block
bound must retain the exact `D_N+K_N` subtraction. A corresponding threshold
with `delta_N` replaced by the S scale would prove S.

Equivalently, prove connected moment bounds

`Tr(T_N^(2m)) <= delta_N^(2m) C_m`

for an unbounded sequence of `m`, with `C_m^(1/(2m))->1`. Any fixed constant
larger than one in the root limit proves only a weakened norm bound and does
not place all spectral zeros on the critical line.

## 7. Current verdict

Full R is false under the assumed Dirichlet GRH by the independently audited
opposite-shift construction.  The same lower bound also refutes the fast
admissible choices `h(N)=sqrt(N)/(log N)^K` in the parameterized Hypothesis S.
The remaining slow-`h` assertion is exactly `||T_N||/S(N)->0`; no existing
theorem inspected proves it, and no audited counterexample refutes it.  See
`hypothesis-s-parameter-audit.md` for the quantifiers.
