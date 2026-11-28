# Determinant-Orbit Prime Wraparound

## 1. The two-copy connected tensor is a determinant surface

For a prime interval `I` and weights `a_p`, the two-copy integer coefficient
is

`b_n=sum_(p_1p_2=n)a_(p_1)a_(p_2)`.                 `(DOP1)`

The nonzero wraparound at shift `h` is

`W_h=sum_m b_(m+hq)bar(b_m)`

` =sum_(p_1p_2-r_1r_2=hq)`

`   a_(p_1)a_(p_2)bar(a_(r_1)a_(r_2))`.              `(DOP2)`

Associate to every tuple the matrix

`M=[[p_1,r_1],[r_2,p_2]]`.                           `(DOP3)`

Then

`det M=p_1p_2-r_1r_2=hq`.                            `(DOP4)`

Thus the first signed wraparound is a weighted count of prime-entry
integral points on the fixed-determinant variety

`V_(hq)={M in Mat_2: det M=hq}`.                     `(DOP5)`

This is the precise homogeneous-dynamics object behind the two-copy tensor.

## 2. Exact parity projection

Assume `q` is odd and every marked prime exceeds `2`.  Both products in
`(DOP2)` are odd, so their difference is even.  Hence

`W_h=0` for every odd h.                              `(DOP6)`

Equivalently, the fixed determinant `hq` must be even.  The local parity
condition removes exactly half of the possible nonzero lift layers before
any analytic estimate.  If an interval contains `2`, the exceptional terms
are explicit boundary tensors and can be separated.

More generally, local reductions of `(DOP4)` modulo a small prime produce
the singular-series factors for the determinant orbit.  Those factors must
be included in the main projection rather than bounded as error.

## 3. What homogeneous dynamics supplies

The variety of integral matrices of fixed nonzero determinant is a
principal homogeneous-space setting for `SL_2`.  Spectral lattice-point
methods count unrestricted integral matrices effectively, and affine sieve
produces points whose coordinate product has few prime factors.

Nevo--Sarnak prove prime-entry Zariski density for `n x n` fixed-determinant
matrices when `n>=3`, using the fact that the final determinant equation is
linear in at least three prime variables.  They explicitly state that the
`n=2` equation

`ad-bc=2m`

with all four entries prime is not known for every fixed `m`; existing
bounded-gap results only guarantee at least one determinant in a small
finite set.  This is exactly the binary critical rank of `(DOP2)`.

Recent unrestricted counts for `2 x 2` matrices with determinant `D` give
uniform asymptotics once the entry bound exceeds `D^(1/2+delta)`.  At the
critical scale `X=D^(1/2)`, the main term changes for prime or prime-square
determinants.  These results have no prime-entry weights and therefore do
not prove `(DOP2)`.

Primary sources:

- A. Nevo and P. Sarnak, *Prime and almost prime integral points on
  principal homogeneous spaces*, arXiv:0902.0692, Theorem 1.4 and Remark
  1.5(2);
- K. Dhanda, A. Haynes and S. Prasala, *Counting `2 x 2` matrices with
  fixed determinant and bounded coefficients*, arXiv:2509.16890.

## 4. The spectral route that remains viable

The determinant-orbit reformulation suggests a relative trace formula:

1. use the `SL_2 x SL_2` action to unfold the fixed-determinant delta symbol;
2. identify the Eisenstein contribution with the local determinant singular
   series and the Ratios diagonal/swapped projections;
3. insert the linked prime weights before the spectral expansion;
4. control the cuspidal spectrum by a Kuznetsov large sieve uniformly for
   `D=hq`, the dyadic intervals and Mellin heights;
5. sum the finitely many even `h` layers and the primitive conductor descent.

A sufficient critical-scale estimate for the weighted, main-term-subtracted
sum in `(DOP2)` would be a fixed power of `q` smaller than its natural
diagonal scale, uniformly for every allowed even `h`.  No audited theorem
currently provides this estimate.  The point of `(DOP2)--(DOP5)` is that
the missing spectral input is now a concrete rank-two determinant-orbit
trace formula, not an unspecified tensor inequality.

## 5. OpenAI/Strassen placement

The determinant polynomial is the alternating contraction of two
two-leg multiplication tensors.  Strassen tags retain the two product
factorizations, while the antisymmetric `2 x 2` contraction selects the
shift `hq`.  OpenAI Euclidean placement separates the local parity sector
and the finitely many lift labels.  The automorphic `SL_2` spectrum then
acts on the determinant orbit left after this tensor restriction.

This route uses the tensor framework to expose the correct homogeneous
space; it does not claim that an ordinary asymptotic tensor spectral point
proves the required cuspidal cancellation.

## 6. Verification

`verify_determinant_orbit_prime_wraparound.py` checks the exact equality
between `(DOP2)` and the determinant-weighted count, the lift labels, the
odd-`h` vanishing for odd `q`, and the explicit exceptional contribution
when the prime `2` is allowed.
