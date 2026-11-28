# Large Smooth Multiplier: Connector-or-Rank Dichotomy

## 1. Deterministic factor split

Let

`T=N^(1/(log log N)^2)`                                `(1.1)`

be the cutoff proved negligible in
`rough-smooth-coefficient-split.md`. Let `r>T` be squarefree and composed of
the determinant-free supply primes. For every integer `h>=1`, at least one of
the following alternatives holds:

1. `r` has a prime divisor `p>T^(1/h)`;
2. `r` has at least `h+1` distinct prime divisors.

Indeed, if all prime divisors are at most `T^(1/h)` and `omega(r)<=h`, then
`r<=T`, a contradiction. No analytic number theory enters this split.

At trace order `m`, take `h=4m`. The large-prime threshold is

`X_m=T^(1/(4m))
 =exp(log N/[4m(log log N)^2])`.                        `(1.2)`

For every `m<=(log log N)^C` and every fixed `C`,

`log X_m=log N/(log log N)^(C+2+o(1))`,                `(1.3)`

which dominates every fixed power of `log log N`.

## 2. Squareful part is negligible in the harmonic law

Under the probability law

`mu_P(r)=1/(c_P r)`, `r in S(P)`,                       `(2.1)`

the exponents of distinct supply primes are independent geometric random
variables. Hence

`Pr_(mu_P)[some p^2 divides r]
 <=sum_(p in P)Pr[p^2 divides r]
 =sum_(p in P)1/p^2
 <<1/(Y log Y)`.                                       `(2.2)`

At polyloglogarithmic trace order, a union bound over every multiplier is
still `(log N)^(-K+o(1))`. Thus the squarefree restriction in Section 1 costs
more saving than `(RCTS)` requires whenever harmonic path domination is
available.

## 3. Connector branch

In the first alternative, mark one prime `p>=X_m`. If the conditioned trace
box produces a balanced Popoviciu/DFI connector at a scale `X>=p^theta` for
some fixed `theta>0`, then

`||C_(n,X)||
 <=X^(-1/66+o(1))
 <=exp(-theta log N/[264m(log log N)^2])`.              `(3.1)`

The logarithm of the right side dominates the forest-code cost
`O(m+rB log(2m))` for every fixed polyloglogarithmic trace regime. Therefore
one such marked large factor pays all combinatorial entropy.

This section is conditional only at the routing phrase: a large factor does
not by itself imply that the two coefficient ranges are balanced. The
unbalanced large-prime boxes must instead be sent to the GRH connector or the
short-cofactor branch.

## 4. Many-factor rank branch

In the second alternative, each active multiplier supplies at least `4m+1`
distinct determinant-free labels. Across a `2m`-step trace word, expose the
labels by first occurrence.

Every label which meets a nonzero divisibility witness costs

`(log N)^(-(K-1)+o(1))`                                `(4.1)`

under triangular exposure, or half that logarithmic exponent under the
simultaneous-rank theorem. Repeated numerical labels and squareful labels
already have the stronger costs recorded in the rank and leaf modules.

Consequently, if even a fixed positive proportion of the marked labels has
nonzero witness rank, the resulting negative energy is

`-Omega(m log log N)`,                                 `(4.2)`

and can be made to dominate the coefficient-independent forest entropy by
choosing the lower cutoff exponent `K` sufficiently large.

The only residual case is that almost all of these `4m+1` labels are
tautological after the earlier trace equations are imposed. This is now a
strong structural degeneracy: it cannot be described merely as "a large
smooth coefficient." It is the exact low-rank class requiring the
forest-to-connector classification.

## 5. Refined remaining classification

After the subpower low-coefficient estimate, squareful deletion, and this
dichotomy, every rough high-trace pattern lies in one of three explicit
classes:

1. a large marked factor routed to a balanced DFI connector;
2. a large marked factor in an unbalanced/short-cofactor box;
3. at least `4m+1` distinct labels per active multiplier, with almost all
   witnesses tautological.

Classes 1 and every positive-rank portion of class 3 have enough quantitative
saving. The unresolved theorem is confined to class 2 and the tautological
core of class 3. Proving that the latter collapses to the local model or
contains an arithmetic connector would complete the large-multiplier part of
`(RRG)`.
