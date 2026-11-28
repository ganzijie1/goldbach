# Higher-Replica Wraparound Range Audit and Prime Repair

## 1. Why the fourth moment does not automatically tensorize

For an interval `I` of length `P<q` and a nonprincipal character modulo the
prime `q`, put

`S_I(chi)=sum_(n in I)chi(n)`.                         `(HRW1)`

The special Ayyad--Cochrane--Zheng fourth-moment estimate removes the
generic conductor term and gives

`1/(q-1)sum_(chi!=1)|S_I(chi)|^4<<P^2 log^2 q`.       `(HRW2)`

This is why the first two-copy wraparound can be controlled after
`P^2` crosses `q`.

For fixed `k>=2`, the general Cochrane--Zheng high-moment estimate recorded
by Cochrane--Shi is only

`1/(q-1)sum_(chi!=1)|S_I(chi)|^(2k)`

` <<_(epsilon,k) q^(k-1+epsilon)+P^k q^epsilon`.      `(HRW3)`

The first term in `(HRW3)` is absent from the special strength `(HRW2)`.
Thus the fourth-moment theorem cannot be propagated to higher copies merely
by a Strassen tensor product.

## 2. Consequence for linked prime weights

Let `a_p` be supported on primes in `I` and satisfy `|a_p|<<P^(-1/2)`.
The complete weighted replica moment is

`M_(2k)=1/(q-1)sum_chi |sum_p a_p chi(p)|^(2k)`.      `(HRW4)`

Taking absolute values, enlarging the prime set to `I`, and separating the
principal character gives from `(HRW3)`

`M_(2k)<<P^k/q+q^(k-1+epsilon)/P^k+q^epsilon`.       `(HRW5)`

The three terms are respectively the uniform rank-one mode, the current
high-moment defect, and the diagonal-scale term.

At the first product-wraparound scale `P^k asymp q`, `(HRW5)` becomes

`M_(2k)<<1+q^(k-2+epsilon)+q^epsilon`.                `(HRW6)`

For `k=2` this is only subpower and the sharper ACZ theorem gives the
explicit polylogarithmic form.  For every `k>=3`, the middle term is a
positive power of `q`; the published general high-moment estimate is
therefore insufficient precisely where the `k`-fold product first crosses
the conductor.  Relative to the coefficient-blind `l1` scale, `k=3` is
exactly critical with no power saving, while `k>3` is strictly worse.

## 3. The coefficient-blind theorem that would suffice

A direct higher-replica analogue of ACZ would be

`# {x_1...x_k=y_1...y_k mod q}`

` =P^(2k)/q+O_(k)(P^k q^o(1))`.                       `(HRW7)`

For linked prime weights, ambient domination by `(HRW7)` would give

`M_(2k)<<P^k/q+q^o(1)`,                              `(HRW8)`

uniformly through `P^k=q`.  This is exactly the scale needed to continue
the replica argument without a conductor-power explosion.  Formula
`(HRW7)` is not supplied by the cited general high-moment theorem.

The linked problem, however, does not require `(HRW7)`.  It has a stronger
coefficient structure that the interval enlargement in `(HRW5)` discarded.

## 4. Prime-specific bounded-lift repair

Write

`(sum_p a_p chi(p))^k=sum_n b_n chi(n)`.

Unique factorization gives

`sum_n|b_n|^2<=k!(sum_p|a_p|^2)^k`.                  `(HRW9)`

Every residue class modulo `q` contains at most

`H_k=1+floor(((2P)^k-P^k)/q)`                        `(HRW10)`

integer products in the relevant interval.  Character orthogonality and
Cauchy on each residue fiber therefore prove

`M_(2k)<=H_k k!(sum_p|a_p|^2)^k`.                    `(HRW11)`

At a balanced first crossing `P^k asymp q`, `H_k=O(2^k)`, so `(HRW11)`
has diagonal scale after taking the `2k`-th root.  This coefficient-sensitive
theorem resolves the bare higher-replica wraparound without proving the
unweighted interval conjecture `(HRW7)`.  See
`prime-replica-bounded-lift-theorem.md`.

## 5. Relation to OpenAI/Strassen geometry

OpenAI tagged permutations describe the integer-equality pairings below
the conductor.  Strassen powers multiply bounds already established on
independent legs.  Once `P^k>=q`, the modular contraction admits new
non-pairing fibers.  The coefficient-blind estimate `(HRW3)` prices them
too highly, but the integer-product register retains enough prime labels
for `(HRW11)`.  OpenAI Hilbert placement reads the maximum lift
multiplicity `H_k`, while tagged permutations read the `k!` unique-
factorization fiber.  This is arithmetic structure exposed by the tensor
model, not a saving created by an ordinary spectral monotone.

The proved frontier is therefore:

1. exact permutation pairing for `P^k<q`;
2. ACZ control of the first `k=2` wraparound;
3. bounded-lift control of every balanced prime-replica wraparound;
4. an open balanced marking decomposition and signed coupling to the linked
   Ratios cofactor.

## 6. Verification and sources

`verify_higher_replica_wraparound_range.py` checks exact finite character
moments, the principal/nonprincipal split and the exponents in
`(HRW5)--(HRW6)`.

`verify_prime_replica_bounded_lift.py` independently checks the repair
`(HRW9)--(HRW11)` on exact character families and residue fibers.

Primary sources:

- A. Ayyad, T. Cochrane and Z. Zheng, J. Number Theory 59 (1996), 398--413;
- T. Cochrane and Z. Zheng, *High order moments of character sums*, Proc.
  Amer. Math. Soc. 126 (1998), 951--956;
- T. Cochrane and S. Shi, *The congruence `x_1x_2 congruent x_3x_4 (mod m)`
  and mean values of character sums*, especially the discussion following
  its equation (7), which records `(HRW3)`.
