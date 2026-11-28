# Archimedean Cauchy Gram Whitening

## 1. The varying real-place family

For each basis vector in the determinant/scale register, the real-place
test is obtained from one fixed multiplicative Schwartz function by a
dilation `a`, with

`1 <= a <= U^C`                                             `(ACGW1)`

for a fixed `C`.  Its Mellin transform is

`F_a(z)=a^z F(z)`.                                          `(ACGW2)`

The nested real Godement section and Yang's Type-I local periods multiply
this by a fixed meromorphic Gamma matrix `M(z,nu,s)`.  The matrix size and
the orders of all poles near `(nu,s)=0` are independent of `U`; the test
register enters only through the diagonal dilation matrix

`D_(nu,s)=diag(a_r^(ell(nu,s)))`,                            `(ACGW3)`

where `ell` is one of finitely many fixed real linear forms.

This description follows directly from Mellin covariance of dilation and
from the fact that the Archimedean Schwartz functions in Yang's nested
Godement construction are fixed.  No value of the vector-dependent
multiplier in `(AMGM)` is required for the norm statement below.

## 2. Shrinking-polydisc bounds

Put

`epsilon_U=c/log(2U)`.                                      `(ACGW4)`

On `|Re ell(nu,s)|<=C_0 epsilon_U`, equations `(ACGW1)--
(ACGW3)` give

`||D_(nu,s)||, ||D_(nu,s)^(-1)|| <= exp(C C_0 c)`.           `(ACGW5)`

For every fixed multi-index `alpha`,

`||partial^alpha D_(nu,s)||`

` <= C_alpha (log U)^|alpha| exp(C C_0 c)`.                 `(ACGW6)`

Thus moving the nested Cauchy contours does not create an `U`-power or a
condition-number loss on the coefficient register.  A fixed pole order of
`M` adds only another power of `log U`.

On the central Mellin line `z=it`, `D_(it)` is diagonal unitary.  If

`C(t)=A(t) K(t) B(t)`                                      `(ACGW7)`

is the fiberwise Archimedean/conductor crossing, its natural Grams are
`G_A=A^*A` and `G_B=B^*B`.  Moore--Penrose whitening gives

`G_A^(-1/2) C G_B^(-1/2)=U_A K U_B`,                       `(ACGW8)`

where `U_A,U_B` are partial isometries.  Gamma factors, the value of
`F`, and zeros of either multiplier therefore cause no regular norm loss;
zeros only remove fibers.  Equations `(ACGW5)--(ACGW6)` give the same
statement, up to `U^o(1)`, on the shrinking Cauchy family.

## 3. Closure of the analytic part of `(YUCT)`

For any candidate section-level insertion of the prescribed form, the BFW
`Mat_2` test occupies the final two columns at finite places, while a fixed
real Schwartz component occupies the real place.  A finite correlated
determinant register is then a finite sum of such factorizable sections.
Yang's distributions and Cauchy coefficient extraction are linear, so
extraction commutes exactly with this sum.

Combine:

1. exact collision-independence of the regular conductor shells;
2. finite-boundary Cauchy Gram control for every non-Archimedean boundary
   term;
3. `(ACGW5)--(ACGW8)` at infinity.

This proves `(YUCT-AN)`: every candidate `U`-dependent nested
BFW--Godement family with the stated local components passes through
Yang's prescribed collision regularization with total natural-Gram cost
`U^o(1)`.  In particular, the corrected
`U^(-1/4+o(1))` conductor gain and endpoint room `999/17728` survive.

It does not construct the **same correlated adelic family** whose geometric
and spectral unfoldings are required in `(GATI)`.  Call that exact
realization clause `(YUCT-EX)`.  Since `(YUCT-EX)` is part of the still-open
same-test identities `(YTOT)+(YOPEN)`, the original combined label `(YUCT)`
must remain open even though all of its analytic growth estimates are now
closed.

This does **not** prove the unwhitened pointwise multiplier identity
`(AMGM)`.  That stronger identity is still needed on the separate
termwise Yang--Han--Wu comparison route.  More importantly, it does not
prove `(YDRT)`: the complete Yang distribution must still be identified
with the centered direct/zero/swapped Mobius--Ratios projection operator.
No projected Li--Liu hypothesis or Goldbach theorem is claimed.

## 4. Verification

`verify_archimedean_cauchy_gram_whitening.py` checks dilation covariance,
shrinking-polydisc condition numbers, fixed-order derivative costs,
fiberwise Moore--Penrose whitening with zeros, and the status distinction
`YUCT-AN=true`, `YUCT-EX=false`, `AMGM=false`, `YDRT=false`.
