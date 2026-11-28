# Long-Line P-Free Fundamental-Lemma Connector

## 1. Sieve sequence on one solution line

Let `(a,b)=1`, and parameterize the positive solutions of

`a m+b l=n`                                             `(1.1)`

on an integer interval `I` of length `L` by

`m=m_0+b t`, `l=l_0-a t`.                              `(1.2)`

Let `P` be determinant-free primes in `(Y,z]`.  For squarefree
`d|product_(p in P)p`, put

`A_d=#{t in I:d|m(t)l(t)}`.                            `(1.3)`

The local calculation in `p-free-cofactor-crt-connector.md` gives the exact
multiplicative root count

`nu(p)=2-1_(p|ab)`, `nu(d)=product_(p|d)nu(p)`,         `(1.4)`

and elementary interval counting gives

`A_d=L nu(d)/d+r_d`, `|r_d|<=nu(d)`.                   `(1.5)`

## 2. Fundamental lemma

Apply Theorem 18.11(a) of Koukoulopoulos, *The Distribution of Prime
Numbers*, with sieve dimension at most two.  If `D=z^u`, then

`#{t in I:(m(t)l(t),product P)=1}`

`=L V_P(a,b)[1+O(u^(-u/2))]
  +O(sum_(d<=D;d|product P)nu(d))`,                    `(2.1)`

where

`V_P(a,b)=product_(p in P)(1-(2-1_(p|ab))/p)`.         `(2.2)`

The standard divisor sum estimate

`sum_(d<=D)2^omega(d)<<D log D`                        `(2.3)`

therefore gives

`S_P(I;a,b)=L V_P(a,b)[1+O(u^(-u/2))]+O(D log D)`.     `(PF-FL)`

This is uniform in the location of `I`, in `n`, and in the coefficient
pair, subject to determinant avoidance.

Primary source:
https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf
(Theorem 18.11(a), proved in Chapter 19).

## 3. Exact separability of the local main term

Put

`V_P^0=product_(p in P)(1-2/p)`,

`g_P(d)=product_(p|d;p in P)(p-1)/(p-2)`.              `(3.1)`

Since `(a,b)=1`, no supply prime divides both coefficients, and hence

`V_P(a,b)=V_P^0 g_P(a)g_P(b)`.                         `(3.2)`

Thus the area term

`[n/(ab)]V_P(a,b)
 =n V_P^0 [g_P(a)/a][g_P(b)/b]`                        `(3.3)`

is rank one.  It belongs to the exact local-density model rather than to the
connected error.  The coefficient divisibility correction creates no new
high-rank main matrix.

## 4. Dyadic operator consequence

On a dyadic coefficient box `a asymp A`, `b asymp B`, suppose every active
solution interval has length comparable to

`rho=n/(AB)>=L_0`.                                     `(4.1)`

Choose `D<=L_0/(log N)^B_0`.  If

`u=log D/log z ->infinity`                             `(4.2)`

and `B_0` is larger than the fixed logarithmic loss in `1/V_P(a,b)`, then
`(PF-FL)` gives uniformly

`S_P(I;a,b)-L V_P(a,b)=o(rho)`.                        `(4.3)`

The Hilbert--Schmidt norm of the resulting error matrix is therefore

`o(rho sqrt(AB))=o(M_(n;A,B))`.                        `(4.4)`

Monotone or smooth endpoint weights follow by partial summation, provided
their scaled variation is bounded.  Hence a long solution line supplies a
whole-batch P-free certificate; its prime period may be much larger than
`L`, so this strictly extends the elementary CRT-period certificate.

## 5. Adaptive cutoff and residual tail

The full stopped supply reaches `sqrt(N)/(log N)^A`, for which `u` is at
most about two even when `L` is of order `N`.  The fundamental lemma cannot
approximate that full sieve with relative `o(1)`; this is the usual parity
boundary.

Instead choose an intermediate cutoff `z=z(L)` with

`log L/log z ->infinity`.                              `(5.1)`

Section 4 removes all P-free constraints up to `z` in one batch.  Only
primes `p>z` remain.  Such a prime is either

1. larger than the current interval and handled by the large-period leaf
   estimate;
2. selected by Buchstab reindexing and moved into a coefficient, where the
   moving-leaf identity applies; or
3. tied across edges and therefore part of the rank/forest residual.

This is a rigorous long-line reduction, not a proof of `(AFEC)`. The clean
one-active coefficient branch is handled separately by the prime-weighted
rough connector. What remains on a short line `log L=O(log z)` is the
cross-edge/shared-label and joint-model part of the centered Buchstab
network. Formula `(PF-FL)` identifies the precise point where the
fundamental lemma stops and parity begins.
