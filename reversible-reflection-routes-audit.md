# Reversible Reflection Routes: Quantum, Microlocal, Coding, and SDPI

## 1. The shared reversible core

On a finite cyclic group `G=Z/qZ`, define

`(J_N f)(x)=f(N-x)`.                                    `(1.1)`

This is a unitary involution.  The fixed-total bilinear form is

`R_f(N)=<f,J_N conjugate(f)>`

with the appropriate convention for a bilinear rather than Hermitian
pairing.  The four disciplines audited below assign different names to
`J_N`, but none turns this reversible map into a contraction.

## 2. Strong data processing

If `X` has any nondegenerate law and `Y=N-X`, then `X` is a deterministic
function of `Y` and conversely.  For every auxiliary random variable `U`
with `U-X-Y`, data processing is equality:

`I(U;Y)=I(U;X)`.                                        `(2.1)`

The KL, chi-square, total-variation, and maximal-correlation contraction
coefficients are therefore one.  Tensoring independent copies keeps them
one.  Any SDPI route needs genuine noise or coarse graining in addition to
reflection; adding such a channel and later recovering a named target loses
exactly the information being estimated.

This does not say that prime endpoints are statistically independent or
dependent in a probabilistic model.  It says the hard support constraint
itself is lossless.  A useful coefficient below one would already be a new
arithmetic theorem about the centered prime weights, not a consequence of
the reflection geometry.

## 3. Quantum-channel formulation

Let `U_N` be the permutation unitary for `J_N` and define the channel

`Phi_N(rho)=U_N rho U_N^*`.                             `(3.1)`

It has Choi rank one and

`||Phi_N||_diamond=1`.                                  `(3.2)`

Indeed unitary conjugation preserves trace norm even with an arbitrary
ancilla, so both inequalities in the definition are equalities.  Repeated
or entangled uses do not reduce the value.

For a weighted reflection `A_w=M_wU_N`,

`||A_w||_op=max_x|w_x|`,                                `(3.3)`

and its singular values are the multiset `(|w_x|)_x`.  Encoding the centered
signed weights as a Hermiticity-preserving superoperator does not make it a
quantum channel; Jordan/Choi and diamond norms take an absolute worst case.
They can amplify a matrix-valued arithmetic estimate stably, but they cannot
derive cancellation of `sum_xw_x`.

## 4. Microlocal/Fourier-integral formulation

On the line, reflection pullback

`(J_Nf)(x)=f(N-x)`                                      `(4.1)`

is a Fourier integral operator associated with the canonical graph

`(x,xi)->(N-x,-xi)`.                                    `(4.2)`

It is exactly unitary on `L2`.  A zeroth-order amplitude gives

`||M_wJ_N||_(2->2)=||w||_infinity`.                     `(4.3)`

Egorov and canonical-transform theorems transport symbol and smoothing
estimates across (4.2); they do not create smoothing for a nondispersive
involution.  In the actual Goldbach operator

`H_N^G=V_N M_(epsilon_N)J_NV_N^*`,                      `(4.4)`

the feature map `V_N` is smoothing/compact, but the generic ideal estimate

`||H_N^G||<=||V_N||^2`                                  `(4.5)`

uses no centering and is main-sized.  Improvement requires cancellation
between signed fibers of `V_N`, exactly the reflected Gram covariance already
isolated in the package.  Microlocal language may organize scale and
stationary/nonstationary cones, but the reflection canonical relation itself
has no decay.

## 5. Coding-theory formulation

For prime `q`, the constraint set

`C_N={(x,y) in F_q^2:x+y=N}`                            `(5.1)`

is a one-dimensional affine linear code.  Its difference code is generated
by `(1,-1)` and has Hamming distance two.  The parity-check vector `(1,1)`
gives the exact character formula

`1_(x+y=N)=q^(-1)sum_(k in F_q)e(k(x+y-N)/q)`.          `(5.2)`

Consequently

`sum_(x+y=N)f(x)f(y)
 =q^(-1)sum_k hat(f)(k)^2 e(-kN/q)`                    `(5.3)`

up to the stated Fourier-sign convention.  This is precisely the
phase-sensitive square already identified in `(PSC)`.

The `q by q` incidence matrix of `C_N` is a permutation matrix, hence has
rank `q` over every field and all singular values one over `C`.  Coding duality
diagonalizes the constraint but does not bound the weighted partition
function on its codewords.  Any weight-enumerator or MacWilliams-type gain
would require special information about the prime weight function, and
estimating the coefficient in (5.3) is again the original arithmetic task.

## 6. Joint verdict

These routes are not unrelated failures; they prove one common fact:

`fixed-total reflection = reversible transport + arithmetic amplitude`.

Information theory measures no contraction, quantum information sees a
unitary channel, microlocal analysis sees a canonical graph with no smoothing,
and coding theory sees a full-rank affine constraint whose dual transform is
the Fourier square.  Therefore a proof must obtain decay from the arithmetic
amplitude before or during transport.  Geometry can preserve and route that
decay but cannot originate it.

## 7. Primary references and verification

- Polyanskiy--Wu, *Strong Data-Processing Inequalities for Channels and
  Bayesian Networks*: https://arxiv.org/abs/1508.06025
- Winter, *Energy-constrained diamond norm...* (for completely bounded trace
  norm context): https://arxiv.org/abs/1712.10267
- Ruzhansky--Sugimoto, canonical transforms and Egorov-type smoothing:
  https://arxiv.org/abs/math/0612274
- Rousse--Swart, global `L2` boundedness for Fourier integral operators:
  https://arxiv.org/abs/0710.4200

`verify_reversible_reflection_routes.py` checks trace-norm invariance with
ancillas, weighted-reflection singular values, affine-code rank, character
orthogonality, and the Fourier-square fixed-target identity.
