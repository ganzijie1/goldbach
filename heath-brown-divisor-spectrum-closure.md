# Multiplicative-Spectral Audit of Every Prime Divisor Range

## 1. The extra Heath--Brown divisor axis is unweighted

The exact identity

`mu(r)=-sum_(abd=r)mu(a)mu(b)`                         `(HDS1)`

places Mobius coefficients on `a,b` but not on `d`.  After completing
`(m,n,a,b,l)`, the dense leading term is

`q^(-5/2) sum_(s in F_q^*) alpha(s)`

` *sum_(d asymp D)d^(-1/2-eta)W(d/D)K(s/d)`,          `(HDS2)`

where `K(t)=q^(-1/2)Kl_q(1,t)`.  The exact norm computation in `(HTI9)` and
the GRH coefficient estimate in `(HTI13)` give

`q^(-5/2)||alpha||_2<<(A B L)^(-eta)q^epsilon`.       `(HDS3)`

This note uses the unweighted `d` axis to bound every remaining length,
including the ranges outside the FKMS Type-I theorem, and then restores the
Gauss reconstruction factor needed for an honest Ratios comparison.

## 2. Exact multiplicative spectrum of the Kloosterman kernel

On `G=F_q^*`, let

`C(s,d)=K(s/d)`.                                      `(HDS4)`

The multiplicative characters diagonalize `C`.  With

`f_chi(d)=chi(d)/sqrt(q-1)`, one has

`C f_chi=lambda_chi f_chi`,

`lambda_chi=q^(-1/2)tau(bar chi)^2`.                  `(HDS5)`

Hence

`|lambda_1|=q^(-1/2)`,

`|lambda_chi|=sqrt(q)` for `chi!=1`.                  `(HDS6)`

This is the precise phase-sensitive spectral datum that an ordinary
Strassen price discards.  Here it is used before taking absolute values of
the actual interval coefficient vector.

## 3. Short divisor blocks

The Weil bound gives `|K(t)|<=2`.  Therefore

`|sum_(s,d)alpha(s)w(d)K(s/d)|`

` <<sqrt(q)||alpha||_2 D^(1/2-eta)`.                  `(HDS7)`

Combining with `(HDS3)`, a block `D=q^gamma` contributes

`<<q^(1/2+gamma/2+epsilon)(A B L D)^(-eta)`.          `(HDS8)`

After the two Mellin displacements, and writing `AB D=q^rho` and
`L=q^lambda`, the exponent is

`E_short=1/2+gamma/2+eta(2-rho-lambda)+epsilon`.      `(HDS9)`

For `gamma<=1/2`, this is at most `3/4+2eta+epsilon`.

## 4. Long divisor blocks

Aggregate the smooth `d` weights by unit residue:

`beta(x)=sum_(d asymp D, d==x mod q)d^(-1/2-eta)W(d/D)`. `(HDS10)`

For every nonprincipal character, Pólya--Vinogradov and partial summation
give

`|beta_tilde(chi)|`

`=|sum_d chi(d)d^(-1/2-eta)W(d/D)|`

` <<q^(1/2)D^(-1/2-eta)log q`.                        `(HDS11)`

Multiplicative Parseval and `(HDS6)` then imply on the nonprincipal sector

`|<alpha,C beta_0>|`

`<<q D^(-1/2-eta+epsilon)||alpha||_2`.                `(HDS12)`

After `(HDS3)`, the long-block contribution is

`<<q^(1-gamma/2+epsilon)(A B L D)^(-eta)`.            `(HDS13)`

Including the Mellin cost gives

`E_long=1-gamma/2+eta(2-rho-lambda)+epsilon`.         `(HDS14)`

Since `rho>=gamma`, for `gamma>=1/2` this is at most

`3/4+(3/2)eta+epsilon`.                               `(HDS15)`

The principal character is much smaller.  Its Kloosterman eigenvalue is
`q^(-1/2)`, while the five principal additive Gauss factors are `-1`
rather than `sqrt(q)`; direct substitution in the multiplicative Parseval
identity makes it negligible compared with `(HDS13)`.

## 5. Restoration of the Ratios normalization

Choose a fixed `eta<1/8` and then a sufficiently small `epsilon`.  The raw
short and long additive bounds meet at `gamma=1/2`, and together give

`E<=3/4+2eta+epsilon<1`.                               `(HDS16)`

Exact Gauss reconstruction multiplies this raw phase sum by
`phi(q)/sqrt(q)=q^(1/2+o(1))`.  Therefore the actual character-family
exponents are

`G_short=1+gamma/2+eta(2-rho-lambda)+epsilon`,         `(HDS17)`

`G_long=3/2-gamma/2+eta(2-rho-lambda)+epsilon`.       `(HDS18)`

At the critical crossing `gamma=1/2`, these are about `5/4`, not below
`1`.  The spectral short/long argument therefore does not prove `(GPC-R)`.
It becomes useful only in tail regions where the negative reciprocal powers
make `(HDS17)` or `(HDS18)` less than `1`.

The constant `-q-1` in the complete transform is frequency-independent;
`(HBF9)` makes its frequency sum factor into zero modes.  On very long
blocks it must still be matched with the exact main-term subtraction, as
explained after `(HBF15)`.

## 6. What remains

This audit removes no critical Ratios obstruction: after normalization it
quantifies the remaining `q^(1/4+O(eta))` deficit at the crossing range.
A stronger coefficient-sensitive cancellation theorem is still needed even
at prime conductor.  Prime-power and arbitrary composite conductor layers,
plus exact identification of the frequency-independent terms with the
Ratios diagonal/swapped Euler products, remain additional requirements.

## 7. Verification

`verify_heath_brown_divisor_spectrum.py` checks `(HDS5)` for all characters
at small primes, the principal and nonprincipal eigenvalue moduli, the
direct bilinear spectral identity, and the short/long exponent envelope
including `(HDS16)`.
