# Variational BDH to P2H Audit

## 1. The exact one-row comparison

Let `z_1,...,z_C` be a real or complex row residual with total zero, and put

`P_j=sum_(b<=j) z_b`, `1<=j<C`.                       `(1.1)`

Its quadratic variation over interval partitions is

`V_2(z)=max_pi sum_(I in pi)|sum_(j in I)z_j|^2`.      `(1.2)`

For each `j`, the two-interval partition `[1,j]`, `[j+1,C]` gives

`2|P_j|^2<=V_2(z)`.

Consequently

`sum_(j<C)|P_j|^2<=(C-1)V_2(z)/2`.                   `(V-to-H)`

The factor `C` cannot be removed. For `C=2m`, take `z_j=1/C` on the first
half and `z_j=-1/C` on the second half. Then

`V_2(z)=1/2`,

`sum_(j<C)|P_j|^2=m/6+1/(12m)
                       =(C/6+1/(3C))V_2(z)`.         `(1.3)`

Thus interval 2-variation and the path `H^-1` energy are not uniformly
equivalent. Variation controls the largest disjoint interval decomposition;
`H^-1` counts all overlapping low-frequency prefixes.

For the explicit P2H flow, applying `(V-to-H)` row by row gives only

`R sum_i sum_(j<C)|H_(i,j)|^2
 <=R(C-1)/2 sum_i V_2(z_i)`.                          `(1.4)`

The extra factor `C` is exactly the scale that the dimension-free feature
energy was designed not to pay.

## 2. Lewko--Lewko variational BDH

Lewko--Lewko prove a variational Barban--Davenport--Halberstam theorem for
the centered one-prime progression sequence. Their left side is averaged
over moduli `q<=Q` and reduced residue classes `a mod q`, and maximizes an
interval-partition square function. It is stronger than the classical
maximal BDH theorem for that linear sequence.

It does not imply P2H for three independent reasons:

1. **fixed modulus:** the Li--Liu target needs every particular `N`, while
   BDH averages over `q`; an exceptional sequence of moduli is allowed;
2. **binary residual:** the P2H source contains the jointly centered
   `Lambda(r)Lambda(qN-r)` Toeplitz--Hankel residual, not the linear sequence
   `Lambda(r)-1`;
3. **overlapping prefixes:** even a hypothetical rowwise binary variational
   theorem incurs the sharp factor `C` in `(1.4)`.

It can estimate linear marginals that arise after one prime factor has
already been averaged. Those marked/marginal leaves are not the remaining
zero-label branch.

Primary source:

- A. Lewko and M. Lewko, *A Variational Barban--Davenport--Halberstam
  Theorem*, https://arxiv.org/abs/1111.6190

## 3. General-sequence BDH does not bypass the binary input

Harper's general-sequence variance theorems apply to a sequence satisfying
explicit progression, non-concentration, and hereditary-sparsity conditions,
and again study variance averaged over auxiliary moduli. Substituting the
Goldbach residual as the general sequence does not make those hypotheses
automatic. Uniform progression control for that residual in short intervals
already contains binary prime correlations of the type missing here.

The theorem is therefore a useful template for a dispersion proof, but it
does not provide the required arithmetic premise for the fixed `N` source.

Primary source:

- A. J. Harper, *Simple Barban--Davenport--Halberstam type asymptotics for
  general sequences*, https://arxiv.org/abs/2412.19644

## 4. Average Goldbach formulas control a different moment

Nguyen proves asymptotics for the summatory Goldbach representation function
in two arithmetic progressions. Under GRH, the displayed remainder is

`O(X log X log(q_1 X) log(q_2 X))`.                  `(4.1)`

This is a signed first cumulative moment

`sum_(n<=X) G(n;q_1,q_2,a_1,a_2)`,

at an endpoint `X`. P2H instead needs a square sum of every cumulative target
error together with the cumulative split error:

`sum_(Q<R)|sum_(q<=Q)e_q|^2`

and

`sum_q sum_(j<C)|sum_(b<=j)z_(q,b)|^2`.              `(4.2)`

