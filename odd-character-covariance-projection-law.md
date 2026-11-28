# Odd-character covariance is an exact projection

## 1. Deterministic factorization

Let `G=(Z/NZ)^x`, `L=|G|`, and let `R` be reflection on `C^G`:

`(Rf)(x)=f(-x)`.

Write `P_-=(I-R)/2`. Let `H` be the physical Hardy feature space and let
`V:C^G->H` be any synthesis operator, `V e_x=v_x`. For each odd character set

`w_chi=sum_(x in G)chi(x)v_x`.

The order-two odd-character projector `(O2)` gives the exact operator identity

`A=(2/L)sum_(chi odd) w_chi tensor w_chi
  =V(I-R)V^*=2 V P_- V^*`.                            `(ACP)`

No probability or independence enters `(ACP)`. The apparent family average
is the resolution of the reflection-odd Fourier projection.

For the prime part of the Li--Liu covariance, `v_x` is the sum of all
prime/Hardy features in residue `x`. Principal, imprimitive, Gamma and endpoint
corrections must be added explicitly, but they do not turn the complete
character basis into independent samples.

## 2. Spectrum and fourth energy

Put `W=sqrt(2) V P_-`. Then `A=WW^*`. Therefore the nonzero eigenvalues of
`A` equal those of

`W^*W=2 P_- V^*V P_-` on `P_-C^G`.                  `(ACG)`

Also

`Tr(A^2)=4 Tr[(P_-V^*VP_-)^2]`.                      `(AC4)`

The cross-character formula

`(4/L^2)sum_(chi,psi odd)|<w_chi,w_psi>|^2`

is exactly `(AC4)`. This explains why opening it produces `O2 tensor O2`:
it is the Hilbert--Schmidt norm of a compressed deterministic Gram operator,
not the variance of a sample mean.

## 3. Corrected interpretation of effective rank

The Wishart aspect ratio `R/M` remains a useful warning about what generic
random features would do, but `M=L/2` is not an arithmetic sample count here.
There is no automatic `1/M` concentration factor.

Low effective rank of the positive Hardy geometry can still help through
`(ACG)`: it may make `P_-V^*VP_-` spectrally simple. The required statement is
deterministic and centered, however. With

`B_N=Q_N(D_N+K_N)Q_N`,

one must prove

`||2V_NP_-V_N^*-B_N||=o(S(N))`                       `(DFG)`

or its periodized/cb version. This is just the original arithmetic theorem in
a more accurate factorization.

## 4. Nearby tools and their limits

The factorization connects the problem to deterministic frame theory,
restricted isometries, Fourier submatrices, operator-valued large sieves and
spectral sparsification.

- A large-sieve upper frame bound controls `||V_N||`, but cannot estimate the
  signed difference from the main-sized prescribed model `B_N`.
- RIP controls selected sparse coefficient vectors. The Hardy/reflection
  vectors needed here are dense and the target is an operator norm on the
  whole odd subspace.
- Kadison--Singer paving or spectral sparsification may choose a partition or
  reweighting. The parity projection `P_-` and arithmetic weights are fixed;
  existential paving does not supply `(DFG)`.
- Matrix discrepancy can choose signs to reduce a sum. The signs here are the
  fixed local reflection signs and cannot be optimized.

Thus these disciplines provide useful proof architectures only after an
arithmetic isotropy estimate for the compressed Gram matrix is established.

## 5. Universality barrier

The factorization `(ACP)` alone imposes no smallness. Let `C>=0` be any
positive operator of rank `r<=L/2`, write `C=WW^*`, and choose an isometry
`J:C^r->P_-C^G`. Setting

`V=2^(-1/2)WJ^*`

gives exactly

`2VP_-V^*=C`.                                         `(ACU)`

Thus every positive spectrum allowed by the rank bound occurs in an odd-
character covariance factorization. Positivity, projection rank, abstract
effective rank and the character resolution cannot by themselves prove
`(DFG)`. All decay must come from the special arithmetic/Hardy structure of
the actual synthesis `V_N` and its comparison with the prescribed model.

## 6. Consequence for the CUE route

The CUE second-chaos quadratic ramp remains a plausible model for the spectrum
of the centered compressed Gram operator. It is not justified by sampling the
characters. A valid random-matrix transfer must instead prove that the
deterministic arithmetic synthesis `V_N`, after local model subtraction, has
the same second-order spectral law uniformly at the moving Green scale. This
is precisely the fixed-modulus cross-character content missing from current
Ratios and `n`-correlation theorems.
