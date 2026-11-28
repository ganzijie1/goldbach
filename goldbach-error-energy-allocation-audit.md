# Goldbach Error Energy and Fixed-Modulus Allocation

## 1. New every-endpoint lower bound

Wren Aquila, *The mean square of the Goldbach error at every large endpoint*
(Hexagon 2611.00850v1, 22 November 2026), proves unconditionally that for
every sufficiently large `X`, separately in the even classes `2,4 mod 6`,

`sum_(X/1000<k<=X)|R(k)-(k-1)S(k)|^2 >>X^2(log X)^2`   `(1.1)`

for the log-weighted ordered Goldbach count. The lower bound survives a
locally fitted singular-series amplitude and additive main term on intervals
of length at least `X exp(-(log X)^(1/3))`.

Primary source:

https://hexagonmath.org/pdf/2611.00850v1

This proves that the natural global scalar error energy cannot be
`o(X^2 log^2 X)`. It does not specify the sign of individual errors and is
not an upper bound.

## 2. Compatibility with slow S

A natural individual error size suggested by (1.1) is

`sqrt(X)log X`.                                        `(2.1)`

After the Li--Liu line normalization `1/X`, this is `log X/sqrt(X)`, which
tends to zero. Thus (1.1) does not refute the projected slow-S norm and does
not refute full slow S.

It also does not refute the selected-target scalar energy threshold derived
in `sparse-target-projection-barrier.md`:

`sum_k|E(kN;X)|^2=o(X^2)`.                             `(STM_j)`

If the natural energy `X^2 log^2 X` is distributed among target residue
classes modulo `N` at density `1/N`, then

`sum_(kN in [cX,X])|E(kN;X)|^2
 <<X^2(log X)^C/N`,                                   `(2.2)`

which is `o(X^2)` uniformly for every `X=N^j` with
`j<=A log log N`. Hence the lower bound identifies the expected optimal
scale and shows that density-level fixed-modulus allocation would suffice.

## 3. Refined scalar target

Define the sparse residue energy statement `(SRE)` by

`sum_(kN in [cX,X])|E(kN;X)|^2
 <<X^2(log X)^C/N^(1-delta_N)`,                        `(SRE)`

where `delta_N->0` slowly enough that
`N^(delta_N)(log X)^C/N->0` throughout the finite window.

The strongest form with `delta_N=0` is the natural `1/N` allocation law.
Unlike a pointwise Goldbach asymptotic, `(SRE)` permits exceptional target
multiples and controls only their collective energy. It is therefore a
strictly more plausible scalar input for the periodized spectral problem.

## 4. What the new paper does not prove

The paper gives a lower bound over all outputs in a fixed small residue class
modulo six. It does not give:

1. an upper bound of the same order;
2. allocation to the single growing-modulus class `0 mod N`;
3. Hardy-valued endpoint weights within each target line;
4. the joint Toeplitz--Hankel `D_N+K_N` centering.

Projecting a trigonometric polynomial onto frequencies divisible by `N` is a
contraction, but has norm one; it supplies no `1/N` factor. Thus (1.1) cannot
be converted into `(SRE)` by Fourier projection alone.

## 5. Relation to `(FFM)`

`(SRE)` would close the optimistic scalar-diagonal surrogate and gives the
correct target-energy budget for a common connector Gram factorization. Full
`(FFM)` remains stronger because it retains endpoint Hardy states and cross
terms between Toeplitz and Hankel cells. The new hierarchy is

`fixed-modulus vector energy => (FFM) => slow S`,

with `(SRE)` as the scalar energy shadow of the first implication.

The lower-bound theorem therefore neither proves nor disproves `(FFM)`. Its
main contribution here is to replace an unrealistic uniformly tiny error by
the correct density-allocation question at the natural `X^2 log^2 X` scale.
