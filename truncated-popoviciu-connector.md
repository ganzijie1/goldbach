# Truncated Popoviciu Connector

## 1. Exact rectangular cofactor truncation

Let

`C_n(a,b)=#{m,l>=1:a m+b l=n}`.                        `(1.1)`

For integers `M,L>=0`, define

`C_n^(M,L)(a,b)=#{1<=m<=M,1<=l<=L:a m+b l=n}`.         `(1.2)`

With the convention `C_k(a,b)=0` for `k<=0`, exact inclusion--exclusion gives

`C_n^(M,L)(a,b)
 =C_n(a,b)-C_(n-aM)(a,b)-C_(n-bL)(a,b)
  +C_(n-aM-bL)(a,b)`.                                  `(1.3)`

Indeed, `m>M` is parameterized by `m=M+m'`, `m'>=1`, and similarly for
`l>L`. A general box `M_0<m<=M_1`, `L_0<l<=L_1` is a four-term difference of
(1.2), hence a sixteen-term combination of full counts in (1.3).

## 2. Shifted Popoviciu phases

Put

`k=n-aM-bL`.                                           `(2.1)`

Whenever `k>=a+b`, Popoviciu's formula applies. Its two inverse phases reduce
exactly to

`k bar(b)-1 =n bar(b)-L-1 (mod a)`,                    `(2.2)`

`k bar(a)-1 =n bar(a)-M-1 (mod b)`.                    `(2.3)`

Thus the Fourier modes are the same Kloosterman-fraction phases as for the
unshifted target, multiplied by `e(-h(L+1)/a)` or
`e(-h(M+1)/b)`. Each multiplier depends on only one coefficient variable and
is absorbed into its arbitrary `l2` coefficient sequence.

The area/boundary term is

`k/(ab)-1/a-1/b
 =n/(ab)-(M+1)/b-(L+1)/a`,                             `(2.4)`

a sum of three separable rank-one matrices. Hence rectangular cofactor
truncation creates no new oscillatory phase and no new high-rank model term.

## 3. Connector norm

Let `a asymp A`, `b asymp B`, `2<=A<=B`, and suppose the shifted target in a
given subbox satisfies

`2(A+B)<=k<=C AB`.                                      `(3.1)`

The rectangular DFI and extreme-aspect large-sieve proofs apply verbatim to
(2.2)--(2.3). After subtracting the shifted separable model (2.4), the
normalized connector therefore obeys

`||hat(mathcal E)_(n;A,B)^(M,L)||
 <<_epsilon A^(-1/96+epsilon)`.                        `(3.2)`

The same estimate holds for a general cofactor box by the sixteen-term
inclusion--exclusion, with only an absolute constant loss.

## 4. Transition across the no-solution boundary

The condition for the shifted count to be nonzero is

`a(M+1)+b(L+1)<=n`.                                    `(4.1)`

On a dyadic coefficient rectangle this is a monotone Ferrers mask. The Schur
multiplier norm of triangular truncation on an `r` by `s` matrix is
`O(log(2+min(r,s)))`; row/column permutations give the same bound for every
Ferrers mask. Splitting at (4.1) therefore costs at most `O(log N)` in
operator norm. This is negligible compared with the subpower connector
saving. On the complementary mask the count is zero and only the explicit
separable terms (2.4) remain.

Consequently (3.2) remains

`A^(-1/96+epsilon)`                                    `(4.2)`

after enlarging `epsilon`, uniformly through the transition.

## 5. Hardy endpoint cutoffs

In the Goldbach--Hankel trace, a feature cutoff such as `a m<=X` gives an
`a`-dependent cofactor endpoint. On a dyadic coefficient box, decompose `m`
and `l` into fixed dyadic intervals. There are `O(log N)` intervals per
cofactor, and each piece is exactly of the form treated above. The total
polylogarithmic coefficient mass is absorbed by (4.2), especially after the
active smooth multiplier cutoff

`A>=N^(1/(log log N)^2)`.

Thus ordinary rectangular endpoint and cofactor cutoffs do not prevent
connector extraction. What remains are cross-edge equality constraints,
stopping normalizations, and the requirement that the exact continuous model
be subtracted before absolute values are taken.
