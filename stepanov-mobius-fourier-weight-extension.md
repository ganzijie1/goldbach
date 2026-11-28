# Stepanov Method with Mobius / Fourier Weights

## 1. What classical Stepanov actually controls

The Stepanov method constructs a nonzero auxiliary polynomial of low degree
that vanishes to high multiplicity on an algebraic set.  Hasse derivatives
make the multiplicity argument valid in positive characteristic.  In its
standard forms it gives point-count or complete character-sum bounds for
low-degree algebraic data.

Three source-level extensions are relevant here.

1. Cochrane--Pinner recover square-root bounds for complete mixed additive
   and multiplicative character sums with rational-function arguments by a
   Stepanov--Schmidt argument.
2. Kim--Yip--Yoo use Hasse derivatives to control product sets contained in
   shifted multiplicative subgroups.
3. Cochrane--Cochrane--Spencer (21 November 2026) run the construction in
   reverse over arbitrary finite fields: the specialized auxiliary
   polynomial is made identically zero, and Frobenius rigidity then gives
   `|A+A| >= |A|^(3/2)/8` for a generating multiplicative subgroup
   `|A|<(3q/8)^(2/3)`.

All three exploit low algebraic complexity or subgroup invariance.  A short
integer interval carrying Mobius values has neither property modulo `q`.

## 2. The reciprocal hypersurface is already linear after inversion

For prime `q`, nonzero `lambda`, and `v_i!=0`, put

`G_lambda(v)=1_(sum_i v_i^(-1)=lambda)`.              `(SMF1)`

Clearing denominators gives the degree-`n` equation

`F_lambda(v)=sum_i prod_(j!=i)v_j-lambda prod_j v_j=0`. `(SMF2)`

On the torus this hypersurface is smooth, since in reciprocal coordinates

`x_i=v_i^(-1)`

it is exactly the affine hyperplane

`x_1+...+x_n=lambda`.                                `(SMF3)`

Its point count is not merely bounded by a Weil or Stepanov estimate; it is
known exactly:

`N_n(lambda)=((q-1)^n-(-1)^n)/q`.                    `(SMF4)`

Thus direct Stepanov point counting cannot create the missing saving.  The
codimension-one main population in `(SMF4)` is real.

For separated weights `b_i` on `F_q^*`, define

`c_i(x)=b_i(x^(-1))`.                                `(SMF5)`

Then the weighted reciprocal incidence is the ordinary additive
convolution

`sum_(sum v_i^(-1)=lambda) prod_i b_i(v_i)`
` = (c_1*...*c_n)(lambda)`.                          `(SMF6)`

Consequently any weighted extension must prove cancellation in the
weights.  There is no remaining nonlinear variety on which an unweighted
point-count theorem can act.

## 3. Exact interval-interpolation barrier

Let `I` be a nonempty proper interval in `F_p` of length `H<p`.  The unique
polynomial of degree at most `p-1` representing its indicator on all of
`F_p` is

`1_I(X)=sum_(a in I)[1-(X-a)^(p-1)]`.                `(SMF7)`

Its coefficient of `X^(p-1)` is `-H`, which is nonzero modulo `p`.
Therefore its degree is exactly `p-1`.

Encoding an interval, or a general Mobius-weighted interval, directly in a
Stepanov auxiliary polynomial consumes the full field degree.  This erases
the degree-versus-multiplicity gain.  The arithmetic weight must instead
be decomposed before the algebraic estimate is applied.

## 4. Fourier weights and the exact additive-energy identity

For a coefficient vector `a` supported on an interval `I`, set

`C_a(x)=sum_(h in I)a(h)e_q(h/x)`, `x!=0`.            `(SMF8)`

For every positive integer `k`, expansion and the identity

`sum_(x!=0)e_q(Delta/x)=q-1` if `Delta=0`, and `-1` otherwise,

give

`sum_(x!=0)|C_a(x)|^(2k)`
` =q E_k^+(a)-|sum_h a(h)|^(2k)`,                    `(SMF9)`

where

`E_k^+(a)=sum_(h_1+...+h_k=h_(k+1)+...+h_(2k))`
`          a(h_1)...a(h_k) conjugate(a(h_(k+1))...a(h_(2k))).` `(SMF10)`

This identity shows exactly what happens to a Fourier weight after
reciprocal permutation: its high moments are governed by the *ordinary
additive energy of the original coefficient vector*.  For `a=mu` this is
a short-interval Mobius correlation problem.  Classical Stepanov does not
bound `(SMF10)`.

The additive Fourier transform of `(SMF8)` is the weighted Kloosterman
transform

`B_a(t)=sum_(h in I)a(h) K_q(ht)`,                    `(SMF11)`

up to harmless sign conventions, where

`K_q(y)=sum_(x!=0)e_q(x^(-1)+yx)`.                   `(SMF12)`

