# Large-Period P-Free Leaf Stripping

## 1. A single affine deletion leaf

Let `I` be an integer interval of length `L`, and let

`Delta(t)=u+v t`, `t in I`,                               `(1.1)`

be positive, at most `N^C`, and nonconstant modulo every prime under
consideration. Put

`P_0=max(Y,L)`, `Y=(log N)^K`,                          `(1.2)`

and let `P_>` be the determinant-free supply primes `p>P_0`. Since `p>L`,
the congruence `p|Delta(t)` has at most one solution in `I`.

Define the centered interval average

`A_p(Delta;I)
 =(1/L)sum_(t in I)[1_(p does not divide Delta(t))-(1-1/p)]`. `(1.3)`

If `k_p` is the number of roots in `I`, then

`A_p=1/p-k_p/L`, `k_p in {0,1}`.                       `(1.4)`

## 2. Harmonic sum bound

The noncollision contribution satisfies

`sum_(p in P_>) 1/p * 1/p
 <<1/(P_0 log P_0)`.                                   `(2.1)`

For the collision contribution, reverse the order:

`sum_(p in P_>) (1/p)(k_p/L)
 <=(1/L)sum_(t in I)sum_(p>P_0,p|Delta(t))1/p`.         `(2.2)`

Every nonzero `Delta(t)<=N^C` has at most
`C log N/log P_0` prime divisors exceeding `P_0`, each with reciprocal at
most `1/P_0`. Hence

`(2.2)<<C log N/(P_0 log P_0)`.                        `(2.3)`

Combining (2.1)--(2.3),

`sum_(p in P_>) |A_p(Delta;I)|/p
 <<C log N/(P_0 log P_0)`.                             `(LP-leaf)`

Relative to the full, unconditioned harmonic supply mass
`V asymp log log N`, this is

`(log N)^(-(K-1)+o(1))`.                               `(2.4)`

The word "full" is essential.  Formula (2.4) applies when the prime slot is
still normalized by the original supply measure `p^(-1)/V` and the range
`p>P_0` is one part of that slot.  It does not assert the same saving after
renormalizing the slot conditionally on `p>P_0`; the harmonic mass of that
tail may be much smaller than `V`.

The same estimate holds for a union of two affine deletion roots, with only
an absolute factor two. These are exactly the local P-free conditions for
the two cofactors on a solution line.

## 3. Adaptive version

Earlier trace labels may determine `u,v,I`, provided that after conditioning

1. the affine form remains nonconstant modulo the fresh prime;
2. every value is a nonzero integer of size at most `N^(C m)`;
3. the interval length is smaller than the fresh prime.

Then a value has at most `Cm log N/log P_0` prime divisors above `P_0`.
Consequently `(LP-leaf)` acquires only a factor `m`, and after division by
the original full supply mass the right side of (2.4) remains

`(log N)^(-(K-1)+o(1))`                                `(3.1)`

for `m<=(log log N)^C`. Iterated conditional expectation multiplies this
cost for sequentially exposed leaves, provided each fresh slot retains its
original harmonic normalization before the large-prime event is selected.

## 4. Forest stripping

In a coefficient-independent incidence forest, remove a line leaf and then
repeat. Every finite forest is exhausted by successive leaf deletion. If at
each stage the current prime label appears only through one or two fixed
affine P-free deletion roots, `(LP-leaf)` applies. A forest with `r` such
leaves contributes

`exp(-(K-1+o(1))r log log N)`.                          `(4.1)`

This matches the triangular determinant-rank energy and absorbs the forest
code whenever the same entropy inequality holds. Repeated numerical labels
already have the stronger collision cost from the determinant-free rank
module.

## 5. Exact residual moving-leaf case

The leaf estimate is complete when the coefficient pair and the cofactor
interval are fixed before the fresh avoidance prime is exposed. It does not
cover a label which is simultaneously

- a selected factor of `a` or `b`, so changing the prime changes the
  Popoviciu coefficient;
- part of a stopping threshold, so changing it moves the interval endpoint;
- shared through a cross-edge equality before the current leaf is removed.

Those moving leaves must first be routed through the all-scale Popoviciu
connector or conditioned into the fixed-interval form above. Thus the
large-period P-free layer now has one explicit remaining structural case:
moving coefficient/stopping leaves. No unidentified large-period local
estimate remains for fixed affine leaves.
