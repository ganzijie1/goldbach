# The Missing Second-`H` Theorem

## 1. Central-line normalization

Let

`P=q^(1/2)`, `X=q^rho`, `H=X/P`, `1/2<rho<1`.             `(MSH1)`

After the two exact AFE main terms and all zero-frequency projections have
been removed, the symmetric long reciprocal block contains the centered
form

`K_cen=sum_(u,v asymp X) mu(u)mu(v)(uv)^(-1/2)`

`      * H^(-1)sum_(j,k asymp H) omega_(j,k)`

`      * e_v(qjk inverse(u))`,                              `(MSH2)`

with smooth factors suppressed.  The precise shifted version is `(MKR-R)`
in `rectangular-mobius-kloosterman-relative-trace.md`; this note fixes
`eta=0` so that different contour-normalization conventions cannot obscure
the power budget.

The ordinary multiplicative large sieve, even after using the exact
product-fibre energy of `jk`, gives only

`K_cen << X q^epsilon`.                                    `(MSH3)`

Restoring prime-character orthogonality and the two critical numerator
weights multiplies this by `q/P`.  Hence `(MSH3)` gives

`q P^(-1) K_cen << qH q^epsilon`.                          `(MSH4)`

The fixed-conductor Ratios target is `q^(1-omega+epsilon)`.  Its exact raw
form is therefore

`K_cen << P q^(-omega+epsilon)`.                   `(MSH-R)`

The improvement from `(MSH3)` to `(MSH-R)` is

`X/(Pq^(-omega))=Hq^omega`.                                `(MSH5)`

Pascadi's preliminary GL(1) lemma supplies the first gain from the
coefficient-normalized trilinear scale `HX` to `X`.  It does not supply the
second gain `(MSH5)`.

## 2. What the theorem must retain

An estimate called `(MSH-R)` is useful only if all of the following are
inside the estimate rather than discarded by absolute values:

1. both Mobius weights in `u` and `v`;
2. the signed direct and swapped AFE main-term subtraction;
3. the normalized multiplication-table coefficient in `jk`;
4. primitive-conductor and multiplier-gcd layers;
5. uniform smooth weights and the required small shift/height box.

An arbitrary-coefficient Kloosterman-fraction bound cannot prove `(MSH-R)`
at its natural large-sieve strength, because that strength is exactly
`(MSH3)`.

## 3. Linked-coefficient presentation

Before separating numerator and reciprocal polynomials, one side of a
ratio has the exact coefficient

`c_(alpha,gamma)(n)=n^(-alpha)`

` * product_(p|n)(1-p^(alpha-gamma)).`                       `(MSH6)`

Its square energy is polylogarithmic.  Prime-character orthogonality below
the conductor produces only equality; beyond the conductor, the first
centered obstruction is the wraparound family

`u-v=hq`, `h!=0`.                                           `(MSH7)`

Thus a second formulation of the missing theorem is a power-saving bound
for the signed wraparound covariance

`q sum_(h!=0) sum_v c_(alpha,gamma)(v+hq)`

`                    d_(beta,delta)(v) W_h(v)`,             `(MSH-L)`

after subtracting the exact direct and swapped terms and adding both AFE
halves.  Low `l2` energy alone does not prove `(MSH-L)`: once the linked
length exceeds `q`, many coefficients occupy each residue class.

`(MSH-R)` and `(MSH-L)` are two interfaces to the same Ratios remainder
only after the full AFE/Poisson transformations are assembled.  This note
does not claim a termwise equivalence between their displayed model sums.

## 4. Product-shift collision subproblem

Character diagonalization isolates one collision component as

`C_prod=H^(-1)sum_(j,k asymp H)`

`                 sum_(v asymp X)mu(v)mu(v+jk)W_(j,k)(v/X).` `(MSH8)`

If the growing-shift mean square

`sum_(a<=4H^2)|sum_(v asymp X)mu(v)mu(v+a)W_a(v/X)|^2`

` << H^2 X^(1+epsilon)`                                    `(MSH-MS)`

held, divisor-fibre Cauchy would give `C_prod<<Hsqrt(X)q^epsilon`.
This beats the raw target `P` for `rho<2/3`.  It controls only the exact
collision projection, not the remaining Kloosterman spectrum or the
conductor-descended layers.  Existing averaged Chowla estimates provide
qualitative or logarithmic average cancellation, not the power-saving
mean square `(MSH-MS)` in this growing product-shift range.

## 5. Research split

There are therefore two honest non-spectral targets:

- prove `(MSH-MS)` to remove the collision sector at least for `rho<2/3`;
- prove a signed dispersion theorem for `(MSH-L)`, or directly `(MSH-R)`,
  that also controls the noncollision sector.

The first is narrower and testable, but insufficient by itself.  The second
has exactly the strength of the unresolved fixed-conductor `2/2` Ratios
remainder.  Neither is implied by GRH, the ordinary GL(1) large sieve, or
polylogarithmic linked-coefficient energy.

## 6. Verification and sources

`verify_mobius_linked_second_h_target.py` checks the complete central-line
exponent ledger, the two successive `H` gains, and the `rho<2/3`
product-shift threshold.

- K. Matomaki, M. Radziwill and T. Tao, *An averaged form of Chowla's
  conjecture*, arXiv:1503.05121.
- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917.

No power-saving Ratios theorem is claimed here.
