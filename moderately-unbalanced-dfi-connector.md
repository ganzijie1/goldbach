# Moderately Unbalanced DFI Operator Connector

## 1. Rectangular centered matrix

Let `2<=A<=B`, `a asymp A`, `b asymp B`, and assume, for a fixed `C`,

`2(A+B)<=n<=C AB`.                                      `(1.1)`

As in the Popoviciu reduction, set

`E_n(a,b)=C_n(a,b)-n/(ab)+1/a+1/b`                     `(1.2)`

on coprime pairs. Let `mathcal E_(n;A,B)` be the rectangular matrix with
these entries. The goal is an `l2(B)->l2(A)` norm estimate with arbitrary
coefficient sequences.

## 2. General DFI input

The Duke--Friedlander--Iwaniec bilinear Kloosterman-fraction theorem gives

`sum_(a asymp A,b asymp B,(a,b)=1)
 alpha_a beta_b e(k n bar(b)/a)
 <<_epsilon ||alpha||_2||beta||_2
 (|k|n+AB)^(3/8)(A+B)^(11/48+epsilon)`.                `(2.1)`

For `B>=A`, (1.1), and `1<=|k|<=H`, this is

`<<||alpha||_2||beta||_2
 |k|^(3/8) A^(3/8)B^(29/48+epsilon)`.                  `(2.2)`

The second Popoviciu sawtooth is handled by interchanging `a` and `b` in the
same DFI theorem. The bound is unchanged because (2.1) is symmetric in the
two range lengths through `AB` and `A+B`.

## 3. Vaaler optimization

Vaaler's degree-`H` approximation and Cauchy--Schwarz give

`|<alpha,mathcal E beta>|
 <<||alpha||_2||beta||_2 [
    (AB)^(1/2)/H
   +A^(3/8)B^(29/48+epsilon)H^(3/8)]`.                 `(3.1)`

The first term is the zero Fourier mode of the positive approximation error.
Balancing the two terms gives

`H_*=A^(1/11)B^(-5/66)`.                               `(3.2)`

When `H_*>=2`, choose an integer `H asymp H_*`. Dividing (3.1) by the
entrywise trivial operator scale `(AB)^(1/2)` proves

`||(AB)^(-1/2)mathcal E_(n;A,B)||
 <<_epsilon A^(-1/11)B^(5/66+epsilon)`.                `(MUD)`

For `A=B=X`, this is `X^(-1/66+epsilon)`, recovering the balanced connector.

## 4. Quantitative aspect range

Fix `delta>0`. If

`A<=B<=A^(6/5-delta)`,                                 `(4.1)`

then `(MUD)` gives

`||(AB)^(-1/2)mathcal E_(n;A,B)||
 <<A^(-5delta/66+epsilon)`.                            `(4.2)`

Thus every fixed amount below the aspect exponent `6/5` gives a genuine
power-saving arbitrary-coefficient connector. At `B=A^(6/5)`, the optimized
Fourier degree is of order one and this argument ceases to save; this is the
exact boundary, not a claim that the matrix has no cancellation there.

## 5. Use with the marked-factor dichotomy

Suppose the large-multiplier split marks `p|a`, so `A>=p>=X_m`. Whenever the
opposite coefficient box satisfies (4.1), (4.2) supplies at least

`X_m^(-5delta/66+epsilon)
 =exp(-c_delta log N/[m(log log N)^2])`.                `(5.1)`

This absorbs all fixed polyloglogarithmic trace entropy. Therefore the marked
branch requiring a non-operator GRH treatment can be narrowed to

`B>A^(6/5-delta)`                                      `(5.2)`

and its symmetric counterpart, together with boxes away from the hyperbolic
scale `AB asymp n`.

The theorem does not rely on the former scalar estimate `(UHK)`, whose full
character/modulus summation remains unaudited.  The underlying smooth
individual twist is now sourced directly from Gao--Zhao's inverse-`L` bound.
Arbitrary trace coefficients cannot be inserted into a character sum
without additional structure; the valid estimate here comes directly from
the coefficient-uniform DFI theorem.
