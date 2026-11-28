# Kneser--Johnson Row-Correlation Reduction

## 1. Replace the signed open cycles by a positive row statistic

Let `E=E_far` be the complex-symmetric signed far-edge matrix from
`(DTE4)`, indexed by three-subsets of an `H`-element interval.  Thus

`E(A,B)=0` unless `A intersect B=empty`,

`|E(A,B)|<<q^(-5/2)`.                                `(KJ1)`

For an ordered pair `(A,C)` with `|A intersect C|=a`, `a in {0,1}`, put

`R_(A,C)=[H]\(A union C)`, `n_a=H-6+a`,

`g_(A,C)(B)=E(A,B)bar(E(C,B))`,
`B in binom(R_(A,C),3)`.                              `(KJ2)`

The open Kneser stratum with opposite intersections `(a,0)` is exactly

`C_(a,0)=sum_(A,C:|A intersect C|=a)`
`             <g_(A,C),A_(n_a)g_(A,C)>`,             `(KJ3)`

where `A_n` is the adjacency matrix of `KG(n,3)`.  This is the correct
Hermitian quadratic form: its expansion is

`E(A,B)bar(E(C,B))E(C,D)bar(E(A,D))`.                 `(KJ4)`

## 2. The exact Johnson spectrum removes the signed harmonics

The four eigenvalues of `A_n`, on Johnson harmonic degrees `j=0,1,2,3`,
are

`lambda_0=binom(n-3,3)`,
`lambda_1=-binom(n-4,2)`,
`lambda_2=n-5`,
`lambda_3=-1`.                                       `(KJ5)`

Let `P_j` be the corresponding orthogonal projectors and
`N_n=binom(n,3)`.  Since `P_0=N_n^(-1)11^*`, `(KJ5)` gives the one-sided
bound

`<g,A_ng> <= |sum_B g(B)|^2+(n-5)||g||_2^2`.         `(KJ6)`

The negative `j=1,3` sectors help and require no estimate.  This is why an
upper bound for the nonnegative full Schatten trace does not require
absolute values on each signed Kneser stratum.

The second term in `(KJ6)` is automatic.  There are `O(H^(6-a))` ordered
pairs `(A,C)`, at most `O(H^3)` common far neighbors, and `(KJ1)` gives

`sum_(A,C)(n_a-5)||g_(A,C)||_2^2`
` <<H^(10-a)q^(-10)<<q^(-8)`                         `(KJ7)`

for `H<=q^(1/5)`.  Thus only the constant Johnson mode remains.

## 3. Smallest positive short-box targets

Define

`mathcal R_a=sum_(A,C:|A intersect C|=a)`
` |sum_(B disjoint A union C) E(A,B)bar(E(C,B))|^2`, `(KJ8)`

for `a=0,1`.  The rotation identity gives `C_(0,1)=C_(1,0)`.  All strata
with `a+b>=2` are already termwise target-size, so `(KJ6)--(KJ7)` imply

`Tr((EE^*)^2) <= mathcal R_0+2mathcal R_1+O(q^(-8+epsilon))`. `(KJ9)`

Consequently the positive row-correlation large sieve

`mathcal R_0+mathcal R_1<<q^(-8+epsilon)`             `(KJ-RLS)`

implies `(DTE4)`, hence `(TSF6)` and `(TIF6)`.

The pointwise bound alone gives

`mathcal R_a<<H^(12-a)q^(-10)`.                      `(KJ10)`

Thus `(KJ-RLS)` asks for an aggregate saving `H^2` when `a=0` and `H`
when `a=1`.  It is a positive mean-square theorem for correlations of two
rows, rather than an arbitrary-sign theorem for four unrelated pullbacks.

## 4. Exact `W_6` form

For disjoint triples, `(DE9)` gives

`E(A,B)=6q^(-5)Sigma_6(A,B)`.                        `(KJ11)`

Hence each inner row correlation in `(KJ8)` is

`36q^(-10) sum_(B disjoint A union C)`
`       Sigma_6(A,B)bar(Sigma_6(C,B))`.              `(KJ12)`

The remaining arithmetic theorem is therefore a three-label short-box
large sieve for a **pair** of `W_6` pullbacks, averaged in the two outer
triples.  Product monodromy on the joint `(A,C,B)` family removes generic
constant top-weight summands, but complete-sum cancellation still does not
imply `(KJ-RLS)` at side length `q^(1/5)`.

The October 2026 FKMS bilinear theorem is one-dimensional and monomial; it
does not state `(KJ-RLS)`.  Pierce--Xu requires side length above
`q^(3/8)` already for a three-dimensional generic form.  Chu's
`q^(1/(k-1)+kappa)` theorem applies to Dirichlet characters of degree-`k`
polynomials and, at `k=6`, requires at least 2800 effective nonsingular
variables; the present pair-sheaf has only nine outer variables and is not
of that type.

## 5. Fixed-kernel cleanup

`squarefree-cubic-fixed-kernel-reduction.md` removes two apparent sources
of complexity at the target scale.  First, replacing the moving common-
neighbor set `binom(I\(A union C),3)` by the fixed space `binom(I,3)` costs
only `O(H^(10-a)q^(-10))`.  Second, Newton's identity gives

`6e_3=p_1^3-3p_1p_2+2p_3`,

and the repeated-label columns represented by `3p_1p_2-2p_3` have fourth
energy `O(H^10q^(-10))`.  Both are at most `O(q^(-8))` when
`H<=q^(1/5)`.

Consequently `(KJ-RLS)` is target-scale equivalent to the same masked row
energy with the fixed ordered kernel `(U_IU_I^*)^(circle 3)`.  The Johnson
reduction is still useful because it exposes positivity and the exact open
strata, but it does not evade the Schur-cube arithmetic core.

## 6. Verification and status

`verify_kneser_johnson_row_correlation.py` checks the exact Kneser
eigenvalues and multiplicities, the one-sided projector inequality, the
Hermitian cycle orientation, and every exponent in `(KJ7)--(KJ10)`.

This reduction does not prove `(KJ-RLS)`, `(DTE4)` or the surviving
Li--Liu hypothesis.  It replaces the earlier four-pullback short-box target
by a strictly more structured positive row-correlation target.
