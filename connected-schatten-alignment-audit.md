# Connected Schatten Cycles and Prime-Power Alignment

## 1. Scope and verdict

This note audits the proposed use of the Milicevic--Robinson--Shupe
prime-power correlation theorem on the remaining critical Type-II face

`nu=1/2`, `rho>=3/5`.                                      `(CSA1)`

The audit has a negative conclusion for the naive argument, but it does not
rule out a refined high-moment proof:

1. a raw Schatten cycle has one independent multiplicative variable on each
   edge, whereas the published correlation theorem has one common additive
   variable;
2. at a prime power, the full-size exceptional set is larger than exact
   pairings and therefore larger than the Ratios diagonal/swapped strata;
3. an `ab`-shift or another legitimate amplification is required before the
   theorem can be applied, and the resulting deep polynomial-alignment strata
   must be counted with their actual arithmetic weights.

Consequently, the earlier direct version of `(CASM-R)` is withdrawn. The
replacement target is the p-adic alignment-counted moment `(PACM-R)` in
Section 5.

## 2. Exact Schatten-cycle identity

Let `H,U` be finite sets of units modulo `q`, let `K` be any complex-valued
function on the units, and form

`B_(h,u)=K(hu)`, `h in H`, `u in U`.                       `(CSA2)`

For every integer `k>=2`, direct matrix multiplication gives

`Tr((BB^*)^k)`

` = sum_(h_1,...,h_k in H) sum_(u_1,...,u_k in U)`

`   prod_(i=1)^k K(h_i u_i) conjugate(K(h_(i+1)u_i))`,    `(CSA3)`

where `h_(k+1)=h_1`. Formula `(CSA3)` has `k` independent variables
`u_1,...,u_k`. It is not a sum of the form

`sum_(x mod q) prod_(j=1)^r Kl_2(x+a_j;q)`,               `(CSA4)`

which has one common additive variable `x`. No relabeling of `(CSA3)` turns
the edge variables into the single variable in `(CSA4)` while preserving the
independent sums. A Cauchy amplification, differencing step, or `ab`-shift
may create `(CSA4)`, but its new variables and norm losses are part of the
proof and cannot be omitted.

This explains why the existing Kowalski--Michel--Sawin high-moment estimate
does not automatically improve when the newer complete-correlation theorem
is inserted: its amplification cost is precisely one of the quantities that
must be re-optimized.

## 3. What the prime-power theorem actually measures

For an odd prime power `q=p^n`, Milicevic--Robinson--Shupe consider `r`
additively shifted normalized Kloosterman factors. Their Theorem 1.1 gives

`S(a;q) <<_r p^(n-(n-Delta^*(a)-1)/ceil(r/2)+1)`.         `(CSA5)`

For generic shifts, `Delta^*=0`, so the saving is approximately
`q^(-1/ceil(r/2))`. The invariant `Delta^*` is not exact-pair depth. It is
built from p-adic agreement of power sums, equivalently (up to the stated
small-prime constants) from polynomial congruences

`prod_i (X-a_i) == prod_i (X-b_i) mod p^Delta`.           `(CSA6)`

The paper proves

`Delta/k <= Delta^0 <= Delta`                             `(CSA7)`

in the relevant `k`-tuple comparison. Thus a shallow pairwise congruence can
support a much deeper polynomial alignment.

## 4. Full-scale non-pairing configuration

Take an odd prime `p`, an integer `m>=1`,

`q=p^(2m)`, `a=p^m`.                                     `(CSA8)`

Then

`(X-a)(X+a)=X^2-a^2 == X^2 mod q`.                       `(CSA9)`

The four shifts `(a,-a,0,0)` are therefore polynomially aligned to full
depth `n=2m`, but they are not an exact-pair configuration modulo `q`: the
residues `a` and `-a` each occur once. Milicevic--Robinson--Shupe Example 1
shows that the corresponding complete correlation has size comparable to
`q`, not a power saving. In the present normalization this is

`sum_x Kl_2(x+a;q) Kl_2(x-a;q) Kl_2(x;q)^2 asymp q`.     `(CSA10)`

Direct finite checks already display the full scale:

- `p=3`, `m=2`, `q=81`: the sum is `54+O(10^-9 i)`;
- `p=5`, `m=2`, `q=625`: the sum is `500+O(10^-8 i)`.

These numbers are diagnostics, not evidence replacing the theorem. Their
role is to falsify any implementation that deletes only exact duplicate
pairs and then assumes every remaining prime-power correlation saves a
power.

The obstruction is genuinely p-adic. For a prime modulus, the classical
exceptional set is exact pairing. Passing to `p^n` introduces singular
stationary phases controlled by `(CSA6)`, and those phases survive ordinary
connected or cumulant language unless the arithmetic subtraction is proved
to remove them.

## 5. Correct replacement target: `(PACM-R)`

Any valid high-moment proof must first derive, with all weights and losses,
an amplified decomposition

`R=sum_(p^n || q) sum_a W_(p,n)(a) S(a;p^n)`.             `(CSA11)`

For `j=0,...,n`, define the alignment mass

`A_(p,n)(j)=sum_(a: Delta^*(a)=j) |W_(p,n)(a)|`.          `(CSA12)`

After applying `(CSA5)`, the exact local budget to be summed is

`sum_(j=0)^n A_(p,n)(j)`

` *p^(n-(n-j-1)/ceil(r/2)+1)`.                           `(CSA13)`

The p-adic alignment-counted moment statement `(PACM-R)` is:

