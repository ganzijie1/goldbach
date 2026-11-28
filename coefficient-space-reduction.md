# Coefficient-Space Reduction

## 1. Hardy feature vectors

For integers `n` coprime to `N`, define

`d_n(s)=n^(-s)/(1+s)`

on the Li-Liu strip `alpha_N < Re(s) < beta`, where
`alpha_N=1/log N` and `beta=1/8`. On the initial half-plane of absolute
convergence,

`u_chi = (L'/L)(1/2+s,chi)/(1+s)
       = -sum_n (Lambda(n)/sqrt(n)) chi(n) d_n`.

Li-Liu's boundary norm calculation gives

`||d_n||^2 = pi [n^(-2 alpha_N)/(1+alpha_N)
                 + n^(-2 beta)/(1+beta)]`.

For `h` in the Hardy space, put `b_h(n)=<h,d_n>`. Then

`|b_h(n)| <= ||h|| ||d_n|| << ||h|| n^(-alpha_N)`.

The map `h -> (b_h(n))` is not the full sequence space: it is a reproducing
kernel image with Gram matrix `<d_m,d_n>`. Any large-sieve theorem only needs
to hold on this structured image, but it must hold uniformly on its unit ball.
The exact transform of `d_n` is a nested exponential tail, not a point mass;
see `fourier-laplace-residual.md` for the resulting continuous-scale kernel.

## 2. Exact odd-character projector

For `(mn,N)=1`, odd-character orthogonality is

`(2/phi(N)) sum_(chi odd) chi(n) conj(chi(m))
 = 1_(n=m mod N) - 1_(n=-m mod N)`.

Consequently, first on a dense truncated core and then by the Li-Liu limiting
argument,

`<P_N h,h>` equals

`sum_(n,m) Lambda(n)Lambda(m)/sqrt(nm)
   [1_(n=m mod N)-1_(n=-m mod N)]
   b_h(n) conj(b_h(m))`.

The literal diagonal `n=m` is

`<D_N h,h> = sum_n Lambda(n)^2/n |b_h(n)|^2`.

After removing it, the remaining congruence pairs are exactly the three
Li-Liu families

`m=n+kN`, `n=m+kN`, and `n+m=kN`.

Subtracting `<K_Nh,h>` centers these off-diagonal pairs by their singular
series and Beta-integral model. This proves the exact coefficient-space form
of the centered character covariance discrepancy.

## 3. Scale of the global unit ball

Because `alpha_N=1/log N`, the worst allowed coefficient decay is

`n^(-alpha_N)=exp(-log(n)/log(N))`.

Thus a dyadic scale `n around N^c` is suppressed only by `exp(-c)`. A crude
positive tail estimate at scale `X` behaves like a logarithmic factor times

`X^(-2/log N)`.

To make such a tail as small as `N^(-1)` at the squared R scale requires

`log X` of order `(log N)^2`.

This is not a lower bound on every possible proof: cancellation can reduce the
tail before absolute values are taken. It does show why a proof based on a
finite truncation plus positive tail control would need ranges as large as

`X=exp(c (log N)^2)`.

By contrast, the arithmetic vector `v_N` comes from a compactly supported
Mellin weight. Its coefficient pairing localizes the direct quadratic form to
the Goldbach scale `n around N`. This is a concrete reason that controlling
`<T_Nv_N,v_N>` may be substantially easier than proving the global operator
bound required by S or R.

## 4. Block operator program

Let `Q_j` select a smooth block `n around exp(j log N)=N^j` in coefficient
space. A rigorous proof program would establish:

1. bounded synthesis and analysis maps between the Hardy space and the
   structured coefficient blocks;
2. a centered fixed-modulus bilinear estimate for every block pair
   `Q_j T_N Q_k`;
3. off-diagonal decay in `|j-k|` from Mellin smoothness;
4. summability over `j,k` before taking the operator norm;
5. a final bound at the S or R threshold.

The arithmetic step is item 2. The other items organize the infinite Hardy
range but cannot replace the missing prime-pair cancellation.
