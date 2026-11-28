# Prime-Replica Bounded-Lift Theorem

## 1. Statement

Let `q` be prime, let `I` be a set of ordinary primes in `(P,2P]`, none
equal to `q`, and put

`lambda(chi)=sum_(p in I)a_p chi(p)`,

`sigma^2=sum_(p in I)|a_p|^2`.                        `(PBL1)`

For every integer `k>=1`, define

`H_k(P,q)=1+floor(((2P)^k-P^k)/q)`.                   `(PBL2)`

Then

`1/(q-1)sum_(chi mod q)|lambda(chi)|^(2k)`

` <=H_k(P,q) k! sigma^(2k)`.                         `(PBL3)`

Unlike the earlier below-conductor replica bound, `(PBL3)` remains valid
after prime products wrap modulo `q`.  When `P^k asymp q`,

`H_k(P,q)=O(2^k)`,                                   `(PBL4)`

so the `L^(2k)` norm pays only

`H_k^(1/(2k))(k!)^(1/(2k))=O(sqrt(k))`.              `(PBL5)`

For linked critical-line weights, `sigma^2<<1/log P`; hence at a balanced
first crossing

`||lambda||_(L^(2k)(characters))<<sqrt(k/log P)`.     `(PBL6)`

The constants in `(PBL4)--(PBL6)` are uniform for fixed comparison bounds
in `P^k asymp q`.  Formula `(PBL3)`, with its explicit `H_k`, is the
unconditional statement outside that regime.

## 2. Proof by integer lifting

Expand the ordinary integer product before reducing modulo `q`:

`lambda(chi)^k=sum_n b_n chi(n)`,                     `(PBL7)`

where

`b_n=sum_(p_1...p_k=n)a_(p_1)...a_(p_k)`.            `(PBL8)`

All relevant `n` lie in `(P^k,(2P)^k]`.  Character orthogonality gives the
exact residue-fiber identity

`1/(q-1)sum_chi |lambda(chi)|^(2k)`

` =sum_(r in F_q^*) |sum_(n=r mod q)b_n|^2`.          `(PBL9)`

Any residue class contains at most `H_k(P,q)` integers in the product
interval.  Cauchy's inequality on each fiber therefore gives

`sum_r |sum_(n=r mod q)b_n|^2`

` <=H_k(P,q)sum_n|b_n|^2`.                           `(PBL10)`

If `n=prod_j p_j^(m_j)` with `sum_j m_j=k`, unique factorization gives

`b_n=[k!/prod_j m_j!]prod_j a_(p_j)^(m_j)`.          `(PBL11)`

The multinomial coefficient in brackets is at most `k!`, and therefore

`sum_n|b_n|^2`

` <=k! sum_n [k!/prod_j m_j!]prod_j|a_(p_j)|^(2m_j)`

` =k!(sum_p|a_p|^2)^k`.                              `(PBL12)`

Combining `(PBL9)--(PBL12)` proves `(PBL3)`.

The former no-wrap theorem is the special case `H_k=1`.  The new point is
that a bounded number of integer lifts costs only a bounded Hilbert-fiber
multiplicity; it does not require cancellation between the nonzero shifts
`n-m=hq`.

## 3. Pairwise-disjoint interval legs

Let `I_1,...,I_k` be pairwise disjoint prime sets with
`I_j subset (P_j,2P_j]`, and put

`lambda_j(chi)=sum_(p in I_j)a_(j,p)chi(p)`,

`sigma_j^2=sum_(p in I_j)|a_(j,p)|^2`.                `(PBL13)`

Set `A=prod_j P_j`, `B=2^k A`, and

`H(P_1,...,P_k;q)=1+floor((B-A)/q)`.                 `(PBL14)`

Because the prime sets are disjoint, unique factorization also remembers
which interval supplied each prime.  Thus the integer product coefficients
have exact square energy `prod_j sigma_j^2`, and the same lift argument
gives

`1/(q-1)sum_chi |prod_j lambda_j(chi)|^2`

` <=H(P_1,...,P_k;q)prod_j sigma_j^2`.               `(PBL15)`

Below the conductor this recovers the previous exact factorization.  At a
balanced crossing `A asymp q`, it loses at most `O(2^k)` before taking the
square root.

## 4. Consequence for the higher-replica audit

The coefficient-blind Cochrane--Zheng high-moment theorem is indeed too
weak at the first crossing for `k>=3`.  But the linked marked-prime problem
has more structure than an arbitrary interval character sum.  Equations
`(PBL3)` and `(PBL15)` provide the coefficient-sensitive replacement
identified as missing in `higher-replica-wraparound-range-audit.md`.

Therefore the bare prime-replica product-wraparound is controlled for every
`k` as long as the number of integer lifts `H` is acceptable.  The remaining
Ratios obstruction is not this incidence count.  It is the signed coupling
to the unmarked linked cofactor after the diagonal, principal and swapped
main terms are subtracted, together with a decomposition ensuring that all
coefficient mass is covered by balanced marked sectors.

## 5. OpenAI/Strassen interpretation

Equation `(PBL7)` is the multiplication restriction of `k` tagged prime
legs to an integer-product register.  Unique factorization bounds the
permutation fiber by `k!`.  Reduction of that register modulo `q` is a
second restriction whose Hilbert fiber multiplicity is `H_k`.  Hence
`(PBL3)` is a genuine relative tensor restriction estimate:

`prime tags -> integer product -> residue product`.

OpenAI tagged permutations encode the first map, and Hilbert placement
measures the second map by the square root of its maximum fiber size.
Strassen tensor powers preserve the multiplication structure.  The saving
comes from arithmetic unique factorization and bounded integer lifting;
ordinary tensor spectral points alone still do not produce it.

## 6. Verification

`verify_prime_replica_bounded_lift.py` checks the exact character/residue
identity `(PBL9)`, the integer coefficient energy `(PBL12)`, the lift bound
`(PBL3)`, the disjoint-leg bound `(PBL15)`, and examples with two, three and
four copies on both sides of the conductor.
