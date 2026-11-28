# Resolved-Label Hardy Sparsity

## 1. Dyadic restricted frame

Let `Omega subset [X,2X] cap {1,...,N-1}` have cardinality `K`. The exact
Hardy Gram formula and its standard majorant give, for `s,t in Omega`,

`0<=<a_s,a_t><<sqrt(st)max(s,t)^(-2)<<1/X`.             `(1.1)`

Every row of the restricted Gram matrix therefore has sum `<<K/X`.
Schur's test proves

`||A_Omega||^2<<min(1,K/X)`,                            `(1.2)`

where `A_Omega c=sum_(x in Omega)c_x a_x`. The minimum uses the global
uniform frame bound when `K/X>1`.

## 2. Reflected sparse operator

Suppose also that `N-Omega={N-x:x in Omega}` lies in `[Y,2Y]`. For arbitrary
weights `w_x`, define

`H_(Omega,w)=sum_(x in Omega)w_x a_x tensor a_(N-x)`.   `(2.1)`

Reflection identifies the two coefficient spaces isometrically, so

`H_(Omega,w)=A_Omega D_w J A_(N-Omega)^*`.              `(2.2)`

Equations (1.2) and (2.2) yield the deterministic estimate

`||H_(Omega,w)||
 <<||w||_infinity
   sqrt(min(1,K/X)min(1,K/Y))`.                         `(RHS)`

In the genuinely sparse range `K<=min(X,Y)`, this is

`||H_(Omega,w)||<<||w||_infinity K/sqrt(XY)`.           `(2.3)`

No distribution theorem for the elements of `Omega` is used.

## 3. Application to a resolved rough label

For a pure rough--rough edge, `w_x=a_P^2(log q_x)(log l_x)` and hence

`||w||_infinity<=a_P^2(log N)^2`.                       `(3.1)`

If conditioning the rest of a trace leaves only `K` possible values of the
shared rough label in the dyadic endpoint block, `(RHS)` gives

`||H||<<a_P^2(log N)^2
 sqrt(min(1,K/X)min(1,K/Y))`.                           `(3.2)`

For central endpoints this is `<<a_P^2(log N)^2K/N`. In particular, a
support satisfying

`K=o(N/(a_P^2(log N)^2))`                               `(3.3)`

gives `o(1)`, and therefore `o(S(N))` since the Goldbach singular series is
bounded below by a positive absolute constant for even `N`.

For a recombined mixed coefficient with no `a_P^2` factor, the corresponding
sufficient central condition is `K=o(N/(log N)^2)`. This identifies the
correct meaning of the concentrated branch: merely having a large maximum
conditional atom is not enough; one needs a heavy-set decomposition whose
heavy support meets (3.3), with the light part returned to the collision or
clean-connector estimate.

## 4. What remains

The lemma closes every finitely or subcritically supported affine prime mode
without a prime-tuple theorem. It does not show that the heavy set produced
by an arbitrary stopped mixed-channel conditioning satisfies the required
cardinality bound. Nor does it compare the main-sized light part with the
continuous singular-series model. Those are now the two quantitative tasks
behind the qualitative word `concentrated`.

