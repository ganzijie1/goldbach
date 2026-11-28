# Function-field geometric second-chaos blueprint

## 1. Two rigorous function-field mechanisms

There are two nearby function-field theories which realize different halves
of the desired number-field argument.

### 1.1 Every-target additive Goldbach by geometric Chebotarev

Bender--Pollack count decompositions of every monic
`F in F_q[t]`, `deg F=n`, into two monic irreducibles. Their Theorem 1.1 is

`R(F;q)=q^(n-1)/(n(n-1))
 +O(n!(n-1)!q^(n-3/2))
 +O(n 2^(binom(n+2,2))q^(n-2))`.                   `(FFG)`

The proof constructs two splitting fields with generic symmetric-group
monodromy, proves their compositum has product Galois group, and applies an
explicit degree-one Chebotarev theorem. This is a genuine every-target square
root mechanism; it does not average `F`.

But its useful range requires, in particular,

`q/[n^3 2^(binom(n+2,2))] -> infinity`.             `(FF-range)`

It therefore proves the large-field/fixed-degree regime, not the fixed-field,
degree-to-infinity regime analogous to the integer problem. The factorial and
geometric-complexity constants are exactly where uniformity is lost.

Primary source: A. Bender and P. Pollack, *On quantitative analogues of the
Goldbach and twin prime conjectures over F_q[t]*,
https://arxiv.org/abs/0912.1702.

### 1.2 Character-family variance by Frobenius equidistribution

Sawin proves equidistribution of Frobenius conjugacy classes for families of
Witt-vector Dirichlet twists. Hochfilzer and Kuperberg--Lalin use this type of
input to turn arithmetic variances into compact-group integrals. For the
`k`-fold von Mangoldt Dirichlet convolution, Kuperberg--Lalin obtain

`Var(S_(Lambda_k,n,Q)^U)
 ~q^n/|Q| int_(U(deg Q-1))
 |sum_(j_1+...+j_k=n)prod_a Tr(U^(j_a))|^2 dU`.     `(FFU)`

For `k=2` and `n<=N`, Diaconis--Shahshahani gives exactly

`int_(U(N))|sum_(a+b=n)Tr(U^a)Tr(U^b)|^2 dU
 =(n^3-n)/3`.                                        `(FF2)`

This is a rigorous arithmetic-to-second-chaos transfer in the large-`q`
limit. It shows that the trace-product structure is not merely a heuristic.

Primary sources:

- W. Sawin, *The equidistribution of L-functions of twists by Witt vector
  Dirichlet characters over function fields*,
  https://arxiv.org/abs/1805.04330;
- V. Kuperberg and M. Lalin, *Sums of divisor functions and von Mangoldt
  convolutions in F_q[T] leading to symplectic distributions*,
  https://arxiv.org/abs/2107.01437;
- L. Hochfilzer, *Variance of sums in short intervals and L-functions in
  F_q[t]*, https://arxiv.org/abs/2102.06415.

## 2. The two non-transferable differences

`(FFU)` does not prove the required Goldbach theorem.

1. Its `Lambda_k` is the multiplicative Dirichlet convolution, encoded by
   factorizations whose degrees add. Goldbach uses the additive reflection
   `m+(N-m)=N`. Equality of the displayed trace algebra does not identify the
   underlying arithmetic incidence relation.
2. The variance averages residue classes/characters and then lets `q` grow.
   Slow S needs every fixed integer modulus `N`, a moving target window and a
   singular Green test down to frequency `1/R`.

Likewise `(FFG)` does not give a trace covariance or operator estimate. It
controls one scalar representation count, and its error constants rule out
the fixed-field limit.

## 3. A precise geometric blueprint

The two methods suggest a three-part replacement for the missing
`(C4RC)/(PCB-RE)`:

1. construct a parameter space for the two reflected prime factors whose
   geometric monodromy is a product group after the complete local
   `D_N+K_N` model is removed;
2. prove an equidistribution theorem for its parity-projected Frobenius/zero
   class functions strong enough for degree-four trace polynomials and
   singular Green approximants;
3. keep the conductor/degree complexity subpower uniformly in every fixed
   `N`, so that the square-root family gain survives through
   `R=O(N^(j-1))`, `j=O(log log N)`.

The number-field analogue of item 1 is the shared-label/CRT classification
already developed in this package. Item 2 is the fixed-modulus connected
four-zero law `(C4RC)`. Item 3 is the missing quantitative uniformity; the
function-field error in `(FF-range)` demonstrates that it cannot be omitted.

## 4. Verdict

Function fields validate the architecture "monodromy/equidistribution plus
second-chaos matrix integral" and even prove an every-target additive
Goldbach asymptotic in a large-field range. They do not prove the integer
spectral hypothesis. Their concrete contribution is a sharper research
target: replace generic Ratios language by a uniform geometric
equidistribution theorem for the exact parity-twisted connected covariance,
with complexity estimates that remain useful as the target dimension grows.
