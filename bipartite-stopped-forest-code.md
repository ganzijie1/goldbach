# Bipartite Forest Code for Stopped Reflection

## 1. Abstract low-rank data

Let `V` be a real vector space with basis `(e_z)_(z in Z)`.  The label set
may be split arbitrarily into left and right labels; the proof treats their
union and therefore applies to the bipartite stopped network.

Suppose a closed word of length `2m` has formal departure vectors

`v(i)=sum_(a<i)t_a e_(z_a)`,                            `(1.1)`

where the nonzero real coefficients `t_a` may depend on all outside labels,
cofactors, orientations, and stopping data, but not on the numerical value
assigned to the current abstract label `z_a`.

On the squarefree stopped support this condition is exact: if `p_z|d`, the
coefficient of that label in `d m` is `(d/p_z)m`, which contains every other
factor but not `p_z`. The nonsquarefree selected support has unweighted
density `o(1)` by (4.7) of `stopped-two-sided-ramare-tree.md`; for Mobius
outer variables it vanishes identically.

For repeated lit occurrences `i,j` of a label `z`, form the pair

`(e_z,v(i)-v(j))`.                                      `(1.2)`

Choose an inclusion-maximal collection of such pairs whose displayed
vectors are jointly independent.  If it contains `q<r` pairs, let `D_0` be
their span.  Then

`dim D_0=2q<2r`.                                        `(1.3)`

Choose a basis of `V/D_0` from images of coordinate vectors.  Call the
corresponding labels regular and the remaining labels omitted.  There are
fewer than `2r` omitted labels.

## 2. Affine-line reduction

Let bars denote images in `V/D_0`.  For every regular label `z`, all its lit
departure vectors lie on one affine line

`L_z=bar(v(i))+R bar(e_z)`.                             `(2.1)`

Indeed, if two lit starts had a difference outside
`D_0+R e_z`, adjoining their pair (1.2) would contradict maximality.  The
regular directions `bar(e_z)` are nonzero and linearly independent by the
choice of quotient basis.

Compress each constant-label run.  Cut the word at omitted runs and at the
boundaries of its `B` prescribed blocks.  Assume every remaining regular run
has nonzero quotient increment.  This is the sole nondegeneracy input:

`sum_(a in run)t_a bar(e_z)!=0`.                        `(2.2)`

It is the stopped-network version of excluding immediate backtracking or a
zero displacement.

There are at most

`s<=(2r+1)B`                                            `(2.3)`

nonempty regular segments and fewer than `2rB` omitted run entries.

## 3. Incidence graph is a forest

Create a bipartite incidence graph with

- one line vertex for each affine line `L_z` used by a regular segment;
- one point vertex for each distinct transition point between consecutive
  regular runs;
- an edge whenever a transition point lies on a line.

**Lemma 3.1.**  This incidence graph is a forest.

**Proof.**  Suppose there were a simple cycle.  Its line vertices correspond
to distinct regular labels.  At a line vertex `L_z`, the two adjacent point
vertices are distinct by (2.2), so their difference is

`c_z bar(e_z)`, `c_z!=0`.                               `(3.1)`

Orient the cycle and sum these differences around it.  The sum telescopes to
zero and gives

`sum_z c_z bar(e_z)=0`.                                 `(3.2)`

This contradicts linear independence of the regular directions. `square`

The argument is unchanged when consecutive line labels lie on opposite
sides of the stopped equation `d m+e ell=N`; left/right type is only an
extra bit attached to a line vertex.

## 4. Universal code

A regular segment gives a walk in the forest.  Under (2.2) it has no
immediate reversal.  A nonbacktracking walk in a forest is the unique simple
path between its ordered endpoints.  Hence the two endpoint line vertices
recover every regular run label in that segment.

The whole equality pattern is encoded by:

1. the run cuts, block cuts, and regular/omitted bits;
2. the equality partition of the fewer than `2rB` omitted run entries;
3. a rooted ordered encoding of the incidence forest, including left/right
   line types;
4. the ordered pair of line endpoints for each of the at most `(2r+1)B`
   regular segments;
5. a representative occurrence for every label confined to a cut position.

**Theorem 4.1 (coefficient-independent bipartite forest code).**  The number
of possible equality patterns is at most

`exp(C[m+rB log(2m)])`,                                 `(4.1)`

for an absolute `C`.  The code universe is independent of all numerical
prime values, the target `N`, the coefficients `t_a`, the stopped products,
and the cofactor/padding choices.

**Proof.**  A rooted ordered forest with `O(m)` vertices has `exp(O(m))`
descriptions.  The cut/type data have the same cost.  The omitted partition
and representative pointers cost at most `(2m)^(O(rB))`.  The segment
endpoint pairs cost at most `(4m)^(2s)` with `s<=(2r+1)B`.  Multiplication of
these bounds proves (4.1).  The decoder uses only incidence and endpoint
data, so none of the numerical coefficients enters the code. `square`

## 5. Probability-weighted paths do not add entropy

For each arithmetic edge, the stopped extraction weights form a probability
distribution, and after aggregation by extracted product satisfy

`sum_d W_N(n,d)=1`.                                     `(5.1)`

For a fixed `2m`-edge trace word, independently sampling all stopped paths
therefore gives a probability space of total mass one.  Equality patterns
are disjoint events in that space, so

`sum_pi Pr[pattern=pi]=1`.                              `(5.2)`

Thus the number (4.1) is needed only after an analytic step enlarges pattern
events or asks for a common coefficient-independent code.  Raw extraction
orders themselves carry no additional `exp(O(m log m))` loss.  Retaining
this probability normalization is strictly better than summing path
descriptions by absolute value.

## 6. Combination with the rank lemma

For a pattern with a simultaneous real-rank-`r_1` minor, the
determinant-free weighted rank theorem supplies

`exp(-((K-1)/2+o(1))r_1 log log N)`.                    `(6.1)`

If the constraints admit triangular exposure, `(K-1)/2` is replaced by
`K-1`.  The code cost in (4.1) is absorbable whenever

`C[m+rB log(2m)]
 <=((K-1)/2-epsilon)r_1 log log N`                      `(6.2)`

or when the `Cm` term is paid by a separate centered-prime/connected-CRT
factor.  This is the exact entropy inequality; no assertion is made when
(6.2) fails.

## 7. Remaining analytic leaf estimate

The theorem proves that mixing left and right labels creates no new
combinatorial obstruction: low-rank regular incidences still have a
coefficient-independent forest code.  It does not estimate the centered
amplitude attached to one decoded forest.

To finish `(RCTS)`, one must now prove that every forest not already paid for
by (6.1) has at least one of the following:

1. an exact `D_N+K_N` centering cancellation at a leaf or first-visit edge;
2. a connected CRT contraction below the period threshold;
3. a balanced DFI or GRH-unbalanced connector after conditioning;
4. enough triangular singleton constraints to satisfy (6.2).

This forest-to-connector statement is the remaining analytic assembly.  The
rank estimate, the stopped support, and the bipartite forest geometry are now
separate proved modules.
