# Ratios--Chowla Expansion

## 1. Exact Dirichlet-series expansion

In the absolutely convergent region, expand

`L(a,chi)/L(s,chi)
 =sum_(m,d>=1) mu(d)chi(md)/(m^a d^s)`

and the conjugate ratio similarly. The primitive-character `2/2` average is
therefore

`R_q(a,b;s,t)
 =sum_(m,n,d,e>=1) mu(d)mu(e)
   /[m^a n^b d^s e^t]
   *sum_(chi mod q)^* chi(md)conj(chi(ne))`.                  `(1)`

When `(mdne,q)=1`, primitive orthogonality gives

`sum_(chi mod q)^* chi(md)conj(chi(ne))
 =sum_(r|(q,md-ne)) phi(r)mu(q/r)`.                          `(2)`

Thus the arithmetic core of the ratios average is a weighted sum of

`mu(d)mu(e) 1_(md=ne mod r)`

over divisors `r|q`. The reflected functional-equation term used for Goldbach
turns the corresponding character parity into the negative congruence
`md=-ne mod r`.

Equations `(1)` and `(2)` are valid before analytic continuation. Moving the
shifts to the critical regime, subtracting polar diagonals, and controlling
the tails are additional nontrivial steps in the Ratios Conjecture.

## 2. Where two-point Chowla enters

For fixed `m,n,r` and congruence index `k`, the positive congruence can be
written

`ne=md+kr`.

Whenever the divisibility condition is resolved, `e` is an affine function
of `d`. The inner Mobius factor is then a two-point affine correlation

`mu(d)mu((m d+k r)/n)`.

The negative congruence has the analogous reflected relation

`ne=-md+kr`,

which is the fixed-total sign needed for Goldbach.

OpenAI's binary corrected Elliott theorem gives cancellation for each fixed
pair of affine forms. Hence it addresses the correct parity kernel inside the
ratios expansion, not merely a superficially related correlation.

## 3. Why the existing Chowla theorem does not prove ratios

In `(1)`, all of `m,n,d,e,r,q,k` range, and the target conductor is `q=N`.
After resolving a congruence, the affine coefficients and constant terms grow
with the summation cutoff. The existing Chowla theorem:

- fixes the affine coefficients before the cutoff tends to infinity;
- gives no uniformity for growing coefficients or moduli;
- gives a logarithmic saving, while maximal Ratios error requires aggregate
  square-root cancellation;
- does not by itself justify analytic continuation from absolute convergence
  to the critical shift box;
- has constants/thresholds that may be ineffective.

Consequently termwise application is invalid, and taking absolute values over
the outer variables destroys the required saving.

## 4. A precise hybrid target

Let `W` be a smooth dyadic weight and let the parameters satisfy the ranges
arising after an approximate functional equation for the four `L`-factors.
A sufficient **uniform affine Mobius assembly theorem** would bound the
off-diagonal part of `(1)` after the polar/main terms are removed:

`sum_(m,n,d,e) W(m,n,d,e)
 mu(d)mu(e) K_q(md-ne)
 =O(q^(1/2)(log q)^A)`,                                     `(UAMA)`

where

`K_q(u)=sum_(r|(q,u)) phi(r)mu(q/r)`,

uniformly for the complex Mellin weights required by the Li-Liu Hardy unit
ball. A parity-reflected companion controls `md+ne`.

`(UAMA)` with a total log loss compatible with `3/2` would imply the
operator-valued ratios target `RC_D^op` from
`ratios-to-hankel-bridge.md`. The parity projection would then feed the exact
Goldbach-Hankel compression.

This formulation identifies a concrete hybrid program:

1. retain primitive orthogonality before absolute values;
2. group the affine Mobius correlations across all outer variables;
3. adapt the centered-prime trace method to the grouped congruence kernel;
4. prove a dimension-free high-trace or bilinear-form bound;
5. use the fixed-total entire Mellin filter to isolate `m+n=N`.

No current theorem proves `(UAMA)`. It is nonetheless narrower than a full
Ratios Conjecture and explicitly exposes the part for which the new ordinary
two-point Chowla machinery is relevant.

