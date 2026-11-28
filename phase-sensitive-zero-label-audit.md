# Phase-Sensitive Audit of the Zero-Label Channel

## 1. Exact Fourier form

Let `G=Z/qZ`, use the unitary Fourier transform, and put

`R_f(N)=sum_(x in G) f(x)f(N-x)`.                      `(1.1)`

Fourier inversion gives

`R_f(N)=sum_(xi in G) hat(f)(xi)^2 e(xi N/q)`.        `(1.2)`

The square in (1.2), rather than `|hat(f)(xi)|^2`, is essential.  It is the
finite cyclic model of the zero-label fixed-total Goldbach channel after the
local singular-series term is removed.

## 2. Singular data do not determine a fixed target

Take `q>=5` and prescribe two conjugate-symmetric Fourier vectors supported
at `+/-1`:

`hat(f)_+1=hat(f)_-1=1`,

`hat(g)_+1=i`, `hat(g)_-1=-i`.                         `(2.1)`

Both inverse transforms are real.  They have identical Fourier magnitudes,
identical Schatten moments, and identical singular values for their cyclic
convolution operators.  At target zero, however,

`R_f(0)=1^2+1^2=2`,

`R_g(0)=i^2+(-i)^2=-2`.                               `(2.2)`

Thus even the sign of the fixed-target convolution is invisible to every
functional depending only on singular values or absolute Fourier
amplitudes.  Tensor powers do not repair this: their singular data remain
multiplicative while the target coefficient retains the product of the
unseen phases.

The same obstruction applies to ordinary additive Cayley spectra, positive
Gram energies, and the complete order-two contractive spectrum.  Takagi
factorization does not help by itself: its diagonal entries are nonnegative
singular values, while the unitary congruence vectors carry exactly the
target-dependent phase discarded by a spectral price.

## 3. Consequence for OpenAI/Strassen closure

Independent local maps in the Strassen preorder act on the two tensor legs
separately.  A phase relation between the two copies in (1.2) is therefore
not an invariant of that preorder.  The contractive Schatten replacement
recovers absolute scale but is still unitarily invariant and phase-blind.

Consequently a valid proof has to expose a phase-sensitive arithmetic edge
before applying the spectral machinery.  Once such an edge `C_N` satisfies
`||C_N||=o(1)`, the mixed-trace, diagram-budget and Crofton--Schatten tools
can route its saving through the closed network.  They cannot infer the
saving from the singular spectrum of the unmarked zero-label kernel.

## 4. Minimal remaining arithmetic statement

Let `E_N(x)` be the locally centered prime weight on a fixed central target
line, including the exact `D_N+K_N` subtraction and any retained Hardy
state.  The phase-sensitive scalar shadow is

`sum_xi hat(E_N)(xi)^2 e(xi N/q)=o(S(N)N)`.            `(PSC)`

For the constant Hardy state this is the centered weighted binary Goldbach
asymptotic itself.  The operator-valued version is the previously isolated
`(FFM)/(PCB-RE)` target.  Hence `(PSC)` is not claimed as proved; it records
the information that any successful new connector must preserve.

The reflected dilation--Cauchy audit does not handle the nonempty-label
branches: its bound is weaker than direct solution counting.  The example
in Section 2 separately shows why the zero-label step cannot be supplied by
a phase-blind norm inequality.  These are two distinct obstructions.

## 5. Verification

`verify_phase_sensitive_zero_label.py` checks the conjugate symmetry,
identical absolute moments, opposite fixed-target square sums, and stability
of the obstruction under tensor powers in exact Gaussian-integer arithmetic.