This is precisely the common-parameter factor in `(LCG3)`.  Hence applying
Fourier transform, inversion, and Fourier transform again is an exact
reduction, not a source of cancellation by itself.

## 5. A concrete weighted Stepanov target

Write `Kl_q(y)=q^(-1/2)K_q(y)`.  For an actual dyadic coefficient class
`A(I)` produced by the Heath--Brown/Vaughan decomposition, define the
sixth-moment restriction target

`sum_(t!=0)|sum_(h in I)a(h)Kl_q(ht)|^6`
`  <<q^(1+epsilon)||a||_2^6`, `a in A(I)`.            `(WSK6)`

The right side is the diagonal/random scale.  `(WSK6)` is deliberately not
asserted for arbitrary full-field vectors: the Kloosterman transform is a
multiplicative Fourier unitary, so a vector obtained by pulling back a
delta mass would violate such a universal hypercontractive statement.
The coefficient class and interval support are essential.

The fixed-tuple correlation theorem quantifies the remaining gap.  After
expanding the sixth moment, pairing configurations contribute
`O(q||a||_2^6)`.  Square-root cancellation for every non-pairing complete
`t`-correlation, followed by absolute summation, gives

`M_6(a) << q||a||_2^6+q^(1/2)||a||_1^6`
`       << q||a||_2^6[1+q^(-1/2)H^3]`.               `(SMF12a)`

Thus the scalar Stepanov--Schmidt/Deligne argument already proves the
desired scale for `H<=q^(1/6)` (up to endpoint losses).  At
`H=q^(1/5)`, its sole excess is `q^(1/10)`.  The Hasse--Gram extension only
needs to recover that weighted off-diagonal factor; it does not need a
better pointwise complete-sum theorem.

There is a cleaner operator formulation.  Put

`U_q(t,h)=K_q(th)/q` on `F_q^*`.                       `(SMF12b)`

Up to its explicit constant direction, `U_q` is a multiplicative Fourier
unitary.  Since `B_a=q^(1/2)U_qa`, `(WSK6)` is equivalent to

`||U_q P_I a||_6 <<q^(-1/3+epsilon)||a||_2`.          `(KSR6)`

Here `P_I` restricts the input to the interval `I`.  Call `(KSR6)` the
**Kloosterman sparse restriction estimate**.  Stated for every coefficient
vector on `I`, it is stronger than the Mobius-class target but has a natural
range:

- generic unitary interpolation gives `(KSR6)` with an unwanted
  `H^(1/3)` factor;
- fixed-tuple algebraic correlation removes that factor only through
  `H<=q^(1/6)`;
- a vector obtained by restricting one conjugate row of `U_q` shows that a
  uniform interval-supported theorem cannot persist beyond the natural
  scale `H about q^(1/3)`.

Thus `H=q^(1/5)` lies strictly between the proved scalar range and the
row-concentration ceiling.  A proof of `(KSR6)` for
`H<=q^(1/3-epsilon)` would settle `(WSK6)` with room to spare.  The
Hasse--Gram construction below is one possible proof language; a `TT*`
restriction argument or a finite-field incidence theorem could be another.

Why `(WSK6)` is useful is an exact exponent calculation.  In the normalized
common-parameter formula,

`sum_h prod_i a_i(h_i) S_6(h)`
` =q^(-1/2)sum_(t!=0)e_q(lambda t)prod_(i=1)^6 B_i(t)` `(SMF13)`

with `B_i(t)=sum_h a_i(h)Kl_q(ht)`, apart from the already explicit zero
and lower-weight terms.  Holder and six copies of `(WSK6)` yield

`|SMF13| <<q^(1/2+epsilon)prod_i||a_i||_2`.           `(SMF14)`

If `|I_i|=q^(alpha_i)`, the desired `(LCG-A)` scale is

`q^(-omega+(sum alpha_i)/2)prod_i||a_i||_2`.          `(SMF15)`

Thus `(WSK6)` implies `(LCG-A)` whenever

`sum_i alpha_i > 1+2 omega`.                         `(SMF16)`

At the balanced Heath--Brown point `alpha_i=1/5`, this leaves

`omega<1/10`.                                        `(SMF17)`

This is the first Stepanov-type formulation found here with enough formal
exponent room for the balanced core.  It does not yet prove `(WSK6)`.

## 6. What must be added to Stepanov to prove `(WSK6)`

Expanding the sixth moment produces six coefficient variables and a
complete correlation in `t` of six Kloosterman traces.  The diagonal
pairings give the right side of `(WSK6)`.  For each fixed off-diagonal
six-tuple, Stepanov--Schmidt or Deligne gives square-root cancellation in
`t`; summing those estimates absolutely loses exactly `q^(1/10)` at the
balanced `q^(1/5)` length.

