# Sparse-Target Projection Barrier

## 1. Root-of-unity projection

Write `e(x)=exp(2 pi i x)` and let

`F(alpha)=sum_(r in Z)c_r e(r alpha)`

be a trigonometric polynomial.  The operator

`P_N F(alpha)=N^(-1)sum_(a=0)^(N-1)F(alpha+a/N)`        `(1.1)`

is the orthogonal projection in `L^2(R/Z)` onto the frequencies divisible
by `N`.  Indeed,

`P_NF(alpha)=sum_(N|r)c_r e(r alpha)`,                 `(1.2)`

and hence Parseval gives the exact identity

`||P_NF||_2^2=sum_k|c_(kN)|^2<=sum_r|c_r|^2=||F||_2^2`. `(1.3)`

There is no universal factor `1/N` in (1.3).  This remains true when `F`
is a square: for `S(alpha)=e(N alpha)`, one has
`F=S^2=e(2N alpha)` and `P_NF=F`.  Thus neither positivity nor the algebraic
form of a Goldbach exponential square creates a density saving by itself.

## 2. Applying the 2026 additive fourth moment

Let `E(r;X)` denote the smoothed minor-arc Goldbach or prime-difference
coefficient at target `r`.  Huixi Li and Zhixin Liu prove under `Q_Theta`
(and therefore under Dirichlet GRH) that

`sum_r|E(r;X)|^2<<X^(5/2)(log X)^100`.                `(2.1)`

Equations (1.2)--(1.3) give only

`sum_k|E(kN;X)|^2<<X^(5/2)(log X)^100`.               `(2.2)`

This is not a technical loss: the root-of-unity projector is a contraction
of norm exactly one, and the square example above saturates it.  Any saving
for the prime square must therefore use arithmetic equidistribution across
the residue of the additive target, not Fourier orthogonality alone.

## 3. Exact comparison with the Hardy block

Put `X=N^j` and restrict both endpoints to a fixed dyadic box of size `X`
inside the `j`th physical block.  The Li--Liu coefficient contains
`1/sqrt(mn) asymp 1/X`.  Moreover the restricted Hardy feature satisfies

`||Q_jq_n|| asymp e^(-j)`                              `(3.1)`

uniformly on such an interior box; the lower bound was proved in
`cross-scale-compactness-barrier.md`, and the upper bound follows directly
by integrating `2 pi n^2 Z^(-3-2/log N)` from `Z>=n`.

Even in the most favorable scalar-diagonal surrogate, where different
targets are declared orthogonal and all variation along a target line is
discarded, (2.2) therefore yields only

`||E_(N,j)||_(HS)
 <<e^(-2j)X^(-1)(sum_k|E(kN;X)|^2)^(1/2)
 <<e^(-2j)X^(1/4)(log X)^50`.                          `(3.2)`

For every fixed `j>=1`, the last expression grows like `N^(j/4)` up to
logs.  Formula (3.2) is not a lower bound on the true centered operator and
does not disprove slow S.  It proves that the additive fourth moment plus
Hardy decay and target orthogonality cannot establish the required block
estimate.

## 4. Why a density `1/N` gain is still insufficient

Suppose one additionally postulates the random-density estimate

`sum_k|E(kN;X)|^2<<N^(-1)X^(5/2)(log X)^C`.            `(4.1)`

Then (3.2) improves only to

`e^(-2j)N^(-1/2)X^(1/4)(log X)^(C/2)
 =e^(-2j)N^(j/4-1/2)(log X)^(C/2)`.                   `(4.2)`

At `j=2` this has no power saving, and for `j>2` it grows.  Hence ordinary
equidistribution of target frequencies among the `N` residue classes would
not close the high blocks.

Ignoring the harmless `e^j`, singular-series and polylogarithmic factors,
the scalar energy needed by this optimistic surrogate is

`sum_k|E(kN;X)|^2=o(X^2)`.                             `(STM_j)`

Compared with (2.1), this requires an `X^(-1/2)` energy saving.  For
`X=N^j`, that is `N^(-j/2)`, not merely the density `N^(-1)` once `j>2`.
The actual Li--Liu problem is stronger still: it needs the analogous
Hardy-valued, jointly `D_N+K_N`-centered estimate before scalar target-line
integration.  That vector statement is precisely the fixed-modulus
`(FFM)/(PCB-RE)` interface already isolated in the package.

## 5. Consequence

The 2026 additive theorem cannot remove even the high fixed-`j` blocks by
root-of-unity extraction.  A successful continuation must prove genuinely
new cancellation inside the selected multiples, for example a vector-valued
large-sieve or reflected-energy theorem with an `X^(-1/2)` energy gain and
joint model centering.  This is arithmetic content, not an omitted use of
Parseval.

Primary source:

https://arxiv.org/abs/2610.26756
