# Balanced-Cycle Polynomial Rank

## 1. Coefficients as formal supply monomials

On the squarefree stopped support, every coefficient `a_i,b_i` is a
squarefree monomial in the abstract determinant-free supply labels

`z_1,...,z_R`.                                          `(1.1)`

Numerical assignment sends each abstract label independently, before
equality conditioning, to a supply prime with harmonic law

`nu(p)=1/(pV)`, `max_p nu(p)<=1/(YV)`.                 `(1.2)`

The cycle determinant is the evaluation of the formal polynomial

`B(z)=product_i a_i-product_i b_i`.                    `(1.3)`

## 2. Weighted Schwartz--Zippel lemma

Let independent variables take values in a finite subset of a field, each
coordinate law having maximum atom at most `rho`.  If a nonzero polynomial
`F` has total degree at most `d`, then

`Pr[F=0]<=d rho`.                                      `(WSZ)`

The usual induction proof of Schwartz--Zippel works verbatim: view `F` as a
polynomial in the last variable, condition the preceding variables, and use
that a nonzero univariate polynomial of degree `j` has at most `j` roots;
the exceptional conditioning for which all coefficients vanish is handled
inductively.  Nonuniformity enters only through the maximum atom `rho`.

For the supply law, every nonformal polynomial identity of degree
`(log log N)^O(1)` therefore costs

`(log N)^(-K+o(1))`.                                   `(2.1)`

Sampling distinct abstract labels without replacement can only remove
diagonal assignments; the same upper bound follows by sequential exposure,
with a harmless polyloglog factor.

## 3. Balance alternative

If `B` in (1.3) is not the zero polynomial, `(WSZ)` pays the balanced-cycle
event.  If `B` is identically zero, unique factorization of formal monomials
gives equality of the multisets of supply-label occurrences on the two
sides:

`product_i a_i identical product_i b_i`.               `(3.1)`

Every nontrivial label in (3.1) occurs on at least two coefficient slots.
This is an equality-pattern/occupancy event already measured by the stopped
harmonic and forest modules.

## 4. Compatibility polynomial

Assume the formal balance (3.1) and let the left null vector be normalized by
`y_1=1`.  Then

`y_i=(-1)^(i-1)
 [product_(j<i)b_j]/[product_(2<=j<=i)a_j]`.            `(4.1)`

Multiply `sum_i y_i` by `D=product_(j=2)^k a_j`.  The compatibility condition
becomes the polynomial identity

`C(z)=D+sum_(i=2)^k (-1)^(i-1)
 [product_(j<i)b_j][product_(j>i)a_j]=0`.              `(4.2)`

Its total degree is at most the total number of coefficient-label
occurrences in the cycle.  If `C` is not the zero polynomial, `(WSZ)` gives
the same power-log cost (2.1).

If `C` is identically zero, its positive and negative monomials must match
as multisets, because distinct Laurent-free monomials are linearly
independent over the integers.  Thus formal compatibility supplies explicit
cross-edge monomial pairings in addition to the global balance pairing.

## 5. Energy of the formal-identity branch

Let `H` be the total number of supply-label occurrences in the cycle and
`S` the number of distinct abstract labels.  Formal balance with `H>0`
implies `H-S>=1`, and typically `H>=2S`.  The stopped occupancy theorem and
the determinant-free repeated-label estimate attach negative energy to this
defect before numerical values are summed.  The compatibility matching in
Section 4 further splits the cycle into paired monomial paths, reducing its
forest-code cost.

If `H=0`, every coefficient is one.  A compatible even cycle is then

`q_i+q_(i+1)=N`,                                       `(5.1)`

so the labels alternate between one reflected pair; it is literal
backtracking with repeated internal labels and receives the rough-prime
collision cost.

Consequently every balanced compatible cycle has one of three payments:

1. weighted polynomial-rank saving from nonformal balance;
2. weighted polynomial-rank saving from nonformal compatibility;
3. formal repeated-label/occupancy energy, with the coefficient-free case
   reduced to alternating collision.

## 6. Formal-identity entropy reduction

Let the balanced cycle have length `k`, and let `E` be the number of its
equations for which at least one of `a_i,b_i` is not one.

If `E>=k/4`, then `H>=E`.  Formal balance makes every used supply label occur
at least twice, so `S<=H/2` and

`H-S>=H/2>=k/8`.                                      `(6.1)`

The stopped harmonic occupancy estimate therefore gives negative energy
`-Omega(K k log log N)` after the supply exponent is chosen. This branch
closes its entropy budget.

If `E<k/4`, delete the `E` nonunit equation edges.  The remaining
`U=k-E` unit edges form at most `E` paths (one cyclic component when `E=0`).
Along every such path,

`q_i+q_(i+1)=N` implies `q_(i+2)=q_i`.                 `(6.2)`

A path of `ell` unit edges has at most two distinct numerical internal
labels among its `ell+1` slots.  Summing over the paths gives rough-prime
occupancy defect at least

`U-E=k-2E>k/2`                                        `(6.3)`

up to an absolute endpoint adjustment when `E=0`; in that case the even
cycle itself has defect `k-2`.

If the alternating rough-prime laws on these paths are nonconcentrated, the
large-prime collision theorem (or the summed small-prime clean connector)
converts (6.3) into negative energy proportional to `k`, and the forest-code
cost is absorbed.

The qualification is essential. The collision theorem does not cover an
arbitrary conditioned law supported on very few primes. A balanced cycle can
leave one affine parameter, and its remaining prime-form conditions may
concentrate that parameter. In that event (6.3) is a combinatorial defect,
not yet a numerical saving.

Thus the formal branch is reduced to the explicit alternative:

1. many nonunit edges, paid by supply-label occupancy via (6.1);
2. many unit edges with a nonconcentrated alternating rough label, paid by
   (6.3) and the collision spectrum;
3. a concentrated alternating rough-prime mode.

The third alternative now has a uniform deterministic treatment for a pure
rough--rough component. Retain the rough prime as a Hilbert coordinate; the
reflected equation is then a weighted partial permutation and repeated
occurrences are routed through norm-one copy tensors. If conditioning leaves
`K` possible endpoints in dyadic reflected ranges `X,Y`,
`resolved-label-hardy-sparsity.md` bounds the actual Hardy operator by

`<<a_P^2(log N)^2
 sqrt(min(1,K/X)min(1,K/Y))`.                           `(6.4)`

The threshold split in `resolved-heavy-light-closure.md` proves the missing
uniformity. Heavy support has `K<=tau^(-1)` and costs
`W/(tau sqrt(XY))`; the light copy contraction costs `W sqrt(tau)`. Taking
`tau=(XY)^(-1/3)` gives `W(XY)^(-1/6)`, hence `N^(-1/3+o(1))` centrally.

No new analytic prime-tuple estimate is required for nonformal examples such
as `t,N-t,N-3t`; their coefficient equalities are polynomial-zero events and
are paid before the one-parameter sum is opened. For stopped success
coefficients, `priority-mobius-collapse.md` provides the missing bounded
synthesis and leaves at most one resolved prime label, which `(RHLC)` closes.
The residual is now the zero-label failure/mixed component and verification
that it retains the joint local model before absolute values are taken.