A pointwise summatory formula does not control either square function with
the required normalization. Squaring a uniform endpoint estimate and
summing endpoints loses the number of targets. The paper's omega result also
warns that the zero terms cannot be discarded from the centering; this is
consistent with the exact zero-resolvent formulation in this package.

Primary source:

- T. T. Nguyen, *Average orders of Goldbach Estimates in Arithmetic
  Progressions*, https://arxiv.org/abs/2407.18266

## 5. The theorem that would actually suffice

For each period block, let `z_(q,j)` be the exact jointly centered binary
prime/model cell source, including both Toeplitz and Hankel sheets. Define

`r_q=sum_j z_(q,j)`,

`H_(q,j)=-sum_(b<=j)(z_(q,b)-r_q/C)`.

A fixed-modulus binary negative-Sobolev BDH theorem of the form

`sum_blocks [
 R sum_q sum_(j<C)|H_(q,j)|^2
 +sum_(Q<R)|sum_(q<=Q)r_q|^2 ]=o(S(N)^2)`             `(BNS-BDH)`

with the exact block weights and mass terms of P2H would prove P2H, hence the
surviving slow S statement by the graph bridge. A more economical version
may pair this source energy directly with the actual Hardy feature energy.

`(BNS-BDH)` differs from classical BDH in all four structural coordinates:

| coordinate | classical/variational BDH | required theorem |
|---|---|---|
| modulus | average over `q` | each fixed `N` |
| arithmetic input | one-prime linear error | two-prime fixed-total residual |
| low-frequency norm | endpoint or interval variation | joint graph `H^-1` |
| centering | progression mean | exact Toeplitz--Hankel model and zero terms |

Opening the square in `(BNS-BDH)` produces four von Mangoldt factors and two
coupled target/split constraints. This identifies the natural analytic input
as a weighted fixed-modulus fourth-order zero/character correlation. A
`2/2` Ratios statement controls a row mean; a uniform parity-twisted `4/4`
law with the graph resolvent weights is the closer conjectural interface.

## 6. Verdict

The audited BDH and average-Goldbach papers do not prove P2H. They do produce
two concrete advances:

1. the exact sharp obstruction `(V-to-H)` explains why variational control
   alone loses a full split dimension;
2. `(BNS-BDH)` is a scalar, fixed-modulus theorem whose proof would close the
   new graph route without requiring arbitrary matrix coefficients.

No proof of `(BNS-BDH)`, P2H, or slow S is claimed here.

## 7. Prime variational harmonic analysis

Mirek--Trojan--Zorin-Kranich prove `r`-variation estimates, `r>2`, for the
normalized prime averaging operators

`A_Y f(x)=Y^(-1)sum_(p<=Y)(log p)f(x-p)`

on every `ell^s`, `1<s<infinity`. Taking `f(n)=Lambda(n)1_(n<=X)` does place
the truncated binary Goldbach convolution inside their linear operator
framework. This is a genuine structural match, but not a P2H bound:

1. their theorem controls `r`-variation only for `r>2`; since
   `V_r<=V_2`, an upper bound for `V_r` does not bound the required quadratic
   variation or the sum of all prefix squares;
2. undoing the normalization on a dyadic block `Y asymp X` costs `X`, while
   `||Lambda 1_[1,X]||_2^2 asymp X log X`; the resulting raw squared scale is
   `X^3 log X`, before the P2H block normalization and model cancellation;
3. the theorem bounds the full prime averaging operator, not its difference
   from the exact Goldbach major-arc/zero model;
4. the factor-`C` obstruction `(V-to-H)` remains even if a binary
   2-variation bound were supplied.

The circle-method multiplier approximation in that work is useful machinery
for a future maximal partial-convolution theorem, but its published
logarithmic approximation and `r>2` endpoint do not prove `(BNS-BDH)`.

Primary source:

- M. Mirek, B. Trojan and P. Zorin-Kranich, *Variational estimates for
  averages and truncated singular integrals along the prime numbers*,
  https://arxiv.org/abs/1410.3255
