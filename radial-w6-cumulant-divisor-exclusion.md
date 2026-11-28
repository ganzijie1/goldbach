# Radial `W_6` Cumulants and Divisor Exclusion

## 1. Use the full rank-44 exponent multiset

For a six-variable direction `a=(a_1,...,a_6)`, choose square roots
`s_i^2=a_i` and let

`L_epsilon(a)=sum_i epsilon_i s_i`, `epsilon_1=1`.    `(CDE1)`

There are `m=32` signed critical values.  The rank of `W_6` is `r=44`.
Theorem A of Ebadi's ray paper says that at radial infinity the nonzero
`L_epsilon^2` give the wild Artin--Schreier exponents, while every vanished
critical value moves one dimension into the tame part.  Thus, uniformly
also on the escape locus, the full additive-exponent multiset is

`E(a)={L_epsilon(a)^2:epsilon} union {0 repeated 12 times}`. `(CDE2)`

The harmless common factor `-1/lambda` is omitted.  A rank-one twist of
slope at most one translates all 44 entries of `(CDE2)` by one scalar; a
twist of larger slope cannot be isomorphic to a tensor product whose breaks
are at most one.  Therefore centered cumulants of the **full** multiset,
not only of the 32 critical values, are necessary invariants under arbitrary
rank-one twisting.

This corrects the bookkeeping subtlety caused by the twelve tame
dimensions.  The simpler critical invariant `J=A^2-B` remains useful when
the twist is known to be tame, but the full cumulants below are the robust
invariants.

## 2. Exact second and third cumulants

Put

`A=sum_i a_i`, `B=sum_i a_i^2`, `C=sum_i a_i^3`.      `(CDE3)`

Rademacher expansion gives

`sum_epsilon L_epsilon^2=mA`,
`sum_epsilon L_epsilon^4=m(3A^2-2B)`,
`sum_epsilon L_epsilon^6=m(15A^3-30AB+16C)`.         `(CDE4)`

For a multiset `z_1,...,z_r`, use the translation-invariant numerators

`K_2=r sum z_i^2-(sum z_i)^2`,
`K_3=r^2 sum z_i^3-3r(sum z_i)(sum z_i^2)+2(sum z_i)^3`. `(CDE5)`

Substituting `r=44,m=32` and `(CDE4)` into `(CDE5)` gives

`K_2(E(a))=128 Q(a)`,
`Q(a)=25A^2-22B`,                                    `(CDE6)`

and

`K_3(E(a))=512 R(a)`,
`R(a)=1151A^3-3102AB+1936C`.                         `(CDE7)`

Both are invariant under every additive translation of `(CDE2)`.
Cumulants add under multiset convolution, exactly as they add for sums of
independent random variables.

The finite exceptional characteristics dividing the displayed constants
are irrelevant to the asymptotic prime-modulus problem; below take `p>47`.

## 3. A four-cycle tensor-product isomorphism has codimension two

Write the four disjoint triples as `A,B,C,D`, and set

`a_1=A union B`, `a_2=B union C`,
`a_3=C union D`, `a_4=D union A`.                     `(CDE8)`

For a triple `X`, write

`s_X=sum_(x in X)x`, `b_X=sum_(x in X)x^2`.          `(CDE9)`

Suppose the two opposite tensor products are geometrically isomorphic up
to rank-one twist:

`F_1 tensor F_3 isomorphic to F_2 tensor F_4 tensor L`. `(CDE10)`

The local exponent multiset of a tensor product is the convolution of the
two exponent multisets.  Translation invariance and additivity of
`K_2,K_3` make the following two equations necessary:

`Q(a_1)+Q(a_3)-Q(a_2)-Q(a_4)=0`,
`R(a_1)+R(a_3)-R(a_2)-R(a_4)=0`.                     `(CDE11)`

Put `u=s_A-s_C`, `v=s_B-s_D`, and
`S=s_A+s_B+s_C+s_D`.  Direct expansion gives

`Q(a_1)+Q(a_3)-Q(a_2)-Q(a_4)=50uv`,                 `(CDE12)`

`R(a_1)+R(a_3)-R(a_2)-R(a_4)`
` =3453uvS-3102[v(b_A-b_C)+u(b_B-b_D)]`.             `(CDE13)`

