# Twisted BFW `PGL_2`--Steinberg Reduction

## 1. Correct target characters

The varying BFW row character is Yang's outer character `lambda=xi`.
The maximal-parabolic inducing character `kappa=chi` is fixed.  Hence the
surviving projective shell has

`psi=chi_0 bar(kappa)`,

`eta=kappa omega' lambda^2`.                           `(TPSR1)`

After the fixed column relabeling and with `delta=kappa omega'`, the
output-dependent family is `T(lambda,psi;lambda^2 delta)`.  In the target
specialization `pi=1 boxplus f`, `omega'=1`, one has `delta=1`.

## 2. Projective matrix family

Let

`G_r=[[r^3,r^3(r+1)],[r,-(r+1)]]`,                   `(TPSR2)`

for `r in k^x`, `r!=-1`.  Its determinant is

`det G_r=-r^3(r+1)^2`,                                `(TPSR3)`

and its projective action is

`G_r.s=r^3(s+r+1)/(rs-r-1)`.                         `(TPSR4)`

This is exactly the corrected incidence coordinate `Phi` in
`twisted-bfw-incidence-correspondence.md`.

Let `rho` be the permutation representation of `PGL_2(k)` on
`ell^2(P^1(k))`, and define the nonabelian Fourier coefficient

`U_delta=sum_(r!=0,-1)delta(r)rho(G_r)`.               `(TPSR5)`

The regular finite kernel `B_delta(t,s)` is precisely the compression of
`U_delta` to input and output coordinates `s,t in k^x`.  The excluded
conditions have a projective meaning: `rs-r-1=0` maps to infinity and
`s+r+1=0` maps to zero.

## 3. Steinberg compression

The projective permutation representation splits as

`rho=1 direct_sum St`,                                `(TPSR6)`

where `St` is the `q`-dimensional Steinberg representation.  Extending a
mean-zero function on `k^x` by zero at `0,infinity` places it inside
`St`.  Therefore

`||P B_delta P||<=||sum_(r!=0,-1)delta(r)St(G_r)||`.  `(TPSR7)`

The formerly proposed local Ramanujan estimate `(TBIC-R)` would follow
from the stronger nonabelian Fourier estimate

`||sum_(r!=0,-1)delta(r)St(G_r)||<=2sqrt(q)`.          `(TPSR-R)`

Both sharp estimates are false at `q=113`, `delta=1`; `(TPSR7)` and the
integer compression certificate in
`twisted-bfw-ramanujan-counterexample.md` give a rigorous counterexample.
The representation-theoretic reduction itself remains exact.

## 4. Bruhat coordinates and current frontier

On the big Bruhat cell, the two unipotent coordinates of `G_r` are

`a/c=r^2`, `d/c=-(r+1)/r`.                            `(TPSR8)`

Thus additive Fourier matrix coefficients of `(TPSR5)` reduce to mixed
quadratic/reciprocal sums in `r`, a Salié--Kloosterman type family.  This
is the right interface for Steinberg harmonic analysis and Pascadi's
nonabelian Fourier framework.

The available Pascadi theorem explains the representation and
amplification mechanism but does not supply a sharp constant for this
curve.  The earlier diagnostics through `q=43` missed the first certified
failure at `q=113`.  The correct open local problem is now a uniform
`C sqrt(q)` estimate with an admissible constant, together with the exact
boundary-channel recombination required by the global application.

The false `(TPSR-R)` and `(TBIC-R)` are not global Li--Liu hypotheses.
No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 5. Source and verification

- A. Pascadi, *Non-Abelian Amplification and Bilinear Forms with
  Kloosterman Sums*, arXiv:2511.08445, projective permutation
  representation, prime-level Steinberg complement and nonabelian Fourier
  coefficient framework.

`verify_twisted_bfw_pgl2_steinberg_reduction.py` checks the projective
matrices, the exact compression identity, the constant/Steinberg
splitting and `(TPSR7)` over sampled prime fields.
