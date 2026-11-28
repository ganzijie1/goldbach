# Original Hypothesis R: Impossibility Certificate

## Scope

This certificate concerns the original full Li--Liu operator `T_N` and the
original Hypothesis R.  It does not concern the projected Goldbach-Hankel
operator `H_N^G`, whose norm bound remains a different open problem.

## The two quantified statements

Li--Liu Hypothesis R is equivalent to

`sqrt(N)||T_N|| <= (log N)^(3/2)sqrt(S(N))`

for every sufficiently large even `N` satisfying the required Dirichlet GRH.
Here the singular-series factor satisfies the standard bound

`S(N) << N/phi(N) << log log N`.

The reconstructed opposite-shift construction states that, for every fixed
`D>0` and every fixed `0<epsilon<1`, every sufficiently large interval
`[X,2X]` contains at least

`X exp(-(log X)^epsilon)`

even integers `N` such that

`GRH(N) => sqrt(N)||T_N|| > (log N)^D`.

The operator in both statements is the same `T_N`, with the same Hardy strip,
boundary norm, continuous-model subtraction, and normalization.  The exact
matrix entry is

`<T_N v_g,v_f> = -B_N(b)/N`.

Its independently checked vector estimates give

`B_N(b) >> H => sqrt(N)||T_N|| >> H^(3/2)/M`,

and the Maier--Buchstab parameter choice makes the right-hand side exceed any
prescribed fixed power of `log N`.

## Explicit contradiction at `D=2`

Fix a constant `C>0` for which `S(N)<=C log log N` for all sufficiently large
`N`.  Hypothesis R would imply

`sqrt(N)||T_N|| <= (log N)^(3/2)sqrt(C log log N)`.

The counterexample theorem with `D=2` supplies arbitrarily large admissible
even `N` for which global Dirichlet GRH implies

`sqrt(N)||T_N|| > (log N)^2`.

But

`(log N)^2 / ((log N)^(3/2)sqrt(C log log N))`

`= sqrt(log N/(C log log N)) -> infinity`.

Consequently the lower bound is eventually strictly larger than the R upper
bound.  The two quantified statements cannot both be true.  Under the user's
assumption of global Dirichlet GRH, the local hypothesis `GRH(N)` needed by the
counterexample holds for every selected modulus, so the GRH assumption does
not provide an escape from the contradiction; it activates it.

## Why OpenAI/Strassen tensor spectra cannot remove the contradiction

Ordinary tensor restriction identifies `cT` with `T` for every nonzero scalar
`c`: multiplication by `c` is an invertible local linear map.  Hence every
ordinary Strassen/OpenAI spectral point satisfies

`F(cT)=F(T)` for `c != 0`.

The target quantity is not scalar invariant:

`||cT||=|c| ||T||`.

Therefore no encoding through the ordinary asymptotic tensor spectrum can
deduce the absolute norm inequality in Hypothesis R.  Replacing arbitrary
local maps by contractions gives a legitimate norm-sensitive spectrum whose
high Schatten prices recover `||T_N||`; applied here, it faithfully detects
the same norm violation.  It cannot change a false inequality into a true
one.

## Projected spectrum is a different theorem

The Li--Liu Goldbach Riesz vector has exact Fourier--Laplace support in
`[N/3,2N/3]`.  Thus its required quadratic form is contained in the exact
compression

`Q_<N U_H^(-1) T_N U_H Q_<N = -H_N^G`.

The opposite-shift counterexample lies outside this compressed channel.  The
projected statement

`||H_N^G|| <= delta_N`

is therefore not refuted by the cross-scale construction, but it is not the
original Hypothesis R.  Proving this projected statement could advance the
Goldbach application; it would not complete a request to prove full R.

## Verdict

The requested proof of the original full Hypothesis R is mathematically
inconsistent with the independently reconstructed lower bound under the same
GRH assumption.  Unless a concrete error is found in that reconstruction,
the original target must be recorded as blocked by contradiction, not as an
open proof obligation and not as completed.  The surviving research target is
the projected Goldbach-visible operator or its exact vector-state estimate.
