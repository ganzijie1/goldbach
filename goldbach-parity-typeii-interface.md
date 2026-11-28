# A parity-sensitive Type-II interface for binary Goldbach

## Status

This note gives a rigorous reduction, not a proof of binary Goldbach.  It
specializes the Friedlander--Iwaniec asymptotic sieve to the shifted-prime
sequence relevant to a fixed even target.  The point is to expose the first
input that is genuinely absent from the existing `1+2` argument.

The reduction is compatible with the conditional Dirichlet-GRH setting of the
Our-Proof project, but Dirichlet GRH alone does not prove the new Type-II input.

## 1. Why changing only the conductor blocks cannot work

Let `D(y)` be any set of squarefree moduli all of whose prime factors are at
most `y`, and let

\[
   F(m)=\sum_{\substack{d\mid m\\d\in D(y)}} c_d.
\]

If `p,q,r>y` are primes, then the only member of `D(y)` dividing either `p` or
`qr` is `1`.  Consequently

\[
   F(p)=c_1=F(qr).                                      \tag{1.1}
\]

This is an exact local indistinguishability certificate.  It applies before
any analytic estimate.  Regrouping the same coefficients by primitive
character conductor can lower their absolute mass, but it cannot add a divisor
that was absent from the original support.  Therefore inserting a Liouville
sign only after the conductor regrouping is not a faithful modification of the
sieve.

In the Our-Proof Section 4 verifier the loss is visible in two places:

1. `folded.py::head_profiles` first combines signed Rosser extensions and then
   replaces each combined coefficient by its absolute value.
2. `spectral.py` uses positive support moments and Cauchy--Schwarz to bound the
   character remainder.

The first operation is efficient and mathematically valid for an upper bound,
but (1.1) shows that retaining its sign still cannot distinguish a prime from a
product of two primes when both factors lie beyond the divisor support.  A new
term containing at least one of those large factors is necessary.

## 2. The shifted-prime sequence

Fix an even integer `N`, put `x=N-2`, and let `W:[0,1]->[0,infinity)` be a
fixed smooth weight supported away from the endpoints.  Define

\[
 a_N(k)=\Lambda_1(N-k)W(k/x),\qquad 1\le k\le x,       \tag{2.1}
\]

where `Lambda_1(n)=log n` for prime `n` and is zero otherwise.  Then

\[
 \sum_{p\le x}a_N(p)\log p
 =\sum_{\substack{p+q=N\\p,q\text{ prime}}}
     (\log p)(\log q)W(p/x).                            \tag{2.2}
\]

Thus positivity of the prime sum on the left gives a Goldbach representation
of `N`.

For a squarefree odd modulus `d`, the Type-I divisor sum is

\[
 A_{N,d}(x)=\sum_{\substack{k\le x\\d\mid k}}a_N(k).
                                                               \tag{2.3}
\]

Its expected local density is generated on primes by

\[
 g_N(2)=0,\qquad
 g_N(ell)=
 \begin{cases}
   0,& ell\mid N,\\
   1/(ell-1),& ell\nmid N,
 \end{cases}                                             \tag{2.4}
\]

which is the same local density used in the Our-Proof sieve.

## 3. The missing parity-sensitive form

For `C>=1`, define the truncated divisor coefficient

\[
 \gamma_C(n)=\sum_{\substack{d\mid n\\d\le C}}\mu(d).   \tag{3.1}
\]

For a dyadic scale `M`, define the Goldbach Type-II form

\[
 \mathcal B_N(M,C)=
 \sum_m\left|
   \sum_{\substack{M<n\le2M\\mn\le x}}
      \gamma_C(n)\mu(mn)a_N(mn)
 \right|.                                                \tag{3.2}
\]

Unlike an ordinary Rosser divisor statistic, (3.2) retains a factor `n` in a
large range and carries the parity-sensitive sign `mu(mn)`.  It therefore does
not suffer from the elementary obstruction (1.1).

## 4. Conditional bridge to Goldbach

The following is a direct specialization of the asymptotic-sieve theorem, with
uniformity in the even parameter `N` made explicit.

**Goldbach Type-II criterion.**  Suppose that for all sufficiently large even
`N` the nonnegative sequence (2.1) satisfies the Friedlander--Iwaniec local
density hypotheses and the following estimates uniformly:

1. There is a level `D>x^(2/3)` for which the strengthened Type-I remainder
   hypothesis of the nonsquarefree-support theorem holds on cubefree moduli up
   to its stated `D` times polylogarithmic enlargement.  In particular, the
   remainders in
   `A_{N,d}(x)=g_N(d)A_{N,1}(x)+r_{N,d}(x)` have the required logarithmic
   saving in the exact weighted average used by that theorem.
