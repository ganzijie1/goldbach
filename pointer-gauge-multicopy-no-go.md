# Pointer-Gauge No-Go for Multicopy Tensor Lifts

## 1. The general pointer lift

Let `H_0` have an orthonormal basis `(e_x)_(x in X)`, and let `w_x` be
arbitrary tensors on any further collection of Hilbert legs.  For complex
coefficients `c_x`, define

`T(c,w)=sum_(x in X)c_x e_x tensor w_x`.               `(1.1)`

The tensors `w_x` need not be orthogonal, normalized, copied labels, or even
of the same tensor rank decomposition.  The first leg alone is a complete
orthogonal pointer to the coefficient index.

For every nonzero `c_x`, write `c_x=|c_x|exp(i theta_x)` and define the
diagonal unitary

`U_c e_x=exp(-i theta_x)e_x`.

Then exactly

`(U_c tensor I)T(c,w)=T(|c|,w)`.                       `(PG)`

Zeros cause no problem: choose an arbitrary phase on those pointer basis
vectors.  Hence every invariant under local unitaries is blind to all
coefficient phases and, for real coefficients, to every sign.

## 2. Consequences for the two tensor spectra

For the ordinary Strassen preorder, arbitrary invertible local maps are
allowed.  If the support of `c` is fixed, the invertible diagonal map

`D_c e_x=c_x^(-1)e_x`

takes `T(c,w)` to `T(1,w)`, and its inverse recovers `T(c,w)`.  Therefore

`F(T(c,w))=F(T(1,w))`                                 `(2.1)`

for every ordinary spectral point `F`.  Magnitudes and phases are both
lost; only the support and the tensors `w_x` remain.

For the contractive Hilbert preorder, `D_c` need not be a contraction, so
magnitudes can remain visible.  But `(PG)` is unitary, so every contractive
spectral point and every Hilbert tensor norm still obeys

`Phi(T(c,w))=Phi(T(|c|,w))`.                           `(2.2)`

This includes projective and injective tensor norms, all flattening Schatten
norms, Crofton--Schatten prices, and every local-unitary replica invariant.

OpenAI's Euclidean placement does not alter `(PG)`: it changes the sites of
the tensor legs, while `U_c` is a permitted local map at the pointer site.
The mean-width price of shared labels may change with the placement, but the
two coefficient arrays in `(PG)` have exactly the same price at every fixed
placement.

## 3. The complete multicopy hierarchy is also phase-blind

Let `Pi_(j,k)` be the symmetric projector on the `k` copies of party `j` and

`F_k(T)=(tensor_j Pi_(j,k))T^(tensor k)`.

For every unitary `U`, the symmetric subspace is invariant under
`U^(tensor k)`, so

`Pi_k U^(tensor k)=U^(tensor k)Pi_k`.                  `(3.1)`

Applying this on the pointer party and using `(PG)` gives

`||F_k(T(c,w))||_2=||F_k(T(|c|,w))||_2`               `(3.2)`

for every copy order `k`.  Thus the positive multicopy container `(MC4)`
cannot recover the sign cancellation while an orthogonal coefficient
pointer survives.  Permutation averaging creates collisions of multisets,
but it does not break the diagonal pointer gauge.

The same statement holds for each connected replica contraction separately,
because such contractions are local-unitary invariants.  Higher-order phase
holonomies arise only after the coefficient pointer has been contracted into
a network containing a genuine cycle.

## 4. Application to the fixed-reflection lift

Every lift of the form

`T_N=sum_x r_N(x)e_x tensor e_(N-x) tensor w_(N,x)`    `(4.1)`

has an orthogonal pointer in its first leg.  Here `r_N(x)` may already be
the arithmetic term minus the singular-series/model coefficient, and
`w_(N,x)` may contain Hardy features, residue labels, smooth-factor states,
target labels or any combination of them.

By `(PG)`, every sign of the centered residual can be removed locally before
any spectral price or multicopy norm is evaluated.  Therefore a small bound
for `(4.1)` must come from the magnitudes `|r_N(x)|`, not from cancellation
between positive and negative residual cells.  That is an `l1`, `l2` or
positive-moment problem and is much stronger than slow S.

The reflection map does not help.  Since `x -> N-x` is injective, the second
leg is another pointer up to a permutation.  Adding more deterministic
injective labels only adds gauge freedom.

## 5. Why downstream compression does not reverse the conclusion

A local map `A` may contract the pointer and create the desired cancellation:

`(A tensor I)T(c,w)`.

Monotonicity gives only

`Phi((A tensor I)T(c,w))<=Phi(T(c,w))`.                `(5.1)`

The right side is phase-blind and generally large.  There is no reverse
bound unless `A` has a controlled right inverse, and the inverse norm then
pays exactly for the lost cancellation.  In the two-term example

`c=(1,-1)`, `w_1=w_2=w`,

contraction of the pointer against `(1,1)/sqrt(2)` gives zero, while the
same contraction after phase removal gives `sqrt(2)w`.  The source norms are
equal.  No monotone source invariant can certify the zero output.

This is distinct from saying that high-order tensors never help.  It says
that the tensor must be formed **after** the cancellation-producing
compression, or without an orthogonal coefficient pointer.  In either case
the resulting tensor must be estimated directly; monotonicity cannot import
smallness from the pointer lift.

## 6. Interaction with the OpenAI lens estimate

The lens lemma in `descent.tex` expands a difference into cells containing
`X-f tensor I_X` and gains a pre-existing local spectral gap `D` at every
erroneous cell.  It routes and amortizes that gap; it does not prove it.

If `X-f tensor I_X` retains an orthogonal pointer to its signed coefficient,
the pointer gauge removes the sign before the local price is evaluated.  A
positive `D` must therefore be proved only after the pointer is eliminated
and the arithmetic/model terms collide in the same output coordinates.
For the Goldbach block, proving that local gap is the missing fixed-target
arithmetic estimate.

## 7. The surviving high-order route

A viable tensor lift must satisfy all three conditions:

1. arithmetic and model contributions collide before any orthogonal branch
   or endpoint pointer is attached;
2. the remaining incidence hypergraph contains cycles whose phases are not
   removable by local diagonal gauges;
3. its positive multicopy norm contracts to the Goldbach--Hankel operator
   with norm-one local maps.

These are exactly the post-centered `(HIN)/(RRP)` constructions already left
open.  The first possible phase data live on connected trace cycles, not on
the raw fixed-reflection matching.  OpenAI Euclidean geometry can price and
route those cycles once an arithmetic gap is known, but pointer-preserving
multicopy lifts cannot create the gap.

## 8. Verification

`verify_pointer_gauge_multicopy.py` checks `(PG)`, equality of singular,
projective/injective matrix norms, ordinary diagonal equivalence, invariance
of complete homogeneous multicopy bounds, explicit separate-party
two-copy symmetrization for three-party tensors, and the cancellation-after-
compression counterexample.
