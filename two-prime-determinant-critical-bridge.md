# Two-Prime Determinant Critical Bridge

## 1. The new source theorem

Rachita Guria's 14 September 2026 revision of *Prime Solutions to a Binary
Additive Equation and Mixed Moments of Character Sums* proves the following
uniform determinant estimate.  If `alpha(n)<<n^epsilon`, then

`S_r(X)=sum_(|a|,|b|,|p|,|d|<=X; ad-pb=r) alpha(a)`

has an explicit main term and error

`O(X^(7/4+epsilon)+|r|^(1/5)X^(31/20+epsilon)).`       `(TPD1)`

Here `p` is prime and the other displayed variables are integral.  Taking
`alpha` to be the prime indicator gives two prime coordinates.  The proof
uses Poisson summation and cancellation in averages of Kloosterman
fractions over primes.  This is a genuine arithmetic cancellation theorem,
not a consequence of an ordinary tensor norm.

Primary source:

- R. Guria, *Prime Solutions to a Binary Additive Equation and Mixed
  Moments of Character Sums*, arXiv:2410.10856v3, Theorems 1.2, 1.3 and
  1.6, `https://arxiv.org/abs/2410.10856`.

## 2. Near-critical determinant scale and the endpoint warning

The paper states the uniform range

`0<|r|<<X^(2-eta)`

for fixed `eta>0`.  Put `|r| asymp X^(2-eta)`.  The two terms in `(TPD1)`
then have exponents

`7/4` and `(2-eta)/5+31/20=39/20-eta/5`.

Thus the second term dominates and the error is

`O(X^(39/20-eta/5+epsilon)).`                          `(TPD2)`

The natural two-prime main scale in an interior dyadic box is
`X^2/(log X)^2`.  Consequently `(TPD2)` retains the relative saving

`X^(-1/20-eta/5+epsilon)(log X)^2`.                    `(TPD3)`

If `q asymp |r|`, this is a `q`-saving exponent

`delta(eta)=(1/20+eta/5)/(2-eta)`,

which tends to `1/40` as `eta` tends to zero.  This limit is a benchmark,
not a proved endpoint estimate.

This corrects the previous frontier statement that no prime-weighted
near-critical determinant estimate was available.  A two-prime estimate is
available above the square-root scale by every fixed power.  The balanced
endpoint `|r| asymp X^2`, which is exactly `q asymp P^2` in the replica
problem, is not included in the paper's asserted uniform range.  Substituting
`eta=0` into the displayed error is only a formal extrapolation and is not
used as a theorem here.

There is, however, a stronger proposition-level conclusion.  The proof
states, before optimizing `H`,

`B_w(X,r)<<X^(7/4+eps)+X^(5/2+eps)/H`

`             +|r|^(1/2)(X/H)^(3/2)X^(7/8+eps),`       `(TPD4)`

and the smoothing error is `O(HX^(1+eps))`.  Choose

`H=max(X^(3/4),|r|^(1/5)X^(11/20)).`                   `(TPD5)`

For `|r|<=C X^2`, this satisfies

`X^(1/2)<=H<=C^(1/5)X^(19/20)<=X`

for sufficiently large `X`.  If `|r|<=X`, use `H=X^(3/4)`; all three
nonzero-frequency terms are `O(X^(7/4+eps))`.  If `|r|>X`, use the second
term in `(TPD5)`; direct substitution gives

`HX=X^(31/20)|r|^(1/5)`

and

`|r|^(1/2)(X/H)^(3/2)X^(7/8)
 =X^(31/20)|r|^(1/5).`

The remaining `X^(5/2)/H` term is at most `X^(7/4)`.  Irving's input is
stated uniformly for every positive integral phase parameter.  Therefore
the displayed propositions in the paper imply the raw main-term formula
uniformly through `|r|<=C X^2`, with endpoint error

`O_C(X^(39/20+eps)).`                                  `(TPD6)`

This is a derivation from the paper's explicitly stated propositions, not a
quotation of its theorem-level uniformity claim.  For nonnegative two-prime
weights and an interior box where the raw main integral is
`asymp X^2/(log X)^2`, `(TPD6)` gives the endpoint relative benchmark
`X^(-1/20+eps)(log X)^2=q^(-1/40+eps)(log q)^2`.

