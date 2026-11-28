# Stopped-Path Hilbert Isometry

## 1. Probability kernel

For every endpoint `n`, let `W_N(n,d)` be the aggregate probability that the
stopped Ramare process extracts the product `d`. The exact stopped identity
gives

`W_N(n,d)>=0`, `sum_d W_N(n,d)=1`.                     `(1.1)`

Let

`E_N={(n,d):W_N(n,d)>0}`

and define

`V_N:l2(n)->l2(E_N)`,

`(V_N f)(n,d)=sqrt(W_N(n,d))f(n)`.                     `(1.2)`

Then

`V_N^*V_N=I`.                                          `(SPI)`

Thus the entire multiplicity of extraction orders and stopped products is
an exact isometric dilation, not an entropy or divisor-energy loss.

## 2. Operator-valued path weights

Let `K` be any auxiliary Hilbert space and let `H_(n,d)` be contractions on
`K`. The diagonal operator

`mathcal H=direct_sum_(n,d) H_(n,d)`

is a contraction, and therefore

`||(V_N tensor I_K)^* mathcal H(V_N tensor I_K)||<=1`. `(2.1)`

Its fiber at `n` is exactly

`sum_d W_N(n,d)H_(n,d)`.                              `(2.2)`

In particular, path signs `(-1)^r`, Mobius signs, stopping indicators,
dyadic bins and norm-one copy/equality maps may all be retained inside this
dilation without loss. Applying the construction independently at the two
reflected endpoints gives the isometry `V_N tensor V_N` and the exact product
weights `W_N(n,d)W_N(N-n,e)`.

## 3. Relation to the heavy--light closure

If the extracted state can be reindexed injectively by its full `P`-part and
one rough prime, `(SPI)` may be composed with the resolved-label frame. The
heavy/light split in `resolved-heavy-light-closure.md` then applies without
any additional factor for the number or ordering of stopped paths.

This removes one previously possible source of loss in the stopped success
network: random-priority/path multiplicity itself is harmless even after
Hilbert-space amplification.

## 4. The divisor reindexing that is not isometric

The Mobius--log transfer subsequently writes the original outer divisor as

`d=ac`, `M=cm`,

and forms

`A_a(M)=sum_(c|M)W_N(ac,a)mu(c)log(ac)`.               `(4.1)`

For fixed physical endpoint `aM`, different divisors `c|M` merge into the
same output state. The map

`(a,c,m)->(a,M=cm)`

is not injective, and `(SPI)` alone does not give a norm bound for the
synthesis `A_a(M)`.

Taking absolute values in (4.1) produces the divisor-function loss and
destroys the Mobius cancellation. The successful branch is now resolved by
`priority-mobius-collapse.md`: performing the Mobius sum pointwise in the
priority variables leaves at most one prime label and gives a bounded
Hilbert dilation. The failure branch and joint `D_N+K_N` model allocation
remain. Neither issue is stopped-path entropy.

## 5. Revised interface

The stopped shared-cycle frontier now has three layers:

1. path/order multiplicity: solved exactly by `(SPI)`;
2. resolved full-`P` endpoint labels: solved by the heavy/light closure
   `(RHLC)`;
3. signed divisor aggregation `(4.1)` after `M=cm`: collapsed to zero or one
   prime label for successful leaves; the failure/mixed recombination stays
   open.

This separation prevents a false use of probability normalization after the
Mobius divisor variables have already been merged.