On the branch `u=0`, the second equation becomes
`v(b_A-b_C)=0`; on `v=0`, it becomes
`u(b_B-b_D)=0`.  Hence the common zero set is contained in the union

`{u=v=0} union {u=0,b_A=b_C} union {v=0,b_B=b_D}`.   `(CDE14)`

Every component in `(CDE14)` has codimension two in the twelve-label base.
Thus a genuine tensor-product isomorphism cannot occupy an irreducible
divisor.

## 4. Ordinary two-pair exceptions also have codimension two

For the adjacent matching `(a_1,a_2)(a_3,a_4)`, equality of the full
second cumulant on each pair gives

`(s_A-s_C)[3(s_A+s_C)+50s_B]+44(e_A-e_C)=0`,
`-(s_A-s_C)[3(s_A+s_C)+50s_D]-44(e_A-e_C)=0`,        `(CDE15)`

where `e_X` is the second elementary symmetric function of the triple.
Their sum factors as

`50(s_A-s_C)(s_B-s_D)=0`.                            `(CDE16)`

On the first branch `(CDE15)` fixes `e_A=e_C`; on the second branch one
remaining nonzero quadratic equation survives.  Both branches have
`O(H^10)` points in an interval box.

For the opposite matching `(a_1,a_3)(a_2,a_4)`, the two equations are
equivalent to

`(s_A-s_C)[3(s_A+s_C)+25(s_B+s_D)]+44(e_A-e_C)=0`,
`(s_B-s_D)[3(s_B+s_D)+25(s_A+s_C)]+44(e_B-e_D)=0`.   `(CDE17)`

After choosing `A,B,s_C,s_D`, each equation prescribes the second
elementary symmetric function of one remaining triple.  A triple with
fixed sum and second elementary symmetric function has `O(H)` ordered
realisations, so `(CDE17)` also has `O(H^10)` solutions.  This recovers the
paired-locus budget with invariants valid under arbitrary rank-one twists.

## 5. Closing `(NPD1)`

A constant subquotient of

`F_1 tensor F_2^vee tensor F_3 tensor F_4^vee`       `(CDE18)`

is a nonzero morphism

`F_2 tensor F_4 -> F_1 tensor F_3`.                  `(CDE19)`

If both opposite tensor products are geometrically irreducible at the
generic point of a candidate divisor, purity makes them semisimple and
Schur's lemma upgrades `(CDE19)` to the isomorphism `(CDE10)`.  Equations
`(CDE12)--(CDE14)` then rule out that divisor.

Define the remaining representation-theoretic gate:

`(ODI1):` on the generic point of every non-pairing divisor, both opposite
ray tensor products are geometrically irreducible.                   `(CDE20)`

Then

`(ODI1) => (NPD1) => (USS2) => (RRC4) => (AN4)`.      `(CDE21)`

The cumulant calculation proves that no additional divisorial
**isomorphism** locus exists.  The formerly residual reducibility mechanism
is closed in `radial-w6-uniform-ray-irreducibility.md`: distinct scaled
Kloosterman factors give a simple source tensor, middle Fourier transform
gives an irreducible specialized `W_6` ray, and the divisor-projection
argument gives irreducibility of each opposite tensor product.  Thus
`(ODI1)`, `(NPD1)`, `(USS2)`, `(RRC4)` and `(AN4)` are proved.

This remains only a fourth-average result.  It does not imply the pointwise
twist norm `(TSF6)`; fixed replica orders `k>=3` still require `(USS_k)` and
`(RSB_k)`.

## 6. Verification boundary

`verify_radial_w6_cumulant_divisor.py` checks:

1. `(CDE4)--(CDE7)` by exact enumeration of all 32 signs and twelve zero
   exponents;
2. translation invariance and convolution additivity of both cumulants;
3. the four-cycle factorizations `(CDE12)--(CDE14)`;
4. the adjacent and opposite pairing identities `(CDE15)--(CDE17)`.

This verifier proves only the displayed algebraic identities.  The l-adic
closure of `(ODI1)` is source-theoretic and is audited in
`radial-w6-uniform-ray-irreducibility.md`.  Neither module proves `(TSF6)`
or slow Hypothesis S.