This endpoint extension still has only two prime coordinates and does not
address the signed four-prime linked covariance.

The 2026 Ganguly--Guria determinant-surface paper supplies a complementary
unweighted spectral estimate.  With smooth compactly supported weights,

`S_V(X,r)=M_V(X,r)+O(|r|^theta X^(1+epsilon)).`          `(TPD7)`

At `|r| asymp X^2`, its relative error against the `X^2` main scale is
`X^(-1+2theta+epsilon)`, which is a power saving for the known
`theta<=7/64`.  That paper permits one arbitrary sequence or two fixed
periodic weights in other variants, but it does not permit four simultaneous
prime weights.

Primary source:

- S. Ganguly and R. Guria, *Lattice points on determinant surfaces and the
  spectrum of the automorphic Laplacian*, arXiv:2410.04637v3, Theorems 1.1,
  1.2, 1.3 and the smoothed theorem quoted from the companion paper,
  `https://arxiv.org/abs/2410.04637`.

## 3. Exact character-moment interface

For prime `q`, character orthogonality gives

`sum_(chi mod q)|sum_(m<=X)chi(m)|^2|sum_(p<=X)chi(p)|^2`

` =phi(q) # {(m_1,p_1,m_2,p_2): m_1p_1=m_2p_2 (mod q)}.` `(TPD8)`

Guria proves an asymptotic for this mixed fourth moment and, after removing
the principal character,

`sum_(chi!=chi_0)|M_chi|^2|P_chi|^2`

` <<X^(79/20+epsilon)+qX^(2+epsilon).`                  `(TPD9)`

This closes the integer-prime mixed tensor.  The first marked-prime
wraparound needed here is instead

`sum_(chi mod q)|P_chi|^4`

` =phi(q) # {(p_1,p_2,r_1,r_2):p_1p_2=r_1r_2 (mod q)},` `(TPD10)`

whose nonzero integer lifts are the four-prime determinant layers

`p_1p_2-r_1r_2=hq.`                                    `(TPD11)`

Equations `(TPD8)` and `(TPD10)` differ in two sparse legs.  The published
theorem cannot be iterated: after the first application its two unrestricted
integer coordinates are inside a coupled determinant constraint, not in a
second independent copy of `(TPD1)`.

## 4. The exact remaining theorem

Let `a_p` be the linked marked-prime weights and let

`W_h=sum_(p_1p_2-r_1r_2=hq)
 a_(p_1)a_(p_2)bar(a_(r_1)a_(r_2)).`

The remaining input is not merely an upper bound for `W_h`.  After the
diagonal, swapped and local singular-series projections are removed, the
centered sum must save a fixed power of `q`, uniformly for every allowed
even `h`, while retaining the inverse-`L` linked cofactor and Mellin
parameters.  Guria's stated two-prime theorem supplies exponents approaching
`q^(-1/40)` for half of the prime projections from above the critical
square-root scale, and the proposition-level audit supplies the endpoint
two-prime benchmark.  Neither result provides the four-prime centered
covariance.

Dirichlet GRH also does not fill the gap.  It gives square-root cancellation
for each individual prime character sum, and therefore diagonal-scale
moment bounds after Cauchy--Schwarz.  It does not identify or cancel the
prescribed determinant lifts `(TPD11)` after the exact Ratios main terms are
subtracted.  That is a four-variable prime correlation, not a statement
about zeros of one Dirichlet `L`-function.

The next viable target is therefore narrower than before:

1. extend the prime Kloosterman-fraction average from one sparse determinant
   coordinate plus one arbitrary coordinate to two sparse coordinates on
   each side;
2. keep the signed linked weights through the Poisson/Kuznetsov transform;
3. identify the zero/Eisenstein terms with the diagonal and swapped Ratios
   projections;
4. prove the four-prime cuspidal remainder saving; `q^(-1/40)` is now the
   audited two-prime endpoint benchmark, not a four-prime theorem.

No proof of `(BLS9)` or of the projected Li--Liu spectral hypothesis is
claimed here.

## 5. Verification

`verify_two_prime_determinant_critical_bridge.py` checks the critical
exponent arithmetic, the `q`-scale conversion, exact small-modulus versions
of `(TPD8)` and `(TPD10)`, determinant lifting, and the odd-lift parity
projection.
