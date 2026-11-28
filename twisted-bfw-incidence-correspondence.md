# Twisted BFW Incidence Correspondence

## 1. The output-dependent shell family

Let `lambda=xi` index the BFW shifted-character row, let `chi_0` index
the matrix-test column, and let `kappa` be the fixed maximal-parabolic
inducing character.  The complete Yang--Jacquet ledger gives

`psi=chi_0 bar(kappa)`, `eta=lambda^2 delta`,

`delta=kappa omega'`.                                  `(TBIC1)`

The fixed shift `chi_0->chi_0 bar(kappa)` is a column permutation.  We
absorb it into the column label `psi` below.

Using the kernel in
`twisted-bfw-projective-modulation-kernel.md`, define

`M_delta(lambda,psi)=T(lambda,psi;lambda^2 delta)`.
                                                               `(TBIC2)`

The dependence of `eta` on the output label is precisely why separate
row-wise unitary modulations do not imply equality of singular spectra.

## 2. Double Mellin reduction

Let `Omega` be the set of pairs `(x,y) in k^2` for which

`x y (1+x)(1+y)(1+x+y)!=0`.

For `(x,y) in Omega`, put

`s=1+x+y`,

`r=(1+x)/y`,

`Phi=(1+x)^3(1+y)/(x y^3)`.                            `(TBIC3)`

Collecting the powers of `lambda`, `psi` and `delta` in `(TBIC2)`
gives the exact identity

`M_delta(lambda,chi_0)`

` =sum_((x,y) in Omega) delta(r)lambda(Phi)psi(s)`.     `(TBIC4)`

Define the finite incidence operator

`B_delta(t,s)`

` =sum_((x,y) in Omega; Phi(x,y)=t; 1+x+y=s) delta(r)`. `(TBIC5)`

If `F(lambda,t)=lambda(t)` is the unnormalized multiplicative Mellin
matrix, then

`M_delta=F B_delta F^T`.                               `(TBIC6)`

Both `F/sqrt(q-1)` and `F^T/sqrt(q-1)` are unitary up to the harmless
character-inversion permutation.  Consequently

`sing(M_delta)=(q-1)sing(B_delta)`.                     `(TBIC7)`

Deleting the principal character on both sides is exactly the same as
compressing `B_delta` away from the constant vectors.  If `P` is the
orthogonal projection onto mean-zero functions on `k^x`, then

`||P_0 M_delta P_0||=(q-1)||P B_delta P||`.            `(TBIC8)`

## 3. A one-parameter algebraic correspondence

The change `(x,y)->(r,s)` is birational on the regular support:

`y=s/(r+1)`,

`x=(rs-r-1)/(r+1)`.                                   `(TBIC9)`

In these coordinates,

`Phi=r^3(r+1+s)/(rs-r-1)`.                            `(TBIC10)`

For each fixed `r`, this is the projective linear transformation

`s -> [r^3 s+r^3(r+1)]/[r s-(r+1)]`,                  `(TBIC11)`

represented by

`G_r=[[r^3,r^3(r+1)],[r,-(r+1)]] in PGL_2(k)`.        `(TBIC12)`

Thus `B_delta` is the character-weighted pushforward of an explicit
rational correspondence between two multiplicative lines.  A formerly
proposed sharp geometric strengthening was

`||P B_delta P||<=2sqrt(q)`                            `(TBIC-R)`

for the shell characters `delta` allowed by the global ledger.  This
inequality is false even in the target specialization `delta=1`: the exact
integer certificate in `twisted-bfw-ramanujan-counterexample.md` gives
`||P B_1P||>2sqrt(113)`.

This formulation opens a non-elementary route through the projective
permutation representation of `PGL_2(k)`.  The mean-zero projective line
is its Steinberg representation, and `B_delta` is a boundary compression
of the group-algebra element `sum_r delta(r)rho(G_r)`.  The viable
replacement is a square-root estimate with a larger constant, or an
estimate for the complete shell sum in which boundary channels may cancel
the regular block.  Pointwise Weil bounds alone give neither statement.

## 4. Finite-field diagnostic

The corrected matrix construction is evaluated by
`diagnose_twisted_bfw_spectrum.py`.  Its output is diagnostic only; the
exact identities `(TBIC4)--(TBIC12)` do not depend on a numerical norm
experiment.

The exact reduction `(TBIC4)--(TBIC10)` is proved independently of this
diagnostic and remains valid after the falsification of `(TBIC-R)`.  No
full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected
Li--Liu hypothesis, or Goldbach theorem is claimed.

## 5. Verification

`verify_twisted_bfw_incidence_correspondence.py` exhausts all character
labels and regular pairs over sampled prime fields.  It checks the
rational coordinate formulas, `(TBIC4)` entry by entry, the matrix
factorization `(TBIC6)`, and the singular-value scaling `(TBIC7)--(TBIC8)`.
`diagnose_twisted_bfw_spectrum.py` produces the separate numerical norm
diagnostic.
