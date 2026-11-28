# Supersymmetric Parity Pairing Defect

## 1. Odd pairing on the character space

Let `J` be the parity involution on a balanced finite-dimensional character
space.  Choose a self-adjoint unitary `S` that swaps the even and odd sectors:

`S^2=I`, `S^*=S`, `SJ=-JS`.                           `(SPD1)`

For example, fix an odd character `omega`, match every even `chi` with
`chi omega`, and use the inverse matching on the odd sector.

## 2. Exact supertrace-defect identity

For every trace-class covariance `G`, cyclicity and `(SPD1)` give

`Tr(JSGS)=Tr(SJS G)=-Tr(JG)`.

Therefore

`Tr(JG)=1/2 Tr[J(G-SGS)]
       =1/2 Tr[J[G,S]S]`.                             `(SPD2)`

This is the finite-dimensional core of a supersymmetric pairing argument.
If `G` commutes with the odd pairing, all nonzero even and odd contributions
pair exactly and the supertrace vanishes.

The quantitative bounds are

`|Tr(JG)|<=1/2||G-SGS||_1=1/2||[G,S]||_1`,           `(SPD3)`

`|Tr(JG)|<=sqrt(d)/2 ||[G,S]||_2`,                   `(SPD4)`

where `d` is the full character-space dimension.  Thus a trace-norm
odd-twist invariance, or a Hilbert--Schmidt invariance saving `sqrt(d)`, is a
sufficient spectral theorem for the parity supertrace.

## 3. Recovery of the matching-graph criterion

If `G=diag(F_chi)` in the character basis, then

`||[G,S]||_2^2
 =2 sum_(chi even)|F_chi-F_(chi omega)|^2`.           `(SPD5)`

Combining `(SPD4)` and `(SPD5)` is exactly the twist-energy Cauchy criterion
from the matching-Laplacian route.  The operator formulation is stronger:
it also retains cross-character covariance blocks instead of discarding
them before the estimate.

## 4. Tensor behavior

For paired systems `(G,S)` and `(H,T)`,

`[G tensor H,S tensor T]
 =[G,S] tensor HT + SG tensor [H,T]`.                 `(SPD6)`

Hence the normalized trace-norm defect is subadditive:

`||[G tensor H,S tensor T]||_1/(||G||_1||H||_1)`

`<=||[G,S]||_1/||G||_1+||[H,T]||_1/||H||_1`.         `(SPD7)`

Tensor powers can assemble a small one-copy defect, but they do not make an
order-one defect small.  This agrees with the ordinary-spectrum no-go: the
new datum is the commutator with the retained grading swap, not another
scalar spectral point.

## 5. Arithmetic meaning and limitation

After the explicit formula, `S` twists a character by `omega`.  Thus
`[G_N,S]` measures the failure of the complete model-centered zero covariance
to be invariant under that odd twist.  On the prime side, its diagonal
compression has multiplier `1-omega(n)bar(omega(m))`, which kills the
same-residue fiber and doubles the reflected Goldbach fiber.

Consequently `(SPD3)` is a valid new sufficient route to `(PFZ-G)`, but not a
shortcut: proving the required `o(NS(N))` trace defect already demands
fixed-conductor, fixed-window control of the reflected prime correlation.
Neither GRH, positive fourth moments nor ordinary Strassen spectral points
provide it.

## 6. Status

The defect identity and norm reductions are exact.  They import the useful
part of supersymmetric index pairing into the problem and specify the
operator that must be small.  No arithmetic estimate for that operator is
proved here.

