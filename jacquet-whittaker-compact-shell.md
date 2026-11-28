# Jacquet Whittaker Compact Shell

## 1. Setup

The direct calculation retains a unit representative `beta` and the
original `gamma,rho`.  Its scale-free shell variables are
`alpha=gamma/beta`, `R=rho/beta` as in
`jacquet-central-beta-normalization.md`; unit beta makes the displayed
valuation statements identical to the normalized ones.

Retain the conductor-one regular matrix

`C=[[c_11,varpi^(-1)b_12],[varpi b_21,c_22]]`,

where `c_11,b_12,b_21,c_22` and

`Delta=c_11c_22-b_12b_21`                           `(JWCS1)`

are units.  On the first ramified Jacquet shell put

`gamma=varpi^(-1)a`, `y=varpi Y`,

with `a,beta,rho` units.  The lattice cutoff is the incidence

`a(c_11+b_12Y)=b_12rho mod varpi`.                    `(JWCS2)`

Let

`H=[[-beta y,beta],[rho-gamma y,gamma]]`,

and consider the remaining spherical `GL_2` Whittaker argument

`D=HC^(-1)`.                                          `(JWCS3)`

## 2. Exact entries

Set

`S=c_11+b_12Y`, `T=b_21+c_22Y`.

Direct inversion gives

`D_11=-beta varpi T/Delta`,

`D_12=beta S/Delta`,

`D_21=(rho c_22-aT)/Delta`,

`D_22=varpi^(-1)(-rho b_12+aS)/Delta`.                `(JWCS4)`

The incidence `(JWCS2)` makes `D_22` integral.  It also forces `S` to be
a unit.  Finally,

`(rho c_22-aT)S`

` =rho Delta mod varpi`,                              `(JWCS5)`

because `aS=b_12rho` modulo `varpi`.  Thus `D_21` is a unit.  Equations
`(JWCS4)` give

`v(D_11)>=1`, `v(D_12)=v(D_21)=0`, `v(D_22)>=0`,

while

`det D=det H/det C=-beta rho/Delta`                   `(JWCS6)`

is a unit.  Therefore

`D=HC^(-1) in GL_2(O)`.                               `(JWCS7)`

## 3. Whittaker consequence

Let `W_sigma` be the normalized spherical Whittaker newvector of the
unramified `GL_2` representation `sigma`.  Right `GL_2(O)` invariance and
`W_sigma(I_2)=1` imply on every regular first-ramified incidence fiber

`W_sigma(HC^(-1))=1`.                                 `(JWCS8)`

Hence the regular first shell is representation-independent.  No Satake
coefficient survives, and the shell-index concern in
`ramified-whittaker-gauss-shell.md` is resolved for this concrete channel.
The conclusion uses both the lattice cutoff and unit determinant; it does
not extend to nonregular matrices or to deeper Jacquet shells.

This closes the spherical-Whittaker part of the regular conductor-one
comparison.  The remaining `(GJH_p)` work is the exact multiplicative
Tate sum in `(rho,Y)`, its match with the two BFW shifted factors, and the
rank of the excluded/nonregular divisors.  No full `(GJH_p)`,
`(MEU_p^diag)`, `(THCC)`, projected Li--Liu hypothesis, or Goldbach
theorem is claimed.

## 4. Verification

`verify_jacquet_whittaker_compact_shell.py` constructs regular rational
`p`-adic lifts, imposes `(JWCS2)`, multiplies `HC^(-1)` directly, and
checks `(JWCS4)--(JWCS7)`, including the residue identity `(JWCS5)` and
all entry valuations.
