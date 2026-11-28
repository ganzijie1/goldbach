# Harmonic Domination of the Stopped Prime Paths

## 1. Typical number of available primes

Use the stopped supply

`P_N={p prime:(log N)^K<p<=sqrt(N)/(log N)^A, p not divides N}`,

and write

`V=sum_(p in P_N)1/p
 =log log N-log log log N+O_(K,A)(1)`.                  `(1.1)`

On the squarefree selected support put

`omega_P(n)=#{p in P_N:p|n}`.                           `(1.2)`

The standard Halberstam--Richert mean-value inequality for a nonnegative
multiplicative function gives, for every fixed `0<tau<1`,

`sum_(n<=N) tau^(omega_P(n))
 <<_tau N exp(-(1-tau)V)`.                              `(1.3)`

This is the restricted-prime form of the classical bound
`sum_(n<=x)y^(Omega(n,T))<<x(log T)^(y-1)`.  One source is
R. R. Hall, *Sets of Multiples*, Section 0.3, equations (0.38)--(0.40),
using the Halberstam--Richert inequality and Mertens' theorem.

If `omega_P(n)<=V/2`, then

`tau^(omega_P(n))>=tau^(V/2)`.                          `(1.4)`

Taking `tau=1/2` in (1.3) proves

`#{n<=N:omega_P(n)<=V/2}
 <<N exp(-c_0 V)`,                                      `(1.5)`

where

`c_0=(1-log 2)/2>0`.                                   `(1.6)`

Hence the low-availability set is

`<<N (log N)^(-c_0+o(1))`.                             `(1.7)`

The same estimate holds for `N-n` by reflection.  This is stronger than the
qualitative `o(N)` stopping-failure bound and controls small Ramare
denominators even when stopping succeeds after one large prime.

## 2. Bounded path length

Before the last extraction the selected product is below
`D=(log N)^A`, while every selected prime exceeds `Y=(log N)^K`.  Therefore
every successful path has length

`r<=R_0=floor(A/K)+1`.                                 `(2.1)`

The number `R_0` is fixed independently of `N` and of the trace order.

If the initial endpoint satisfies `omega_P(n)>V/2`, then throughout the
path the number of remaining available primes is at least

`V/2-R_0>=V/3`                                         `(2.2)`

for sufficiently large `N`.  Every transition probability is consequently
at most `3/V`.

## 3. One-endpoint harmonic domination

Let `p_1,...,p_r` be a fixed ordered tuple of distinct supply primes whose
product `d` is a valid successful stopped path.  Since `d<=sqrt(N)`,

`N^(-1)#{n<=N:d|n}<=1/d+1/N<=2/d`.                     `(3.1)`

On the typical set (2.2), the average total weight of this ordered path is
therefore at most

`2(3/V)^r product_(i=1)^r 1/p_i
 =2*3^r product_(i=1)^r nu(p_i)`,                       `(3.2)`

where

`nu(p)=1/(pV)`.                                         `(3.3)`

Thus, up to a constant depending only on `A/K`, the stopped ordered labels
are dominated by independent harmonic labels.  No independence assertion
about divisibility events past the CRT range is used in (3.2).

## 4. Reflected two-endpoint domination

Let left and right successful paths have distinct-prime products `d,e` and
lengths `r,s`.  On their actual support,

`(d,e)=1`, `de<=N`.                                     `(4.1)`

The simultaneous divisibility conditions are

`n=0 mod d`, `n=N mod e`.                               `(4.2)`

CRT gives one residue class modulo `de`, so

`N^(-1)#{1<=n<N:(4.2)}<=1/(de)+1/N<=2/(de)`.           `(4.3)`

Combining (4.3) with the two path-weight bounds gives

`average path-pair weight
 <=2*3^(r+s)
   product_(i=1)^r nu(p_i) product_(j=1)^s nu(q_j)`.    `(4.4)`

This is the exact product-law majorant needed before equality-pattern and
rank analysis.

## 5. Occupancy saving under the harmonic law

Let `X_1,...,X_R` be independent with law `nu`, and put

`alpha=max_p nu(p)<=1/(YV)`.                            `(5.1)`

Fix an equality partition `pi` of the `R` slots.  If its blocks have sizes
`k_1,...,k_b`, then after dropping numerical distinctness between blocks,
its assignment mass is at most

`product_(j=1)^b sum_p nu(p)^(k_j)
 <=alpha^(R-b)`.                                        `(5.2)`

If exactly `S` blocks are singletons and every other block has size at least
two, then

`b<=S+(R-S)/2=(R+S)/2`,                                `(5.3)`

and hence

`mass(pi)<=alpha^((R-S)/2)`.                            `(5.4)`

The number of all partitions of `R=O(m)` slots is at most

`R^R=exp(O(m log(2m)))`.                                `(5.5)`

For trace order `m<=(log log N)^C`, this entropy is negligible compared
with any fixed positive multiple of

`m log(1/alpha)=(K+o(1))m log log N`.                   `(5.6)`

Therefore every pattern in which a fixed positive proportion of the slots
belongs to nonsingleton blocks has a power-log saving at the normalized
bounded-reflection level, even after summing all raw equality partitions.

## 6. The complementary singleton class

If (5.4) does not give the required saving, a positive proportion of the
prime slots are singleton blocks.  For each such block, exact centering
followed by deletion expansion gives the alternatives in
`reflected-leaf-witness-lemma.md`:

1. exact zero for a clean singleton;
2. an extra `1/p`-type saving for a noncolliding deletion;
3. a nonzero divisibility witness, handled by the adaptive/simultaneous rank
   theorem;
4. a tautological witness.

The first three alternatives all meet the bounded-network logarithmic
budget. Hence after harmonic domination and occupancy saving, only
configurations with many tautological singleton witnesses remain in that
model.

## 7. Exact remaining class

A tautological witness means that a deletion residue coincides identically
with the singleton's own lit site or its reflected site; the associated
integer `Delta` is zero before the prime is chosen.  Such events receive no
rank cost and must be matched against

1. immediate backtracking/duplicate-site terms;
2. diagonal and continuous local-density terms in `D_N+K_N`; or
3. a balanced arithmetic connector created after contracting the duplicate
   sites.

Thus the stopped-path probability problem and the equality-pattern entropy
are controlled for bounded Liouville/Mobius reflection. The unresolved
forest assembly in that model has narrowed to the uniform identification
and cancellation of tautological singleton configurations.

## 8. Weighted-operator limitation

The counting estimate (1.7) must not be applied directly to
`Lambda(n)Lambda(N-n)`. Prime endpoints have no medium prime divisor and
therefore lie in the low-availability class, while carrying the principal
Goldbach mass. A small unweighted exceptional set is not small after this
change of measure.

For the Li--Liu operator, the stopped tree must instead be inserted after
the Mobius/divisor expansion of the von Mangoldt weights. The extracted
outer Mobius variables are bounded, but moving their residual factors into
the cofactors introduces divisibility coordinates and retains `log d log e`
weights. A complete transfer must prove that

1. the harmonic domination survives those logarithmic weights and the
   Hardy/Gram contractions;
2. the low-availability outer-divisor class is absorbed by the exact
   `D_N+K_N` model or a separate connector estimate; and
3. tautological singleton configurations match the same model before
   absolute values are taken.

These weighted transfers are not proved here. Consequently the note proves
a parity-network module, not `(RCTS)` or slow Hypothesis S.
