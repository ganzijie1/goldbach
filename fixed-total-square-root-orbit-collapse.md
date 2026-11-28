# Fixed-total square-root orbit collapse

## 1. Collision geometry on a Goldbach anti-diagonal

The odd-character fourth design gives the signed kernel

`1_(ab=cd)-1_(ab=-cd)` in `G=(Z/NZ)^x`.

On a fixed-total Goldbach line the endpoint residues are

`(a,b)=(x,-x)`, `(c,d)=(y,-y)`.

Consequently

`ab=cd  <=> x^2=y^2 (mod N)`,

`ab=-cd <=> x^2=-y^2 (mod N)`.                       `(SR1)`

Since prime endpoints not dividing `N` are units, put `r=y/x`. Then `(SR1)`
is exactly

`r^2=1 (mod N)` or `r^2=-1 (mod N)`.                 `(SR2)`

Thus the single-character fourth-design energy collapses, after restricting
its four coefficient slots to two fixed-total endpoint pairs, to finitely many
square-root permutation orbits.

## 2. Exact orbit expansion

Let

`R_+(N)={r in G:r^2=1}`, `R_-(N)={r in G:r^2=-1}`.

For any pair-amplitude `g:G->C`, the signed fourth collision form is

`Q_N(g)=sum_(r in R_+)sum_x g(x)overline(g(rx))
        -sum_(r in R_-)sum_x g(x)overline(g(rx))`.     `(SRQ)`

Each inner sum is a correlation with a unitary permutation. Hence the orbit
collapse removes the four-variable combinatorics but does not itself create a
small norm.

Write `N=2^a prod_(j=1)^s p_j^(e_j)` with odd `p_j`. The Chinese remainder
theorem gives

`#R_+(N)=2^s*c_a`,

where `c_a=1` for `a=0,1`, `c_a=2` for `a=2`, and `c_a=4` for `a>=3`. Also
`R_-(N)` is empty if `a>=2` or any odd `p_j=3 (mod 4)`; otherwise

`#R_-(N)=2^(#{j:p_j=1 (mod 4)})`.                    `(SRC)`

In particular both counts are at most `2^(omega(N)+1)=N^(o(1))`.

## 3. CRT sign structure

Every `r in R_+(N)` is a choice of local sign on each odd prime-power factor
(with the familiar extra two-adic roots). Away from the two-adic exception,
there are complementary divisors `D,E` of `N` such that

`rx=x (mod D)`, `rx=-x (mod E)`.                     `(CRT-sign)`

The Wick orbits are the global choices `r=1` and `r=-1`. A nontrivial root is
a mixed CRT sign pattern: it copies the first endpoint on one set of local
factors and reflects it on the complementary set. Roots of `-1`, when they
exist, are local quarter-turn patterns.

This explains the relationship with the existing local covariance tensor:
the non-Wick part is not arbitrary sum-product energy; it is a sum of
subpower-many local sign/quarter-turn correlation operators.

## 4. Auxiliary diagonal target

For a diagonal single-character fourth statistic, one may ask for

`sum_(r in R_+\{+1,-1}) <g_N,P_r g_N>
 -sum_(r in R_-)<g_N,P_r g_N>=o(delta_N^2)`,          `(ROOT4)`

with the diagonal/reflection Wick terms allocated to an appropriate model.

This target is strictly narrower than general `(SP4)`. It asks for prime-pair
decorrelation under explicit CRT involutions/quarter turns, not under all
multiplicative collisions.

It is **not** a reduction of `(Z4_N)`. The exact projected Hilbert--Schmidt
energy has two independent character indices, so opening it yields a product
of two order-two reflection projectors rather than the order-four kernel used
in `(SR1)`. See `character-fourier-design-vs-cue.md`, `(X2x2)`.

## 5. What remains difficult

The trivial operator bound is

`|Q_N(g)|<=(#R_++#R_-)||g||_2^2`,

which has no saving. A nontrivial `r` maps `x` to the representative of `rx`
in the physical interval; after opening that map into affine pieces, one meets
four prime forms

`x`, `N-x`, `rx-kN`, `N-(rx-kN)`.

Their coefficients and the piece count grow with `N`. Fixed-coefficient
linear-forms theorems, GRH for individual characters, and classical
Bombieri--Vinogradov estimates do not give the required every-`N`, jointly
centered operator bound.

A coefficient-uniform four-prime estimate on these CRT root orbits would be a
valid theorem for the diagonal statistic. It cannot close the projected fourth
moment without a separate comparison showing that the double-projector
cross-character energy is dominated by, or reducible to, this diagonal form.
No such comparison is known, and the naive identification is false at the
level of exact character orthogonality.
