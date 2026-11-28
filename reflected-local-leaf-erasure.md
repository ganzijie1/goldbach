# Reflected Local Leaf Erasure

## 1. Exact orthogonal modes

Let `N` be even and let `p` be a prime with `p not divides N`.  For a
uniform residue `R mod p`, put

`A_p=1_(R=0)`, `B_p=1_(R=N mod p)`.                    `(1.1)`

The two events are disjoint.  Define the centered sum and difference modes

`U_p=A_p+B_p-2/p`, `V_p=A_p-B_p`.                      `(1.2)`

Then

`E U_p=E V_p=E(U_p V_p)=0`,                            `(1.3)`

`E U_p^2=2(p-2)/p^2`, `E V_p^2=2/p`.                  `(1.4)`

Thus

`u_p=p U_p/sqrt(2(p-2))`, `v_p=sqrt(p/2)V_p`           `(1.5)`

are an orthonormal basis of the two-dimensional centered local space.  This
is the normalized eigenbasis of the local reflection covariance matrix.

The reflected avoidance factor has an especially simple form.  Since
`A_p B_p=0`,

`(1-A_p)(1-B_p)-(1-2/p)=-U_p`.                         `(1.6)`

Hence the centered local Goldbach sieve factor lies entirely in the sum
mode; the difference mode records orientation but not simultaneous
avoidance.

## 2. Exact leaf erasure in the CRT model

Let `P` be a finite set of primes not dividing `N`.  Under the uniform CRT
law modulo `Q=product_(p in P)p`, the residue coordinates are independent.

**Lemma 2.1 (one-coordinate erasure).**  Fix `p in P`.  If `F` is any
integrable function of the residue coordinates at primes in `P\{p}`, then

`E_CRT[u_p F]=E_CRT[v_p F]=0`.                          `(2.1)`

More generally, every tensor monomial in the local orthonormal modes has
zero expectation if some prime coordinate occurs exactly once.

**Proof.**  Independence factors the expectation, and the single local
factor has mean zero by (1.3). `square`

This is an exact cancellation before absolute values.  It is stronger than
an estimate based on the positive covariance tensor.

## 3. Forest leaves

In the incidence forest of `bipartite-stopped-forest-code.md`, every point
vertex represents a transition between two distinct regular lines and has
degree at least two.  Therefore every nontrivial tree component has a line
leaf; an isolated component is itself a line vertex.

If the residue attached to such a line leaf enters the decoded trace
amplitude through exactly one centered mode and all other factors are
independent of that residue, Lemma 2.1 annihilates the whole forest pattern.
Iterating leaf removal annihilates every such fully multilinear forest.

Call this the **clean-leaf condition**.  Under that condition, low rank is
not an obstruction: it creates the forest leaf needed for exact local
centering.

## 4. Interval-versus-CRT transfer

For an interval `I` of length `L`, write its residue tensor as

`R_(I,P)=U_P+Delta_(I,P)`.                              `(4.1)`

The exact connected bound is

`||Delta_(I,P)||_2<=Q/(2L)`.                            `(4.2)`

Let `G` be any Hilbert contraction of the local residue tensor whose CRT
expectation vanishes by clean-leaf erasure.  Then

`||G(R_(I,P))||<=Q/(2L)`.                               `(4.3)`

The reflected lift `R -> (R,N-R)` is isometric, so (4.3) is uniform in the
Goldbach total `N`.  If `Q<=L^(1-epsilon)`, the clean-leaf pattern has the
power saving `L^(-epsilon)/2` in the actual interval model.

## 5. Large-prime leaf defects

Past the period threshold, three effects can prevent direct use of Lemma
2.1.

1. **Repeated leaf label.**  A line leaf may occur in several stopped runs
   or trace factors, producing a higher local moment rather than one
   centered mode.
2. **Residue-dependent deletion.**  A stopping, padding, or vertex-deletion
   condition may itself depend on the leaf residue, so the remaining factor
   `F` is not independent of that coordinate.
3. **Large joint period.**  Even a clean CRT cancellation cannot be
   transferred by (4.2) once `Q` exceeds the interval length.

The first defect is constrained by the equality pattern.  The second is the
source of positive witness/triangular congruence arguments in the ordinary
centered-prime method.  The third is handled for nondegenerate systems by
the determinant-free weighted rank lemma rather than by total variation.

## 6. Exact residual leaf theorem needed

Combining the proved modules reduces the remaining forest assembly to the
following statement.

For every decoded low-rank stopped forest at trace order
`m<=(log log N)^C`, one must show that at least one line leaf is

1. clean and supported below the CRT period threshold, hence erased by
   (4.3);
2. residue-dependent in a way that exposes a nonzero triangular divisibility
   constraint, hence pays `(log N)^(-(K-1)+o(1))`;
3. part of a balanced or GRH-unbalanced arithmetic connector; or
4. removed exactly by the continuous/diagonal `D_N+K_N` model term.

The local cancellation (1.3)--(2.1), the existence of a line leaf, and the
small-period transfer (4.3) are proved.  What remains is to show that the
three defects in Section 5 always route a forest into alternatives 2--4.
That routing theorem, rather than a new local spectral calculation, is the
current endpoint of the proof.
