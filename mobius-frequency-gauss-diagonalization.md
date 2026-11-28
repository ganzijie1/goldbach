# Mobius-Frequency Gauss Diagonalization

## 1. Exact multiplicative spectrum

Let `q` be prime, `G=F_q^*`, `d=q-1`, and

`K(a,l)=e(a bar(l)/q)`, `a,l in G`.                     `(MGD1)`

For a multiplicative character `chi` modulo `q`, put

`f_chi(l)=chi(l)/sqrt(d)`,

`tau(chi)=sum_(x in G) chi(x)e(x/q)`.                   `(MGD2)`

Changing variables `x=bar(l)` gives the exact eigenrelation

`K f_chi=tau(bar(chi)) f_chi`.                          `(MGD3)`

The principal eigenvalue is `-1`; every nonprincipal eigenvalue has modulus
`sqrt(q)`. This is the phase-refined version of
`K K^*=qI-J`. The full-frequency assembly is therefore diagonal, but it has
no magnitude gap on any nonprincipal character direction.

## 2. Bilinear spectral identity

For residue coefficient vectors `A,beta` define the multiplicative Fourier
transform

`fhat(chi)=sum_(x in G) f(x)bar(chi(x))`.               `(MGD4)`

Then

`sum_(a,l in G) A(a) beta(l)e(a bar(l)/q)`

` =d^(-1) sum_chi tau(bar(chi))`

`   *Ahat(bar(chi)) betahat(chi)`.                      `(MGD5)`

Equation `(MGD5)` is the exact signed assembly of all additive Fourier
frequency blocks. Applying absolute values replaces every nonprincipal
Gauss phase by `sqrt(q)` and recovers the flat operator norm. A saving must
come from correlation between the actual coefficient transforms and the
phases `tau(bar(chi))/sqrt(q)`.

## 3. The actual product coefficient factorizes

Let

`A(a)=sum_(mnr==a mod q) alpha_m gamma_n delta_r`,       `(MGD6)`

with all variables coprime to `q`. Multiplicativity of `chi` gives

`Ahat(bar(chi))`

` =[sum_m alpha_m chi(m)] [sum_n gamma_n chi(n)]`

`  *[sum_r delta_r chi(r)]`.                            `(MGD7)`

For the one-swap coefficients,

`alpha_m=m^(-a)W_1(m)`,

`gamma_n=n^(b-1)W_2(n)`,

`delta_r=mu(r)r^(-s)W_3(r)`,

`beta_l=mu(l)l^(-t)W_4(l)`.                            `(MGD8)`

Substitution of `(MGD7)--(MGD8)` into `(MGD5)` gives exactly the dyadically
truncated one-swap character average: two numerator polynomials, two
reciprocal polynomials, and one Gauss/root-number phase.

Thus the full-frequency problem has not been reduced to an arbitrary
Kloosterman matrix estimate. It is the distinguished matrix coefficient

`sum_chi epsilon_bar(chi) X_chi Y_bar(chi)`,             `(MGD9)`

where `|epsilon_chi|=1` off the principal character and `X,Y` are the actual
Dirichlet-polynomial vectors.

## 4. Consequence for tensor and Strassen spectra

On the nonprincipal character sector, `(MGD3)` is `sqrt(q)` times a diagonal
unitary. Tensor powers multiply the phases and magnitudes:

`lambda_(chi_1,...,chi_k)=prod_i tau(bar(chi_i))`.       `(MGD10)`

After normalization and taking a Strassen root, the magnitude remains one.
Every ordinary positive singular-value spectral point sees only this flat
magnitude. It cannot detect the signed average `(MGD9)`.

OpenAI Euclidean routing remains useful for organizing dyadic and conductor
components after a phase-sensitive local estimate is proved. It cannot
replace the required root-number/Gauss-phase covariance.

The ordinary and dual ratios used in the parity-inversion module cancel
root numbers only after both full ratios asymptotics are supplied. Their
two-by-two algebra is not an independent estimate for `(MGD9)`.

## 5. Correct full-frequency target

The first part of `(PACM-R)` can now be stated without frequency-block
language. After exact diagonal and swapped subtraction, prove uniformly on
the required shift box that

`|sum_(chi mod q)^* epsilon_bar(chi)`

` *X_chi Y_bar(chi)|`

` <=q^(-omega) ||X||_2||Y||_2`,                         `(GPC-R)`

for the specific truncated numerator/reciprocal vectors in `(MGD8)`, with
the conductor-layer normalization and an `omega` exceeding the Mellin cost.

For arbitrary vectors `(GPC-R)` is false: choose
`Y_bar(chi)=bar(epsilon_bar(chi))bar(X_chi)` to attain the flat norm. Any
proof must use the linked Dirichlet-polynomial origin of both vectors and the
exact main-term subtraction.

Only after `(GPC-R)` is localized by a legitimate amplification does the
`Delta^*` p-adic alignment count from
`connected-schatten-alignment-audit.md` become applicable.

For the **full** `L`-ratio, there is also an exact global alternative to
estimating the Gauss phase directly.  One numerator functional equation
absorbs `tau(bar(chi))/sqrt(q)` and leaves an ordinary parity-separated
`2/2` ratio; the two-ratios parity inversion then expresses it through two
unweighted `2/2` ratios.  The odd family carries an essential factor `i`.
See `single-functional-equation-gauss-absorption.md`.  This identity does
not act termwise on the dyadically truncated vectors in `(MGD8)`, so it
redirects the global Ratios route but does not prove the local `(GPC-R)`
estimate.

## 6. Reference-integrity matrix

| Requirement | Evidence | Status |
|---|---|---|
| Diagonalize the full reciprocal kernel | `(MGD1)--(MGD3)` and verifier | verified |
| Assemble additive frequency blocks without absolute values | `(MGD5)` and verifier | verified |
| Retain the actual product/Mobius coefficient structure | `(MGD6)--(MGD8)` and verifier | verified |
| Obtain a power saving for arbitrary character vectors | aligned-vector counterexample | contradicted |
| Prove `(GPC-R)` for the actual linked Dirichlet vectors | current moment/large-sieve ranges audited in `gauss-phase-moment-range-audit.md` | open; existing theorems do not cover the phase or reciprocal length |
| Convert `(GPC-R)` into a costed p-adic alignment moment | `(PACM-R)` | not started |

## 7. Verification

`verify_mobius_frequency_gauss_diagonalization.py` checks all character
eigenrelations, the direct/spectral bilinear identity, product-convolution
factorization, parity invariance of magnitudes, and tensor eigenvalues for
prime moduli.
