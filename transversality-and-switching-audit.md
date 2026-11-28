# Brascamp--Lieb Transversality and Switching-Chain Audit

## 1. Fixed-total Brascamp--Lieb datum

Ignoring the affine target shift, the two endpoint maps are

`B_1(t)=t`, `B_2(t)=-t`.                                `(1.1)`

With the scaling exponents `p_1=p_2=1/2`, the Brascamp--Lieb inequality is
exactly

`int sqrt(f(t)g(N-t))dt
 <=(int f)^(1/2)(int g)^(1/2)`.                         `(1.2)`

This is Cauchy--Schwarz after reflection.  Its sharp constant is one and is
attained whenever `g(N-t)` is proportional to `f(t)`.  There is no target-
dependent or dimension-dependent saving.

For the unrooted product `int f(t)g(N-t)dt`, the corresponding `L1 times L1`
bound has no finite universal constant: concentrate both functions in
matching intervals of length `epsilon`.  The product integral grows like
`1/epsilon` while both `L1` norms stay one.

The geometric reason is that the two endpoint directions are the same
one-dimensional direction with opposite orientation.  Multilinear
restriction, Kakeya and nonlinear Brascamp--Lieb gains require transverse
normal data or curvature across independent directions.  Reflection changes
orientation but creates no new direction.  Thus their baseline estimate on
the fixed-total line is the already audited Cauchy bound.

This does not make decoupling irrelevant to the full Li--Liu operator.
Different Mellin-frequency cones can be stationary or nonstationary, and the
package already uses that distinction.  It says only that the bare binary
fixed-total core has no transversality gain before arithmetic oscillation is
inserted.

## 2. Reflection Markov chain

On split points modulo `q`, the deterministic reflection kernel is

`P=J_N`, `P(x,y)=1_(y=N-x)`.                            `(2.1)`

It is a Markov kernel but not mixing: its state graph is a union of orbits of
size one or two and `P^2=I`.  The lazy kernel

`P_lazy=(I+J_N)/2`                                     `(2.2)`

has eigenvalues zero and one, with the eigenvalue one occurring once for
every reflection orbit.  Except for a single orbit, its spectral gap in the
ergodic sense is zero.

To connect distinct split points one must add switches

`(x,N-x)->(x+h,N-x-h)`.                                 `(2.3)`

For a chain restricted to prime pairs, the acceptance and conductance of
these switches depend on simultaneous primality at the two new endpoints.
Proving a uniform Poincare, log-Sobolev or canonical-path bound therefore
requires lower bounds on prime-pair mass across every bottleneck.  This is at
least binary-Goldbach strength and is not supplied by generic switch-chain
theory.

## 3. Stein exchangeable pairs

Stein's exchangeable-pair method would sample a split `X` from a target law
and make a reversible switch `X->X'`.  For the positive weighted prime-pair
law the normalization is

`Z_N=sum_x Lambda(x)Lambda(N-x)w_N(x)`.                 `(3.1)`

This is the weighted Goldbach mass itself.  Before proving it is positive and
has the expected asymptotic, the proposed probability law and its reversible
chain are unavailable.  Replacing it by the continuous beta model gives a
well-defined reference chain, but comparing its generator with the prime
chain requires the same centered covariance or Stein discrepancy as the
original problem.

The linear regression condition in an exchangeable-pair proof does not
remove this issue.  Its remainder term is a conditional difference of the
prime-pair weights under (2.3), hence a shifted four-endpoint arithmetic
correlation.  Bounding it would be a stronger input than the scalar target.

## 4. A possible positive interface

There is a precise conditional route worth retaining.  Suppose one constructs
a reference switch kernel with spectral gap `lambda_N` on the continuous
split interval and proves a generator comparison

`|<f,(L_prime-L_ref)g>|
 <=epsilon_N E_ref(f)^(1/2)E_ref(g)^(1/2)`              `(4.1)`

uniformly for the Hardy feature test class, with
`epsilon_N=o(lambda_N)`.  Standard perturbation and Stein arguments would
then transfer concentration/weak convergence to the prime-pair law and feed
the weak Hardy--Littlewood compactness bridge.

But (4.1) is a new phase-sensitive four-prime switch estimate.  Generic
Markov or Stein theory converts it; it does not prove it.  This interface is
therefore an alternative formulation of `(PCT)/(FFM)`, not a closure from
existing probability theory.

## 5. Primary references and verification

- Bennett--Carbery--Christ--Tao, *The Brascamp--Lieb Inequalities:
  Finiteness, Structure, and Extremals*:
  https://arxiv.org/abs/math/0505065
- Bennett--Bez, nonlinear Brascamp--Lieb and multilinear convolution:
  https://arxiv.org/abs/0906.2064
- Dyer--Jerrum--Muller, switch chains for perfect matchings:
  https://arxiv.org/abs/1501.07725

`verify_transversality_switching.py` checks sharp discrete Brascamp--Lieb
inequalities, concentrating `L1` counterexamples, and the complete spectrum
and orbit multiplicities of reflection and lazy-reflection chains.
