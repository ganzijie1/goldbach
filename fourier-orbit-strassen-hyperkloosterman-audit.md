# Fourier-Orbit Obstruction for Strassen Prices of the Hyper-Kloosterman Kernel

## 1. The exact tensor orbit

Let `q` be prime, `s>=3`, and extend the toric phase by zero from
`G^(s+1)` to `F_q^(s+1)`:

`T_(s,c)(x1,...,xs,y)`

` =1_(x1...xsy!=0)e_q(c x1...xs/y)`.                 `(FO1)`

Let `F_q` denote the normalized additive Fourier matrix

`F_q(h,x)=q^(-1/2)e_q(hx)`.                           `(FO2)`

The fully completed tensor is exactly

`That_(s,c)=F_q^(tensor(s+1)) T_(s,c)`.               `(FO3)`

On the dense frequency torus, the earlier completion theorem gives

`q^((s+1)/2) That_(s,c)(h)`

` =q^2 Kl_(s-2),q(h1...hs/(c h_(s+1)))`

`  -(q+1)(-1)^s`.                                    `(FO4)`

Thus the rank-two and rank-three Kloosterman families are not new tensors
in the Strassen preorder.  They are local Fourier-coordinate presentations
of the original monomial phase tensor.

## 2. Consequence for the ordinary asymptotic spectrum

Every `F_q` is invertible.  Hence `(FO3)` is a local restriction in both
directions.  For every ordinary Strassen spectral point `Phi`,

`Phi(That_(s,c))=Phi(T_(s,c))`.                       `(FO5)`

The normalization `q^(-(s+1)/2)` is also invisible: multiplication by a
nonzero scalar is an invertible local map.  Therefore no ordinary spectral
point can read the coefficient-size distinction between the raw complete
sum, the Weil square-root bound, and a hypothetical extra `q^(-omega)`
saving.

All nonzero multipliers `c` are also locally permutation-equivalent.  Indeed

`T_(s,c)(x1,x2,...,y)=T_(s,1)(c x1,x2,...,y)`.       `(FO6)`

So Euclidean placement and the ordinary asymptotic spectrum cannot detect
cancellation across the root-number or completed-frequency multiplier
family by assigning different prices to its members.

## 3. The scale-sensitive contractive spectrum also has no Fourier gain

In the contractive replacement, `F_q` and `F_q^*` are local unitaries and
hence contractions.  The two tensors remain equivalent.  Across every
bipartition `I|I^c`, flattening `(FO3)` gives

`Flat_I(That)=U_I Flat_I(T) U_(I^c)^T`,              `(FO7)`

where both `U` matrices are unitary tensor products.  Every singular value,
Schatten moment, operator norm and effective rank is therefore identical.

This matches the classification of order-two contractive spectral points:
all such points are Schatten powers.  OpenAI's Euclidean placement can
route the legs and price their shared labels, but local Fourier rotation
cannot lower any cut price.

## 4. Why a small completed coefficient is not an upper bound

A fixed hyper-Kloosterman value in `(FO4)` is obtained by projecting every
leg of `That` onto one frequency basis vector.  This is a local restriction,
so spectral monotonicity gives only

`Phi(coefficient)<=Phi(That)`.                        `(FO8)`

For the ordinary spectrum, every nonzero scalar coefficient has the same
value as `1`, irrespective of its magnitude.  For the contractive spectrum,
`(FO8)` is still the wrong direction for controlling the full weighted
assembly.  A family of small projections does not bound the off-diagonal
or untested part without a reconstruction theorem.

Tensor powers do not repair the direction.  Both sides of `(FO5)` multiply,
and the normalized Strassen root returns the same one-copy price.  Aligned
Mellin characters in the `Kl_3` presentation retain the exact
`sqrt(q)` complete spectral scale found in the Heath--Brown audit.

## 5. Implication for `(SHIFT-HBK)` and `(HBK-CORE)`

The OpenAI/Strassen geometry cannot itself produce either missing arithmetic
input:

1. `(SHIFT-HBK)` needs cancellation after a shift/amplification that changes
   the correlation variety, not merely a local Fourier basis change;
2. `(HBK-CORE)` needs a quantitative bound for the actual Mobius-weighted
   coefficient state, whereas ordinary prices discard amplitude and
   contractive cut prices are invariant under `(FO3)`.

The framework remains useful after an arithmetic estimate is known.  It can
assemble shifted copies, shared frequency labels and conductor blocks while
charging Euclidean routing entropy.  But the strict `q^(-omega)` must enter
through a trace-function correlation theorem, a phase-sensitive pointed
state, or another estimate not invariant under the local Fourier orbit.

This is a route-specific obstruction, stronger than the general scalar
invariance warning: it proves that the newly discovered `Kl_2/SL_2` and
`Kl_3/SL_3` representations themselves do not acquire a cheaper Strassen
price merely because their individual coefficients satisfy Weil bounds.

## 6. Reference-integrity matrix

| Requirement | Evidence | Status |
|---|---|---|
| Hyper-Kloosterman completion is a local Fourier orbit | `(FO1)--(FO4)` | proved |
| Ordinary Strassen prices distinguish raw and completed kernels | contradicted by `(FO5)` | false |
| Contractive cut prices gain under completion | contradicted by local unitary equivalence `(FO7)` | false |
| Multiplier family has different tensor prices | contradicted by local permutation `(FO6)` | false |
| Euclidean geometry can assemble already-small shifted blocks | price/direct-sum/tensor laws | available |
| Euclidean/Strassen theory supplies `(SHIFT-HBK)` or `(HBK-CORE)` | no phase-sensitive upper estimate | open arithmetic input remains |

## 7. Verification

`verify_fourier_orbit_strassen_hyperkl.py` checks the full local Fourier
identity, Parseval invariance, the dense-torus hyper-Kloosterman formula,
multiplier permutation equivalence, and equality of representative
bipartite singular spectra at small primes.
