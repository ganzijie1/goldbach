# Jacobi Coboundary Gauge Audit

## 1. The squared Jacobi phase is separable

For a multiplicative character `chi`, put

`m_chi=tau(bar chi)^2/q`.                              `(JC1)`

For `eta=chi_1chi_2chi_3` nonprincipal, the
Gauss--Jacobi identity gives

`prod_(i=1)^3 m_(chi_i)=m_eta Theta(chi_1,chi_2,chi_3)^2`, `(JC2)`

where

`Theta=J_3(bar chi_1,bar chi_2,bar chi_3)/q`.          `(JC3)`

Hence

`Theta^2=prod_i m_(chi_i)/m_eta`.                      `(JC4)`

This is an exact multiplicative `3`-coboundary.  It is not an irreducible
random phase on the character-product surface.

## 2. Linearized gauge equivalence

Let `C_3` be the ordinary product-incidence map

`(C_3z)(eta)=sum_(chi_1chi_2chi_3=eta)z(chi_1,chi_2,chi_3)`. `(JC5)`

Let `B_Theta` insert `Theta^2` in the same sum.  On the block where all
input characters and the output are nonprincipal, define diagonal maps

`D_in(chi_1,chi_2,chi_3)=prod_i m_(chi_i)`,
`D_out(eta)=m_eta^(-1)`.                               `(JC6)`

All diagonal entries in `(JC6)` have modulus one, and `(JC4)` gives

`B_Theta=D_out C_3 D_in`.                              `(JC7)`

Therefore `B_Theta` and the unphased incidence map have exactly the same
singular values on the generic block.  No arbitrary-coefficient operator
saving can come from equidistribution of `Theta^2`.

The principal-character hyperplanes have explicit `m_1=q^(-1)` factors.
They are degenerate channels to be separated, not evidence of generic
phase cancellation.

## 3. The cubic target after gauge removal

For Mellin coefficients `c_chi`, put

`d_chi=m_chi c_chi`.                                  `(JC8)`

The exact cubic output is simply

`T_f(eta)=sum_(chi_1chi_2chi_3=eta)prod_i d_(chi_i)`
`        =(d*d*d)(eta)`.                              `(JC9)`

Equivalently, on a nonprincipal output,

`T_f(eta)=m_eta(B_Theta(c tensor c tensor c))(eta)`.   `(JC10)`

Formula `(JC9)` is just the Mellin transform of the pointwise cube
`(U_qf)^3`.  The hard information is not a pseudorandom Jacobi kernel; it
is the relative position of the structured subspace

`D_m M(P_I ell^2(G))`                                 `(JC11)`

inside the character group, where `M` is Mellin transform and `D_m` is
the Gauss-phase multiplier.

## 4. Consequences for proposed literature routes

Unweighted equidistribution of normalized Jacobi sums cannot imply
`(JCR3-mu)`.  On the generic block the entire phase can be absorbed into
the coefficient vectors by unitary diagonal maps.  A theorem that is
uniform for arbitrary `ell^2` coefficients sees exactly the ordinary
triple convolution norm after this gauge change.

A useful theorem must instead retain the physical interval subspace in
`(JC11)`.  Equivalent formulations are:

1. a restriction theorem for ordinary triple convolution on the
   Gauss-rotated Mellin image of `I`;
2. the reciprocal-fiber principal-angle theorem;
3. the connected Schur-cube estimate before absolute values.

This also sharpens the arithmetic-geometry catalog audit.  Tannakian
invariant projectors remain useful for separating constant summands, but
the squared Jacobi phase itself supplies no generic spectral gap.

## 5. Relation to the shared-twist orbit

The Gauss multiplier `D_m` in `(JC11)` is exactly the arithmetic part that
prevents the interval orbit from reducing to elementary multiplicative
product energy.  The subsequent additive twist becomes the Gauss--Hankel
kernel in `(MO3)`.  Thus the two exact normal forms agree:

- Jacobi gauge removal leaves a rotated short-support subspace;
- Mellin shared-twist compression pairs that subspace through a fixed
  Gauss--Hankel unitary.

OpenAI Euclidean geometry can record these subspaces and shared labels;
it cannot replace `D_m` by independent random phases without proving an
arithmetic universality theorem such as `(AKC_theta)`.

## 6. Verification and status

`verify_jacobi_coboundary_gauge.py` checks `(JC2)--(JC10)` directly over
small prime fields and compares the complete singular spectra of
`B_Theta` and `C_3` on the generic block.

This audit corrects the interpretation of the Mellin--Jacobi route.  It
does not prove `(JCR3-mu)`, `(AKC_theta)` or the Li--Liu spectral
hypothesis.
