# Determinant-Free Weighted Prime Rank Lemma

## 1. Prime probability space

Fix constants `K>1` and `0<beta<1`.  For a large even integer `N`, put

`Y=(log N)^K`, `Z=exp((log N)^beta)`,

`P_N={p prime:Y<p<=Z and p does not divide N}`.          `(1.1)`

Let

`V_N=sum_(p in P_N)1/p`, `nu_N(p)=1/(p V_N)`.           `(1.2)`

The calculation in `two-sided-ramare-reflection.md` gives

`V_N=beta log log N-log log log N-log K+O(1)`.          `(1.3)`

In particular, `nu_N` is a probability measure and

`V_N=(beta+o(1))log log N`.                             `(1.4)`

The exclusion `p not divides N` is structural: it removes every diagonal
solution `p(m+ell)=N` in the two-sided Ramare identity.

## 2. One nonzero determinant constraint

**Lemma 2.1.**  Let `Delta` be a nonzero integer with

`|Delta|<=N^A`,                                           `(2.1)`

where `A>=1` may depend on `N`.  Then

`Pr_(p distributed as nu_N)[p divides Delta]
 <= A log N/(Y log Y V_N)`.                              `(2.2)`

**Proof.**  If `r` distinct primes larger than `Y` divide `Delta`, then

`Y^r<=(product_(p|Delta,p>Y)p)<=|Delta|`,

so `r<=log|Delta|/log Y<=A log N/log Y`.  Each selected
prime has reciprocal at most `1/Y`.  Therefore

`sum_(p in P_N,p|Delta)1/p
 <=A log N/(Y log Y)`.

Division by `V_N` proves (2.2).  No distribution theorem for primes in
progressions is used. `square`

For fixed `A`, (1.4) and `Y=(log N)^K` turn (2.2) into

`Pr[p|Delta]
 <=(A/(K beta)+o(A))
   (log N)^(1-K)/(log log N)^2`.                         `(2.3)`

Thus every genuinely nonzero determinant constraint has a fixed
power-of-logarithm cost.

## 3. Adaptive rank exposure

The determinant at a later trace vertex can depend on prime labels already
chosen.  Independence still gives a product bound.

**Theorem 3.1 (adaptive weighted rank).**  Let `p_1,...,p_r` be independent
with law `nu_N`.  For each `i`, after `p_1,...,p_(i-1)` have been exposed,
let

`Delta_i=Delta_i(p_1,...,p_(i-1))`                      `(3.1)`

be a nonzero integer satisfying `|Delta_i|<=N^A` for every history under
consideration.  Then

`Pr[p_i divides Delta_i for every 1<=i<=r]
 <=eta_N(A)^r`,                                         `(3.2)`

where

`eta_N(A)=A log N/(Y log Y V_N)`.                       `(3.3)`

**Proof.**  Conditional on every prior history, Lemma 2.1 bounds the next
event by `eta_N(A)`.  Iterating conditional expectation proves (3.2).
`square`

The same statement holds when `A=A_N` grows.  In particular, if the trace
order is `m<=(log log N)^C` and every determinant is at most `N^(C_1 m)`,
then

`eta_N(C_1 m)=(log N)^(-(K-1)+o(1))`.                  `(3.4)`

Consequently a rank-`r` nondegenerate pattern pays

`exp(-(K-1+o(1))r log log N)`.                          `(3.5)`

This is strong enough to absorb any pattern family whose logarithmic
weighted multiplicity is at most

`(K-1-epsilon)r log log N`.                             `(3.6)`

Condition (3.6), rather than a bare count of diagrams, is the exact entropy
budget needed in the reflected high-trace expansion.

## 4. Repeated-prime collisions

Independent labels may coincide.  Since

`max_(p in P_N)nu_N(p)<=1/(Y V_N)`,                     `(4.1)`

one has

`Pr[p_i=p_j]=sum_p nu_N(p)^2<=1/(Y V_N)`.               `(4.2)`

For `s` previously exposed labels, the conditional probability that a fresh
label repeats one of them is at most

