# Kneser Four-Cycle Intersection Strata

## 1. Two opposite-pair invariants classify every cycle

Let `(S_1,S_2,S_3,S_4)` be an ordered closed four-walk in `KG(H,3)`, so

`S_i intersect S_(i+1)=empty`                          `(KFC1)`

with cyclic indices.  Put

`a=|S_1 intersect S_3|`, `b=|S_2 intersect S_4|`.     `(KFC2)`

Every label in `S_1 union S_3` is disjoint from every label in
`S_2 union S_4`, because all four cross pairs are adjacent in the cycle.
Therefore

`(S_1 union S_3) intersect (S_2 union S_4)=empty`,    `(KFC3)`

and `(a,b) in {0,1,2,3}^2` completely records the intersection matrix.
The cycle uses exactly

`12-a-b` distinct interval labels.                    `(KFC4)`

## 2. Exact stratum count

The number of ordered cycles in stratum `(a,b)` is

`N_(a,b)(H)=binom(H,3) binom(3,a) binom(H-3,3-a)`
` *binom(H-6+a,3) binom(3,b) binom(H-9+a,3-b)`,       `(KFC5)`

with the convention that an impossible binomial coefficient is zero.
The factors choose `S_1`, then `S_3` with overlap `a`, then `S_2` outside
their union, and finally `S_4` with overlap `b` with `S_2` while remaining
outside `S_1 union S_3`.

In particular,

`N_(a,b)(H)=O(H^(12-a-b))`.                           `(KFC6)`

Cyclic rotation by one place exchanges `a` and `b`.  Under the conjugated
Schatten orientation it conjugates each summand.  Each fixed stratum is
already real because, after fixing one opposite pair, the other-pair
incidence matrix is real symmetric.  Hence the weighted contributions of
`(a,b)` and `(b,a)` are equal, not merely equinumerous.

## 3. Thirteen of the sixteen strata are automatic

Every signed disjoint-edge entry is `O(q^(-5/2))`.  The absolute
contribution of stratum `(a,b)` to the fourth trace is therefore

`O(H^(12-a-b)q^(-10))`.                               `(KFC7)`

At `H=q^(1/5)`, this is

`O(q^(-38/5-(a+b)/5))`.                               `(KFC8)`

The target is `q^(-8+epsilon)`.  Hence every stratum with

`a+b>=2`                                              `(KFC9)`

is already bounded termwise.  The only open strata are

`(a,b)=(0,0),(1,0),(0,1)`.                            `(KFC10)`

By rotation there are only two distinct arithmetic sums:

1. `C_00`, the fully separated cycle with twelve distinct labels;
2. `C_10`, the cycle with exactly one shared label in one opposite pair.

The termwise sizes are `q^(-38/5)` and `q^(-39/5)`.  Thus `C_00` needs a
collective `q^(-2/5)` saving, while `C_10` needs only `q^(-1/5)`.

## 4. Refined sufficient theorem

The disjoint-edge theorem `(DTE4)` follows if

`|C_00|<<q^(-8+epsilon)`,

`|C_10|<<q^(-8+epsilon)`.                              `(KFC11)`

All other cycle strata are absorbed by `(KFC7)--(KFC9)`.  This replaces
one undifferentiated `12`-label problem by two clean open-locus estimates
with known required savings.

In derived-geometric language, `(a,b)` is the excess-intersection type of
the two opposite pairs.  The thirteen closed strata are boundary terms
whose codimension already pays for their weight.  Six operations and
derived fiber products can now be restricted to the generic `12`-label
open stratum and its first codimension-one boundary.  The remaining issue
is still analytic: summing the Frobenius traces with interval weights.

## 5. Finite open-stratum diagnostics

The first interval size at which the fully disjoint twelve-label stratum
can occur is `H=12`.  Direct construction gives:

| `q` | `H` | `q^8 C_00` | `q^8 C_10=q^8 C_01` |
|---:|---:|---:|---:|
| 1009 | 12 | -1.972852 | 2.916903 |
| 5003 | 12 | 0.020618 | -0.231207 |

Individual strata need not be positive, but both samples are at the
predicted `q^(-8)` scale rather than their termwise scales.  The command
`python diagnose_kneser_open_strata.py --q 1009 --h 12` reproduces the
calculation.  These values are evidence only.

## 6. Verification and status

`verify_kneser_four_cycle_strata.py` exhausts small Kneser graphs, verifies
`(KFC3)--(KFC5)`, checks the rotation symmetry and the sum over all strata
against `Tr(A_KG^4)`, and verifies every exponent in `(KFC7)--(KFC10)`.
It also tests random complex-symmetric Kneser weights and verifies directly
that the conjugated stratum sum equals `Tr((EE^*)^2)`, is nonnegative in
total, and has real symmetric `(a,b)` contributions.

It does not prove `(KFC11)`, `(DTE4)` or the surviving Li--Liu hypothesis.
