# Heath--Brown/Kloosterman Length Polytope

## 1. The exact equal-length window

For a Kloosterman modulus `c`, Blomer--Pascadi's equal-length theorem is
nontrivial throughout

`c^(13/28)<L<c^(7/12)`.                               `(HBK1)`

At `L=c^(1/2)` it saves `c^(-1/32)` over the elementary bound.  The endpoints
come from different terms of their theorem, so one cannot enlarge `(HBK1)`
by retaining only the critical-range term.

## 2. A rigorous grouping lemma

Write the dyadic lengths in one Heath--Brown block as `N^(alpha_i)`, with

`alpha_i>=0`, `sum_i alpha_i=1`.                      `(HBK2)`

If every atomic exponent obeys

`alpha_i<=5/42`,                                     `(HBK3)`

then some subproduct lies in the equal-length window.  Indeed, add factors
until the partial exponent first reaches `13/28`.  The overshoot is at most
`5/42`, and

`13/28+5/42=7/12`.                                   `(HBK4)`

Thus every fully short block can be grouped into a variable covered by
`(HBK1)`, up to harmless endpoint margins.

## 3. The Type-III subset-sum obstruction

The grouping assertion is false for unrestricted Heath--Brown blocks.  The
three-factor pattern

`(alpha_1,alpha_2,alpha_3)=(1/3,1/3,1/3)`            `(HBK5)`

has subset sums only `0,1/3,2/3,1`, none in `(HBK1)`.  The grid pattern
`(25,25,25,9)/84` gives another counterexample: its nontrivial subset sums
nearest the window are `34/84` and `50/84`.

These are genuine Type-III blocks.  They show that the `c^(-1/32)` balanced
bilinear estimate alone does not cover the von Mangoldt decomposition.

## 4. What the full Blomer--Pascadi argument does cover

Their application to twisted `GL(2)` second moments combines:

1. the unequal-length Kloosterman bounds of Theorems 5.5 and 5.7;
2. a shifted-convolution estimate;
3. a trivial/short-variable estimate;
4. an exceptional-spectrum large sieve.

They solve the resulting exponent optimization under `MN<=q^(2+epsilon)`
and obtain a uniform `q^(-1/90+epsilon)` saving.  This demonstrates that
unbalanced blocks can be covered by a portfolio of estimates, rather than by
forcing every block into `(HBK1)`.

It does not solve `(VTK-E)` directly.  The transformed variables in their
moment have Hecke/divisor coefficients and a two-polynomial functional-
equation constraint.  Our four-von-Mangoldt determinant energy has a
different Heath--Brown polytope, twist multiplier, zero-determinant model and
conductor-divisor sum.  Its exponent map must be derived before their linear
program can be reused.

## 5. The remaining finite optimization problem

For each Heath--Brown dyadic type, one must record:

- the exponent vector `(alpha_i)`;
- the two lengths `(M,N)` after delta/Voronoi transformation;
- all normalization and Cauchy losses;
- which of the equal, unequal, shifted-convolution and Type-I bounds applies;
- the resulting exponent relative to the `N^3` centered-energy scale.

The desired certificate is a finite cover of that polytope by regions with
strictly negative excess exponent.  A single uncovered face, such as a
Type-III face on which every available estimate is critical, prevents a
proof of `(VTK-E)`.

This is now the shortest honest use of the new Kloosterman technology: not
an informal appeal to Kuznetsov, but an explicit finite linear optimization
after the arithmetic main terms have been removed.

Primary source:

- Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic
  characters*: https://arxiv.org/abs/2607.24311

## 6. Status

The equal-length window, grouping lemma and Type-III counterexamples are
proved.  The complete transformed Heath--Brown exponent map has not yet been
derived, so the required polytope cover and `(VTK-E)` remain open.

