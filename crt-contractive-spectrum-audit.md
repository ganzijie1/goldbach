# CRT Tensorization versus Contractive Tensor Prices

## 1. Question

The reflected local covariance matrices in
`reflection-local-covariance-spectrum.md` tensorize exactly over a finite set
of primes by the Chinese remainder theorem.  This note tests whether either

1. the ordinary Strassen/OpenAI spectral price, or
2. the norm-sensitive contractive spectrum

can turn that local tensor product into the `o(1)` estimate required by the
surviving slow Hypothesis S.

The answer is negative for the positive local covariance tensor itself.  The
calculation is exact and identifies the additional signed object that a
successful tensor argument would have to control.

## 2. Local covariance prices

Recall

`C_(p,N)=[[v_p,c_(p,N)],[c_(p,N),v_p]]`,

with `v_p=(p-1)/p^2`.  Its eigenvalues are

- `2(p-1)/p^2,0` if `p|N`;
- `(p-2)/p^2,1/p` if `p` does not divide `N`.

For the contractive Schatten spectral point

`F_s(C)=Tr(C^s)`, `s>=1`,

this gives

`F_s(C_(p,N))=[2(p-1)/p^2]^s` if `p|N`,                `(2.1)`

and

`F_s(C_(p,N))=[(p-2)/p^2]^s+(1/p)^s` otherwise.        `(2.2)`

For a finite prime set `P`, CRT gives

`C_(P,N)=tensor_(p in P) C_(p,N)`,

so tensor multiplicativity gives the exact global price

`F_s(C_(P,N))=prod_(p in P)F_s(C_(p,N))`.              `(2.3)`

In particular,

`||C_(P,N)||
 =Q^(-1) prod_(p in P,p|N) [2(p-1)/p]`,                `(2.4)`

where `Q=prod_(p in P)p`.  This small value is only the unnormalized rare
divisibility-event scale.

## 3. Whitening removes the apparent decay

To compare different primes on unit variance, whiten by

`W_(p,N)=C_(p,N)/v_p`.

The eigenvalues become

- `2,0` if `p|N`;
- `(p-2)/(p-1),p/(p-1)` if `p` does not divide `N`.

Therefore

`||tensor_(p in P) W_(p,N)||
 =2^(omega_P(N)) prod_(p in P,p does not divide N)p/(p-1)`. `(3.1)`

If `P={p:p<=z}` and `N` is even, comparison with the Mertens product gives

`||tensor_(p<=z) W_(p,N)|| >=prod_(p<=z)p/(p-1)
 asymp exp(gamma)log z`.                                `(3.2)`

Indeed, replacing a factor `p/(p-1)` at a prime dividing `N` by `2`
multiplies the product by `2(p-1)/p>=1`.

Thus the norm-sensitive tensor price grows.  The `Q^(-1)` in (2.4) is
exactly canceled when the rare local events are restored to unit variance.
Local positive covariance has no hidden `o(1)` factor.

## 4. The same obstruction for sifted avoidance tensors

Let

`Z_(p,N)=1_(p does not divide n(N-n))/P_p(N)`,

where `P_p(N)` is the local probability that neither reflected endpoint is
divisible by `p`.  Then `E Z_(p,N)=1`, while

`E Z_(p,N)^2=1/P_p(N)`.                                 `(4.1)`

CRT independence gives

`E [prod_(p in P)Z_(p,N)]^2=prod_(p in P)1/P_p(N)`.     `(4.2)`

For primes not dividing `N`, `P_p(N)=1-2/p`, while at primes dividing `N` it
is `1-1/p`.  Uniformly in even `N`, the product in (4.2) is at least a
positive multiple of `log z` by Mertens' theorem; for fixed `N` it has order
`(log z)^2`.  The centered sifted indicator therefore has a growing, not
vanishing, `L2` fluctuation.  The singular series is its local mean
correction, not a concentration theorem.

## 5. What ordinary Euclidean prices see

For order-two tensors under arbitrary local linear restriction, the ordinary
Strassen spectrum only sees rank.  Here

- `rank(C_(p,N))=1` when `p|N`;
- `rank(C_(p,N))=2` when `p` does not divide `N`.

Thus the rank of the CRT tensor is

`2^(number of p in P with p not dividing N)`.           `(5.1)`

OpenAI's Euclidean price is a scaled logarithm of such an ordinary spectral
point.  It can price the routing distance of the shared prime labels, but it
is invariant under nonzero scalar rescaling and therefore cannot distinguish
(2.4) from the whitened tensor (3.1).

The direct-sum bound for alternative networks also cannot supply the missing
cancellation.  Expanding a sieve product into its local alternatives creates
exponentially many signed terms; replacing their signed sum by a direct sum
adds an entropy price and discards the cancellation that Hypothesis S needs.

## 6. Exact consequence for the proof program

The two available spectral theories fail in complementary ways:

1. ordinary Strassen/OpenAI prices retain routing complexity but erase
   amplitude;
2. contractive Schatten prices retain amplitude, but the positive CRT tensor
   has norm at least of logarithmic order after normalization.

Consequently a successful tensor proof cannot stop at the product of local
positive covariance matrices.  It must introduce a signed connected tensor,
for example a cumulant of the centered prime-supply network after subtracting
the singular-series model, and prove that its high contractive prices decay.

This is exactly the arithmetic content missing from the finite-window block
criterion `(FBCC)`.  Euclidean placement can still organize shared labels in
that connected trace expansion, but it does not prove the connected-cumulant
bound by itself.