`s/(Y V_N)`.                                            `(4.3)`

At polylogarithmic-in-`log log N` trace order, (4.3) is smaller than every
rank cost in (2.3).  Sampling two labels `(p,q)` and conditioning on `p!=q`
therefore changes all estimates by a factor `1+o(1)`.

## 5. Simultaneous rank constraints

The adaptive theorem is strongest when the constraints admit a triangular
exposure. A general trace minor may contain several not-yet-exposed labels
in every equation. The following independent-copy argument covers that
case, at the cost of taking a square root.

**Theorem 5.1 (simultaneous weighted rank).** Let `r>=1`, let
`B in M_r(Z)` be nonsingular over `R`, and let `f:P_N^r->Z^r` be arbitrary.
Let the `2r` coordinates of `c,y in P_N^r` be independent with law `nu_N`.
Suppose `M>=2` and

`|(B(y-y'))_i|<=M`                                      `(5.1)`

for all `y,y' in P_N^r` and all `i`. Put

`d_(M,Y)=floor(log M/log Y)`.                            `(5.2)`

Then

`Pr[c_i divides (B y+f(c))_i for every i]
 <=[alpha_N(1+d_(M,Y))]^(r/2)`,                         `(5.3)`

where

`alpha_N=max_p nu_N(p)<=1/(Y V_N)`.                    `(5.4)`

**Proof.** Let `E(c,y)` be the divisibility event and let `y'` be an
independent copy of `y`. Cauchy--Schwarz conditional on `c` gives

`Pr(E(c,y))^2<=Pr(E(c,y) and E(c,y'))`.

Subtracting the two congruences removes the arbitrary term `f(c)`, so the
last probability is at most

`Pr[c_i divides (B(y-y'))_i for every i]`.              `(5.5)`

Write `v=B(y-y')`. If a prescribed coordinate set `S` of size `a`
vanishes, the rows of `B` indexed by `S` have rank `a`. Choose an
invertible `a`-column minor. Conditional on `y'` and on all coordinates of
`y` outside that minor, the equations `v_i=0`, `i in S`, determine at most
one vector of values for the remaining coordinates. The atom bound gives

`Pr[v_i=0 for i in S]<=alpha_N^a`.                      `(5.6)`

Every nonzero `v_i` has absolute value at most `M` and hence has at most
`d_(M,Y)` prime divisors in `P_N`. Conditional on `v`, its controlling
prime therefore divides it with probability at most
`d_(M,Y)alpha_N`. Summing over the exact zero set yields

`sum_(S subset {1,...,r})
 alpha_N^|S| [d_(M,Y)alpha_N]^(r-|S|)
 =[alpha_N(1+d_(M,Y))]^r`.

Taking the square root proves (5.3). `square`

If `M<=N^(C_1 m)` and `m<=(log log N)^C`, then

`alpha_N(1+d_(M,Y))
 <=(log N)^(-(K-1)+o(1))`,                              `(5.7)`

so an arbitrary real-rank-`r` system pays

`exp(-((K-1)/2+o(1))r log log N)`.                      `(5.8)`

This is the determinant-free analogue of the random-prime rank argument in
the ordinary centered-prime trace method. Unlike Theorem 3.1, it does not
require a triangular ordering and allows the affine term to be an arbitrary
function of the controlling primes.

## 6. Bipartite form

Let the left labels `p_i` and right labels `q_j` be independent copies of
`nu_N`.  Expose them in any order.  Suppose an incidence pattern has `r`
steps at which the newly exposed label is required to divide a nonzero
integer determined by earlier labels and bounded by `N^A`.  Theorem 3.1
gives the same factor `eta_N(A)^r`, regardless of which side contains the
new label.

This is the required two-family extension of the elementary random-prime
rank mechanism.  It applies directly to nonzero minors and collision
determinants produced by the equations

`p m+q ell=N`,                                          `(6.1)`

because every selected prime is already coprime to the fixed determinant
`N`.  The estimate is uniform in the value of `N`; only the polynomial size
bound for the exposed determinants enters.

