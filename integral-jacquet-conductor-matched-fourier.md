# Integral Jacquet Conductor-Matched Fourier Coordinate

## 1. The surviving integral shell

The formulas retain a unit beta representative.  Their scale-free shell
variables are `alpha=gamma/beta`, `R=rho/beta` after the beta Tate
normalization in `jacquet-central-beta-normalization.md`.

After the higher-shell vanishings, set

`gamma=a`, `y=Y`, `rho=aY+varpi r`,                  `(IJCF1)`

where `a,Y,beta,rho` are units and `r in O`.  Modulo `varpi`, put

`E=a c_11-rb_12`.                                    `(IJCF2)`

For `D=HC^(-1)`, the relevant entries are

`D_12=beta(varpi^(-1)Yb_12+c_11)/Delta`,

`D_21=varpi(r c_22-a b_21)/Delta`,

`D_22=(-rb_12+a c_11)/Delta`.                        `(IJCF3)`

## 2. The vanishing divisor

If `E=0 mod varpi`, then `D_22 in varpi O`.  Moreover

`r c_22-a b_21=a Delta/b_12 mod varpi`,              `(IJCF4)`

which is a unit, so `v(D_21)=1`.  The bottom row has positive common
valuation.  As in `integral-jacquet-nonunit-support-vanishing.md`, the
right-Iwasawa diagonal ratio is anti-dominant and

`W_sigma(D)=0`.                                       `(IJCF5)`

Thus the apparent pole `E=0` is removed by spherical Whittaker support.

## 3. The conductor-matched Fourier coordinate

If `E!=0 mod varpi`, then `D_22` is a unit.  Right `GL_2(O)` reduction
gives

`W_sigma(D)=psi(D_12/D_22)`

` =e_p(beta Yb_12/E)`.                                `(IJCF6)`

The integral part of `D_12/D_22` is invisible to the conductor-`O`
additive character.  Define

`t=b_12/E in k^x`.                                    `(IJCF7)`

As `r` ranges over
`k-{a c_11/b_12}`, `(IJCF7)` is a bijection onto `k^x`, with inverse

`r=a c_11/b_12-1/t`.                                  `(IJCF8)`

Under this projective change, `(IJCF6)` becomes

`W_sigma(D)=e_p(beta Yt)`.                             `(IJCF9)`

This is an additive Fourier coordinate in the conductor-matched `g=0`
contribution.  It must not be multiplied formally by the phase `e_p(-a)`
from the disjoint `g=-1` shell: the two valuation shells are additive
pieces of the Jacquet integral.  The remaining exact task is to track the
multiplicative Tate and matrix-test characters through
`(IJCF7)--(IJCF8)` and determine whether the two shell contributions
recombine into the BFW kernel, or whether one belongs to the projected
residual sector.  Only after that recombination may one identify a BFW
frequency such as `t=ax` with the required conjugations.

No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 4. Verification

`verify_integral_jacquet_conductor_matched_fourier.py` checks the exact
matrix entries, the support-zero divisor identity, the unit-cell
right-Iwasawa phase coefficient, and the projective bijection
`r <-> t` over sampled prime fields and rational `p`-adic lifts.
