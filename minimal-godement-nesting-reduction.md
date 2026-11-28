# Minimal Godement Nesting Reduction

## 1. Yang's minimal section is a nested maximal section

For the minimal Eisenstein representation

`pi=chi_1|.|^(nu_1) boxplus chi_2|.|^(nu_2)`

`   boxplus chi_3|.|^(nu_3)`,                         `(MGNR1)`

Yang equations `(e5.1)--(e5.3)` write the section as

`f(g)=chi_1(det g)|det g|^(1+nu_1)`

` *int_(GL_2) Phi_(2x3)((0,g')g) h(g'^(-1))`

`       *chi_1(det g')|det g'|^(3/2+nu_1) dg'`,      `(MGNR2)`

where `h` is itself the `GL(2)` principal-series Godement section produced
from `Phi_(1x2)`.  Thus `(MGNR2)` is exactly Yang's maximal-parabolic
Godement construction with the inner cuspidal vector replaced by a
principal-series vector.  No formal limit from a cuspidal representation is
needed.

## 2. Exact insertion of the BFW matrix test

For a local BFW/Han--Wu test `Psi in S(Mat_2(F))`, define

`E(Psi)([c_0|C])=1_(O^2)(c_0)Psi(C)`.                `(MGNR3)`

As already proved for the maximal section, this is an isometric embedding.
On the standard Levi `iota(a)=diag(1,a)`, one has

`(0,g')iota(a)=(0,g'a)`,                              `(MGNR4)`

and hence

`E(Psi)((0,g')iota(a))=Psi(g'a)`.                    `(MGNR5)`

Substituting `(MGNR5)` into `(MGNR2)` gives

`f_Psi(iota(a))=c(a) int_(GL_2)Psi(g'a)h(g'^(-1))m(g')dg'`. `(MGNR6)`

This is literally the same full-group Godement--Jacquet convolution used
in the conductor audit.  The only difference is that `h` now belongs to
the unramified principal series `chi_2 boxplus chi_3` rather than to a
cuspidal `GL(2)` representation.

## 3. Consequence at the conductor

At the central minimal specialization all three characters are trivial and
the inner `GL(2)` vector is unramified.  The BFW local calculation and the
Sakellaridis torus--Kuznetsov transfer are representation-uniform on the
unramified tempered spectrum; the Satake dependence occurs only in the
outer relative character and the positive radial factor already included
in the full transfer.

Therefore the conductor-local minimal section has the same Gram-normalized
crossing

`T_q=(q-1)^(-1)P B_1P`.                              `(MGNR7)`

No new maximal-to-minimal conductor lemma is required.  This conclusion
uses the full `(CMEU_q)` theorem, not merely the section-level identity
`(MGNR6)`.

At an unramified good place, nesting the outer character `chi_1` with the
two inner Satake characters `chi_2,chi_3` gives the three parameters of the
minimal `GL(3)` principal series.  Its standard local factor is therefore

`prod_(i=1)^3 prod_(r=1)^2`

` (1-p^(-s)alpha_i beta_r)^(-1)`,                    `(MGNR8)`

the same factor used in the translated Whittaker sample theorem.  The
good-prime Casselman--Shalika filters consequently remain applicable.

## 4. What this closes and what remains

This reduction closes the **representation mismatch at finite local
places**:

1. the BFW `Mat_2` test enters Yang's minimal section through the same
   last-two-column embedding;
2. the conductor relative character is still `(MGNR7)`;
3. the unramified nested Satake data is exactly the `E_3` data used by the
   Rankin--Selberg energy estimate.

It does not prove the global test comparison `(YHCI)`.  Two substantive
interfaces remain:

1. at infinity, the nested minimal Godement section induced by the explicit
   matrix test must give Yang's Type-I weight and the actual smooth
   Poisson/Mellin coefficient simultaneously;
2. globally, Yang's singular, degenerate and residual distributions for
   this section must equal Han Wu's `DG+DS` distribution before the central
   zeros are used.

These are now the precise contents of `(YHCI)`.  The finite conductor and
good-prime representation types are no longer part of that gap.

The first item is sharpened in
`archimedean-minimal-godement-multiplier-target.md`: after standard local
`L`-factors are removed, compute the two parity multipliers
`m_epsilon(lambda)` in `(AMGM)`.  Holomorphic nonvanishing and at-most-
exponential inverse growth are sufficient, because the prescribed BHKM
weight has Gaussian vertical decay and can absorb the inverse multiplier
inside the existing Mellin right inverse.

## 5. Sources and verification

- L. Yang, *Spectral Reciprocity: A Fourier--Analytic Approach*, equations
  `(e5.1)--(e5.3)` and Theorem A.
- Y. Sakellaridis, the split-torus/Kuznetsov transfer and relative-character
  matching.

`verify_minimal_godement_nesting_reduction.py` checks the exact block
embedding and nested/full-group convolution over finite matrix models, the
three-by-two Euler-factor count and the conductor normalization.  The
Archimedean and global distribution comparisons are not numerically
certified.
