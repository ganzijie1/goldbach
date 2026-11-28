# Finite-abelian addition tensor and the high-order encoding test

## 1. The natural three-party encoding

Let `G` be a finite abelian group of order `q`. Its addition tensor is

`A_G=sum_(x,y in G) e_x tensor e_y tensor e_(x+y)`.     `(AT1)`

This is the obvious high-order object for a fixed-total problem: contracting
the third leg against `e_N` selects the slice `x+y=N`. Weighting the first
two legs by a sequence `u` gives

`A_G(u)=(D_u tensor D_u tensor I)A_G`.                 `(AT2)`

For prime weights, the pointed contraction of `(AT2)` against the normalized
all-ones vectors on the first two legs and `e_N` on the third is

`q^(-1) sum_x u_x u_(N-x)`.                            `(AT3)`

Thus the Goldbach coefficient is exactly a coherent pointed contraction of
the weighted addition tensor.

## 2. Local Fourier equivalence to a copy tensor

Let `F` be the normalized character Fourier transform. Apply `F` to the first
two legs and the conjugate transform to the third. Character orthogonality
gives

`(F tensor F tensor conjugate(F))A_G
 =sqrt(q) sum_(chi in dual(G)) e_chi^(tensor 3)
 =sqrt(q) Delta_3(q)`.                                 `(AT4)`

This is a local-unitary equivalence. Therefore

`||A_G||_sigma=sqrt(q)`, `||A_G||_*=q^(3/2)`.          `(AT5)`

Every ordinary quantum/support spectral point sees only the support size
`q`. Every connected replica character gives the corresponding absolute
copy moment. The bare addition constraint has no hidden higher-order phase or
entanglement beyond a GHZ/copy tensor.

## 3. Where the arithmetic difficulty moves

Equation `(AT4)` does not diagonalize the weighted tensor `(AT2)` because the
diagonal multiplier `D_u` becomes convolution in Fourier coordinates. It
shows precisely that all nontrivial structure comes from the local weight
operators and from subtracting the continuous/singular-series model:

`centered tensor = A_G(u)-A_G(model)`.                 `(AT6)`

The positive semiring laws do not linearize the subtraction in `(AT6)`.
Triangle inequalities discard the desired cancellation and return the large
individual prices. Replica characters can retain the interference, but their
positive multicopy container `(MC4)` then asks for the same centered
high-order additive correlations.

## 4. Orthogonal target labels do not help

Another lift labels each summand separately,

`L=sum_x c_x v_x tensor w_(N-x) tensor e_x`.           `(AT7)`

Contracting the last leg against the normalized all-ones vector recovers the
coherent sum only after multiplying by `sqrt(q)`. For fixed first two test
vectors, optimization over the label leg gives an `l2` norm of the summands,
not their signed sum. The recovery factor and Cauchy--Schwarz exactly restore
the dimension loss. This is the same coefficient-orthogonal obstruction as
`(PN7)`.

Using the target `t=x+y` rather than the individual `x` does not change the
conclusion for a single fixed target: contraction by `e_N` has norm one, so a
global injective bound must control every target simultaneously and is at
least as strong as the `N` slice.

## 5. Consequence for `(HIN)`

The most natural three-party Goldbach lift does not create a new spectral
mechanism:

1. the unweighted addition tensor is locally a copy tensor by `(AT4)`;
2. copied/GHZ structure is phase-blind under all known positive ordinary
   points and all connected replica moments;
3. the prime weights become local nonunitary maps;
4. model subtraction is where the unresolved signed fixed-total correlation
   reappears.

A useful `(HIN)` encoding must therefore do more than expose the equation
`x+y=t`. It must incorporate the centered arithmetic model into the tensor
network before symmetrization, so that the permutation average cancels model
diagrams internally. Equivalently, it must prove a new connected additive
correlation theorem; Fourier-diagonalizing the incidence relation alone
cannot do so.

## 6. Remaining precise possibility

The nontrivial candidate is a **centered feature tensor** whose legs include
the Hardy feature, the reflected Hardy feature and a model-coupled auxiliary
state, with the arithmetic and continuous components represented in the same
tensor rather than as a direct sum. If contractive maps extract `H_N^G`, then
`(HIN)` remains sufficient. But its `k`-copy projector expansion necessarily
contains the centered fixed-total prime diagrams already isolated in
`(Z4_N)` and `(RRP)`.

Thus the addition-tensor audit removes a false shortcut while preserving one
honest target: cancellation inside the centered multicopy permutation
average, not entanglement of the addition law itself.

