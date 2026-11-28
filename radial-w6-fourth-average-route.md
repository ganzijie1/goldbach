# Radial `W_6` Fourth-Average Route

## 1. The nonzero-twist fourth moment is an additive autocorrelation

Keep the rank-one coefficient matrices from
`kloosterman-matrix-khintchine-square-function.md`,

`M_lambda=sum_(t in F_q)e_q(lambda t)B_t`,
`B_t=v_t^T v_t`.                                      `(RWA1)`

Put

`C_d=sum_t B_(t+d)B_t^*`.                             `(RWA2)`

Then

`M_lambda M_lambda^*=sum_d e_q(lambda d)C_d`,         `(RWA3)`

and matrix-valued Parseval gives the exact identity

`1/q sum_lambda Tr((M_lambda M_lambda^*)^2)`
` =sum_d ||C_d||_(S_2)^2`.                            `(RWA4)`

Consequently the nonzero-twist average is

`A_4(I):=1/(q-1)sum_(lambda!=0)||M_lambda||_(S_4)^4`
` =[q sum_d||C_d||_(S_2)^2-||(sum_tB_t)(sum_tB_t)^*||_(S_2)^2]`
`   /(q-1)`.                                          `(RWA5)`

The independent Steinhaus benchmark is

`R_4=Tr(S_L^2)+Tr(S_R^2)-sum_t beta_t^4`,             `(RWA6)`

as in `(MK15a)`.  There is no abstract positivity theorem
`A_4<=R_4` for positive rank-one `B_t`: for scalar coefficients
`B_0=B_1=B_2=1` in `F_17` and all other coefficients zero,

`A_4=121/8`, `R_4=15`, `A_4-R_4=1/8`.                `(RWA7)`

Thus the negative defects observed for Kloosterman matrices must use their
arithmetic trace structure, not positivity, Euclidean placement or a
general matrix Khintchine principle.

## 2. Every far edge is a trace on a radial `W_6` sheaf

For an ordered six-label direction `a=(a_1,...,a_6)`, let

`E_lambda(a)=sum_t e_q(lambda t)prod_i K_q(ta_i)/q^6`.

The exact orthogonality calculation in the Ebadi interface gives

`E_lambda(a)=q^(-5)Sigma_(6,lambda)(a)`.              `(RWA8)`

Changing `t` to `lambda^(-1)t` gives

`E_lambda(a)=E_1(lambda^(-1)a)`.                      `(RWA9)`

Ebadi's trace identity for the pure weight-seven, rank-44 sheaf `W_6` is

`-q Sigma_6(a)=Tr(Frob_a|W_6)+5q+9q^2+5q^3`.         `(RWA10)`

Define the normalized radial trace

`tau_a(x)=q^(-7/2)Tr(Frob_(xa)|W_6)`.                 `(RWA11)`

The top-weight part of an edge is therefore `-q^(-5/2)tau_a(lambda^(-1))`.
Every term in which at least one edge is replaced by a lower-weight term
from `(RWA10)` gains at least `q^(-1/2)` and is already summable over
`H^12` labels at `H<=q^(1/5)`.

## 3. The exact radial correlation needed

On a twelve-label Kneser four-cycle, write its four disjoint triples as
`A,B,C,D`.  The radial directions of the four edges are

`a_1=A union B`, `a_2=B union C`,
`a_3=C union D`, `a_4=D union A`.                     `(RWA12)`

The open top-weight average is controlled by

`1/(q-1)sum_(x!=0)`
` tau_(a_1)(x) conjugate(tau_(a_2)(x))`
` tau_(a_3)(x) conjugate(tau_(a_4)(x))`.              `(RWA13)`

The required one-dimensional theorem is the following.

**Radial ray correlation `(RRC4)`.**  Uniformly on the twelve- and
eleven-label open strata, `(RWA13)` is `O(q^(-1/2))` unless the four radial
sheaves can be partitioned into two geometrically isomorphic
standard/dual pairs, up to rank-one twist.  It is `O(1)` on the paired
locus.  The conductors are bounded independently of `q`.

This is the curve-level Goursat--Kolchin--Ribet statement naturally
suggested by the new ray geometry.  It is stronger than large monodromy of
one geometric generic ray: it is uniform over all finite-field directions
in the interval box and classifies pairwise exceptional specializations.

## 4. Critical values make the paired locus cheap enough

Let `n=6`, `m=2^(n-1)=32`, and put

`A(a)=sum_i a_i`, `B(a)=sum_i a_i^2`.

Ebadi's critical values at infinity are `-L_epsilon(a)^2/lambda`.  From
his first two moment identities,

`sum_epsilon L_epsilon^2=mA`,
`sum_epsilon L_epsilon^4=m(3A^2-2B)`.                `(RWA14)`

Their centered second moment is therefore

`sum_epsilon(L_epsilon^2-A)^2=2m(A^2-B)`.            `(RWA15)`

For arbitrary rank-one Artin--Schreier twists one must also include the
twelve tame dimensions of `W_6`.  The full additive-exponent multiset has
the 32 critical values and twelve additional zeros.  Its translation-
invariant second cumulant is, up to a nonzero scalar,

`Q(a)=25A(a)^2-22B(a)`.                               `(RWA16)`

The full derivation is in `radial-w6-cumulant-divisor-exclusion.md`.  For a
triple `X`, write `s_X=sum_(x in X)x` and
`e_X=sum_(x<x' in X)xx'`.  The adjacent matching
`(a_1,a_2)(a_3,a_4)` imposes

