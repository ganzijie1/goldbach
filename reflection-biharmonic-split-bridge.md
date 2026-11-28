# Reflection-Biharmonic Split Bridge

## 1. Two exact vanishing moments

Let `z_1,...,z_M` be one fixed-total split row after its exact row-mass
correction. Arithmetic and model terms are both invariant under endpoint
reflection, so

`z_j=z_(M+1-j)`, `sum_(j=1)^M z_j=0`.                 `(1.1)`

The first moment also vanishes exactly:

`sum_j j z_j=(M+1)/2 sum_j z_j=0`.                    `(1.2)`

Hence the split polynomial

`C_z(w)=sum_(j=1)^M z_j w^j`

has a double zero at the trivial split character:

`C_z(1)=C_z'(1)=0`,

`C_z(w)=(1-w)^2 C_Q(w)`.                              `(DZ)`

This is stronger than the target polynomial, where zero total mass gives
only one forced factor `1-w`.

## 2. Exact second primitive

Define the first and second cumulative sequences

`G_j=sum_(i<=j)z_i`, `1<=j<M`,

`Q_j=sum_(a<=j)G_a`, `1<=j<M`.                        `(2.1)`

Reflection gives

`G_(M-j)=-G_j`,

so `sum_(j<M)G_j=0` and `Q_(M-1)=0`. Polynomial
telescoping now gives

`C_z(w)=(1-w)C_G(w)=(1-w)^2C_Q(w)`.                  `(2.2)`

The horizontal P2H energy is therefore

`sum_(j<M)|G_j|^2
 =1/(2pi)int |C_z(e^(i theta))|^2/
                    |1-e^(i theta)|^2 d theta`

`=1/(2pi)int |1-e^(i theta)|^2
                    |C_Q(e^(i theta))|^2 d theta`.    `(SBH)`

Thus the split Green singularity is removed algebraically. The row is a
second discrete derivative and its P2H energy is the Dirichlet energy of the
second primitive `Q`.

## 3. The remaining quadratic obstruction

The double zero does not by itself give a dimension-free bound: the second
primitive can still be large. The first unforced Taylor coefficient is

`C_z''(1)=sum_j j(j-1)z_j`,                            `(3.1)`

which is an affine combination of the symmetric quadratic moment
`sum_j j(M+1-j)z_j`. This is the first Euler-jet coefficient left open in
`low-frequency-symmetry-jet-algebra.md`.

Consequently the two coordinates of `(2D-cum)` have different frontiers:

1. **target direction:** only one forced zero; it needs `(TGL)/(MS-G)`, or a
   genuine strong-hyperuniform/coboundary theorem;
2. **split direction:** two forced zeros; its lowest obstruction is the
   centered quadratic Goldbach jet, followed by the even symmetric jets
   needed at the retained resolution.

This separation prevents over-assuming target hyperuniformity in the split
coordinate and shows exactly where reflection already pays one Green factor.

## 4. What would close the split half

A scale-uniform bound for the second primitives,

`sum_rows sum_j |Q_(row,j)-Q_(row,j-1)|^2=o(S(N)^2)`,  `(SBH-G)`

with the P2H block weights, is exactly the split half of the graph condition.
Equivalently one may prove the Chebyshev-stable even-jet estimate `(LFJ)`.
The double-zero identity proves the equivalence of these formulations; it
does not supply the arithmetic smallness.

