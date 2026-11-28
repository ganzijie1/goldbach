# Rough-Prime Collision Spectrum

## 1. Gap in the internal prime support

The determinant-free supply is

`P={p:Y<p<=Z,p not divide N}`.                         `(1.1)`

In the rough expansion an internal prime satisfies `q notin P`.  The
Goldbach endpoint restriction also excludes `q|N`.  Hence every surviving
internal prime lies in

`q<=Y` or `q>Z`.                                       `(1.2)`

There is no uncontrolled middle range.

## 2. Small internal primes

For `q<=Y=(log N)^K`, a rough endpoint contributes the normalized factor

`a_P log q<=a_P log Y
 <<(log log N)^2/log N`.                               `(2.1)`

Thus every *numerically fixed* small internal-prime label has a power-log
amplitude saving before any cancellation. A bounded physical endpoint
multiplier does not change this estimate.

This is not a bound for the sum over all `q<=Y`: the number of candidates can
offset a pointwise estimate.  An unconditioned dyadic small-prime family must
remain inside the clean connector's `l2` norm, or use the collision estimate
of Section 3 (which has the same form on any dyadic range containing
sufficiently many primes).  Only bounded initial ranges are handled purely
by (2.1).

## 3. Large-prime collision law

Fix a dyadic interval `Q<q<=2Q` with `Q>Z`.  Put

`S_2(Q)=sum_(Q<q<=2Q)(log q)^2`,
`nu_Q(q)=(log q)^2/S_2(Q)`.                            `(3.1)`

The prime number theorem (Chebyshev upper and lower bounds would suffice
away from the first finite ranges) gives

`S_2(Q) asymp Q log Q`,
`sum_(Q<q<=2Q)(log q)^4 asymp Q(log Q)^3`.             `(3.2)`

Therefore two independent internal slots collide with probability

`sum_q nu_Q(q)^2<<log Q/Q`.                            `(RPC)`

More generally, the standard occupancy/Cauchy argument shows that a pattern
with `R` large-prime slots but only `S` distinct numerical labels costs

`(C log Q/Q)^((R-S)/2)`                                `(3.3)`

relative to independent slots.

## 4. Stability and concentration alternative

Let a conditioned slot carry an additional weight `h(q)`. If

`sum_q |h(q)|^2(log q)^2>=c S_2(Q)` and
`||h||_infinity<=C`,                                  `(4.1)`

then the same proof gives `(RPC)` with a constant depending on `c,C`.

If (4.1) fails, the weight is concentrated on a subset of small weighted
prime mass.  In the stopped trace this concentration must be recorded rather
than discarded.  The existing leaf/rank dichotomy then asks whether the
subset is selected by

1. a nonzero divisibility relation `q|Delta`, which has determinant-rank
   saving;
2. a finite endpoint/stopping interval, which is a diagonal restriction and
   can be dyadically exposed; or
3. a tautological cross-edge equality, which remains in the low-rank forest
   core.

Thus the collision theorem is unconditional for undistorted or
nonconcentrated slots.  It does not assert that an arbitrary adversarial
`h(q)` has collision saving.

## 5. Consequence for the clean connector

Combine Sections 2--4 with
`clean-prime-weighted-rough-connector.md`.  A cross-edge repeated internal
prime is harmless unless all of the following hold:

- it is in the large range `q>Z`;
- conditioning concentrates its dyadic prime law;
- the concentration is not a nonzero rank witness;
- and the equality is tautological in the remaining forest pattern.

This removes generic repeated rough-prime labels from `(AFEC)`.  The exact
residual is a concentrated tautological shared-label core, not an arbitrary
prime collision.
