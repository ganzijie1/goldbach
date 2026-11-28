# Composite-conductor Gauss-layer decomposition

## 1. Exact generalized Gauss formula

Let `chi mod N` be induced by the primitive character `chi*` of conductor
`f|N`, and define the low additive-mode coefficient

`c_m(chi;N)=sum_(a in U_N)e(ma/N)conjugate(chi(a))`.   `(CG0)`

Put

`g=(N,m)`, `N_0=N/g`, `m_0=m/g`.

The Hasse--Joris generalized Gauss-sum formula, applied to
`conjugate(chi)`, gives

`c_m(chi;N)=0` if `f` does not divide `N_0`.          `(CG1)`

If `f|N_0`, then

`c_m(chi;N)`

`=phi(N)/phi(N_0) * mu(N_0/f)`

`* conjugate(chi*(N_0/f)) chi*(m_0) tau(conjugate(chi*))`. `(CG2)`

Here a primitive character is extended by zero off the units of its conductor,
and `tau(1 mod 1)=1`. Formula `(CG2)` therefore also includes the vanishing
caused by a common prime factor between `f` and `N_0/f`.

The source formula is Proposition 1 of the Hasse--Joris general Gauss-sum
identity: if `M_0=M/(M,a)` and `a_0=a/(M,a)`, the sum vanishes unless the
conductor divides `M_0`; otherwise it is

`phi(M)/phi(M_0) mu(M_0/f) lambda(M_0/f)`

`* conjugate(lambda(a_0))tau(lambda)`.

## 2. Root-number layers

Let `alpha(chi*)` be zero or one according as `chi*` is even or odd. With the
standard functional-equation convention,

`tau(conjugate(chi*))`

`=i^alpha sqrt(f) epsilon(conjugate(chi*))`.          `(CG3)`

Thus every surviving imprimitive coefficient is an explicit scalar multiple
of one primitive root-number vector at conductor `f`. For `(m,N)=1`, the
formula simplifies to

`c_m(chi;N)=mu(N/f)conjugate(chi*(N/f))`

`*chi*(m)tau(conjugate(chi*))`.                       `(CG4)`

It is nonzero only when `N/f` is squarefree and coprime to `f`. Consequently
the even-composite low-mode character lift decomposes into at most `tau(N)`
primitive conductor layers. Since `tau(N)=N^(o(1))`, the conductor count is
compatible with a polylogarithmic mode family if each layer has a uniform
power or logarithmic saving.

There is no intrinsic coefficient-energy loss from this splitting. Finite
group Plancherel gives, for every `m`,

`sum_(chi mod N)|c_m(chi;N)|^2=phi(N)^2`.             `(CGP)`

Indeed `(CG0)` is the unnormalized character Fourier transform of the
unit-modulus function `a -> e(ma/N)` on `U_N`. Thus a vector-valued estimate
compatible with conductor orthogonality can sum all layers without a
`tau(N)` loss. Separate scalar layer estimates are not automatically enough:
opening the Goldbach square includes cross-conductor zero covariances, and
those must be bounded jointly or removed by an exact model block structure.

This is the correct extension of the prime-modulus identity
`c_m(chi)=chi(m)tau(conjugate(chi))`. It also identifies the arithmetic
content hidden in the imprimitive explicit-formula correction `R_4`: finite
Euler factors and conductor lifting must be kept, but the Gauss vector itself
does not require arbitrary covariance tomography.

## 3. The zero mode is forced into the principal layer

For `m=0`, one has `g=N` and `N_0=1`. Formula `(CG1)` kills every conductor
`f>1`; `(CG2)` gives

`c_0(chi_0;N)=phi(N)`

for the principal character. Hence the conductor decomposition unifies the
two earlier observations:

1. every nonzero low mode is a finite sum of primitive root-number layers;
2. the terminal mode has no nonprincipal/root-number layer at all.

The parity cross-residue law is therefore genuinely necessary for `m=0`, not
an artifact of having first worked at prime modulus.

## 4. What remains analytically

The algebraic composite-modulus gap is now reduced to the following uniform
tasks:

1. carry the root-twisted KLM explicit formula at each primitive conductor
   `f|N_0`, with its exact scalar from `(CG2)`;
2. control the cross-conductor covariance in an `l2`-compatible way, using
   `(CGP)` rather than losing `tau(N)` by an `l1` sum;
3. retain the Euler factors at primes dividing `N/f` and match them to the
   singular-series/Beta model;
4. prove the centered fixed-target cross-term saving, not only the positive
   large-height diagonal;
5. use the separate cross-residue parity law for `m=0`.

The corrected prime-modulus theorem `(ERTKLM)` addresses the first item only in the
single layer `f=N=q`. Formula `(CG2)` makes the required composite extension
finite and explicit, but does not itself prove the analytic uniformity or
model cancellation.

## 5. Verification

`verify_composite_gauss_layers.py` constructs complete Dirichlet character
tables from the local structure of `U_N`, determines every conductor by
factorization through reduction maps, and checks `(CG1)--(CG2)` for primitive
and imprimitive characters, zero and nonzero modes, and cyclic and noncyclic
even unit groups. It also checks the exact Plancherel law `(CGP)`.

Primary formula source:

- K. Komatsu, *On Gauss sum characters of finite groups and generalized
  Bernoulli numbers*, Proposition 1 (quoting Hasse and Joris), Journal de
  Theorie des Nombres de Bordeaux 13 (2001), 143--158.