`(s_A-s_C)[3(s_A+s_C)+50s_B]+44(e_A-e_C)=0`,
`-(s_A-s_C)[3(s_A+s_C)+50s_D]-44(e_A-e_C)=0`.        `(RWA17)`

Their sum factors as

`50(s_B-s_D)(s_A-s_C)=0`.                            `(RWA18)`

On the first branch one has `s_A=s_C,e_A=e_C`; on the second one has
`s_B=s_D` and one remaining nonzero quadratic equation.  Directly solving
for the last coordinate shows that each branch contains `O(H^10)` points
of `I^12`.  The other adjacent matching is identical by rotation.

For the opposite matching `(a_1,a_3)(a_2,a_4)`, the two equations are
equivalent to

`(s_A-s_C)[3(s_A+s_C)+25(s_B+s_D)]+44(e_A-e_C)=0`,
`(s_B-s_D)[3(s_B+s_D)+25(s_A+s_C)]+44(e_B-e_D)=0`.   `(RWA19)`

If `s_A!=s_C`, the first equation fixes `s_D` and the second fixes `e_D`;
a triple with prescribed sum and second elementary symmetric function has
at most `2H` realizations in `I^3`.  If `s_A=s_C`, then also `e_A=e_C`,
and the remaining quadratic equation gives an even smaller count.  Thus
the opposite paired locus is also `O(H^10)`.  On the eleven-label stratum,
the same argument needs only codimension one to stay within the target and
the two equations remain sufficient.

## 5. Exponent ledger for an averaged fourth-Schatten theorem

Assume `(RRC4)`.  On the generic twelve-label locus, `(RWA13)` and the four
edge factors give

`H^12 q^(-10)q^(-1/2)`
` =q^(-81/10)` at `H=q^(1/5)`.                        `(RWA20)`

On the paired locus, `(RWA16)--(RWA19)` give

`H^(10+o(1))q^(-10)=q^(-8+o(1))`.                    `(RWA21)`

The eleven-label generic term is `q^(-83/10)` and its exceptional term is
at most `H^10q^(-10)=q^(-8)`.  All strata with at least two opposite-label
identifications and all repeated/overlap edge sectors were already closed
pointwise in the Kneser and distinct-triple reductions.  Mixed lower-weight
terms from `(RWA10)` have the same `q^(-1/2)` reserve.

Therefore

`(RRC4) => A_4(I)<<q^(-8+epsilon)`.                  `(AN4)`

The specialization input is now supplied by
`radial-w6-uniform-ray-irreducibility.md`: middle Fourier transform proves
uniform ray irreducibility on the distinct-coordinate stratum, while the
second and third cumulants exclude a divisorial standard/dual coupling.
Consequently `(RRC4)` holds and `(AN4)` is a proved averaged `(NTS4)`
theorem.

## 6. Why the average still does not prove `(TSF6)`

From `(AN4)` alone,

`max_(lambda!=0)||M_lambda||_op`
` <=((q-1)A_4(I))^(1/4)<<q^(-7/4+epsilon)`.           `(RWA22)`

The target is `q^(-2+epsilon)`, so a fixed fourth average loses exactly
`q^(1/4)`.  The dilation covariance does not remove this loss.  A proof of
the uniform hypothesis still needs either:

1. the growing-replica comparison `(AKC_theta)/(RDSM)`; or
2. a new propagation theorem showing that one large twist forces at least
   `q^(1-o(1))` comparably large twists.

Thus `(RRC4)` is substantial progress but not a proof of `(TSF6)` or
slow Hypothesis S.

## 7. What the November 2026 ray paper proves and does not prove

H. Ebadi,
[*Stationary Phase along Rays and the Determinant of Linearly Constrained
Kloosterman Families*](https://arxiv.org/abs/2611.16254), proves:

- the critical-value polynomial and `(RWA14)`;
- explicit complete-ray cancellation with bounded conductor;
- connected monodromy `SL_(r(n))` on the geometric generic ray, assuming
  the ambient theorem.

Its Theorem 15.6 and Remark 15.9 explicitly say that the generic-ray result
does not assert the same group for every finite-field direction.  It does
not classify when two specialized rays are geometrically isomorphic up to
rank-one twist, nor the joint monodromy of the four directions `(RWA12)`.
Accordingly that paper alone does not prove `(RRC4)`.  The missing uniform
irreducibility is supplied by the independent strictly-generous/middle-
Fourier argument in `radial-w6-uniform-ray-irreducibility.md`; no claim of
uniform full `SL_44` monodromy is needed.

## 8. Verification boundary

`verify_radial_w6_fourth_average.py` checks:

1. `(RWA3)--(RWA6)` for sampled real rank-one matrix families;
2. the exact scalar counterexample `(RWA7)`;
3. the critical-value centered identity `(RWA15)`;
4. the critical-only matching equations that motivated the reduction;
5. the generic/exceptional exponent ledger `(RWA20)--(RWA22)`;
6. finite Kloosterman diagnostics for the sign of `A_4-R_4`.

`verify_radial_w6_cumulant_divisor.py` separately checks the full rank-44
twist-invariant equations `(RWA16)--(RWA19)`.

The finite diagnostics alone do not prove the l-adic input.  Together with
the cited source theorems and the uniform-ray module they certify `(RRC4)`,
`(AN4)` and averaged `(NTS4)`.  They do not prove `(TSF6)`, `(TIF6)` or
slow Hypothesis S.
