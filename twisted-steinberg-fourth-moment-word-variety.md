# Twisted Steinberg Fourth-Moment Word Variety

## 1. The fourth word moment

Let

`U_delta=sum_(r in R) delta(r) St(G_r)`,

where `R=k^x\{-1}`, `d=|R|=q-2`, and

`G_r=[[r^3,r^3(r+1)],[r,-(r+1)]]`.

The fourth Schatten moment is

`Tr((U_delta U_delta^*)^2)`

` =sum_(a,b,c,d in R) delta(ac/(bd))`

`    *chi_St(G_a G_b^(-1) G_c G_d^(-1)).`             `(TSF1)`

This module classifies the identity words in `(TSF1)`.  It does not
estimate the remaining signed character sum.

## 2. A rational surface in `PGL_2`

Put `H(a,b)=G_a adj(G_b)`.  Its projective coordinates are

`A=-a^3(ab+2b+1)`,

`B= a^3b^3(a-b)`,

`C=-(a-b)`,

`D=-b^3(ab+2a+1)`.                                  `(TSF2)`

The word in `(TSF1)` is projectively scalar exactly when

`[H(a,b)]=[H(d,c)]`.                                  `(TSF3)`

If `a=b`, the off-diagonal coordinate `C` in `(TSF2)` shows that `(TSF3)`
forces `c=d`.  This gives the first pairing component.  Suppose now that
`a!=b` and `c!=d`.  Dividing the `B` coordinate by `C` gives

`B/C=-(ab)^3`.

Consequently every collision has

`dc=zeta ab`, `zeta^3=1`.                             `(TSF4)`

Write `d=ta` and `c=zeta b/t`.  Equality of `A/C` and `D/C` gives two
degree-four equations in `t`.

## 3. The ordinary cube-root branch

For `zeta=1`, `t=1` is the second pairing component.  Remove this factor
from both equations.  Their resultant in `t` is, up to a nonzero scalar,

`a^9 b^9 (a-b)^2 (ab-1)^2 T(a,b) E(a,b)`,             `(TSF5)`

where

`T=a^4b+2a^3b+a^3+ab^4+2ab^3+b^3`                   `(TSF6)`

and

`E=a^4b^2-a^3b^3+2a^3b^2+2a^3b+a^2b^4`

`  +2a^2b^3+2a^2b^2+2a^2b+a^2+2ab^3`

`  +2ab^2-ab+b^2`.                                   `(TSF7)`

Thus every non-pairing collision on this branch lies on `ab=1`, the
trace-zero curve `T=0`, or the degree-six curve `E=0`.  These are
one-dimensional exceptional fibres of the rational surface map, not a
third two-dimensional pairing component.

## 4. The nontrivial cube-root branches

For `zeta^2+zeta+1=0`, let `R_zeta(a,b)` be the resultant of the two
degree-four equations before any `t-1` division.  It is not the zero
polynomial.  Two exact specializations certify this in every
characteristic other than three: after primitive-content removal,

`R_zeta(1,2) ~ 424 zeta+47`,

`R_zeta(1,3) ~ 953 zeta+172`.                          `(TSF8)`

Their norms to the prime field are `162057` and `773877`, whose gcd is
`3`.  Hence at least one specialization is nonzero in every
characteristic different from three.  The resultant has total
`(a,b)`-degree at most `48`.  Therefore these branches also contribute
only `O(q)` collision pairs.

Combining the branches gives, for odd characteristic,

`#\{(a,b,c,d): G_aG_b^(-1)G_cG_d^(-1)=1 in PGL_2\}`

` =2d^2-d+O(q).`                                      `(TSF9)`

The implied constant is absolute.  Characteristic three can be checked
directly; it has no distinct nontrivial cube-root branch.

## 5. Spectral consequence and limitation

Since `chi_St(1)=q`, the identity-word contribution to `(TSF1)` is

`q(2d^2-d)+O(q^2)=2q^3+O(q^2)`.                       `(TSF10)`

This is the expected fourth-moment scale for `q` singular values of size
`sqrt(q)`.  The extra projective relations do not change its leading
order.  A fixed fourth moment only yields a norm bound of order `q^(3/4)`.
Growing moments may still prove a corrected `C sqrt(q)` estimate, but they
cannot prove the refuted exact `2sqrt(q)` endpoint.

No cancellation estimate for the nonidentity terms of `(TSF1)` is
claimed here.  Their individual Steinberg characters are bounded, but
absolute summation is far too large.

## 6. Verification

`verify_twisted_steinberg_fourth_moment_word_variety.py` checks `(TSF2)`,
the resultant factorization `(TSF5)--(TSF7)`, both nontrivial-root
specializations in `(TSF8)`, and direct identity-word counts over sampled
prime fields.
