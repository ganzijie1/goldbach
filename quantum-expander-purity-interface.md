# Quantum-Expander Interface for the Mobius Shift Orbit

## 1. Density-matrix form of the target

Let `u_j=T_j f/||f||_2` for `0<=j<A` and define the shift-orbit density
matrix

`Omega_A=A^(-1)sum_(j<A)|u_j><u_j|`.                 `(QEP1)`

The exact identity already established in
`mobius-autocorrelation-form-factor.md` is

`Q_A(f)=A Tr(Omega_A^2)`,

`K_A(f)=A Tr(Omega_A^2)-1`.                          `(QEP2)`

Thus `(MAQE)` asks for

`Tr(Omega_A^2)-1/A << X^(-1+epsilon)`.              `(QEP3)`

This is a finite-scale quantum mixing statement: the Renyi-2 purity of the
shift ensemble must be within `X^(-1+epsilon)` of the maximally mixed value.

## 2. Exact spectral-gap model

On `d` dimensions consider the depolarizing channel

`Phi_lambda(R)=lambda R+(1-lambda)Tr(R)I/d`,

with `0<=lambda<1`.  For a density matrix `R` and `sigma=I/d`,

`Phi_lambda^t(R)-sigma=lambda^t(R-sigma)`,            `(QEP4)`

so

`Tr[(Phi_lambda^t(R)-sigma)^2]`

`  =lambda^(2t)Tr[(R-sigma)^2]`.                     `(QEP5)`

Starting from a pure state, the purity defect is exactly

`Tr(Phi_lambda^t(R)^2)-1/d`

`  =lambda^(2t)(1-1/d)`.                             `(QEP6)`

Therefore a uniform channel gap would prove `(QEP3)` after a mixing depth

`t log(1/lambda) >= (1/2-o(1))log X`.                `(QEP7)`

This is the precise gain that a quantum-expander version of the determinant
graph would need.

## 3. Exact comparison with the current graph moment

The current binary Chowla proof does use a long auxiliary operator moment.
With `L=log X`, it takes `R=ceil(L^varrho/2)`, `varrho=1/2`, and proves for
each fixed `E_0` that

`T_R/(DYMN) << L^(-2 R E_0)`.                        `(QEP7a)`

The endpoint interpolation then takes a `1/(2R)` power, yielding only
`L^(-E_0)`.  This is an amplitude statement, not the purity estimate
`X^(-1+epsilon)` in `(QEP3)`.

To obtain centered amplitude `X^(-1/2+epsilon)` through the same moment-root
mechanism, one would need instead

`T_R/(DYMN) << X^(-(1-2epsilon)R)`,                  `(QEP7b)`

up to the endpoint factors.  Equivalently, forcing `(QEP7a)` to this scale
would require `E_0` to grow like `log X/(2 log log X)`.  The theorem chooses
`E_0` and the associated pattern parameter `k` as fixed constants before
`X` grows; it supplies no such uniformity.

The proof also partitions the available primes into
`B asymp log log X` successful scale intervals, but it reuses their
transition structure along the length-`2R` paths.  Therefore the precise
barrier is not merely path count.  It is the spectral base in the high
moment: a negative log-power per moment versus the required negative
`X`-power per moment.

## 4. Relation to Strassen and OpenAI Euclidean tensor prices

For independent channels, traceless contraction coefficients multiply:

`lambda(Phi tensor Psi)=lambda(Phi)lambda(Psi)`       `(QEP8)`

on a tensor product of centered sectors.  This is exactly the kind of
multiplicative assembly that Strassen's asymptotic spectrum and OpenAI's
Euclidean tensor geometry can price.

They do not, however, prove either input needed in the arithmetic problem:

1. that one prime-scale determinant transition contracts the centered
   shift register by a fixed amount; or
2. that repeated prime-scale transitions behave as independent tensor
   factors after collisions, repeated primes and the exceptional sector
   are retained.

The missing arithmetic theorem can therefore be stated as a quantum
expander with collision control:

`||Pi_0 Phi_1 Phi_2 ... Phi_t Pi_0||_(2->2)`

`  << X^(-1/2+epsilon)`.                              `(QEP9)`

Here `Pi_0` removes the stationary mode and the channels keep the shift
label as an orthogonal output.  A high-replica trace method or a
nonbacktracking determinant transfer operator could in principle prove
`(QEP9)`.  Scalar fixed-shift cancellation cannot.

## 5. Status

This module supplies a scale-correct spectral interface, not the missing
arithmetic gap.  It explains exactly what tensor asymptotic spectra can
propagate once a local centered contraction and replica independence have
been proved.

`verify_quantum_expander_purity.py` checks `(QEP4)--(QEP7)` with exact
rational matrices and verifies the logarithmic-versus-polynomial mixing
depth separation.  Equation `(QEP7a)` is quoted from the audited proof
architecture; `(QEP7b)` is its exact exponent conversion.
