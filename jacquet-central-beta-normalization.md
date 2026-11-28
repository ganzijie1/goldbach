# Jacquet Central-Beta Normalization

## 1. Scale-free Jacquet variables

On the regular set `beta,rho!=0`, define

`alpha=gamma/beta`, `R=rho/beta`.                     `(JCBN1)`

Then the corrected Jacquet matrix factors as

`H(beta,gamma;rho,y)=beta H_0(alpha,R;y)`,

`H_0=[[-y,1],[R-alpha y,alpha]]`, `det H_0=-R`.        `(JCBN2)`

The first-column vector and Whittaker argument become

`q=(-alpha,R-alpha y)^t`,

`HC^(-1)=beta H_0C^(-1)`.                             `(JCBN3)`

Thus the moving-lattice cutoff depends on `alpha,R,y,C`, not separately
on `beta`.  For unramified `sigma`, central equivariance gives

`W_sigma(HC^(-1))=omega_sigma(beta)W_sigma(H_0C^(-1))`. `(JCBN4)`

## 2. Exact beta Tate factor

Insert `(JCBN1)` into the scalar ledger `(YJCL7)`.  The inducing character
becomes `chi(R)` and is independent of `beta`.  Since

`d gamma=|beta|d alpha`, `d^x rho=d^x R`,

and additive `d beta=|beta|d^x beta`, the complete beta-dependent factor
is

`int_(F^x) nu(beta)|beta|^k bar(psi)(beta alpha)d^x beta`, `(JCBN5)`

where

`nu=xi omega' omega_sigma`,

`k=2s-lambda+1/2`.                                    `(JCBN6)`

For `alpha!=0`, the change `u=beta alpha` gives the exact scaling law

`(JCBN5)=nu(alpha)^(-1)|alpha|^(-k)`

` *int_(F^x)nu(u)|u|^k bar(psi)(u)d^x u`.             `(JCBN7)`

The last integral is a row-diagonal local Tate/Gauss factor.  After its
extraction, the shell variable is `alpha=gamma/beta`; beta does not create
a separate crossing operator.

## 3. Correct scope of the shell results

The shell calculations in
`jacquet-lattice-shell-classification.md` and the subsequent vanishing
modules may therefore be read scale-freely after replacing

`gamma -> alpha`, `rho -> R`, `beta -> 1`.             `(JCBN8)`

Their assumption that the normalized diagonal variable is a unit is the
condition `R in O^x`, not separate unit conditions on the original
`beta,rho`.  The beta radial direction is closed by `(JCBN7)`.  The
subsequent negative- and positive-R modules classify `v(R)!=0`; their
surviving character modulations are composed with the BFW kernel in the
two twisted-kernel modules.

On the first ramified normalized shell `alpha=varpi^(-1)a`, `(JCBN7)`
also explains how the additive phase and the beta character combine into
the multiplicative Mellin weight in `a`.  Exact orientation still depends
on the identifications of `nu`, the inducing character `chi`, and the BFW
input/output labels.

No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 4. Verification

`verify_jacquet_central_beta_normalization.py` checks `(JCBN1)--(JCBN4)`
over sampled prime fields, verifies all determinant and first-column
identities, and checks the beta exponent `k` after both Jacobian factors.