A valid extension therefore needs all three of the following features:

1. **Arithmetic decomposition before interpolation.** Replace `mu` by an
   exact Heath--Brown/Vaughan convolution so the auxiliary construction
   sees several product variables, not the degree-`p-1` interpolant of
   `mu 1_I`.
2. **Gram rather than scalar nonvanishing.** Impose the Hasse-derivative
   conditions on a family of auxiliary polynomials and estimate the
   off-diagonal Gram form before taking absolute values.  The output must
   retain `||a||_2`, not `||a||_1`.
3. **Exceptional-locus subtraction.** Classify the pullback isomorphisms
   of the six Kloosterman sheaves.  Pairings and lower-weight pieces must be
   matched to the direct/swapped Ratios terms; only the connected remainder
   is eligible for a power saving.

Call such a result a **Hasse--Gram Stepanov restriction theorem**.  Its
minimal deliverable is `(WSK6)` for the finite list of coefficient classes
actually produced by the determinant/Heath--Brown block.  Proving it for
arbitrary full-field coefficients is impossible; proving the stronger
interval-supported `(KSR6)` below the `q^(1/3)` concentration threshold is
plausible but not necessary.

## 7. Nearby published results and the remaining mismatch

- Cochrane--Pinner supplies the complete rational-function square-root
  estimate needed after all coefficient variables are fixed, but not the
  `l2`-preserving sum over those variables.
- Bourgain--Garaev proves arbitrary-weight power savings for multilinear
  *product-of-reciprocals* phases and sharp reciprocal-energy estimates for
  intervals.  The present dual locus is an additive reciprocal constraint,
  which becomes `(SMF3)`.  Their theorems become applicable only if an
  additional noncircular A/B-process exposes their product phase.
- Fouvry--Kowalski--Michel and Korolev--Shparlinski treat Mobius-twisted
  trace functions.  The former gives a scalar prime-modulus power saving in
  long ranges, and the latter reaches `q^(1/2+epsilon)` with logarithmic
  saving.  Neither proves the sixth-moment, short `q^(1/5)` restriction
  estimate `(WSK6)` or its squarefree-conductor vector version.
- The 2026 reverse-Stepanov theorem is powerful for multiplicative
  subgroups because Frobenius invariance replaces nonvanishing.  A Mobius
  interval has no corresponding finite-field subgroup invariance.

## 8. Finite diagnostic for `(WSK6)`

`diagnose_stepanov_wsk6.py` computes the complete prime-field Kloosterman
table by FFT and reports

`R_6(a)=sum_(t!=0)|sum_(h in I)a(h)Kl_q(ht)|^6`
`       /(q||a||_2^6)`                               `(SMF18)`

for `I=[H,2H)`, `H=round(q^(1/5))`.  Across
`q=1009,5003,20011,100003,200003`, the ratios for Mobius weights, constant
weights, fixed-seed random signs and a row-aligned adversarial vector lie
between `9.7` and `13.9`.  They show no growth over this range.

This is only numerical evidence.  In particular, the balanced intervals
are very short at feasible `q`, and a bounded sample cannot establish a
uniform sixth-moment theorem.  The diagnostic is retained because it tests
the normalization and fails to reveal an immediate concentration
counterexample.

## 9. Verdict

Stepanov is usable, but not as a direct point-count proof of the reciprocal
hypersurface.  The exact viable research target is `(WSK6)`: a weighted,
`l2`-preserving Hasse--Gram restriction estimate for the actual
Mobius/divisor coefficient classes.  If it is proved on six balanced axes,
the exponent ledger leaves up to `1/10` of a `q`-power before Mellin and
composite-conductor costs.

No cited theorem currently proves `(WSK6)`, so the surviving spectral
hypothesis remains open.

Primary sources:

- Albert Cochrane, Todd Cochrane, Craig Spencer, *Stepanov's method and
  uniform sumset estimates in arbitrary finite fields*, arXiv:2611.28533.
- Todd Cochrane, Christopher Pinner, *Using Stepanov's method for
  exponential sums involving rational functions*, JNT 116 (2006), 270--292.
- Seoyoung Kim, Chi Hoi Yip, Semin Yoo, *Multiplicative structure of shifted
  multiplicative subgroups and its applications to Diophantine tuples*,
  arXiv:2309.09124.
- Jean Bourgain, Moubariz Garaev, *Sumsets of reciprocals in prime fields
  and multilinear Kloosterman sums*, arXiv:1211.4184.
- Etienne Fouvry, Emmanuel Kowalski, Philippe Michel, *Algebraic trace
  functions over the primes*, arXiv:1211.6043.
- M. A. Korolev, I. E. Shparlinski, *Sums of algebraic trace functions
  twisted by arithmetic functions*, arXiv:1804.01337.
