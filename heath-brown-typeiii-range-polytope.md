# Heath--Brown Type-III Range Polytope on the Critical Face

## 1. Exponent simplex

After the exact `K=2` Heath--Brown decomposition, write a dyadic factorization

`a asymp q^alpha`, `b asymp q^beta`, `d asymp q^gamma`,

`alpha+beta+gamma=rho`, `alpha,beta,gamma>=0`.         `(HT1)`

The source identity also gives `alpha,beta<=rho/2+o(1)`, but the range
calculation below does not need that extra restriction.

Suppose a localization-preserving completion has reduced a block to the
Fouvry--Kowalski--Michel--Sawin trilinear form

`sum_(j,m,n) A_j B_m C_n K(j^u m^v n^w)`,            `(HT2)`

with normalized `Kl_3` as the gallant trace function.  Their Theorem 1.4 is
nontrivial, with fixed positive margins, when

`J>=q^epsilon`, `M N>=q^(1/2+epsilon)`.              `(HT3)`

Ignoring arbitrarily small endpoint margins, a permutation of `(a,b,d)`
fits `(HT3)` exactly when

`min(alpha,beta,gamma)>0`

and at least one exponent satisfies

`0<alpha_i<rho-1/2`.                                 `(HT4)`

The other two exponents then have sum `rho-alpha_i>1/2`.

## 2. Exact uncovered central triangle

For

`1/2<rho<3/4`,                                      `(HT5)`

the positive interior not covered by `(HT4)` is

`alpha>=rho-1/2`, `beta>=rho-1/2`,

`gamma>=rho-1/2`, `alpha+beta+gamma=rho`.            `(HT6)`

This is a nonempty central triangle because

`3(rho-1/2)<=rho  <=>  rho<=3/4`.                    `(HT7)`

At the critical lower endpoint `rho=3/5`, its vertices are permutations of

`(1/10,1/10,2/5)`,                                  `(HT8)`

and the balanced point `(1/5,1/5,1/5)` lies strictly inside.  Thus the
trilinear theorem helps precisely on the unbalanced side regions; it does
not cover the balanced Heath--Brown core at the critical exponent.

For `rho>3/4`, the central triangle is empty.  With fixed theorem margins,
the corresponding uniform threshold is slightly above `3/4`; the endpoint
itself is not gained for free.

## 3. Comparison with Type II

The same paper's Type-II consequence becomes nontrivial once the product of
its two interval lengths exceeds `q^(3/4+epsilon)`.  Grouping the three
Heath--Brown factors into two coefficient axes therefore requires

`rho>3/4+epsilon`.                                   `(HT9)`

So Type II and Type III meet at the same `rho=3/4` geometric threshold for
the balanced three-factor simplex.  Type III is nevertheless useful below
that threshold because it covers the side regions `(HT4)`.

## 4. Two qualifications

This polytope is a **conditional range audit**, not an application theorem.

First, the current exact `Kl_3` formula arises after full additive
completion, while Mobius Fourier coefficients have full support.  One still
needs a localization-preserving partial completion or a coefficient-
sensitive full-frequency theorem before `(HT2)` is available on the
original dyadic lengths.  The direct partial completion of `(m,n,l)` has
now been evaluated and collapses to a single product incidence, which
reconstructs `mu`; it does not supply `(HT2)`.  Thus a prior shift or
amplification `(SHIFT-HBK)` is necessary.

Second, zero or `q^o(1)` factor lengths lie on Type-I boundary faces and do
not satisfy the fixed positive margins in `(HT3)`.  They need the scalar
Mobius--trace estimate, GRH progression tail, or a separate Type-I
argument; they are not included in the central triangle `(HT6)`.

## 5. Refined remaining target

The new estimate needed below `rho=3/4` is no longer an unspecified
"non-abelian bound".  It is enough to combine:

1. a localization-preserving realization of the `Kl_3` kernel;
2. FKMS Type III on the side regions `(HT4)`;
3. a new balanced-core estimate on `(HT6)` for `3/5<=rho<3/4`;
4. separate Type-I control of the boundary faces;
5. conductor descent and the signed Ratios assembly.

Call item 3 `(HBK-CORE)`.  At `rho=3/5`, it concerns three genuine factor
axes all of length at least `q^(1/10+o(1))`, with total product `q^(3/5)`.
This is the sharp range mismatch left by the currently audited gallant-sheaf
theorems.

## 6. Verification

`verify_heath_brown_typeiii_polytope.py` enumerates rational exponent grids,
checks the equivalence between `(HT4)` and the complement of `(HT6)`,
checks the `3/4` nonemptiness threshold, and verifies the critical vertices
and balanced counterexample.
