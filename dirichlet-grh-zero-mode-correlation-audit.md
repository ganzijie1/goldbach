# Dirichlet GRH, the zero mode, and zero-correlation orientation

## 1. Why the terminal mode is decisive

Let

`S_N(alpha)=sum_(n<=N) Lambda(n)e(n alpha)`.

For `0<=m<N`, finite Fourier orthogonality gives the exact identity

`sum_(x+y=N) Lambda(x)Lambda(y)e(-mx/N)`

`=int_0^1 S_N(alpha-m/N)S_N(alpha)e(-N alpha)dalpha`,

up to the harmless wrap terms if the finite support is embedded in a cyclic
group no larger than the support. Taking a group larger than `2N` removes
those terms exactly.

The case `m=0` is the von-Mangoldt-weighted binary Goldbach representation
function. Therefore the terminal/zero component of `(LC4)` is not an easy
member of a low-dimensional family: it already contains the fixed-target
binary Goldbach error after the singular-series/Beta model is subtracted.
Any proof of `(LC4)` must in particular control this coefficient for every
admissible `N`.

Reflection parity still helps with the remaining path modes. On the full
symmetric path, odd sine modes vanish and the surviving cumulative mode is
`sin(2pi mn/N)`. After integration by parts its test on the split measure is
`cos(2pi mn/N)-1`, hence belongs to the even character frame. This reduces the number of tests to
`K=polylog(N)`, but it does not remove `m=0`.

## 2. What Dirichlet GRH gives, and what it does not

Assume the stated Dirichlet GRH: every nontrivial zero of every primitive
Dirichlet `L`-function has real part `1/2`.

This is strong enough to make the major-arc Goldbach model uniformly positive
and to sharpen exceptional-set estimates. Pintz--Althofer,
*The Goldbach exceptional set: an exponent 7/12 and conditional refinement*
(arXiv:2610.15559), prove under the zero boundary `Re rho<=theta` that

`E(X) << X^(g(theta)+epsilon)`,

where `g(theta)=theta(5-4theta)/(2(2-theta))`. At `theta=1/2`, this gives

`E(X) << X^(1/2+epsilon)`.

This is a major conditional saving, but it is not `E(X)=0`. The proof is
explicit about the remaining mechanism: the major-arc coefficient is of size
`X`, while Bessel's inequality converts a global minor-arc `L^2` estimate into
a bound for the number of exceptional Fourier coefficients. An `L^2` bound
can allow a sparse set of large coefficients, so it cannot certify every
fixed target.

The older exact average formulas show the same boundary. Languasco--Zaccagnini,
*The number of Goldbach representations of an integer* (arXiv:1011.3198),
prove under RH

`sum_(n<=N) R(n)=N^2/2-2 sum_rho N^(rho+1)/(rho(rho+1))`

`+O(N log^3 N)`.

This controls an average over target integers. Differencing such a formula at
one integer loses the saving: an `O(N log^3 N)` cumulative error can change by
that full amount between adjacent targets. Hence neither the zero locations
nor the average explicit formula prove the fixed coefficient required here.

## 3. The orientation mismatch and its reflection correction

Goldston--Suriajaya, *On an Average Goldbach Representation Formula of Fujii*
(arXiv:2110.14250), connect average Goldbach errors and prime short-interval
variance to Montgomery's pair-correlation form

`F(x,T)=sum_(gamma,gamma') x^(i(gamma-gamma'))w(gamma-gamma')`.

This is a difference statistic. It naturally appears when an explicit-formula
remainder is multiplied by its complex conjugate, as in `|S|^2` or a variance.

The fixed Goldbach coefficient above contains

`S_N(alpha-m/N) S_N(alpha)`,

not `S_N(alpha-m/N) conjugate(S_N(alpha))`. After inserting explicit formulas,
the genuinely quadratic zero term is oriented by sums of ordinates,
schematically

`exp(i(gamma+gamma') log N)`,

rather than by `gamma-gamma'`. The functional equation supplies many reflected
pairs `gamma'=-gamma`; those are the sum-oriented diagonal and must be matched
against the singular-series/Beta model. The remaining off-diagonal term is a
signed second-chaos sum.

There is an important correction. Complex conjugation sends a zero ordinate
`eta` of `L(s,psi)` to `-eta` for `L(s,conjugate(psi))`. Hence a sum phase can
be rewritten exactly as a difference phase after reflecting the second zero
family. For a self-dual zeta family and a weight depending only on the sum,
this removes the orientation mismatch completely.

For the present Dirichlet problem the reflection changes `psi` to
`conjugate(psi)` and transforms every individual-height, Gauss and arc weight.
Standard GUE/Montgomery pair correlation therefore still does not directly
bound the needed coefficient, but orientation alone is not the obstruction.
The exact reflected formulation and the comparison with the two-sided
cross-character statistic of Kandhil--Languasco--Moree are recorded in
`reflected-dirichlet-zero-pair-route.md`.

## 4. Exact analytic target left by this audit

Let `V_N` denote the exact major-arc/model function used for the projected
Goldbach kernel, including the local singular series. Define

`C_m(N)=int_0^1 [S_N(alpha-m/N)S_N(alpha)`

`-V_N(alpha-m/N)V_N(alpha)]e(-N alpha)dalpha`.

The low-mode part of the spectral problem asks for the correctly normalized
energy of `C_0(N),...,C_K(N)`, with `K=polylog(N)`, to be `o(delta_N^2)`.
This is the circle-method form of `(LC4)`; it preserves the square phase and
does not replace it by an absolute value.

A zero-based proof would need all of the following:

1. a uniform explicit formula for additive frequencies at every rational
   denominator entering the major/minor-arc partition;
2. exact subtraction of the reflected `gamma'=-gamma` and pole terms;
3. a phase-sensitive bound for the remaining sum-oriented two-zero chaos,
   uniformly for the fixed target `N` and `m<=polylog(N)`;
4. summability over the Dirichlet character family and the arc denominators.

Dirichlet GRH supplies the real parts in item 1. It does not supply items 2--4.
Montgomery pair correlation helps with a conjugated, averaged difference
problem. Reflection repairs the bare orientation, but no audited theorem
controls the transformed character/Gauss/arc weights required in item 3.

## 5. Consequence for the tensor route

The rank-polylogarithmic character lift and OpenAI Euclidean placement remain
useful after a bound for the vector `(C_m)` is known. Neither changes the
analytic orientation of `S^2`. Ordinary spectral prices also discard global
amplitude, and positive Schatten/mean-width bounds replace the square phase by
absolute energy. Those operations cannot manufacture the sum-oriented zero
cancellation.

The most concrete new research target is therefore a **model-centered,
weighted reflected Dirichlet zero-correlation estimate** for the finite family
`m<=polylog(N)`. It is stronger than GRH and than the currently available
scalar pair-correlation bounds, but narrower than a full pointwise
Hardy--Littlewood theorem because it only asks for the modes surviving
`(PLHF)`.

## Sources checked

- Pintz--Althofer, arXiv:2610.15559, especially Theorem 3 and the Bessel
  exceptional-set step.
- Languasco--Zaccagnini, arXiv:1011.3198, Theorem 1 and the circle-method
  `L^2` remainder estimate.
- Goldston--Suriajaya, arXiv:2110.14250, the Fujii formula and Theorem 5 on
  Montgomery pair correlation and short-interval variance.

These sources support the reductions and limitations above; none is cited as
a proof of `(LC4)`.
