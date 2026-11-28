# Local U2 Energy and the Centered Shift Spectrum

## 1. The short-shift target is a centered Gram estimate

Let `f_X(n)=mu(n)w(n/X)` be supported in an interval of length comparable
with `X`, extend it by zero, and write

`C_X(a)=sum_n f_X(n)conjugate(f_X(n+a))`.             `(LUS1)`

For an integer `A<X`, form the shift synthesis operator

`V_A e_h = tau_h f_X`, `0<=h<A`.                    `(LUS2)`

Its Gram matrix is Toeplitz:

`(V_A^*V_A)_(h,k)=C_X(k-h)`.                        `(LUS3)`

If `E_X=C_X(0)` and

`K_A=V_A^*V_A-E_X I_A`,                             `(LUS4)`

then the following identity is exact:

`||K_A||_(S_2)^2`

` =sum_(0<|a|<A)(A-|a|)|C_X(a)|^2`.                `(LUS5)`

Consequently

`(A/2)sum_(1<=a<=A/2)|C_X(a)|^2`

` <=(1/2)||K_A||_(S_2)^2`

` <=A sum_(1<=a<A)|C_X(a)|^2`                      `(LUS6)`

for real `f_X`.  Thus the product-shift target `(PSC-MS)` is, up to a
harmless dyadic change of `A`, precisely

`||K_A||_(S_2)^2 << A^2 X^(1+epsilon)`.             `(CSG)`

This is the local `U^2` energy of the Mobius sequence in the shift window.
It is stronger than qualitative Fourier uniformity: it requires random-scale
variance simultaneously over a fixed-power family of short shifts.

## 2. Fourier form

Put

`M_X(theta)=sum_n f_X(n)e(ntheta)`.                  `(LUS7)`

Then `C_X(a)` is the `a`-th Fourier coefficient of `|M_X|^2`.  If `P_A`
denotes projection onto the nonzero frequencies `0<|a|<A`, `(LUS5)` is the
triangularly weighted version of

`||P_A(|M_X|^2)||_(L^2(T))^2`.                      `(LUS8)`

This identifies the exact missing analytic input.  A bound for
`sup_theta |M_X(theta)|`, or a logarithmic `U^2` saving, does not imply
`(CSG)` at `A=X^alpha`: Parseval over all shifts loses the localization to
the first `A` Fourier coefficients.

## 3. Why the raw Schatten-4 tensor quantity fails

The uncentered fourth moment is

`||V_A||_(S_4)^4=||V_A^*V_A||_(S_2)^2`

` =A E_X^2+||K_A||_(S_2)^2`.                       `(LUS9)`

Since `E_X asymp X` while `A<X`, the deterministic diagonal term is
`asymp A X^2`, larger than the desired off-diagonal scale `A^2 X` by
`X/A`.  No estimate for the raw positive fourth moment can expose the
needed cancellation without first subtracting `E_X I_A`.

The subtraction is not cosmetic.  `K_A` is generally indefinite, so it is
outside the nonnegative semiring on which an ordinary Strassen spectral
point is additive on direct sums and multiplicative on tensor products.
The Hilbert--Schmidt energy remains multiplicative under tensor products,
but centering does not commute with direct sums in the required positive
semiring sense.

## 4. Exact interface with OpenAI's Euclidean tensor prices

OpenAI's 24 November 2026 theorem assigns a price

`H(T;x)=W(S)log_2 F_S(T)`                            `(LUS10)`

on a finite Euclidean placement `S`, where `F_S` is a Strassen spectral
point and `W(S)` is normalized mean width.  In particular, a common
`q`-valued label placed on `S` costs `W(S)log_2 q`.

This gives a valid assembly layer for the `A` shift labels in `(LUS2)`:
it prices the wires that copy a shift index to the arithmetic legs.  It does
not prove `(CSG)`, for two independent reasons.

1. Every ordinary spectral point is invariant under multiplication of a
   nonzero tensor by a scalar, whereas `(CSG)` is an amplitude estimate.
2. The Euclidean price applies before the signed centering in `(LUS4)`;
   the positive shared-label tensor contains the diagonal contribution in
   `(LUS9)` and cannot distinguish it from off-diagonal covariance.

The correct division of labor is therefore

`analytic CSG estimate -> centered replica contraction`

`                      -> Euclidean/Strassen assembly`,               `(LUS11)`

not the reverse implication.

## 5. Consequence for the rectangular Goldbach block

In the principal-angle reduction,

`X=q^rho`, `H=X/sqrt(q)`, `A=H^2`.                  `(LUS12)`

`(CSG)` and the divisor-energy bound for the product coefficient give

`C_prod << H sqrt(X) q^epsilon`

`       =q^(3rho/2-1/2+epsilon)`.                  `(LUS13)`

This is smaller than the relative-trace scale `q^(1/2)` exactly when

`rho<2/3`.                                          `(LUS14)`

Hence a local centered-shift theorem would cover the whole present
`rho<=8/15` Type-II collision range with room to spare.  It would still not
control the off-collision Kloosterman spectrum or the conductor-descended
PBK terms.  Those remain separate obligations.

## 6. Audit of nearby 2026 inputs

- Verjovsky, *How Random Is the Mobius Function? Smoothing, Probability,
  and the Riemann Hypothesis*, arXiv:2607.25002, gives RH reformulations via
  local moments of one Mobius Fourier polynomial.  It does not prove the
  growing-shift variance `(CSG)`.
- Matomaki--Pandey--Pliego--Teravainen--Wang,
  arXiv:2610.09567, proves cancellation of Mobius in every interval of
  length `X^(19/35+epsilon)` and higher-order uniformity results for primes.
  This is a one-interval/nilsequence theorem, not a random-scale second
  moment for `C_X(a)` over `a<=A`.
- Matomaki--Radziwill--Tao, arXiv:1503.05121, proves an `L^1` average over
  growing shifts with logarithmic decay.  As shown in
  `product-shift-chowla-principal-angle.md`, this gives only `o(HX)` after
  the product weights, not the power saving in `(LUS13)`.

Primary sources:

- OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*,
  `https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026`.
- `https://arxiv.org/abs/2607.25002`.
- `https://arxiv.org/abs/2610.09567`.
- `https://arxiv.org/abs/1503.05121`.

`verify_local_u2_centered_shift_spectrum.py` checks `(LUS3)--(LUS6)`, the
raw/centered decomposition `(LUS9)`, tensor multiplicativity of the
Hilbert--Schmidt energy, and the exponent threshold `(LUS14)`.
