# OpenAI Mixed-Trace Tools and the Zero-Label Obstruction

## 1. Question addressed

The remaining reflected connected-trace problem contains a pure
failure/mixed, zero-label channel. Two OpenAI result families look relevant:

1. the dimension-free mixed-trace and positive matrix-energy argument in
   *The maximal triangular Hilbert transform at the symmetric point*;
2. the signed tensor-density, diagram-budget, and high-moment argument in
   *Signed tensor densities and diagram budgets for the Thorp shuffle*.

This note determines exactly what those tools can and cannot contribute to
the Li--Liu trace problem. Both can route an arithmetic saving after a small
connector has been exposed, but positivity, centering, tensorization, and
high traces alone cannot create that saving.

## 2. A centered positive projection with no trace decay

Let

`u=2^(-1/2)(1,-1)^T`,

`P=uu^*=1/2 [[1,-1],[-1,1]]`.                         `(2.1)`

Then

`P=P^*=P^2`, `P>=0`, `P(1,1)^T=0`.                    `(2.2)`

Thus `P` is simultaneously positive semidefinite and exactly centered in
both variables. Nevertheless its nonzero singular spectrum is `{1}`. For
every `1<=p<infinity` and every integer `m>=1`,

`||P||=||P||_p=1`,

`Tr[(PP^*)^m]^(1/(2m))=1`.                            `(2.3)`

Consequently neither a positive matrix-energy estimate nor passage to an
arbitrarily high even trace produces any decay from exact centering.

The obstruction is stable under the tensor operation used by Strassen and
the OpenAI Euclidean theory. For every `k>=1`,

`P_k=P^(tensor k)=u_k u_k^*`, `u_k=u^(tensor k)`,       `(2.4)`

is again a centered rank-one orthogonal projection, and

`Tr[(P_kP_k^*)^m]^(1/(2m))=1`.                        `(2.5)`

For any cut separating the two legs of this order-two tensor, its Schatten
price is

`log Tr(|P_k|^p)=0`.                                  `(2.6)`

Hence the scale-sensitive Crofton--Schatten energy has zero, rather than
negative, connector energy on this family. Ordinary Strassen spectral
points see only its rank, also one.

A higher-rank version is `Q_d=I_d-d^(-1)11^*`. It is positive and centered,
but

`Tr[(Q_dQ_d^*)^m]^(1/(2m))=(d-1)^(1/(2m))>=1`.        `(2.7)`

The rank-one family (2.4) shows that the obstruction is not an entropy loss
caused by a large centered subspace.

## 3. Transfer theorem once a connector exists

The same calculation identifies the valid use of the OpenAI tools. Let a
closed Hilbert tensor network have contraction-valued vertices and suppose
one exposed edge is an operator `C`. Contract every other vertex first. The
remaining scalar has the form

`<xi,C eta>`, with `||xi||,||eta||<=1`.                `(3.1)`

Therefore

`|network|<=||C||`.                                   `(3.2)`

More generally, if a rectangular block factors as

`B=L C R`, `||L||,||R||<=1`,                          `(3.3)`

then

`||B||<=||C||`,

`||B||_p<=||C||_p`.                                   `(3.4)`

This is the operator-ideal principle behind the existing Popoviciu
connector criterion. The mixed-trace inequality can sum or interpolate
several such routed costs without a dimension factor. The signed-tensor
diagram budget can pay the combinatorial multiplicity of their routing.
Neither theorem changes the premise that at least one connected arithmetic
edge must already have norm `o(1)` after the exact model is subtracted.

## 4. Consequence for the zero-label state

The pure failure/mixed channel has the same formal information as (2.2)
before its arithmetic coefficients are estimated:

- exact joint centering after the `D_N+K_N` model is retained;
- a self-adjoint or Gram realization;
- contraction-valued copy and routing maps;
- tensor and high-trace multiplicativity.

The family `P_k` satisfies all four properties but violates every desired
power-log trace saving. It follows that no argument using only those
properties can prove `(RCTS)` or `(AFEC)` for the zero-label channel.

In particular:

1. the triangular-Hilbert positive energy can close a network only after an
   arithmetic connector supplies a negative scale;
2. the Thorp signed-type entropy cannot be imported without an analogue of
   the independent switch law or a separately proved arithmetic
   anti-concentration estimate;
3. increasing the Schatten moment order cannot replace the missing
   fixed-target binary-prime covariance.

This is a structural obstruction, not a counterexample to either OpenAI
theorem. Their hypotheses hold in settings with additional analytic or
probabilistic input that is absent from the deterministic Goldbach channel.

## 5. Revised proof order

The viable combined route has the following order.

1. Use the reflected version of the centered-prime trace method, or another
   arithmetic argument, to expose one of:
   - an all-scale Popoviciu connector;
   - a budget-sufficient CRT/rank certificate;
   - a genuinely small jointly centered zero-label connector.
2. Use the mixed-trace energy to route and combine connector estimates
   without a dimension loss.
3. Use the signed tensor/diagram budget to sum the surviving high-trace
   patterns.
4. Apply the Crofton--Schatten price and take the high-even-moment limit.

Steps 2--4 are spectral closure mechanisms. The remaining new theorem is
Step 1 for the pure failure/mixed reflected Goldbach kernel. Equivalently,
one still needs `(FFM)/(PCB-RE)`, or an arithmetic statement strong enough
to imply it. The OpenAI results materially simplify the closure after that
input, but they do not prove the input.

## 6. Verification

`verify_centered_projection_obstruction.py` checks the tensor-power formulas,
exact row and column centering, idempotence, and all tested trace moments in
rational arithmetic.
