# Marked-Prime Character Replica Moments

## 1. The prime mixer in the character family

Let `q` be prime and let `I` be a set of ordinary primes contained in
`(P,2P]`, none equal to `q`.  For arbitrary complex weights `a_p`, put

`lambda_I(chi)=sum_(p in I)a_p chi(p)`,

`sigma_I^2=sum_(p in I)|a_p|^2`.                      `(MPR1)`

For the linked ratio mixer one takes

`a_p=p^(-alpha)(1-p^(alpha-gamma))V(p/P)`.

The estimate below is independent of GRH.  It uses the family of all
multiplicative characters and the fact that tensor copies retain the prime
labels until the final character contraction.

## 2. Exact replica-moment bound below the conductor

Suppose `(2P)^k<q`.  Character orthogonality gives

`1/(q-1) sum_(chi mod q)|lambda_I(chi)|^(2k)`

` =sum_(p_1...p_k=r_1...r_k)`

`   a_(p_1)...a_(p_k)bar(a_(r_1)...a_(r_k))`.         `(MPR2)`

There is no modular wraparound because both products are positive and less
than `q`.  Unique factorization says that the two `k`-tuples have the same
prime multiset.  Every ordered tuple has at most `k!` permutations, hence

`1/(q-1) sum_chi |lambda_I(chi)|^(2k)`

` <=k! (sigma_I^2)^k`.                                `(MPR3)`

Equivalently,

`||lambda_I||_(L^(2k)(characters))`

` <=(k!)^(1/(2k))sigma_I<<sqrt(k)sigma_I`.            `(MPR4)`

Removing the principal character preserves the unnormalized upper bound;
normalizing by the `q-2` primitive nonprincipal characters costs only
`(q-1)/(q-2)`.

For linked critical-line weights,

`sigma_I^2<=4 sum_(P<p<=2P)1/p<<1/log P`.             `(MPR5)`

Thus every fixed admissible replica moment tends to zero at the natural
one-mark scale, even though the worst individual character is only bounded
polylogarithmically by GRH.

## 3. Several disjoint marked intervals

Let `I_1,...,I_J` be pairwise disjoint prime sets and put

`Lambda(chi)=prod_(j=1)^J lambda_(I_j)(chi)`.

If every product formed by selecting one prime from each interval is less
than `q`, then orthogonality and unique factorization give the exact identity

`1/(q-1)sum_chi |Lambda(chi)|^2`

` =prod_(j=1)^J sigma_(I_j)^2`.                       `(MPR6)`

Disjointness prevents a prime from moving between interval labels.  Formula
`(MPR6)` is the clean multi-leg tensor law needed for Euclidean assembly:
the square energies multiply before the alternatives are summed.

## 4. Weighted cofactor interface

For any character-family function `F(chi)`, Holder and `(MPR3)` give

`E_chi |lambda_I(chi)F(chi)|^2`

` <=(k! sigma_I^(2k))^(1/k)`

`   *(E_chi |F(chi)|^(2k/(k-1)))^((k-1)/k)`.          `(MPR7)`

This is the rigorous interface to the unmarked cofactor in the one-mark
decomposition.  It converts a sufficiently controlled cofactor moment into
a factor `O(k/log P)` at the squared level.  Multiple disjoint marks use
`(MPR6)` before Holder.

The missing input is now explicit: the relevant cofactor is another linked
ratio polynomial with the diagonal and swapped components removed.  Its
required moment cannot be replaced by an arbitrary large-sieve bound,
because that would lose the exact Ratios centering.

## 5. Strassen and OpenAI interpretation

The `k`th replica expands the prime mixer tensor into `k` labeled copies.
The character-family contraction in `(MPR2)` is a diagonal tensor on the
product residue.  Below the conductor, its surviving terms are exactly the
permutation pairings of equal prime multisets.  This is a genuine arithmetic
use of tensor powers: the `k!` in `(MPR3)` is the complete pairing entropy.

The OpenAI tagged-permutation construction can encode these pairings and
the distinct interval labels at logarithmic payload width.  Hilbert
placement combines the interval legs at their square-function price.
Strassen multiplication propagates `(MPR3)` and `(MPR6)` through further
tensor products.  None of these geometric operations estimates the
cofactor in `(MPR7)`; they preserve a saving supplied by orthogonality and
unique factorization.

## 6. Exact remaining obstruction

Replica moments solve the marked prime legs only while their integer product
stays below `q`.  A complete proof still has to:

1. cover the coefficient mass by admissible marked sectors without an
   `l1` loss;
2. estimate the centered linked cofactor moment in `(MPR7)`;
3. handle the first product wraparound `prod p_i-prod r_i=hq`;
4. match the surviving permutation pairings with both Ratios main terms.

The first non-pairing replica configuration is therefore no longer vague:
it is precisely a multiplicative product-wraparound congruence.  This is
the next arithmetic tensor to analyze.

## 7. Verification

`verify_marked_prime_character_replica_moments.py` checks character
orthogonality, exact integer-product moments, the `k!` pairing bound,
multi-interval factorization and the first failure when the product crosses
the conductor.

