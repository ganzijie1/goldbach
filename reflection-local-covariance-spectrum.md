# Reflection-Local Covariance Spectrum

## 1. Fold the long shift into a local pair

Treating `n` and `N-n` as the shifted pair `n,n+h` makes the shift grow with
the cutoff. A more natural fixed-total coordinate is the reflected pair

`v_N(n)=(n,N-n)`.

For a prime `p`, choose `r` uniformly modulo `p` and define

`I_p(r)=1_(r=0 mod p)`,  
`J_(p,N)(r)=1_(N-r=0 mod p)`.

Both have mean `1/p` and variance

`v_p=(p-1)/p^2`.

Their covariance is exact:

`c_(p,N)=E[(I_p-1/p)(J_(p,N)-1/p)]
 = (p-1)/p^2` if `p|N`, and `-1/p^2` if `p` does not divide `N`.

The normalized local correlation is therefore `1` at primes dividing `N`
and `-1/(p-1)` otherwise.

## 2. The local two-point spectrum

The centered divisibility covariance matrix is

`C_(p,N)=[[v_p,c_(p,N)],[c_(p,N),v_p]]`.

Its eigenvectors are the sum and difference modes `(1,1)` and `(1,-1)`.
The eigenvalues are:

- if `p|N`: `2(p-1)/p^2` and `0`;
- if `p` does not divide `N`: `(p-2)/p^2` and `1/p`.

This is a literal finite-dimensional spectrum attached to the Goldbach
reflection. The vanishing difference mode for `p|N` records that the two
divisibility events coincide. The smaller sum-mode eigenvalue for `p` not
dividing `N` records their mutual exclusion.

## 3. Exact reconstruction of the singular series

The probability that neither reflected endpoint is divisible by `p` is

`P_p(N)=1-1/p` if `p|N`, and `1-2/p` otherwise.

Divide by the independent-prime baseline `(1-1/p)^2`. The local density ratio
is

`sigma_p(N)=p/(p-1)` if `p|N`, and
`sigma_p(N)=p(p-2)/(p-1)^2` otherwise.

Consequently

`S(N)=prod_p sigma_p(N)`

for even `N`, with the usual convergent interpretation. Thus the Goldbach
singular series is exactly the determinant-free product of local reflection
avoidance corrections encoded by `C_(p,N)`. No heuristic independence is
needed for the one-prime calculation; only the passage to all primes is
global.

## 4. Finite-prime tensorization

For a finite prime set `P` and uniform `r mod Q`, `Q=prod_(p in P)p`, the
Chinese remainder theorem makes the local residue coordinates independent.
Hence the joint reflected divisibility law is the tensor product

`otimes_(p in P) C_(p,N)`

after centering each two-point coordinate. Its eigenvectors are tensor
products of local sum/difference modes and its eigenvalues are products of
the local eigenvalues above.

For `n` uniform in an interval of length `X`, this product law is approximated
with total-variation error at most `Q/X` before further tests. Therefore the
finite-prime tensor spectrum is effective as long as the selected modulus
product remains well below `X`.

This gives a concrete place for contractive tensor spectra: unlike the raw
prime tensor, the factors are normalized covariance matrices with an absolute
scale and known singular directions.

## 5. The remaining global obstruction

Primality requires avoiding all primes up to about `sqrt(N)`. Their product is
far larger than `N`, so the exact finite tensorization cannot be extended by
the elementary CRT comparison. Truncating to a product below `N` is a sieve,
and positive covariance/singular-value bounds alone encounter the parity
barrier.

The OpenAI two-point Chowla proof overcomes parity for fixed translations by
centered prime supplies and a high-trace argument. Its direct block transfer
uses

`L=(log X)^(1/A)`, `A>=1000`, `M=exp(103L)`,
and maximum displacement `R_L=h exp(100L)`.

The boundary comparison requires `M>>R_L`, which naturally restricts a
uniform version of that implementation to roughly

`h << exp(3(log X)^(1/A))`.

Goldbach reflection corresponds to scale `h asymp X` if unfolded as a
translation, far outside this range. Folding removes that geometric boundary
loss, but a new reflected centered-prime trace theorem is still required to
control the global parity component.

## 6. Proposed reflected trace target

Let `B_(N,P)` be the centered bipartite incidence operator whose left vertex
is `n`, right vertex is `N-n`, and whose prime-coordinate blocks are normalized
by `C_(p,N)` for `p in P`. A viable new theorem would be a dimension-free bound

`||B_(N,P)-B_(N,P)^local||
 <= C sqrt(S(N)/N)(log N)^(3/2)`                              `(RCT)`

uniformly as the prime supplies grow through the sieve range, with the local
tensor product supplying `B^local`. The reflection avoids an `h`-sized edge;
the norm must instead be controlled through centered residue complexity.

After inserting the von Mangoldt/logarithmic weights and taking the projective
limit over prime supplies, `(RCT)` would feed directly into the reflected Gram
operator. This target is not proved. Its advantage is diagnostic precision:
it centers by the exact local two-point spectrum and asks only for the global
departure from the CRT tensor model.

