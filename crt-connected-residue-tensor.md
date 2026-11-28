# The Connected CRT Residue Tensor

## 1. Definition

Let `P` be a finite set of primes and

`Q=prod_(p in P)p`.

For an interval `I` of `L` consecutive integers, define its joint residue
tensor

`R_(I,P)=(1/L)sum_(n in I) tensor_(p in P)e_(n mod p)`

in `tensor_(p in P) ell2(Z/pZ)`.  The independent CRT model is

`U_P=tensor_(p in P)[(1/p)sum_(r mod p)e_r]`.

Define the connected boundary tensor

`Delta_(I,P)=R_(I,P)-U_P`.                              `(1.1)`

It vanishes identically when `I` is a union of complete residue periods
modulo `Q`.

## 2. Exact interval bound

Write `L=kQ+r`, `0<=r<Q`.  Exactly `r` residue classes modulo `Q` occur
`k+1` times in `I`, and the other `Q-r` classes occur `k` times.  Hence the
`ell1` distance between the interval residue law and the uniform law is

`||Delta_(I,P)||_1
 =2r(Q-r)/(LQ)
 <=Q/(2L)`.                                             `(2.1)`

The coefficient identification from `Z/QZ` to the CRT tensor basis is an
isometry for every `ellp` norm.  Therefore

`||Delta_(I,P)||_2<=||Delta_(I,P)||_1<=Q/(2L)`.          `(2.2)`

This is uniform in the position of `I` and contains no unspecified
constant.

## 3. Reflected Goldbach lift

For each prime define

`V_(p,N)e_r=e_r tensor e_(N-r)`.

The images of the basis vectors are orthonormal, so `V_(p,N)` is an
isometry.  The tensor product `V_(P,N)=tensor_p V_(p,N)` sends the residue
label of `n` to the paired reflected labels of `(n,N-n)`.  Consequently the
reflected connected tensor

`Delta_(I,P)^ref=V_(P,N)Delta_(I,P)`

satisfies the same exact bound

`||Delta_(I,P)^ref||_2<=Q/(2L)`.                        `(3.1)`

The growing translation `N` has disappeared: reflection is implemented by
a local basis permutation and costs no Hilbert norm.

## 4. Crofton--Schatten price

For every cut flattening, the Schatten `2`-price of a tensor equals its
squared Hilbert norm.  Therefore, if the occupied sites have mean width
`W(S)`, the energy of `crofton-schatten-euclidean-price.md` satisfies

`H_2(Delta_(I,P);x)=W(S)log||Delta_(I,P)||_2^2`.         `(4.1)`

Combining (2.2) and (4.1),

`H_2(Delta_(I,P);x)
 <=2W(S)log[Q/(2L)]`.                                   `(4.2)`

The same holds for the reflected lift.  Thus the connected tensor has a
strictly negative Euclidean energy whenever `Q<2L`.

More concretely, if `Q<=L^(1-epsilon)`, then

`||Delta_(I,P)^ref||_2<=L^(-epsilon)/2`,                `(4.3)`

and its energy has a negative term
`-2epsilon W(S)log L`.

Every product of local Hilbert contractions applied to this tensor inherits
the same norm bound.  This proves genuine tensor concentration for all
normalized local residue tests below the CRT period threshold.

## 5. Prime-supply range

For `P={p:p<=z}`, the prime number theorem gives

`log Q=theta(z)=(1+o(1))z`.

Hence any fixed choice

`z<=(1-epsilon)log L`

lies in the decaying regime (4.3).  All local reflected divisibility
dependence from these small primes is therefore captured by the singular
series plus a power-saving connected tensor.

Primality is not a bounded-norm local function of only these residues.
Detecting that both `n` and `N-n` have no prime factor up to their square
roots requires prime supplies whose product is exponentially larger than
`L`.  The exact estimate (2.2) then becomes useless.  This is the tensor form
of the sieve parity barrier.

## 6. Consequence for Hypothesis S

The CRT/small-prime part of the proposed tensor proof is now complete:

1. the local reflected covariance spectrum and singular-series factors are
   exact;
2. their connected interval-versus-CRT tensor decays by `Q/L`;
3. reflection is an isometric local map, so the bound is uniform in the
   growing Goldbach total `N`;
4. the Crofton--Schatten energy records this decay with absolute scale.

What remains is a large-prime connected-supply theorem that crosses the
period threshold without expanding into total variation.  OpenAI's ordinary
two-point Chowla trace method is a model for such parity breaking, but its
published affine theorem fixes the coefficients and supplies no uniformity
when the constant term grows with the cutoff.  A reflected version would
need to preserve the isometric folding above throughout the multiplicative
dilation and high-trace argument.

Until that theorem is proved, (3.1) is a rigorous small-prime component of a
tensor proof of S, not the full proof.
