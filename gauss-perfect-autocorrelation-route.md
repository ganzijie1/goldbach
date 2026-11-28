# Gauss Perfect-Autocorrelation Route

## 1. The phase-sensitive spectrum

Let `q` be prime, `G=F_q^*`, `d=q-1`, and let the character group be
`Ghat`.  Include the principal character and set

`tau(chi)=sum_(x in G) chi(x)e(x/q)`.                    `(GPA1)`

For every multiplicative character `psi`, character orthogonality gives

`sum_(chi in Ghat) tau(chi psi) bar(tau(chi))`

` =d^2 1_(psi=1)`.                                     `(GPA2)`

Thus the complete Gauss sequence has perfect cyclic autocorrelation.  Its
character-group Fourier transform is

`sum_chi tau(chi)bar(chi(a))=d e(a/q)`, `a in G`.        `(GPA3)`

The transformed magnitude is exactly constant.  Strictly speaking the
original sequence is not a constant-amplitude CAZAC sequence: the principal
value has magnitude one while every nonprincipal value has magnitude
`sqrt(q)`.  The correct statement is perfect autocorrelation plus a flat
dual magnitude.

## 2. Exact rewrite of the remaining covariance

For any character-indexed vector `Z`, define

`Zhat(a)=sum_chi Z(chi)bar(chi(a))`.                     `(GPA4)`

Expanding the Gauss sum gives

`sum_chi tau(bar(chi))Z(chi)`

` =sum_(a in G)e(a/q)Zhat(a)`.                          `(GPA5)`

Consequently `(GPC-R)` is a single additive Fourier coefficient of the
multiplicative inverse transform of the linked Ratios vector.  This is a
phase-sensitive spectral formulation; unlike an ordinary singular-value
spectrum, it retains the phases that distinguish the target.

There is also an exact shift-correlation identity.  Put

`W(chi)=tau(bar(chi))Z(chi)`.  Then

`|sum_chi W(chi)|^2`

` =sum_psi sum_chi W(chi psi)bar(W(chi))`.               `(GPA6)`

For `Z=1`, `(GPA2)` cancels every nontrivial shift and `(GPA6)` is exact at
the natural scale.  For the actual `Z`, proving cancellation requires a
weighted Gauss-derivative correlation

`sum_chi tau(bar(chi psi))bar(tau(bar(chi)))`

` *Z(chi psi)bar(Z(chi))`.                              `(GPA7)`

This is a sixth/eighth-order linked Dirichlet-polynomial object after
expansion.  It is a legitimate higher-moment target, but not a free
consequence of `(GPA2)`.

## 3. Tensor powers do not create a gap

For `k` independent character coordinates, autocorrelations and Fourier
transforms factor.  The dual magnitude is `d^k`, while the normalized
Strassen root is still one.  Hence tensor powers preserve the perfect phase
code but do not contract it.

The aligned choice

`Z(chi)=bar(tau(bar(chi)))`

saturates the natural norm.  Therefore no coefficient-free inequality can
follow from `(GPA2)--(GPA3)`.  Any saving must use the numerator/reciprocal
origin of `Z`, the exact main-term subtraction, or a new arithmetic estimate
for `(GPA5)` or `(GPA7)`.

## 4. A usable new spectral target

The phase-sensitive alternative to ordinary positive tensor spectra is:

`|sum_(a in G)e(a/q)Zhat(a)|`

` <=q^(-omega) sqrt(q) ||Z||_2`,                        `(GAF-R)`

after the exact diagonal/swapped projection and with the normalization used
in `(GPC-R)`.  Equivalently, one may prove a costed aggregate bound for the
weighted shifts `(GPA7)` whose off-diagonal cancellation beats the diagonal
term by the required Mellin exponent.

`(GAF-R)` is not yet proved.  Its advantage is diagnostic: it identifies the
missing spectral datum as the angle of the linked Ratios vector against the
flat additive phase `e(a/q)`, rather than another singular value of the
already flat Kloosterman operator.

## 5. Verification

`verify_gauss_perfect_autocorrelation.py` checks `(GPA2)--(GPA6)`, the flat
dual magnitude, tensor factorization and the aligned saturation examples for
prime moduli.
