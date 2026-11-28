# ACZ Product-Wraparound Tensor Bound

## 1. The first replica wraparound is a classical energy tensor

Let `q` be prime.  For intervals `I,J` contained in `[1,q-1]`, with
lengths `P,R`, define

`A(chi)=sum_(n in I)a_n chi(n)`,

`B(chi)=sum_(m in J)b_m chi(m)`.                       `(ACZ1)`

Character orthogonality gives the exact identity

`1/(q-1) sum_(chi mod q)|A(chi)B(chi)|^2`

` =sum_(n_1 m_1 = n_2 m_2 mod q)`

`   a_(n_1)b_(m_1)bar(a_(n_2)b_(m_2))`.              `(ACZ2)`

The terms with equality over the integers are the permutation pairings
already isolated in the below-conductor replica theorem.  Every new term is
a product wraparound

`n_1m_1-n_2m_2=hq`, `h!=0`.                           `(ACZ3)`

Thus the first missing tensor is exactly the interval multiplicative-energy
tensor, not a new formal tensor invariant.

## 2. Ayyad--Cochrane--Zheng input

The prime-modulus interval theorem of Ayyad, Cochrane and Zheng states that
for four intervals of respective lengths `H_1,...,H_4`,

`# {x_1x_2=x_3x_4 mod q}`

` =H_1H_2H_3H_4/q`

`  +O((H_1H_2H_3H_4)^(1/2) log^2 q)`.                `(ACZ4)`

Taking the intervals in the order `I,J,I,J` gives

`E_q(I,J)<<P^2R^2/q+PR log^2 q`.                      `(ACZ5)`

This theorem includes all nonzero `h` in `(ACZ3)` and is therefore valid
on both sides of the conductor threshold `PR=q`.

## 3. Weighted prime restriction

Suppose that `a_n` is supported on primes in `I`, `b_m` is supported on
primes in `J`, and

`|a_n|<=A`, `|b_m|<=B`.                               `(ACZ6)`

Taking absolute values in `(ACZ2)` and enlarging the prime sets to their
ambient intervals gives the rigorous domination

`1/(q-1) sum_chi |A(chi)B(chi)|^2`

` <=A^2B^2 E_q(I,J)`

` <<A^2B^2(P^2R^2/q+PR log^2 q)`.                    `(ACZ7)`

For linked critical-line prime weights,

`a_p=p^(-alpha)(1-p^(alpha-gamma))V(p/P)`,

`b_r=r^(-beta)(1-r^(beta-delta))W(r/R)`,              `(ACZ8)`

bounded smooth cutoffs and positive denominator shifts imply

`A<<P^(-1/2)`, `B<<R^(-1/2)`.

Consequently

`1/(q-1) sum_chi |A(chi)B(chi)|^2`

` <<PR/q+log^2 q`.                                    `(ACZ9)`

The coefficient-blind product of the two `l1` scales is
`sqrt(PR)/(log P log R)`.  Hence the `L2` norm in `(ACZ9)`, relative to
that product scale, gains

`<<(log P log R)(q^(-1/2)+(PR)^(-1/2)log q)`.         `(ACZ10)`

In particular, for dyadic lengths that are powers of `q`, `(ACZ10)` is a
genuine power saving even when `PR>q`.  For one interval repeated twice,

`1/(q-1)sum_chi |A(chi)|^4<<P^2/q+log^2 q`.           `(ACZ11)`

This closes the coefficient-blind first product-wraparound estimate that
was missing from the marked-prime replica analysis.

## 4. Exact centered form and the remaining signed problem

Deleting the principal character in `(ACZ2)` is exact:

`1/(q-1) sum_(chi!=1)|A(chi)B(chi)|^2`

` =weighted_energy_q(a,b)`

`  -|sum_n a_n|^2|sum_m b_m|^2/(q-1)`.               `(ACZ12)`

The subtraction is important.  The main term in `(ACZ4)` is the uniform
rank-one mode, while the ACZ error is the centered multiplicative-energy
defect.  Formula `(ACZ7)` is safe for arbitrary complex linked weights, but
it discards the cancellation in `(ACZ12)` and therefore retains the harmless
`PR/q` term.

The Li--Liu Ratios remainder needs more than `(ACZ9)`: it couples this marked
prime tensor to a signed linked cofactor and subtracts both the diagonal and
the swapped approximate-functional-equation term.  ACZ controls the bare
wraparound incidence tensor.  It does not prove

`E_chi[ A(chi)B(chi) F(chi) ]`

with the required Ratios centering for an inverse-`L` cofactor `F`.

## 5. OpenAI/Strassen interpretation

The four interval legs in `(ACZ4)` form a Hilbert tensor whose character
contraction is `(ACZ2)`.  The rank-one uniform mode is the principal
character in `(ACZ12)`; its orthogonal complement is the wraparound defect.
OpenAI Hilbert placement can keep the interval labels and combine disjoint
dyadic alternatives.  Strassen tensor products propagate the local bound
`(ACZ9)`.

Neither framework proves `(ACZ4)`.  The power saving is supplied by the
arithmetic geometry-of-numbers/character-moment theorem, while tensor
geometry preserves it through the marked-prime assembly.

The next target is therefore narrower than before: a coefficient-sensitive,
signed version of `(ACZ12)` with the centered linked cofactor inserted.

## 6. Verification and source

`verify_acz_product_wraparound_tensor.py` checks `(ACZ2)`, `(ACZ3)`, the
principal subtraction `(ACZ12)`, the interval-energy count, weighted prime
domination and examples on both sides of `PR=q`.

Primary source: A. Ayyad, T. Cochrane and Z. Zheng, *The congruence
`x_1x_2 congruent x_3x_4 (mod p)`, the equation `x_1x_2=x_3x_4`, and mean
values of character sums*, J. Number Theory 59 (1996), 398--413.  The
prime-modulus fourth-moment statement is also recorded as equation (7) in
T. Cochrane and S. Shi, *The congruence `x_1x_2 congruent x_3x_4 (mod m)`
and mean values of character sums*.
