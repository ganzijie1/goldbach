# BFW--Jacquet Projective Coordinate

## 1. Source-side conductor-one variables

In Section 4.2.1 of Balkanova--Frolenkov--Wu, the regular residue of the
dual matrix weight contains

`chi(((1+x)(1-xu))/(x(1-(1+x)u))) chi_0(u)^(-1)`.     `(BJPC1)`

Their consecutive changes of variables are equivalent on the regular
residue field locus to

`X=x`, `u=(1+x+y)^(-1)`.                              `(BJPC2)`

They turn `(BJPC1)` into

`chi((1+x)(1+y)/(xy)) chi_0(1+x+y)`

` =A_chi(x)A_chi(y)chi_0(1+x+y)`,                     `(BJPC3)`

where `A_chi(t)=bar(chi)(t)chi(t+1)`.  This is the
source-level origin of the two shifted-character factors in the published
finite BFW crossing.

## 2. The projective coordinate in the translated matrix

For the translated BFW matrix of
`bfw-first-column-cutoff-collapse.md`, reduction modulo `varpi` gives

`c_11=z u(1+X)`,

`b_12=varpi C_12=z(1-u(1+X))`.                        `(BJPC4)`

Hence the projective ratio governing the corrected Jacquet lattice is

`r=c_11/b_12=u(1+X)/(1-u(1+X))`.                      `(BJPC5)`

Under the exact BFW substitution `(BJPC2)`, this becomes

`r=(1+x)/y`.                                          `(BJPC6)`

The first-ramified lattice incidence `(BJLI5)` is

`a(r+Y)=rho`,                                         `(BJPC7)`

and therefore selects

`a=rho y/(1+x+yY)`                                    `(BJPC8)`

whenever the denominator is nonzero.  Its Jacquet additive phase remains
`e_p(-a)`.

## 3. Exact remaining mismatch

Equations `(BJPC3)` and `(BJPC8)` put the BFW character chart and the
Jacquet moving-lattice chart in common variables.  They also expose what
is not yet proved.  The published BFW kernel contains

`A_chi(x)A_chi(y)chi_0(xy-1)`,

or, after Gauss expansion,

`bar(chi_0)(a)e_p(-a)A_chi(x)Ahat_chi(ax)`.

At this stage the corrected Jacquet calculation has produced `e_p(-a)`
and the exact selector `(BJPC8)`.  The subsequent modules
`integral-jacquet-generic-gauss-vanishing.md`,
`integral-jacquet-nonunit-support-vanishing.md`, and
`integral-jacquet-conductor-matched-fourier.md` evaluate the remaining
Whittaker shells and extract a separate `g=0` phase `e_p(beta Yt)`.  It is
an additive shell contribution, not a factor multiplying the `g=-1`
phase.  Yang (7.4) gives multiplicative Tate weights to both outer
variables, so the still-open step is to evaluate the shell recombination,
track those weights and the matrix-test characters, and only then test a
`t=ax` identification with the BFW conjugations.  In particular, setting
`Y=1` is not a valid shortcut.

The divisor `1+x+yY=0` is likewise a genuine Jacquet lattice-jump divisor.
It may be projected as a boundary term only after the `(rho,Y)` transform
is evaluated and its rank is known.

No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 4. Verification

`verify_bfw_jacquet_projective_coordinate.py` exhausts regular tuples over
sampled prime fields and checks `(BJPC2)--(BJPC8)`, including the original
BFW rational factor, both shifted factors, the projective ratio and the
lattice-selected value of `a`.

## 5. Source

O. Balkanova, D. Frolenkov and H. Wu, *On Weyl's Subconvex Bound for
Cube-Free Hecke Characters: Totally Real Case*, arXiv:2108.12283,
Section 4.2.1 and pages 38--39 of the arXiv PDF.
