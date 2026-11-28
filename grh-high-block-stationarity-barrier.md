# GRH High-Block Stationarity Barrier

## 1. The tempting relative-error argument

For a reduced residue `r mod N`, Dirichlet GRH gives

`psi(X;N,r)=X/phi(N)+O(sqrt(X)log^2(2NX))`.             `(1.1)`

When `X=N^j` with `j>2`, the error is smaller than the progression main term
by the power `N/sqrt(X)=N^(1-j/2)`. This suggests that high period blocks
might become elementary under GRH. The suggestion is false for the Li--Liu
covariance because its Hardy vector has a different normalization.

## 2. The normalized error is stationary

The opposite-residue vector is

`E_r(X)=sqrt(2pi)/X [
 sum_(n<=X,n=r mod N)Lambda(n)sqrt(n)
 -sum_(n<=X,n=-r mod N)Lambda(n)sqrt(n)]`.              `(2.1)`

Partial summation turns the `sqrt(X)` error in (1.1) into an `O(X)` error
after the `sqrt(n)` weight is inserted. The outside factor `1/X` then gives

`E_r(X)<<log^2(2NX)`,                                  `(2.2)`

with no power decay in `X/N^2`. In explicit-formula language, on GRH the
factor `X^(rho-1/2)` becomes `X^(i gamma)`: increasing `X` changes the phase
of the zero contribution but not its amplitude. High physical scale is a
longer observation time for the zero process, not a damping parameter.

## 3. Aggregate Parseval still gives no fixed-block decay

Finite Fourier Parseval on the reduced residue group, followed by the GRH
character bound, gives the dimension-free estimate already proved in
`grh-opposite-residue-tail.md`:

`sum_r|E_r(X)|^2<<log^4(2NX)`.                         `(3.1)`

Let `Q_j` restrict the Fourier--Laplace variable to
`N^j<=X<N^(j+1)`. Since

`P_N=(1/2)sum_r E_r tensor E_r`,                       `(3.2)`

positivity and Tonelli yield

`Tr(Q_jP_NQ_j)
 =(1/2)sum_r||Q_jE_r||^2
 <<int_(N^j)^(N^(j+1))
   log^4(2NX)X^(-2/log N)dX/X + O(N^(-j/4)polylog(N))`.
                                                               `(3.3)`

With `u=log X/log N`, the first integral is exactly

`(log N)^5 int_j^(j+1)
 e^(-2u)(u+1+log(2)/log(N))^4 du`.                    `(3.4)`

Consequently

`Tr(Q_jP_NQ_j)
 <<e^(-2j)(j+1)^4(log N)^5`                           `(3.5)`

up to an absolute constant. The residue dimension has disappeared, but for
every fixed `j` the bound grows polylogarithmically. It becomes useful only
when `j` itself grows like a sufficiently large multiple of `log log N`,
which is precisely the remote-tail localization already proved.

## 4. Why separate component bounds cannot finish

The desired object is

`Q_j(P_N-D_N-K_N)Q_j`,                                 `(4.1)`

not the positive term `Q_jP_NQ_j`. Equations (3.3)--(3.5) discard the
centered cancellation with the diagonal and beta model. Bounding all three
components separately therefore leaves polylogarithmic size even though the
conjectured residual is `o(S(N))`.

This also explains why the elementary relative error in (1.1) cannot prove
that all `j>2` blocks vanish. The missing estimate is a covariance theorem
for the stationary zero oscillations, jointly across characters and jointly
with the Toeplitz--Hankel model. On the prime side this is `(FFM)/(PCB-RE)`;
on the zero side it is a matrix-valued pair-correlation statement. GRH fixes
the real parts of the zeros but supplies no such correlation law.

## 5. Consequence

The high finite-window blocks cannot be reduced to the critical blocks by a
single-residue PNT under GRH. Any successful high-scale theorem must exploit
one of:

1. cancellation of zero phases after averaging over odd characters;
2. a centered fixed-modulus fourth moment for `L'/L`;
3. a prime-side reflected energy estimate retaining `D_N+K_N` jointly.

The power saving `N^(1-j/2)` belongs to the unweighted progression main
term; it is not present in the normalized Li--Liu covariance.
