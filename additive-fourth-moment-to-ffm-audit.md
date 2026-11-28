# Additive Fourth Moments versus the Fixed-Modulus FFM Target

## 1. The 2026 fourth-moment theorem

Huixi Li and Zhixin Liu, *Fourth moments of prime exponential sums and
exceptional sets for sums and differences of primes* (arXiv:2610.26756),
prove under `Q_Theta`, hence under Dirichlet GRH, that for a fixed smooth
prime weight

`int_(minor arcs)|S_w(alpha)|^4 dalpha
 <<X^(5/2)(log X)^100`.                                `(1.1)`

Primary source:

https://arxiv.org/abs/2610.26756

By additive Parseval their equation (2) identifies (1.1) with

`sum_r |R_(+,minor)(r;X)|^2`                           `(1.2)`

and with the analogous sum over prime differences. This gives the square-root
exceptional-set bound for scalar Goldbach and difference targets.

## 2. The individual-target loss

For one prescribed target `r`, (1.1)--(1.2) give only

`|R_(+,minor)(r;X)|
 <=X^(5/4)(log X)^50`.                                 `(2.1)`

The Goldbach major term has size `asymp X`. Thus (2.1) is larger than the
main term by `X^(1/4)` and supplies no every-target asymptotic or positivity.

Chebyshev instead shows that the number of targets with a main-sized error
is at most

`O(X^(1/2)(log X)^100)`.                               `(2.2)`

This is a strong almost-all theorem, but an infinite sparse sequence of the
specific even moduli used in the Li--Liu operator remains possible.

## 3. Mismatch with `(FFM)`

The functional fixed-modulus target is

`Tr([R_A(P_N-D_N-K_N)R_A]^2)=o(S(N)^2)`               `(FFM)`

for every sufficiently large even `N`. It fixes the modulus first, retains
all periodized Toeplitz and Hankel cells, and takes a fourth moment of the
Hardy-valued reflected residue process.

Equation (1.2) instead averages scalar Fourier coefficients over additive
targets `r`. It has none of the following uniformities:

1. selection of one prescribed target `N`;
2. a fixed-modulus residue covariance at that `N`;
3. the full family of Hardy cutoff states;
4. joint `D_N+K_N` centering across all period cells.

The two statements are both fourth moments, but in different variables.
Replacing the target average by its largest summand loses exactly the
`X^(1/2)` exceptional-set factor and does not prove `(FFM)`.

## 4. What can be retained

The theorem proves that the pure failure Goldbach kernel has a strong global
additive fourth moment under GRH. It can support average-over-`N` numerical or
exceptional-set versions of the spectral program. To prove slow S, it would
need a fixed-modulus maximal upgrade whose right side is logarithmically
small after Hardy normalization. No such upgrade is stated or proved in the
paper.

Accordingly arXiv:2610.26756 is compatible with, but does not fill, the last
`(FFM)/(PCB-RE)` arithmetic input.
