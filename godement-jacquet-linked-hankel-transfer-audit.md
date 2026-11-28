# Godement--Jacquet Linked Hankel Transfer Audit

## 1. Exact unramified ratio test

Let `pi_p` be an unramified tempered representation of `GL(2,Q_p)` and
normalize the spherical Hecke operator so that its Satake eigenvalue is
`lambda_p`.  Then

`L_p(w,pi_p)^(-1)=1-lambda_p p^(-w)+p^(-2w).`       `(GJH1)`

The Godement--Jacquet basic vector on `Mat_2(Q_p)` has spherical zeta
transform `L_p(a,pi_p)`, up to the standard half-density shift.  Therefore
the finite spherical-Hecke multiplier

`P_(p,s)=1-p^(-s)T_p+p^(-2s)`                       `(GJH2)`

applied to that basic vector has transform

`Z_p(a,P_(p,s)Phi_p,pi_p)`

` =L_p(a,pi_p)/L_p(s,pi_p).`                        `(GJH3)`

Equation `(GJH3)` is an exact Satake-side statement.  It does not require a
Dirichlet-polynomial approximation to `1/L_p(s,pi_p)`.

Put `x=p^(-a)` and `r=p^(a-s)`.  Expanding `(GJH3)` gives

`(1-lambda_p r x+r^2x^2)/(1-lambda_p x+x^2)`

` =sum_(k>=0)c_p(k)x^k`,                             `(GJH4)`

where, with `lambda_k=lambda_pi(p^k)`,

`c_p(0)=1`, `c_p(1)=(1-r)lambda_p`,

`c_p(k)=(1-r)(lambda_k-r lambda_(k-2))`, `k>=2`.    `(GJH5)`

Thus the matrix-space test can retain the same linked local factor
`1-p^(a-s)` found in the coefficient calculation.  This closes the formal
local-encoding part of the matrix-space proposal: the inverse Euler factor
is a compactly supported Hecke polynomial, not a nonlocal reciprocal
distribution.

## 2. What the Hankel transform really supplies

For `X=Mat_2`, Wen-Wei Li's formulation identifies the model transition
with the usual Fourier transform on Schwartz--Bruhat half-densities.  The
local Godement--Jacquet functional equation is

`Z_p^GJ(1-mu,F Phi,beta^vee)`

` =gamma_p^GJ(mu,pi_p) Z_p^GJ(mu,Phi,beta).`        `(GJH6)`

The transform is a continuous isomorphism of Schwartz spaces and an
`L^2`-isometry.  Hence `(GJH6)` exactly reflects the Mellin parameter and
records the gamma factor.  It is suitable for matching the direct and
swapped Ratios residues.

It does **not** give a norm contraction.  For every local test,

`||F Phi||_2=||Phi||_2`.                             `(GJH7)`

Consequently an `X -> H` gain cannot follow from Plancherel or the local
functional equation alone.  Any such gain must come after the polar and
degenerate terms are removed, from cancellation in the regular global
orbit or spectral sum.

There is also no support theorem here that turns a test of arithmetic
length `X` into one of length `H`.  A finite Hecke multiplier at one prime
has compact local support, but the tensor product over a growing set of
primes has growing global support and growing test complexity.  Unitarity
prevents this complexity from disappearing merely by applying the Hankel
transform.

## 3. The resulting quantitative target

Combine the exact local ratio test with the double-centered matrix-space
Motohashi distribution.  The remaining theorem would have to construct a
factorizable family `Phi_(q,H;a,b,s,t)` such that:

1. at every unramified prime its spherical transform is the required
   product of local `2/2` Ratios factors, using `(GJH2)` for both reciprocal
   legs;
2. at the conductor prime it uses the valuation-one determinant shell and
   sends its deep channel exactly to the direct/swapped degenerate
   distributions;
3. after those distributions are subtracted, its regular geometric side is
   the linked wraparound `0<|h|<=H`;
4. the regular spectral side is bounded with a fixed power saving and with
   Schwartz/Sobolev constants uniform in `q` and in the growing Hecke
   product.

Call this strengthened statement `(GJ-MST)`.  It refines `(MST)` by making
the good-prime ratio test explicit.  The BHKM estimate shows that, **after**
an exact transfer to residual length `H=q^(9/554)`, the available dual
spectral estimate would save `q^(-259/1108+epsilon)`.  Neither the
Godement--Jacquet functional equation nor Li's global framework proves that
transfer.

The decisive unresolved estimate is therefore not a local fundamental
lemma anymore.  It is a conductor-uniform, centered global relative-trace
bound that converts the long tensor product of exact local ratio tests into
the residual determinant register without paying its `l1`/Sobolev size.

## 4. Status of the route

This route makes two genuine advances and one exclusion:

- the linked quotient `L_p(a,pi_p)/L_p(s,pi_p)` is realized exactly by a
  finite local Hecke operation on the Godement--Jacquet basic vector;
- the Fourier/Hankel functional equation provides the correct mechanism for
  reflecting the numerator parameter and matching swapped terms;
- because the transform is unitary, it cannot by itself prove the missing
  `H/X` contraction or the projected Li--Liu hypothesis.

No fixed-conductor `2/2` Ratios asymptotic, `(GJ-MST)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 5. Primary source and verification

- Wen-Wei Li, *Zeta integrals, Schwartz spaces and local functional
  equations*, arXiv:1508.05594, Sections 6.1, 6.3 and 6.4, especially the
  Fourier isometry and the Godement--Jacquet local functional equation,
  `https://arxiv.org/abs/1508.05594`.
- H. Wu, *On Motohashi's Formula*, arXiv:2001.09733,
  `https://arxiv.org/abs/2001.09733`.

`verify_godement_jacquet_linked_hankel.py` checks the exact local Satake
multiplier, the linked coefficient factor, the Hecke recurrence, finite
Euler tensor assembly, and finite Fourier-Plancherel norm preservation.
