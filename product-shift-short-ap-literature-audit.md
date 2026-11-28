# Product Shifts versus Short Arithmetic Progressions

## 1. Exact change of variables

Keep

`X=q^rho`, `H=X/sqrt(q)`, `1/2<rho<1`.               `(PSA1)`

For fixed `j asymp H`, the collision sum contains

`sum_(k asymp H) sum_(v asymp X) mu(v)mu(v+jk)`.      `(PSA2)`

Splitting `v` into residue classes modulo `j` turns `(PSA2)` into short
autocorrelations of the progression sequences `mu(a+jn)`.  The relevant
physical window and progression modulus are

`h_phys=jH asymp H^2=q^(2rho-1)`, `q_AP=j asymp H`,   `(PSA3)`

so `h_phys/q_AP asymp H -> infinity`.  In terms of the ambient length `X`,

`h_phys=X^delta`, `delta=2-1/rho`.                    `(PSA4)`

This is the correct interface to short-interval results; using a window of
length `H` in the original integer variable would be a normalization error.

## 2. What the hybrid KMT theorem supplies

Klurman--Mangerel--Teravainen's hybrid theorem averages the square of a
short progression sum over the interval start and residue class.  Under
GRH its exceptional-modulus set can be removed, and `(PSA3)` satisfies its
basic condition `q_AP<=h_phys/10` for large `H`.

Its quantitative parameter obeys

`epsilon >= (log(h_phys/q_AP))^(-1/200)`,             `(PSA5)`

and the conclusion is an `epsilon`-fraction of the trivial short-average
variance.  Hence this input yields at best a logarithmic saving in the
present polynomial geometry.

More importantly, expansion of a short-sum square produces a signed first
average of the correlations `C_X(a)`.  The needed collision theorem is the
second moment

`sum_(a<=4H^2)|C_X(a)|^2 << H^2 X^(1+epsilon)`.       `(PSA-MS)`

That is a four-point Mobius statement.  Positivity does not convert the KMT
short-sum variance into `(PSA-MS)`.

## 3. The higher-uniformity length mismatch

Matomaki--Pandey--Pliego--Teravainen--Wang prove higher-order uniformity of
the Mobius function in every interval of length at least
`X^(3/5+epsilon)`.  For `(PSA4)`, reaching that length requires

`2-1/rho >= 3/5`, equivalently `rho>=5/7`.            `(PSA6)`

On the other hand, even the conjectural random-scale bound `(PSA-MS)` gives
`C_prod<<Hsqrt(X)` and beats the raw Ratios target `P=sqrt(q)` only when

`rho<2/3`.                                           `(PSA7)`

Since `5/7>2/3`, the published every-interval higher-uniformity range and
the range in which `(PSA-MS)` would close the collision are disjoint.  In
addition, the Goldbach reflection has dependent linear parts, so ordinary
linear-forms Gowers control cannot simply be substituted for `(PSA-MS)`.

Menon's 2026 improvement to averaged Chowla sharpens logarithmic decay in
the Matomaki--Radziwill method, but it does not state the power-scale
four-point mean square `(PSA-MS)`.

## 4. Surviving theorem

The short-progression reparameterization is still useful because it gives a
more structured sufficient input than an arbitrary growing-shift Chowla
bound.  One may target a **fourth-moment hybrid theorem** for `mu(a+jn)`:

1. average over `j asymp H`, residue classes, and interval starts;
2. retain the multiplication-table weight in `jk`;
3. subtract diagonal pairings before absolute values;
4. gain a fixed power rather than `(log H)^(-c)`;
5. remain valid at `h_phys=H^2`, below `X^(3/5)`.

No cited theorem has all five properties.  Proving it would settle the
collision projection only; the noncollision Kloosterman covariance and
conductor layers would remain.

## 5. Sources and verification

- O. Klurman, A. P. Mangerel and J. Teravainen, *Multiplicative functions
  in short arithmetic progressions*, arXiv:1909.12280, Theorem 1.6.
- K. Matomaki, A. Pandey, J. Pliego, J. Teravainen and M. Wang, *Higher
  order uniformity of the primes and cancellation of the Mobius function
  in shorter intervals*, arXiv:2610.09567.
- S. Menon, *Improved bounds for multiplicative functions in almost all
  short intervals*, arXiv:2607.15574.

`verify_product_shift_short_ap_audit.py` checks `(PSA3)--(PSA7)` and the
disjoint threshold ranges.  No Ratios power saving is claimed.
