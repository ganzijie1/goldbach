# Positive-R Resonant Character Modulation

## 1. Characters from the complete ledger

After central-beta normalization, write the unit characters contributed
by the alpha, R and y variables as follows:

`nu=xi omega' omega_sigma`,

`theta=chi xi omega'`.                                `(PRRCD1)`

On either positive-R resonance `(g,m)=(0,1),(1,2)`, the exceptional
projective evaluation in
`positive-R-resonant-plane-reduction.md` has, up to radial and Haar
scalars, the finite character kernel

`E(r)=sum_(a,R in k^x)`

` bar(nu)(a)bar(xi)(a)theta(R)xi(R-ar)`,              `(PRRCD2)`

where `r=c_11/b_12 in k^x` and characters are extended by zero at zero.
The two resonances have different spherical radial coefficients but the
same residue-character geometry.

## 2. Exact separation

Set `R=aru`.  Since `a,r` are nonzero, this is a bijection in `R`, and
`(PRRCD2)` becomes

`E(r)=(theta xi)(r)`

` *[sum_(a in k^x)bar(nu)(a)theta(a)]`

` *[sum_(u in k)theta(u)xi(u-1)]`.                   `(PRRCD3)`

The first bracket is multiplicative orthogonality.  Therefore

`E(r)=0` if `theta!=nu`,                              `(PRRCD4)`

and, if `theta=nu`,

`E(r)=(q-1)J(theta,xi)(theta xi)(r)`,                 `(PRRCD5)`

where

`J(theta,xi)=sum_u theta(u)xi(u-1)`.

Thus every potentially shifted positive-R resonance is either zero or a
single multiplicative modulation of the BFW projective coordinate `r`.
If `M_eta f(r)=eta(r)f(r)`, then the multiplicative Mellin transform sends
it to the unitary label translation

`fhat(chi) -> fhat(chi bar(eta))`.                    `(PRRCD6)`

It is a norm-one monomial operator, not a scalar diagonal factor.  It
cannot create a dense crossing matrix, but its character relabeling must
be included in any exact comparison with the BFW kernel.

In the labels of `(PRRCD1)`, the nonzero selection rule is

`chi|_(O^x)=omega_sigma|_(O^x)`.                      `(PRRCD7)`

The radial coefficients and Jacobi scalar may still contribute to the
outside synthesis Gram or residual normalization.  This note proves a
single character modulation, not its cancellation or identity action.

The positive-R negative-alpha channel from
`positive-R-boundary-satake-channel.md` remains a separate Satake boundary
audit.  No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 3. Verification

`verify_positive_R_resonant_character_diagonalization.py` exhausts all
multiplicative-character triples and all `r in k^x` over sampled prime
fields, checking `(PRRCD2)--(PRRCD5)` directly.