For a bipartite constraint matrix, choose any nonsingular real minor across
the union of left and right numerical-label columns. Theorem 5.1 applies to
that minor after all outside labels are fixed. Thus real rank, rather than
invertibility modulo a selected prime, is sufficient. When the minor is
triangular, Theorem 3.1 recovers the stronger unsquared saving.

## 7. Sieve compatibility

The same supply has enough mass for the exceptional endpoints in the exact
Ramare identity.  A dimension-one upper-bound sieve with level `D=N^(1/2)`
has sieve parameter

`s=log D/log Z=(1/2)(log N)^(1-beta)`,                  `(7.1)`

which tends to infinity.  Its fundamental-lemma error is therefore
negligible.  Since primes dividing `N` have been deleted and

`product_(p in P_N)(1-1/p)=exp(-V_N+O(sum_(p>Y)p^(-2)))`,

the count of `n<=N` having no prime factor in `P_N` is

`<=N (log N)^(-beta+o(1))`.                             `(7.2)`

The same bound holds for `N-n`, and their union has this order.  For the
square-safe Mobius identity, the extra set on which some `p^2|n` has size

`<=N sum_(p>Y)1/p^2+O(pi(Z))
 =N O(1/(Y log Y))+N^(o(1))`.                           `(7.3)`

Thus the determinant-free choice simultaneously provides a divergent sieve
mass, negligible exceptional endpoints, and the rank saving (3.5).

## 8. Crofton--Schatten interpretation

In a connected trace, an exposed nonzero determinant constraint contributes
at most

`log eta_N(C_1 m)=-(K-1+o(1))log log N`                `(8.1)`

to the logarithmic network weight.  Rank `r` therefore supplies negative
energy

`-(K-1+o(1))r log log N`.                              `(8.2)`

For a general simultaneous rank system, the always-valid bound from
Theorem 5.1 is half as large:

`-((K-1)/2+o(1))r log log N`.                          `(8.3)`

Local Hilbert contractions cannot increase the Crofton--Schatten energy, so
this gain survives routing through the reflected tensor network.  If a
connected pattern has positive rank after model centering and satisfies the
entropy budget (3.6), or the same budget with `(K-1)/2` for a nontriangular
minor, it contributes the fixed power-log saving required by `(RCTS)`.

## 9. Exact remaining gap

The lemma does **not** prove `(ODR)` by itself.  It does not charge a pattern
when the alleged determinant vanishes identically after earlier equations
are imposed.  Such patterns form the low-rank/degenerate class.  To finish
the reflected trace theorem one must prove that every centered degenerate
pattern either

1. is annihilated by the `D_N+K_N` model subtraction;
2. is encoded by a bipartite forest whose total weight satisfies (3.6);
3. contains a balanced Kloosterman connector or a genuine ternary Mobius
   variable already covered by the proved connector estimates; or
4. reduces to a residual binary fixed-total correlation.

The fourth alternative is the only potentially irreducible class.  Showing
that it is absent after connected centering, or proving cancellation for it,
is now the precise combinatorial-arithmetic task separating the proved rank
module from slow Hypothesis S.

## 10. Larger stopped-tree supply

The rank proofs above use only the lower cutoff `Y`, the reciprocal mass
`V_N`, and a size bound for the integer constraints. They therefore remain
valid for the larger supply in `stopped-two-sided-ramare-tree.md`, namely

`Y=(log N)^K`, `Z_*=sqrt(N)/(log N)^A`, `p not divides N`. `(10.1)`

For this supply, Mertens' theorem and the same divisor deletion give

`V_N^*=log log N-log log log N-log(2K)+O(1)`.           `(10.2)`

Hence `alpha_N<=1/(Y V_N^*)`, and both the triangular saving (3.5) and the
simultaneous saving (5.8) hold with the same exponents. The sieve statement
in Section 7 should not be reused at this larger upper cutoff; its correct
replacement is the stopped-failure bound

`O(N log log N/log N)`                                  `(10.3)`

proved by the upper-bound sieve in the stopped-tree note.