1. derive `(CSA11)` from the connected Ratios remainder by a legitimate
   amplification, recording every Cauchy, completion and conductor factor;
2. identify only the truly subtracted Euler-product configurations, without
   replacing all positive-depth polynomial alignments by exact pairings;
3. prove that `(CSA13)`, summed over prime powers and CRT layers, is below the
   flat completed-kernel budget by a fixed conductor power.

If `(PACM-R)` yields

`Tr((BB^*)^k)<=q^(2k-2k omega+o(1))`                    `(CSA14)`

for some fixed `k` and `omega>0`, the Schatten root still gives the desired
operator saving. What fails is not the implication `(CSA14) => operator
gap`; what fails is the unproved identification of every exceptional
alignment with a diagonal/swapped main term.

## 6. Consequences for tensor and spectral approaches

Strassen tensor powers, Euclidean tensor geometry, and Schatten roots can
propagate a local saving once `(CSA13)` supplies it. They cannot eliminate a
full-scale local correlation such as `(CSA10)`. Tensoring that correlation
multiplies both its mass and ambient scale, and taking the asymptotic root
returns the same local exponent.

The remaining research question is therefore arithmetic and geometric at
the same time: estimate the weighted codimension of deep p-adic polynomial
alignment inside the exact amplified Ratios coefficient family. Useful
tools may include p-adic stationary phase, incidence bounds for congruence
varieties, Igusa-style local zeta functions, arithmetic invariant theory, or
an automorphic trace formula. None counts as progress until it proves the
weighted estimate `(CSA13)` with the amplification costs included.

## 7. Exact `+ab`-shift exponent audit

The Kowalski--Michel--Sawin Type-II reduction shows what happens after a
legitimate shift.  After the initial Cauchy step and `n -> n+ab`, its complete
block is

`Sigma_II(b)=sum_r sum_(s_1!=s_2)`

` Kbold(s_1 r,s_1 b) conjugate(Kbold(s_2 r,s_2 b))`,      `(CSA15)`

with `b in [B,2B)^(2l)`.  Thus even after the common additive variable `r`
has been created, two independent dilations `s_1,s_2` remain.  The published
MRS theorem applies directly only to the diagonal `s_1=s_2`, which is
explicitly absent from `(CSA15)`.

Suppose optimistically that MRS could be applied to every fixed dilation
pair.  There are `4l` Kloosterman factors, so its generic one-variable saving
would be only `q^(-1/(2l))`.  Summing the `q^2` dilation pairs separately
would give

`|Sigma_II(b)| <= q^(3-1/(2l)+o(1))`.                   `(CSA16)`

Write `M=q^rho`, `N=q^(1/2)`, `B=q^b` and `A=N/B` in the KMS reduction.
If a complete three-variable estimate is `q^(3-delta)`, its generic term can
be nontrivial only if

`delta > 2-2rho+b`.                                     `(CSA17)`

For the fixed-dilation MRS insertion, `delta=1/(2l)<=1/4`; even with `b=0`,
condition `(CSA17)` fails throughout

`3/5 <= rho <= 7/8`.                                    `(CSA18)`

The joint finite-field KMS theorem is much stronger: away from its
exceptional varieties it gives square-root size `q^(3/2)`.  Yet the outer
Hölder and exceptional-variety terms yield at most the previously computed
bilinear saving `(rho-1/4)/8`, while the completed flat-scale deficit is
`(rho-1/2)/2`.  The former is no larger for `rho>=7/12`.

Therefore neither a fixed-dilation use of MRS nor generic three-variable
square-root cancellation closes `(CSA1)`.  A successful high-moment proof
must improve the weighted exceptional-stratum contribution using the actual
multiplicative convolution coefficients, or avoid the KMS Cauchy/Hölder loss
with a new coefficient-sensitive amplification.

## 8. Reference-integrity matrix

| Requirement | Primary source | Evidence in this module | Status |
|---|---|---|---|
| State the complete shifted-correlation theorem with its alignment parameter | Milicevic--Robinson--Shupe, Theorem 1.1 | `(CSA5)--(CSA7)` | verified |
| Preserve the distinction between polynomial and pairwise alignment | Definitions 1--2 and Lemma 3.2 | `(CSA6)--(CSA9)` | verified |
| Test the claimed non-pairing exceptional configuration | Example 1 | theorem citation plus direct checks in the verifier | verified |
| Audit the `+ab` conversion and its remaining dilation variables | Kowalski--Michel--Sawin, Section 4.1 | `(CSA15)--(CSA18)` | verified |
| Bound every deep alignment layer with actual Ratios weights | required new theorem `(PACM-R)` | budget `(CSA11)--(CSA13)` | not started |
| Assemble prime powers and conductor descent | required new theorem `(PACM-R)` | stated explicitly | not started |

## 9. Primary sources

- D. Milicevic, C. Robinson and C. Shupe, *Sums of products of
  Kloosterman sums to prime power moduli*, arXiv:2608.21346, especially
  Definitions 1--2, Theorem 1.1, Lemma 3.2 and Example 1.
- E. Kowalski, P. Michel and W. Sawin, *Stratification and averaging for
  exponential sums: bilinear forms with generalized Kloosterman sums*,
  arXiv:1802.09849v5, especially Section 4.1 and Theorems 4.1 and 4.3.

## 10. Verification

`verify_connected_schatten_alignment.py` checks `(CSA3)` against explicit
matrix powers, verifies the full-depth polynomial congruence with failure of
exact pairing, evaluates the prime-power correlations in `(CSA10)`, and
checks the exponent barriers `(CSA17)--(CSA18)`.
