# Binary Additive Mobius Frontier

## 1. Autocorrelation is not additive convolution

For a finite Mobius polynomial

`M_X(alpha)=sum_(n<=X) mu(n)e(alpha n)`,                 `(1.1)`

fixed-shift Chowla is a Fourier coefficient of

`|M_X(alpha)|^2`,                                       `(1.2)`

whereas the reflected sum

`C_mu(N)=sum_(1<=n<N) mu(n)mu(N-n)`                     `(1.3)`

is a coefficient of

`M_X(alpha)^2`.                                         `(1.4)`

Complex conjugation in `(1.2)` changes a difference constraint into the sum
constraint in `(1.4)`. No reflection or change of variables turns one fixed
Fourier coefficient into the other uniformly in `N`.

Davenport's uniform estimate

`sup_alpha |M_X(alpha)|<<_A X/(log X)^A`                `(1.5)`

does not prove a pointwise saving in `(1.3)`: the direct coefficient bound
from `L2` is

`|C_mu(N)|<=int_0^1 |M_X(alpha)|^2 dalpha
 =sum_(n<=X)mu(n)^2 asymp X`.                           `(1.6)`

Using one supremum and one `L1` norm is worse than `(1.6)`. Thus ordinary
Fourier uniformity is not the missing binary cancellation.

## 2. Current pointwise results

Banks--Shparlinski, arXiv:2506.08787, prove strong ternary Mobius bounds and,
under Dirichlet GRH, a relative `H^(-1/8+o(1))` gain when a third variable
has length `H`. Their Section 7.6 explicitly states that `H=1` remains out
of reach and is a variant of Chowla.

Mangerel, arXiv:2404.12117, proves for all sufficiently large `N`

`|sum_(n<N) lambda(n)lambda(N-n)|<N-1`.                 `(2.1)`

This rules out perfect sign alignment but gives no quantitative
`o(N)` saving. The introduction states that the conjectural

`sum_(n<N)lambda(n)lambda(N-n)=o(N)`                    `(2.2)`

was previously known only under the incompatible assumption of infinitely
many Siegel zeros, and explains that ordinary binary-correlation methods are
unsuited to the large reflected shift.

Cantarini--Gambini--Zaccagnini, arXiv:2603.10241, derive explicit formulas
for Cesaro and general weighted averages of Liouville/Mobius additive
convolutions. Their pointwise inputs require RH together with a zero
simplicity/negative-moment hypothesis, and their conclusions remain averaged
in the target. They do not prove `(2.2)` for every `N`.

Lichtman's arXiv:2611.28392 almost optimizes the logarithmic saving for
ordinary binary Chowla, but only for each fixed shift. Guo 2608.23500 and
Hughes 2609.28526 provide growing-shift logarithmic averages only far below
shift size `X`. None controls `(1.3)` at target `N asymp X`.

## 3. Consequence for the spectral hypothesis

The critical compression

`Q_<N T_N Q_<N=-H_N^G`                                 `(3.1)`

is a weighted von-Mangoldt analogue of `(1.3)`, centered by the singular
series model. Slow S requires

`||H_N^G||=o(S(N))`.                                    `(3.2)`

Testing `(3.2)` against the Li--Liu Goldbach vector already yields an
every-even-`N` weighted binary Goldbach asymptotic. Therefore a proof cannot
be completed by combining fixed-shift Chowla, ternary Mobius estimates, or
averaged convolution formulas without an additional pointwise binary input.

The DFI and multiplicative-large-sieve connectors now control the full
centered Popoviciu matrix with arbitrary coefficients for every aspect ratio
throughout `2(A+B)<=n<<AB`, including the large-divisor/small-cofactor
range. The unresolved binary input is therefore not the unrestricted scalar
`(GMC)` matrix. It is the high-trace extraction problem: cofactor restrictions
and the exact continuous model must be retained until a full connector or a
nonzero rank witness is exposed.

## 4. Exact new theorem that would finish the critical block

Let `F_N` be the cumulative centered Goldbach measure from
`goldbach-hankel-compression.md`. Any one of the following would close the
critical part of slow S:

1. the direct operator estimate `||H_N^G||=o(S(N))`;
2. the stronger two-weight Besov estimate
   `E_N(F_N)=o(S(N)^2)`;
3. a uniform family of smoothed fixed-total estimates at the scale required
   by every adjacent-interval commutator test;
4. a connected-trace extraction theorem showing that each constrained
   reflected divisor pattern contains the uniform Popoviciu connector, a CRT
   contraction, or enough nonzero determinant rank while preserving the
   singular-series centering.

No audited source proves any of these statements, even assuming Dirichlet
GRH alone.
