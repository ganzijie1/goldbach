# Fourier-Laplace Form of the Goldbach Residual

## 1. The unitary coordinates

Li-Liu Lemma 5.2 gives a unitary map

`U_H : L2(R,w_N(xi) dxi) -> H_N`,

`(U_H f)(s)=(2pi)^(-1/2) int_R f(xi) exp(s xi) dxi`,

where

`w_N(xi)=exp(2 alpha_N xi)+exp(2 beta xi)`,

`alpha_N=1/log N` and `beta=1/8`.

Put `X=exp(-xi)`. Then `dxi=-dX/X` and the frequency-space measure becomes

`dmu_N(X)=[X^(-2 alpha_N)+X^(-2 beta)] dX/X`

on `(0,infinity)`.

## 2. Exact transform of the Dirichlet features

For every real `x>0`, set

`d_x(s)=x^(-s)/(1+s)`.

The elementary Laplace identity

`x^(-s)/(1+s)=int_(-infinity)^(-log x)
                 x exp(xi) exp(s xi) dxi`

shows that

`U_H^(-1)d_x(xi)=sqrt(2pi) x exp(xi) 1_(xi<=-log x)`.

In the `X` coordinate this vector is

`q_x(X)=sqrt(2pi) (x/X) 1_(x<=X)`.

This formula is valid for continuous `x`, so it transforms both the discrete
prime terms and the continuous Beta model in the same coordinates.

## 3. Character partial-sum process

On the half-plane of absolute convergence,

`u_chi(s)=g_chi(s)/(1+s)
 =-sum_n Lambda(n)chi(n)n^(-1/2)d_n(s)`.

Therefore its Fourier-Laplace vector is

`Q_chi(X)=-sqrt(2pi)/X sum_(n<=X) Lambda(n)chi(n)sqrt(n)`.

Under GRH, the right side belongs to the weighted `L2` space and agrees with
the continued Hardy vector by uniqueness. Hence the positive character
operator becomes the covariance operator

`U_H^(-1) P_N U_H
 =(2/phi(N)) sum_(chi odd) Q_chi tensor Q_chi`.

Odd-character orthogonality gives its integral kernel, relative to `dmu_N`,

`P_hat_N(X,Y)=2pi/(XY) sum_(n<=X,m<=Y,(nm,N)=1)
 Lambda(n)Lambda(m)sqrt(nm)
 [1_(n=m mod N)-1_(n=-m mod N)]`.

## 4. Exact diagonal

Since

`D_N=sum_((n,N)=1) [Lambda(n)^2/n] d_n tensor d_n`,

its transformed kernel is

`D_hat_N(X,Y)=2pi/(XY)
 sum_(n<=min(X,Y),(n,N)=1) n Lambda(n)^2`.

This is exactly the literal `n=m` part of `P_hat_N`.

## 5. Continuous Beta model

For `h=kN`, the three model families have relations

`y=x+h`, `x=y+h`, and `x+y=h`,

with signs `+,+,-` and density `S(h)`. Define

`M_N(X,Y)=sum_(k>=1) S(kN) [M_k^+(X,Y)+M_k^+(Y,X)-M_k^-(X,Y)]`,

where

`M_k^+(X,Y)=int_0^min(X,(Y-kN)_+) sqrt(x(x+kN)) dx`,

and

`M_k^-(X,Y)=int_max(0,kN-Y)^min(X,kN) sqrt(x(kN-x)) dx`,

with an integral interpreted as zero when its upper endpoint is below its
lower endpoint. Transforming the beta-integral formula term by term gives

`K_hat_N(X,Y)=2pi M_N(X,Y)/(XY)`.

For fixed `X,Y` only finitely many `k` contribute, so this cumulative formula
has no convergence ambiguity.

## 6. Explicit residual kernel

Define the signed arithmetic rectangle discrepancy

`A_N(X,Y)=sum_(n<=X,m<=Y,(nm,N)=1)
 Lambda(n)Lambda(m)sqrt(nm)
 [1_(n=m mod N)-1_(n=-m mod N)]
 -sum_(n<=min(X,Y),(n,N)=1) n Lambda(n)^2
 -M_N(X,Y)`.

Then the Li-Liu operator is unitarily equivalent to the integral operator on
`L2((0,infinity),dmu_N)` with kernel

`R_N(X,Y)=2pi A_N(X,Y)/(XY)`.

In particular,

`Hypothesis R(N) <=> ||R_N||_(L2(dmu_N)->L2(dmu_N)) <= delta_N`.

This is an exact arithmetic-kernel form of the spectral hypothesis.

## 7. Concrete sufficient estimates

### Weighted Schur estimate

For any positive measurable control function `p(X)`, Schur's test gives R if

`sup_X [1/p(X)] int |R_N(X,Y)| p(Y) dmu_N(Y) <= delta_N`

and the symmetric bound holds. Since `R_N` is Hermitian, one bound with a
symmetric choice of `p` suffices.

This estimate is usually too strong because it takes an absolute value before
integrating, but it is now a fully explicit sufficient arithmetic statement.

### Logarithmic blocks

Let `I_j={X:N^j<=X<N^(j+1)}` and let `Q_j` be multiplication by its indicator.
Cotlar-Stein almost orthogonality would prove R from block bounds on

`Q_j R_N Q_k`

whose row and column square-root sums are at most `delta_N`. Unlike a scalar
BDH estimate, these bounds must be uniform over functions inside each block.

### High moments

The trace moment is now the explicit closed-scale integral

`Tr(T_N^(2m))=int prod_(r=1)^(2m)
 R_N(X_r,X_(r+1)) prod_r dmu_N(X_r)`,

with `X_(2m+1)=X_1`. This is the precise closed-walk object to which tensor
network or spectral-graph bookkeeping may be applied.

## 8. Consequence for the proof strategy

The remaining new theorem is no longer merely "control the Hardy operator."
It is a pointwise-in-`N` spectral bound for the explicit centered rectangle
kernel `A_N(X,Y)` across all logarithmic prime scales. Existing GRH bounds
control the individual character partial sums, while R requires cancellation
in their covariance after the exact diagonal and the three singular-series
models are removed.

On the critical block `0<X,Y<N`, all difference channels and all sum channels
except `n+m=N` vanish. The resulting exact reflected-frame factorization and
feature Gram kernel are recorded in `goldbach-hankel-compression.md`.

For the full spectral hypotheses S/R, all logarithmic scales still matter.
For the Goldbach conclusion itself, Li--Liu Proposition 7.4 gives
`supp(U_H^(-1)v_N) subset [N/3,2N/3]`; hence the complete arithmetic
quadratic form lies in this critical block.  The cross-scale opposite-shift
counterexample to full R is therefore absent from the projected
Goldbach-visible problem.
