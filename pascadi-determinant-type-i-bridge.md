# Pascadi Determinant Estimate and the Type-I Bridge

## 1. The exact published input

Let `X>=2`, let `f,g` be fixed smooth functions supported in `(1,2)`, and
let `alpha_(n1),beta_(n2)` be arbitrary sequences on `n1,n2 asymp X`.
Pascadi's determinant theorem estimates

`S_Delta(X)=sum_(m1 n2-m2 n1=Delta)`
` alpha_(n1) beta_(n2) f(m1/X)g(m2/X)`.

After subtracting its explicit gcd-integral main term, the error is

`<<||alpha||_2||beta||_2 X^o(1)`
` *min(X^(19/20),X^(11/12)+X^(7/8)|Delta|^(1/32)`
`                         +|Delta|^(1/2)).`           `(PDT1)`

In particular it is `O(||alpha||||beta||X^(11/12+o(1)))` uniformly for
`0<|Delta|<<X^(4/3)`, and it is always
`O(||alpha||||beta||X^(19/20+o(1)))` on the nonempty support
`|Delta|<=3X^2`.  This theorem has a fixed determinant.  It does not use an
average over the Goldbach modulus.

## 2. Exact reduction of the odd-twist multiplier

Fix a prime modulus `q` and an odd character `omega mod q`.  Put

`r(n,m)=omega(n)bar(omega(m))`,
`delta_omega(n,m)=1-r(n,m)`.

On the positive determinant congruence

`n m'=m n' mod q`,

character multiplicativity gives `r(n,m)=r(n',m')`.  Therefore

`delta_omega(n,m)bar(delta_omega(n',m'))`
` =|1-r(n,m)|^2=2-r(n,m)-bar(r(n,m)).`               `(PDT2+)`

On the negative determinant congruence

`n m'=-m n' mod q`,

oddness gives `r(n',m')=-r(n,m)`, and hence

`delta_omega(n,m)bar(delta_omega(n',m'))`
` =(1-r(n,m))(1+bar(r(n,m)))`
` =bar(r(n,m))-r(n,m).`                              `(PDT2-)`

Thus, on either congruence, the four-variable twist becomes a linear
combination of at most three products of one-variable character weights on
the pair `(n,m)`.  If `(n,m)` occupy the two smooth slots in `(PDT1)`, these
weights can be absorbed into `f` and `g`.  The odd twist causes no loss of
length and does not require a four-variable coefficient theorem.

For general composite `q`, the same identities hold on unit variables.
Nonunits and imprimitive conductor layers still have to be separated before
applying a primitive spectral estimate.

## 3. What the theorem closes

Consider a central Goldbach block in which all four original variables have
size `X asymp q`, and suppose two legs have fixed smooth weights while the
other two carry arbitrary coefficients of divisor size.  Write

`n m' minus_or_plus m n'=h q`.                       `(PDT3)`

There are `O(q)` possible nonzero values of `h`.  For arbitrary legs of
length `X` and divisor-size coefficients,

`||alpha||_2||beta||_2=X^(1+o(1)).`                 `(PDT4)`

Using the uniform `19/20` branch of `(PDT1)` and summing the errors
absolutely over `h` gives

`q * X^(1+19/20+o(1))=q^(3-1/20+o(1))`             `(PDT5)`

when `X asymp q`.  The range `|h q|<<q^(4/3)` enjoys the stronger `1/12`
saving, but most allowed `h` require the global `1/20` branch.  Therefore
the two-smooth/two-arbitrary, nonzero-determinant part has a genuine power
saving over the `q^(3+o(1))` centered-energy scale.

This closes a real subproblem of `(VTK-E)`.  It does not close four von
Mangoldt legs, because `(PDT1)` permits only two arbitrary coefficient
sequences.

## 4. The Type-I short-factor ledger

Apply a Vaughan or Heath--Brown identity to each of the two would-be smooth
von Mangoldt legs.  A typical Type-I piece has a short divisor `d<=U` and a
long smooth variable.  Applying `(PDT1)` separately for two fixed short
divisors `d,e` retains `(PDT5)`, but an `l1` summation over `(d,e)` costs
`U^2`.  The resulting bound is

`q^(3-1/20+o(1)) U^2`.                              `(PDT6)`

It is power-saving only when

`U<q^(1/40-epsilon).`                               `(PDT7)`

Even a hypothetical orthogonal `l2` assembly costing only `U` reaches only
`U<q^(1/20-epsilon)`.  Standard prime decompositions require much longer
short-factor ranges, so the published fixed-determinant theorem cannot be
summed term by term to prove `(VTK-E)`.

The missing form is a vector-valued determinant estimate in which the
short divisors are retained inside the spectral/Kloosterman form:

`sum_(h,d,e) E_(h,d,e)^circ <<q^(3-delta)`           `(DET-TI)`

for some fixed `delta>0`, with divisor-bounded short coefficients, both
determinant signs, arbitrary even `q`, and the explicit gcd-integral main
terms removed before the norm estimate.  Equivalently, one needs a
trilinear or quadrilinear version of `(PDT1)` whose saving survives the
Heath--Brown coefficient norms rather than their `l1` masses.

There is a partial improvement when all forced determinants `Delta=jq` are
kept together.  Cross-grouping the short factors with the opposite arbitrary
legs and applying the Bettin--Chandee trilinear theorem proves a power saving
for the symmetric double-Type-I range `U<q^(1/15-epsilon)`.  See
`determinant-progression-trilinear-gain.md`.  This does not cover the full
Vaughan/Heath--Brown length polytope, so `(DET-TI)` remains the global target.

## 5. Main-term and zero-determinant requirements

The term `Delta=0` is excluded from Pascadi's theorem and contains the
proportional-vector diagonal.  It belongs to the Wick/local-density model
in `(VTK-E)` and must be evaluated separately.  For `Delta!=0`, the theorem
also subtracts an explicit gcd-integral main term.  To use `(PDT5)` in the
Goldbach energy, the sum of these main terms over `Delta=hq` must be matched
exactly with the principal, imprimitive and singular-series contractions in
`D_chi^circ`.  A small error bound without this matching is not sufficient.

The negative determinant sign is reduced to the same equation by changing
the sign of one variable; the proof is insensitive to replacing a positive
compactly supported smooth function by one on the corresponding negative
interval.  This is a harmless analytic extension, but it should be stated
when the theorem is invoked.

## 6. Consequence for the proof program

Pascadi's 2026 theorem removes the earlier concern that the determinant
step necessarily averages the prescribed modulus.  It proves a fixed-
modulus power saving for the balanced two-smooth/two-arbitrary block and
absorbs the odd-twist multiplier after `(PDT2+/-)`.

The shortest remaining Type-I task is no longer a new scalar Kloosterman
bound.  It is `(DET-TI)`: preserve the two short-factor indices through the
spectral argument, and identify every resulting main term with the exact
centering of `(VTK-E)`.  Until that estimate and the separate Type-III faces
are covered, the Li--Liu slow spectral hypothesis is not proved.

Primary source:

- Alexandru Pascadi, *Sums of Kloosterman fractions and applications*,
  Corollary 1.5 and Theorem 5.3: https://arxiv.org/abs/2611.34917

## 7. Status

Equations `(PDT2+/-)` and the exponent ledger `(PDT5)--(PDT7)` are exact.
The published theorem proves the two-smooth/two-arbitrary subproblem.
`(DET-TI)`, main-term matching for all conductor layers, and the complete
von-Mangoldt polytope remain unproved.