2. For every `M` and `C` in the asymptotic-sieve ranges,
   `B_N(M,C) <= A_{N,1}(x)(log x)^(-A)` with the fixed sufficiently large
   exponent required by that theorem.
3. `A_{N,1}(x)` has its expected positive order of magnitude, uniformly in
   `N`.
4. The secondary local densities satisfy
   `0<=g_N(p^2)<=g_N(p)` and `g_N(p^2)<<p^(-2)`, and the sequence satisfies
   the theorem's `L^2` mass condition.  For (2.1), the expected density is
   `g_N(p^2)=1/(p(p-1))` when `p` does not divide `N` and is zero apart from
   the isolated prime exception when `p|N`; the `L^2` condition follows from
   `a_N(k)<=log N` once the uniform positive first moment is established.

Then the asymptotic sieve gives

\[
 \sum_{p\le x}a_N(p)\log p
   =H_N A_{N,1}(x)(1+o(1)),\qquad H_N>0,                 \tag{4.1}
\]

uniformly for sufficiently large even `N`.  Equation (2.2) then proves binary
Goldbach above an effective threshold if all constants are effective.  A finite
verification closes the remaining range.

This criterion is sufficient, but it is deliberately not labelled as a new
theorem about primes: its hypotheses contain the unresolved parity-breaking
estimate.

## 5. Relation to the current `1+2` proof

The existing computation supplies explicit Type-I-like progression control and
a switched upper bound sufficient to leave `P union P2`.  It reaches moduli of
logarithmic size at most about `3 log(N)/5` in the cited Section 4 analysis.  It
does not establish the cubefree asymptotic-sieve remainder hypothesis beyond
exponent `2/3`, and it does not establish (3.2).  The original asymptotic-sieve
paper explicitly notes that the truncation in `gamma_C` must remain shorter
than the Type-II variable; its parameter inequalities force `D` somewhat
larger than `x^(2/3+epsilon)` in realistic applications.

The paper's rough-variable variant replaces (3.2) by the same estimate with
`n` restricted to have no prime factor below a controlled threshold `P`.  This
may be useful here because it removes small-prime contamination before the
bilinear analysis, but it strengthens the requested logarithmic saving and does
not eliminate the Moebius-prime correlation.

Dirichlet GRH bounds a prime sum for one character or one progression.  After
expanding (3.2), however, one still has an outer absolute value and a coupled
Möbius sign over products `mn`.  Summing individual GRH bounds loses the needed
cancellation.  Hence Dirichlet GRH is useful Type-I input but is not, by itself,
the parity-breaking axiom.

The natural analytic attack on (3.2) is a dispersion decomposition followed by
Poisson/Voronoi transforms.  This produces bilinear Kloosterman-type sums.  A
spectral large sieve, Kuznetsov formula, or geometric bounds for the resulting
complete trace functions are plausible tools, but none of the cited results
currently supplies the uniform every-`N` estimate (3.2) in the full required
range.

## 6. Comparison with Liouville-convolution rigidity

Mangerel proves that the full convolution

\[
 \left|\sum_{1\le n<N}\lambda(n)\lambda(N-n)\right|<N-1
\]

for all sufficiently large `N`.  That theorem rules out complete sign
saturation on the full interval.  A Goldbach exception in the Our-Proof support
only forces `lambda(N-p)=+1` for those primes `p` whose complements lie in
`P union P2`; it does not force every summand of the full Liouville convolution
to have one sign.  The rigidity theorem therefore does not directly close the
gap.  It does suggest a secondary strategy: prove a quantitative stability
version showing that saturation on the positive-density Chen support already
forces near-periodicity of `lambda`.  No such stability theorem is presently
available.

## 7. Concrete research target

The next non-circular target is not another pointwise spectral hypothesis.  It
is the following explicit estimate:

\[
 \boxed{\sup_{M,C}\mathcal B_N(M,C)
   \ll A_{N,1}(x)(\log x)^{-A}}
                                                               \tag{7.1}
\]

in the Friedlander--Iwaniec ranges, uniformly for every sufficiently large even
`N`, together with the required high-level Type-I remainder estimate.  Any
spectral, automorphic, algebraic-geometric, or trace-function proposal can now
be tested against (7.1), rather than against an informal request to "break the
parity barrier."

## References

- J. Friedlander and H. Iwaniec, *Asymptotic sieve for primes*, Annals of
  Mathematics 148 (1998), 1041--1065.
- A. P. Mangerel, *On a Goldbach-type problem for the Liouville function*,
  arXiv:2404.12117.
- N. Z. Li and Z. Shen, *The global 1+2 Goldbach conjecture*, and the official
  Section 4 verifier at revision
  `dde0e2c8ac9f796ca9abae1917b809dac2160e38`.
