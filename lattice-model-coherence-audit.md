# Lattice Model and Target-Coherence Audit

## 1. The tempting discrete-model argument

Replace the continuous beta integral on a line `m+n=qN` by its integer
Riemann sum. The arithmetic and discrete model then occupy the same
anti-diagonal, with centered coefficient

`c_(m,n)=Lambda(m)Lambda(n)-S(qN)`.                    `(1.1)`

Because each pair `(m,n)` belongs to one anti-diagonal, it is tempting to
square the coefficients and expect a Frobenius gain. This would incorrectly
insert an extra factor `1/(mn)`.

## 2. Exact Hardy factorization and the missing factor

The uniformly bounded Hardy synthesis uses

`a_n=d_n/sqrt(n)`,                                     `(2.1)`

whose Fourier--Laplace form is

`a_n(X)=sqrt(2pi n)X^(-1)1_(n<=X)`.                   `(2.2)`

The prime covariance is therefore

`sum_(m,n)c_(m,n) a_m tensor a_n`,                     `(2.3)`

not a matrix with coefficients `c_(m,n)/sqrt(mn)` between the bounded
frames. Equivalently, if `A e_n=a_n`, then the discrete centered line is

`A C A^*`,                                             `(2.4)`

where `C` is the weighted anti-diagonal matrix with entries (1.1). Its
coefficient-space operator norm is

`||C||=max_(m+n=qN)|c_(m,n)|`,                         `(2.5)`

because reflection is a partial permutation. This is generally of logarithmic
size, not `o(1)`. Using the coefficient Frobenius norm is even larger and the
boundedness of `A` does not convert it into a small physical norm.

## 3. The feature vectors are coherent on a dyadic block

On a physical block with upper cutoff well above `2X`, the exact restricted
Gram kernel has the leading size

`<a_s,a_t> asymp e^(-2j)sqrt(st)/max(s,t)^2`            `(3.1)`

for `X<=s,t<=2X`, while

`||a_s||^2 asymp e^(-2j)/s`.                           `(3.2)`

Consequently the normalized correlation is

`|<a_s,a_t>|/(||a_s||||a_t||) asymp min(s,t)/max(s,t)`. `(3.3)`

It is bounded below by a positive absolute constant throughout a factor-two
box. Rank-one line features can therefore add coherently. If `K` centered
line masses have the same sign and comparable endpoint geometry, their norm
is of order `K` times one line norm; no deterministic Hilbert-space argument
replaces `K` by `sqrt(K)`.

The same phenomenon appears in the Hilbert--Schmidt square. Its diagonal
part contains the apparently small sum of individual squared weights, but
the off-diagonal terms are

`c_n conjugate(c_u)<a_n,a_u><a_(qN-n),a_(qN-u)>`.       `(3.4)`

By (3.3), these terms retain the square of the total centered Goldbach mass
on every central subinterval. They are exactly the scalar every-target
correlation that the weak Hardy--Littlewood bridge isolates.

## 4. Consequence for a Ratios-based full-S proof

A pointwise Ratios estimate of size `X^(-omega)` for each target line cannot
be combined with target counting by an abstract `ell2` argument. At maximal
`omega=1/2`, absolute summation loses `K=X/N`, and the line features are too
coherent to justify a square-root replacement.

To close the full periodized block, Ratios or reflected energy must directly
control a centered target energy, for example a bound of the schematic form

`sum_(q,q') E_q conjugate(E_(q')) G_(q,q')=o(S(N)^2)`,  `(TCE)`

where `G_(q,q')` is the actual Hardy target Gram matrix. Diagonal scalar
errors alone do not imply `(TCE)`. A common connector factorization remains
useful only when its squared norms already contain the centered energy; the
Gram inequality cannot manufacture that centering after the positive prime
and continuous model pieces have been separated.

## 5. What the lattice discretization still gives

The Riemann discretization can be used to put the arithmetic and model terms
on a common coefficient graph and to separate deterministic quadrature
error. This is a valid organizational step. It does not by itself produce a
small coefficient operator, because the surviving coherent mode is the
Goldbach/prime-difference line mass. Any proof using this graph must remove
that mode with an arithmetic asymptotic before applying frame bounds.
