# Periodized Toeplitz--Hankel Prime Covariance

## 1. Period coordinates

Write every positive integer coprime to the even modulus `N` uniquely as

`n=aN+r`, `a>=0`, `1<=r<N`, `(r,N)=1`.                 `(1.1)`

For a Hardy test vector `h`, put

`c_h(a,r)=Lambda(aN+r)b_h(aN+r)/sqrt(aN+r)`.           `(1.2)`

Odd-character orthogonality gives the exact coefficient form

`sum_(n,m)c_h(n)conj(c_h(m))
 [1_(n=m mod N)-1_(n=-m mod N)]`.                      `(1.3)`

In period coordinates the two congruences are

`m=bN+r`                                               `(difference)`

and

`m=bN+(N-r)=(b+1)N-r`.                                `(sum)`

Thus the positive channel has difference

`m-n=(b-a)N`,                                          `(1.4)`

while the negative channel has fixed total

`m+n=(a+b+1)N`.                                        `(1.5)`

The period indices are therefore Toeplitz in the first channel and Hankel in
the second. The critical Goldbach line is the first Hankel anti-diagonal
`a=b=0`.

## 2. Exact reflected residue factorization

Let `J` be reflection on reduced residues, `(Jx)(r)=x(N-r)`. For a finite
period cutoff `L`, define the Hardy-vector-valued residue sum

`U_(L,r)=sum_(0<=a<L)
 Lambda(aN+r)/sqrt(aN+r) d_(aN+r)`.                    `(2.1)`

The truncated odd-character covariance is exactly

`P_(N,L)=sum_r [U_(L,r) tensor U_(L,r)
                -U_(L,r) tensor U_(L,N-r)]`           `(2.2)`

and, because reflection permutes the reduced residues,

`P_(N,L)=1/2 sum_r
 (U_(L,r)-U_(L,N-r)) tensor
 (U_(L,r)-U_(L,N-r))`.                                `(2.3)`

This recovers positivity without separating the difference and sum channels.
It also shows why they must be centered jointly: each reflected residue fiber
contains both.

The literal terms `a=b` and equal endpoints in the first channel are exactly
the diagonal operator `D_N`. The remaining continuous Toeplitz and Hankel
cell models are the two difference beta terms and the fixed-total beta term
of `K_N`.

## 3. Cell covariance

For period cells `a,b`, the unweighted arithmetic matrix entry is

`C_N(a,b)=sum_(r mod N)^* [
 Lambda(aN+r)Lambda(bN+r)
 -Lambda(aN+r)Lambda((b+1)N-r)]`.                      `(3.1)`

For `a!=b`, its first term is a prime-pair sum at shift `|a-b|N`. Its second
term is a one-period slice of the Goldbach sum with target `(a+b+1)N`.
When `a=b`, the exact `Lambda^2` diagonal must be removed before comparison
with the model.

Hardy tests replace the constant residue weight in (3.1) by products of the
structured coefficients (1.2). Hence a scalar Hooley variance controls only
one constant-weight compression. Full slow S asks for the largest singular
value of the complete weighted Toeplitz--Hankel cell operator.

## 4. Exact collective fourth-moment target

Let `R_A` be the proven finite-window cutoff and put

`T_(N,A)=R_A(P_N-D_N-K_N)R_A`.

The Hilbert--Schmidt sufficient condition is

`Tr(T_(N,A)^2)=o(S(N)^2)`.                             `(4.1)`

Using (2.2), its first term is a fourth moment of the reflected residue
process:

`1/4 sum_(r,s)
 |<R_A(U_r-U_(N-r)),R_A(U_s-U_(N-s))>|^2`,             `(4.2)`

followed by the exact two cross terms with `D_N+K_N` and the square of that
model. Formula (4.2) is the periodized form of the connected `m=1` trace in
`reflected-connected-trace-s-criterion.md`. It jointly sums all shifts
`kN`; no absolute value is taken shift by shift.

More generally, the `2m` trace is a closed alternating Toeplitz--Hankel tensor
network. Period labels live on cycle vertices, residue labels on reflected
edges, and the `D_N+K_N` subtraction removes disconnected pairings. This is
the exact interface for a Strassen/Crofton high-trace price.

## 5. Audit of the closest progression-moment theorem

Sun-Kai Leung, *Moments of primes in progressions to a large modulus*, Forum
Mathematics 38 (2026), 555--574, computes residue-class moments assuming a
uniform `q`-variant prime `k`-tuple conjecture. Its Theorem 1.1 concerns the
one-time scalar process

`psi(X;q,r)-X/phi(q)`

averaged over residues. It requires

`X^(1-2delta/(K+3))<=phi(q)<=X/log X`.                 `(5.1)`

For the present modulus `q=N` and scale `X=N^j`, even `K=2` and the maximal
allowed `delta<1/2` force `j<5/4+o(1)`. Thus the theorem does not reach the
blocks `j>=2`, let alone the window `j=O(log log N)`.

There are three further mismatches:

1. it gives moments of one endpoint count, not the covariance process over
   all Hardy cutoffs;
2. it does not include the reflected Hankel channel in (3.1);
3. its prime `k`-tuple input has fixed `K`, whereas the connected-trace route
   needs controlled dependence for `K=4m` with growing `m` unless the
   Hilbert--Schmidt target (4.1) is proved directly.

The paper is strong evidence that a uniform prime-tuple hypothesis can
produce Gaussian residue statistics near the modulus scale. It does not
prove the collective covariance needed here.

## 6. New sufficient arithmetic statement

The cleanest nonseparated target is the following functional fixed-modulus
fourth moment:

`(FFM)  Tr([R_A(P_N-D_N-K_N)R_A]^2)=o(S(N)^2)`         `(6.1)`

for every sufficiently large even `N` and one fixed `A>4`.

`(FFM)` is stronger than slow S but weaker than controlling each shift
separately in total variation: it permits cancellation among all Toeplitz and
Hankel cells before squaring. Tail localization and
`||T_(N,A)||<=||T_(N,A)||_HS` prove

`(FFM) => ||T_N||=o(S(N))`.                            `(6.2)`

The substantive open step is to prove (6.1), not its operator-theoretic
implication.
