# Positive-R Negative-Alpha Character Modulation

## 1. Boundary residue and characters

On `v(R)=m>0`, `v(alpha)=-1`, the cutoff selects

`Y=-r`, `r=c_11/b_12 in k^x`,                      `(PRNAD1)`

as proved in `positive-R-boundary-satake-channel.md`.  Write

`alpha=varpi^(-1)a`, `R=varpi^mR_0`.

After central-beta normalization, the unit-character factors from the
complete ledger are

`bar(nu)(a)theta(R_0)xi(Y)`,                          `(PRNAD2)`

with `nu,theta` as in
`positive-R-resonant-character-diagonalization.md`.  The spherical
Whittaker factor is the radial coefficient `W_m` and is independent of
`a,R_0` and the residue representative.

## 2. Exact orthogonality

The complete residue kernel at fixed `m,r` is therefore

`B_m(r)=W_m xi(-r)`

` *[sum_(a in k^x)bar(nu)(a)]`

` *[sum_(R_0 in k^x)theta(R_0)]`.                    `(PRNAD3)`

Multiplicative orthogonality gives

`B_m(r)=0` unless both `nu` and `theta` are principal. `(PRNAD4)`

In the exceptional principal-principal case,

`B_m(r)=(q-1)^2W_m xi(-1)xi(r)`.                     `(PRNAD5)`

Thus the positive-R negative-alpha boundary is a single multiplicative
modulation in the BFW projective coordinate.  In Mellin labels it is the
unitary translation `chi -> chi bar(xi)`, not a scalar diagonal.  Its
radial Satake series is the exact multiplier
`L_p(1/2+a,sigma tensor theta)-1` by
`positive-R-boundary-satake-resummation.md`; hence it adds no dense crossing
or power loss.  The relabeling and fixed scalar still have to be assigned
in the exact BFW/residue comparison.

Combined with `positive-R-resonant-character-diagonalization.md`, this
reduces every identified positive-R projective incidence to a norm-one
character relabeling.  No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`,
projected Li--Liu hypothesis, or Goldbach theorem is claimed.

## 3. Verification

`verify_positive_R_negative_alpha_diagonalization.py` exhausts all
character triples and projective residues over sampled prime fields and
checks `(PRNAD3)--(PRNAD5)` directly.
