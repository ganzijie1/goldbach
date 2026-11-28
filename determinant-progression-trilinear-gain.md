# Determinant-Progression Trilinear Gain

## 1. Why fixed determinants lose too much

In the twist energy the determinant is not one arbitrary integer.  It runs
through the prescribed progression

`Delta=j q`, `|j|<<q`,                                `(DPT1)`

because all four original variables have size `q`.  Applying a fixed-
`Delta` theorem and summing its errors absolutely discards this structure.
For two Type-I short factors of common dyadic length `U`, that procedure
only reaches `U<q^(1/39-epsilon)` after the optimal convolution regrouping.

The progression can instead be retained through Poisson summation and put
into the numerator variable of a trilinear Kloosterman-fraction form.

## 2. Cross-grouping the short factors

Write the two would-be smooth von Mangoldt legs as

`x=d l`, `y=e k`, with `d,e asymp U`,                 `(DPT2)`

and consider

`x y'-y x'=j q`.

Cross-grouping gives

`l(d y')-k(e x')=j q`.                               `(DPT3)`

The two arbitrary variables now have length `Uq`; their coefficients are
Dirichlet convolutions such as

`c(r)=sum_(d y'=r, d asymp U) a_d b_(y')`.

For divisor-bounded input coefficients,

`||c||_2<<(Uq)^(1/2)q^o(1)`.                         `(DPT4)`

The dependence of a smooth cutoff `f(dl/q)` on both `d` and `l` is
separated by Mellin inversion on the dyadic rectangle.  The odd-character
factors split in the same way.  Their imaginary powers have modulus one,
so `(DPT4)` is unchanged up to `q^o(1)`.

This regrouping also explains the favorable aspect ratio in the fixed-
determinant theorem.  The four lengths are

`(M1,M2,N1,N2)=(q/U,q/U,Uq,Uq)`,

and Bettin--Chandee's determinant parameter is exactly `R=2`.

## 3. Poisson frequency and the progression variable

Let `g` be the gcd of the two cross-grouped arbitrary variables.  Poisson
summation in one long smooth variable has frequency length

`H asymp U^2/g`                                      `(DPT5)`

and prefactor `g/U^2`.  Its Kloosterman phase is

`e(-(q/g)(r j) bar(v)/u)`.                           `(DPT6)`

The product `a=rj` is supported at length

`A asymp qU^2/g`,                                    `(DPT7)`

and its convolution coefficient has norm

`||nu||_2<<A^(1/2)q^o(1)`                            `(DPT8)`

by the divisor bound.  The two denominator variables have common length

`K asymp Uq/g`.                                      `(DPT9)`

Consequently

`(|theta|A)/(K^2) asymp 1`, `theta=q/g`.             `(DPT10)`

This is the critical large-numerator boundary.  Pascadi's strongest
`K^(-1/12)A^(-1/3)` specialization does not apply there, but the uniform
Bettin--Chandee trilinear theorem remains nontrivial because its dependence
is only `(1+|theta|A/K^2)^(1/2)`.

## 4. Exact exponent ledger

Bettin--Chandee bound the balanced trilinear form by the coefficient norms
times

`(AK^2)^(7/20)(2K)^(1/4)`
` +(AK^2)^(3/8)(2AK)^(1/8)`.                         `(DPT11)`

Multiplying `(DPT11)` by

`(g/U^2) * (K*A^(1/2))`,                             `(DPT12)`

where `K` is the product of the two arbitrary-sequence norms and
`A^(1/2)` is `(DPT8)`, gives

`q^(14/5+o(1)) U^(33/20) g^(-9/5)`
` +q^(23/8+o(1)) U^(15/8) g^(-15/8)`.               `(DPT13)`

The sum over gcd layers converges up to `q^o(1)`.  Relative to the generic
`q^3` centered-energy scale, the two savings are

`delta_1=1/5-(33/20)u`,
`delta_2=1/8-(15/8)u`,                               `(DPT14)`

when `U=q^u`.  Both are positive exactly in the range

`u<min(4/33,1/15)=1/15`.                             `(DPT15)`

Thus the model-centered, nonzero-frequency double-Type-I block has a power
saving for

`U<=q^(1/15-epsilon)`.                               `(DPT-TI)`

## 5. Smooth separation and main terms

The derivation uses only standard separations, but each is necessary:

1. dyadically localize `d,e,j,r`;
2. use Mellin/Fourier separation for the compact smooth kernel depending on
   the normalized determinant `j/q` and on the four normalized variables;
3. absorb the separated one-variable factors into the three arbitrary
   coefficient sequences;
4. remove the zero Poisson frequency before applying the trilinear bound;
5. identify that zero frequency, together with `Delta=0`, with the exact
   gcd-integral/local-density centering in `(VTK-E)`.

On fixed compact supports the transforms have rapidly decaying tails, so
steps 1--3 cost `q^o(1)`.  Step 5 is arithmetic bookkeeping, not an error
estimate; it must still be executed for imprimitive and nonunit layers at
general even modulus.

## 6. What this does and does not prove

`(DPT-TI)` is stronger than applying the fixed-determinant theorem one
shift at a time.  It is also a fixed-modulus result: the average is over the
forced multiples `j q`, not over the modulus `q`.

It closes only the symmetric double-Type-I face with one short convolution
factor on each of two von Mangoldt legs.  A full Vaughan identity also
contains Type-I coefficients whose convolution length can be a product of
two cutoffs, and Type-II terms with both factors long.  A Heath--Brown
identity contains higher-dimensional short-factor products.  Those faces
must be placed into `(DPT-TI)`, the Blomer--Pascadi balanced region, or a
new unequal/shifted-convolution region without leaving an uncovered length
vector.

Accordingly this is progress toward `(DET-TI)` and `(VTK-E)`, not a proof
of either statement and not a proof of the Li--Liu spectral hypothesis.

Primary sources:

- Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1
  and Corollary 1: https://arxiv.org/abs/1502.00769
- Pascadi, *Sums of Kloosterman fractions and applications*, Theorems 1.2
  and 5.3: https://arxiv.org/abs/2611.34917

## 7. Status

The cross-grouping, critical ratio `(DPT10)`, and all exponents in
`(DPT13)--(DPT15)` are exact.  The remaining proof obligation is a finite
cover of every Vaughan/Heath--Brown length face together with exact
zero-frequency and conductor-layer matching.

