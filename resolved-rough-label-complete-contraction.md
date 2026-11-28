# Resolved Rough-Label Complete Contraction

## 1. Resolved endpoint states

Fix a finite supply `P`. For a dyadic set `R` of `P`-smooth integers put

`E_R(X)={(r,q):r in R, q outside P prime, rq<=X}`.       `(1.1)`

The map

`iota_R:E_R(X)->{1,...,X}`, iota_R(r,q)=rq`              `(1.2)`

is injective. Indeed, `r` is the full `P`-part of `rq`, and the remaining
factor is the prime `q`. Thus resolving the internal rough prime does not
introduce a multiplicity in physical endpoint space.

For dyadic `R,S` and even target `N`, define the resolved rough reflection

`J_(R,S)e_(s,l)=e_(r,q)` if `rq+sl=N`,                  `(1.3)`

and zero if no such state exists. Injectivity of (1.2), on both sides,
shows that (1.3) is a partial permutation. In particular

`||J_(R,S)||<=1`.                                       `(1.4)`

## 2. Weighted and Hilbert-space-valued form

Let `H_(r,q;s,l):K_(s,l)->K_(r,q)` be arbitrary auxiliary operators with

`sup ||H_(r,q;s,l)||<=1`.                               `(2.1)`

They may carry every label belonging to the rest of a trace network. Put

`(Wf)_(r,q)=a_P^2(log q)(log l)
 H_(r,q;s,l)f_(s,l)`                                   `(2.2)`

when `rq+sl=N`, and zero otherwise. Since every row and every column has at
most one nonzero operator block,

`||W||<=a_P^2 max_(rq+sl=N)(log q)(log l)
       <=a_P^2(log N)^2`.                              `(RLC)`

This is a complete contraction statement: the estimate is unchanged after
tensoring all scalar fibers with an arbitrary Hilbert space. It therefore
does not require a nonconcentration assumption for a rough-prime law.

The endpoint multiplier in (2.2) may also contain Hardy Gram factors,
interval cutoffs, phases, or stopping multipliers, provided their assembled
auxiliary operator has norm at most one.

## 3. Equality tensors cost no norm

For a prime-label Hilbert space with basis `(e_q)`, the equality/copy map

`Delta e_q=e_q tensor e_q`                              `(3.1)`

is an isometry, because the vectors on the right are orthonormal. Its
adjoint merges two equal labels and kills unequal labels. More generally,

`Delta_d e_q=e_q^(tensor d)`                            `(3.2)`

has norm one for every fixed incidence degree `d`.

Consequently a numerical rough prime shared by several trace edges can be
kept as a resolved Hilbert coordinate. Equality of its occurrences is
routed through norm-one copies and merges; it need not be estimated by the
maximum atom of a conditioned probability distribution.

## 4. Local normalized saving

For coefficient boxes `r asymp A`, `s asymp B`, recall

`M_(N;A,B)=sqrt(AB) max(1,N/(AB))
           =max(sqrt(AB),N/sqrt(AB))`.                 `(4.1)`

The arithmetic-geometric mean alternative gives

`M_(N;A,B)>=sqrt(N)`.                                  `(4.2)`

Hence, at the coefficient-network normalization used in `(AFEC)`, the
resolved connector has local normalized norm

`||W||/M_(N;A,B)
 <=a_P^2(log N)^2/sqrt(N)=N^(-1/2+o(1))`.              `(4.3)`

This is stronger than the logarithmic saving required of a **local edge** by
`(AFEC)`. It is also complementary to the clean connector:

1. if the internal prime is summed and not shared, use reflection--Cauchy
   in `clean-prime-weighted-rough-connector.md`;
2. if it is retained or concentrated because another edge uses the same
   numerical label, resolve it and use `(RLC)`.

This statement must not be read as a standalone bound for a closed Hardy
trace. Closing a resolved state cycle takes a trace over its state space;
the local operator norm does not by itself pay that dimension. The missing
bridge is supplied by `resolved-label-hardy-sparsity.md`: if the conditioned
mode is supported on `K` dyadic physical endpoints `x asymp X` and their
reflections satisfy `N-x asymp Y`, then its actual Hardy-operator norm is

`<<a_P^2(log N)^2 K/sqrt(XY)`.                          `(4.4)`

Therefore genuinely concentrated support is harmless, while a main-sized
support must still be treated by the nonconcentrated collision/clean
connector and joint centering alternatives.

The heavy/light split is now uniform for every resolved shared-label cycle.
`resolved-heavy-light-closure.md` combines the sparse Hardy bound with the
light copy contraction and gives `W(XY)^(-1/6)`, or `N^(-1/3+o(1))` on a
central block. Thus no conditional-law dichotomy remains for the pure
full-`P`-part resolved component.

## 5. Exact scope and remaining transfer

The proof uses that `r` is the **full** `P`-part of the endpoint. It applies
directly to every atomic `R_P R_P` edge and to every connected component in
which shared rough labels remain explicit.

It does not automatically apply to a stopped success coefficient `a` which
is only an extracted subproduct of the endpoint's `P`-part. There the same
physical endpoint can have several decompositions `aM`, and the stopped
weights `B_a(M_P),C_a(M_P)` must first be represented by a bounded synthesis
or by the harmonic occupancy law. Nor does `(RLC)` identify a continuous
local-model edge with an atomic prime-label edge: a model edge has no
numerical prime coordinate.

Accordingly a quantitatively sparse concentrated alternative in
`balanced-cycle-polynomial-rank.md` is closed for the pure `R_P R_P`
component. The remaining issue is to turn the qualitative
concentrated/nonconcentrated split into a uniform weighted decomposition,
and to embed `R_P D_P` and `D_P D_P` stopped coefficients into a resolved
endpoint synthesis whose copy maps and model subtraction remain bounded
before absolute values are taken.
