# Goldbach BDH Applicability Audit

## 1. The theorem actually required

For a prescribed growing modulus `N`, endpoint scale `X`, target block
`q mod R` and exact Hilbert-valued target/split residual `E_X`, the long-block
input isolated by the Cauchy hybrid is

`sum_(q mod R)||sum_(h=0)^(H-1)E_X((q+h)N)||_H^2`

` <<H X^2(log X)^A/N`.                                `(FBDH)`

The quantifiers are essential:

1. every prescribed modulus `N`, not almost all moduli;
2. the single output class `0 mod N`, not an average over output classes;
3. all cyclic sliding starts in each retained block;
4. raw residuals, so the same estimate controls the long-block anchor;
5. the exact joint `D_N+K_N` target/split model before squaring.

At `H=1`, `(FBDH)` is `(OPT-L2*)`; at the dyadic `H_s` it is raw `(LMV)`.
It is therefore a fixed-modulus, output-progression, variational Goldbach BDH
theorem, not the classical prime BDH theorem.

## 2. Quantifier comparison with nearby literature

### Salmensuu

Salmensuu proves a binary Goldbach theorem with the two prime summands in
prescribed residue classes for almost all moduli up to essentially the square-
root range, almost all choices of the second residue class, and almost all
admissible target integers. This is strong enough for representation
existence on a triple average, but it does not select a predetermined modulus
or bound the square of an exact Goldbach residual.

At `X=N^j`, the requested modulus has size `N=X^(1/j)`, so it lies inside the
square-root range for `j>=2` (at the endpoint when `j=2`). The obstruction is
therefore not merely the modulus exponent: it is the exceptional-modulus
quantifier and the absence of `(FBDH)`'s model-centered `L2` conclusion.

### Halupczok and earlier Goldbach mean values

Halupczok's proved theorems average over moduli `q<=Q` and impose progressions
on one or two prime summands. The target integer is fixed or averaged over an
ordinary interval. The proposed unifying conjecture still averages the
modulus and asks for a Bombieri--Vinogradov-type maximum over a summand
residue; its cited BDH variant replaces that maximum by a sum over residues.
These are different axes from the output restriction `n=0 mod N` in
`(FBDH)`.

The short-interval scale also diverges in the remote blocks. The physical
target window furnished by the Cauchy hybrid is essentially

`Delta=N^2 polylog(N)^(-1)=X^(2/j)polylog(N)^(-1)`     `(2.1)`

on `X=N^j`. Thus its exponent relative to `X` is `2/j`; from `j=4` onward it
is below `3/5`, before accounting for the exact progression and split-vector
requirements.

### Bhowmik--Halupczok--Matsumoto--Suzuki

Their fixed-`q` explicit formulas concern cumulative averages of Goldbach
representations whose *summands* occupy specified residue classes. The main
terms include Dirichlet-zero contributions, and the conclusion is a first
moment in the represented integer. It is structurally useful for identifying
the common zero wave, but it neither supplies the output-progression square
energy nor the exact Li--Liu model matching.

### General and variational BDH theorems

General-sequence BDH and variational BDH estimates average over moduli and
residue classes. The variational endpoint control is relevant to the split
lift, but averaging cannot be discarded when `N` is fixed in advance. Applied
to a Goldbach coefficient sequence, such a theorem can at most show that
most pairs `(q,a)` are good unless an additional de-averaging theorem rules
out concentration at `(N,0)`.

## 3. Two exact non-transfer principles

Let `A(q,a)>=0` denote any progression energy. A BDH estimate

`sum_(q<=Q)sum_(a mod q)A(q,a)<=B`                    `(3.1)`

implies only `A(N,0)<=B`. It does not imply the natural per-class bound
`A(N,0)<<B/Q^2`: the entire mass may be supported at `(N,0)`. Positivity and
variational endpoint control do not change this logical fact.

Likewise, an almost-all representation theorem does not bound a centered
`L2` residual. A residual supported on `J` exceptional targets with amplitude
`M` has energy `JM^2`, even when `J/R->0`. The theorem needed here must control
the weighted energy, not only the cardinality of failures.

These examples do not refute the arithmetic statement `(FBDH)`; they show
that its proof must use more than the quantifiers of the existing averaged
theorems.

## 4. The closest viable dispersion target

The literature suggests the following precise new theorem rather than a
direct import:

`(PFBDH)`: for every prescribed `N`, prove `(FBDH)` uniformly for
`H>=N omega_N^2/polylog(X)` after exact major-model subtraction, first for
scalar target rows and then for the joint target/split Hilbert vector.

An acceptable proof may average over the sliding start `q` and over dyadic
endpoint blocks; it may not average away the specified modulus `N`. Its
minor-arc step must retain signed cancellation before the output progression
is selected, exactly as `(FP-PC)` or `(RA-EA)` requires.

For `R>=16`, `(PFBDH)` absorbs both `(HLSA)` and long-block anchors. The finite
`R<16` blocks remain a separate fixed-target/small-shift package. This is the
sharp current interface between known Goldbach mean-value technology and the
surviving slow spectral hypothesis.

## 5. Verification

`verify_goldbach_bdh_applicability.py` checks the prescribed-modulus spike,
first-moment/energy separation, sparse-exception energy growth, and the
remote-block exponent `Delta=X^(2/j)` used in the range comparison. These are
logical applicability checks, not numerical evidence for or against
`(PFBDH)`.

## 6. Primary sources audited

- J. Salmensuu, [The Goldbach conjecture with summands in arithmetic
  progressions](https://arxiv.org/abs/2106.00778).
- K. Halupczok, [Goldbach's problem with primes in arithmetic progressions
  and in short intervals](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.839.pdf).
- G. Bhowmik, K. Halupczok, K. Matsumoto and Y. Suzuki,
  [Goldbach Representations in Arithmetic Progressions and zeros of
  Dirichlet L-functions](https://arxiv.org/abs/1704.06103).
- A. J. Harper, [Simple Barban--Davenport--Halberstam type asymptotics for
  general sequences](https://arxiv.org/abs/2412.19644).
- A. Lewko and M. Lewko, [A Variational Barban--Davenport--Halberstam
  Theorem](https://arxiv.org/abs/1111.6190).
