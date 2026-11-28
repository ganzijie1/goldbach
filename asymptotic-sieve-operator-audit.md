# Audit of an Operator-Valued Asymptotic-Sieve Closure

## 1. Why the asymptotic sieve is the right comparison

The long-line fundamental lemma supplies the classical distribution axiom
for the affine sequence.  The all-scale Popoviciu theorem supplies a
bilinear oscillatory estimate after both coefficient variables have been
exposed.  This resembles Friedlander--Iwaniec's asymptotic sieve, whose new
bilinear axiom breaks the classical parity barrier.

The resemblance does not by itself verify the new axiom.

## 2. One-sided extraction of the second prime

Fix coefficient variables `a,b` and regard

`c_r=Lambda((n-a r)/b)1_(n-ar>0)1_(b|n-ar)`            `(2.1)`

as a sequence in `r`.  Recovering the second von Mangoldt factor from a
sieve applied to `(c_r)` requires a Friedlander--Iwaniec bilinear condition
of the schematic form

`sum_m alpha_m sum_k gamma_k mu(mk)c_(mk)=small`.       `(2.2)`

Substitution of (2.1) turns (2.2) into

`sum_(m,k) alpha_m gamma_k mu(mk)
 Lambda((n-a m k)/b)1_(b|n-a m k)`.                    `(AS-B)`

This is a reflected Mobius--von Mangoldt correlation with a target and
coefficients growing at the same scale as the summation.  After opening the
second `Lambda`, it becomes the two-sided divisor network
`d u+e v=n`, not an unweighted solution count.

## 3. What the Popoviciu connector proves instead

The proved connector estimates the centered matrix

`#{u,v>=1:d u+e v=n}-[separable area/boundary model]`   `(3.1)`

for arbitrary external `l2` sequences in `d,e`.  It gives cancellation in
the reciprocal phases of the coefficient pair.  In `(AS-B)`, however, the
Mobius factor is attached to a product of the internal sieve variables and
the remaining von Mangoldt factor depends on the same solution.  It is not
an external row or column coefficient.  Taking its absolute value discards
exactly the parity cancellation required by the asymptotic sieve.

Therefore the unweighted Popoviciu bound does not verify axiom `(AS-B)`.
An operator-valued version would need a norm estimate uniform in the
internal Mobius/sieve weights, not merely arbitrary weights on the two
outer coefficient axes.

## 4. Primary-source check

Friedlander and Iwaniec explicitly explain that the cancellation in their
axiom `(B)` comes from the signs of `mu(mn)` in the inner bilinear sum.  They
also state that for the twin-prime sequence they do not know how to prove
the relevant `(B)` condition (or the required high distribution level).
The present fixed-total pair is of that binary affine type.

Primary source:
https://arxiv.org/abs/math/9811186

See in particular the discussion following axiom `(B)` in Section 1 and the
weighted form `(B')` at the start of Section 2.

## 5. Exact new theorem that would close this interface

For each dyadic coefficient box, define the internally weighted connector

`mathcal G_(n;A,B)(d,e)
 =sum_(u,v;du+ev=n) w_d(u)w_e(v) Phi(du,ev)
  -mathcal M_(n;A,B)(d,e)`,                            `(5.1)`

where `w_d,w_e` are the exact stopped Mobius--log/rough-success weights and
`mathcal M` is the jointly assembled local-density model.  The missing
estimate is

`||mathcal G_(n;A,B)||
 <=M_(n;A,B)(log N)^(-c)`                              `(OSP)`

uniformly after the finite Hardy and stopping decompositions, with enough
stability under cross-edge conditioning to enter a `2m`-trace.

`(OSP)` is a sieved Popoviciu connector, or equivalently an operator-valued
asymptotic-sieve axiom. The long-line fundamental lemma proves its Type-I
part; the ordinary Popoviciu theorem proves the version with `w_d=w_e=1`;
and `clean-prime-weighted-rough-connector.md` proves the two-von-Mangoldt
version whenever the internal prime labels are local to that edge, even with
an arbitrary bounded physical endpoint multiplier. The determinant-rank,
collision, and forest modules control generic label collisions.

The remaining internally weighted Type-II/parity part is therefore narrower
than (5.1): it consists of prime labels shared across edges or weights which
depend nonseparably on another unconditioned label, together with exact joint
model allocation. It is not proved by the clean connector.

This audit prevents a circular closure: assuming `(OSP)` without proving
its internal-weight uniformity would simply rename the remaining reflected
binary prime-correlation theorem.
