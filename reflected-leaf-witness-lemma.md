# Reflected Leaf Witness Lemma

## 1. One deleted residue set

Let `R` be uniform on `Z/pZ`, let `S subset Z/pZ`, and put `s=|S|`.  For a
residue `x`, define

`X_x(R)=1_(R=x)-1/p`, `F_S(R)=1_(R not in S)`.          `(1.1)`

**Lemma 1.1 (exact deletion average).**

`E[X_x F_S]
 =s/p^2` if `x not in S`,

`E[X_x F_S]=-(p-s)/p^2` if `x in S`.                   `(1.2)`

**Proof.**  Since `E F_S=1-s/p`,

`E[X_xF_S]=(1/p)F_S(x)-(1/p)(1-s/p)`,                  `(1.3)`

which is exactly (1.2). `square`

Thus a singleton centered coordinate is either

1. **noncolliding**, with an extra factor `s/p^2`; or
2. **colliding**, because its distinguished residue belongs to `S`, with a
   potentially larger factor of order `1/p`.

There is no third case.

## 2. Reflected sum and difference modes

Assume `p not divides N`.  The distinguished reflected residues `0` and
`N mod p` are distinct.  With

`U_p=X_0+X_N`, `V_p=X_0-X_N`,                           `(2.1)`

Lemma 1.1 gives the following.

If neither `0` nor `N` belongs to `S`, then

`E[U_pF_S]=2s/p^2`, `E[V_pF_S]=0`.                     `(2.2)`

If exactly one distinguished residue lies in `S`, both mode averages have
absolute value at most

`1/p+2s/p^2`.                                           `(2.3)`

If both lie in `S`, the `U_p` average has absolute value at most
`2/p+2s/p^2`, while the two leading terms cancel exactly in `V_p`. These
formulas include the clean case
`S=emptyset`, where both averages vanish exactly.

## 3. Arithmetic witness

In a trace word, the deleted residues have the form

`S={-a_1,...,-a_s} mod p`                               `(3.1)`

after translating the current site to residue zero.  The reflected
distinguished residues are `0` and `N`.  A colliding case therefore implies

`p|a_j` or `p|(a_j+N)`                                  `(3.2)`

for some `j` (with the sign changed if the opposite translation convention
is used).

If the corresponding integer `Delta_j` is nonzero and
`|Delta_j|<=N^(C m)`, it is precisely a triangular prime-divisor constraint.
For the determinant-free supply, Theorem 3.1 of
`determinant-free-prime-rank-lemma.md` gives relative cost

`(log N)^(-(K-1)+o(1))`                                 `(3.3)`

for each independently exposed witness.  A simultaneous family is handled
by Theorem 5.1 with half this exponent.

If `Delta_j` vanishes identically, the witness is tautological.  Such a term
must be classified as immediate backtracking, a same-site deletion, or a
model/diagonal component; the rank lemma correctly assigns it no saving.

## 4. Summed noncollision saving

Let `P_N` be either determinant-free supply and suppose `s<=H`.  Before
normalization, the harmonic mass of a singleton prime is

`V_N=sum_(p in P_N)1/p`.                                `(4.1)`

The noncolliding deletion contribution has total mass at most

`sum_(p in P_N) H/p^2
 <<H/(Y log Y)`.                                        `(4.2)`

Relative to (4.1), this is

`<<H/(Y log Y V_N)`.                                    `(4.3)`

For `Y=(log N)^K` and
`H<=(log log N)^C`, (4.3) is

`(log N)^(-K+o(1))`.                                   `(4.4)`

This is stronger than the fixed logarithmic saving required by `(RCTS)`.

## 5. Repeated labels

If a would-be leaf prime occurs in a second abstract slot, it is no longer a
singleton.  Under the normalized harmonic law, the probability of a
numerical collision is

`sum_p nu_N(p)^2<=1/(Y V_N)`.                           `(5.1)`

At polyloglog trace order, a union over prior slots still costs

`(log N)^(-K+o(1))`.                                   `(5.2)`

Thus repetition itself supplies a power-log saving unless it was already
encoded as one abstract repeated label.  In the latter case it belongs to
the low-rank equality pattern and is handled by the forest code rather than
being counted as a fresh singleton.

## 6. Leaf trichotomy

For a genuine singleton line leaf whose residue dependence is a product of
avoidance/deletion indicators, the exact alternatives are now:

1. no deletion dependence: exact CRT mean zero;
2. noncolliding deletion dependence: the extra factor (4.4);
3. colliding deletion dependence: a divisibility witness (3.2), hence a
   rank saving unless the witness is tautological.

Together with the collision estimate for repeated numerical labels, this
proves the local analytic estimate for every non-tautological forest leaf.

## 7. Remaining extension

The full stopped `D_N+K_N` trace contains more than products of simple
avoidance indicators: reciprocal stopping normalizations, bin cutoffs, and
continuous Beta-model factors also occur.  To finish the forest assembly,
one must expand or condition these factors so that their dependence on the
leaf residue is either

1. independent of that residue;
2. a bounded union of deletion sets to which Lemma 1.1 applies; or
3. a coefficient handled by a balanced arithmetic connector.

The exact deletion calculation shows that no additional parity phenomenon
occurs at a simple leaf.  The unresolved work is the uniform decomposition
of the full analytic weights into these leaf-admissible forms while keeping
the `D_N+K_N` subtraction inside the trace.
