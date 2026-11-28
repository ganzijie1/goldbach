# Mangerel--Pierce Certificate Transfer Audit

## 1. The genuine GRH parity-breaking theorem

Mangerel, *On Shusterman's Goldbach-type problem for sign patterns of the
Liouville function*, arXiv:2412.17199, proves under Dirichlet GRH that every
sufficiently large even `N` has `a+b=N` with

`lambda(a)=lambda(b)=-1`.                               `(1.1)`

For prime targets he proves much more: every sign pattern occurs at least

`N exp(-C(log log N)^6)`                               `(1.2)`

times. The proof uses approximate dilation symmetry modulo `N`, organized by
Pierce expansions.

Primary source:

`https://arxiv.org/abs/2412.17199`.

This is a real every-target parity-breaking result under GRH. The paper also
states explicitly that binary Goldbach remains out of reach under GRH.

## 2. Why the theorem does not directly hit the Li--Liu certificate

Let `C_N(n)>=0` denote a Li--Liu certificate weight supported on

`n=p`, `N-n=rq`,                                       `(2.1)`

where `p,q` are prime, `r=1` or prime, and `r^10<=q^9`. Its total mass is of
order at least `S(N)N/(log N)^2` for every large even `N`.

The exact parity projector separates the prime and semiprime branches by the
sign of `lambda(N-n)`. To use Mangerel's dilation argument on this restricted
measure, one would need a multiplier `d`, `(d,N)=1`, for which the modular
permutation

`phi_d(n)=dn mod N`                                    `(2.2)`

both changes the relevant Liouville parity and approximately preserves the
certificate weight.

But (2.2) does not preserve (2.1): even if `n` is prime and `N-n` is a
prime/semiprime, neither `phi_d(n)` nor `N-phi_d(n)` is forced to have the
same factorization type.

## 3. Exact missing transfer estimate

A sufficient certificate-dilation statement would be

`sum_(n<N)|C_N(phi_d(n))-C_N(n)|
 =o(sum_(n<N)C_N(n))`                                  `(PCT)`

for at least one parity-switching `d` from the Pierce construction, or a
weaker signed covariance version of `(PCT)`.

Indeed, if the Liouville sign changes on all but `o(mass(C_N))` of the
relevant orbit and `(PCT)` holds, pairing orbit points forces

`sum_n C_N(n)lambda(N-n)=o(sum_n C_N(n))`,              `(3.1)`

so the prime parity projector has positive mass.

## 4. Expansion cost

Expanding the left side or the natural `L2` surrogate of `(PCT)` couples

1. primality of `n` and `phi_d(n)`;
2. the constrained prime/semiprime factorizations of `N-n` and
   `N-phi_d(n)`.

On each Pierce interval `phi_d(n)=dn-kN` is affine, but the product of the two
certificate weights is still a fixed-target four-factor prime/almost-prime
correlation. Li--Liu's well-factorable rectangular theorem controls one
certificate weight in arithmetic progressions; it does not state the
self-correlation `(PCT)`. Ordinary GRH controls the individual character
zeros but not this four-factor product.

In fact, even the left prime coordinate of a support overlap in `(PCT)`
requires simultaneous primality of the two affine forms

`n`, `dn-kN`                                            `(4.1)`

on a Pierce interval. For fixed `d!=1` this is already a two-prime problem
with determinant `kN`; the right certificate coordinate adds two more prime
or almost-prime conditions. Hence `(PCT)` is not a disguised consequence of
the prime number theorem in progressions.

The density comparison alone is insufficient. The lower bound (1.2) is much
smaller than `N/(log N)^2` asymptotically, and even a larger ambient sign
class need not intersect the sparse certificate set in the required parity.

## 5. Verdict

The Pierce method is the closest audited theorem that genuinely breaks a
reflected Liouville parity pattern for every target under GRH. Its exact
interface with the Li--Liu route is `(PCT)`, not the ambient sign-pattern
count. Proving `(PCT)` would be new and would itself require a fixed-total
multi-prime correlation beyond the current rectangular distribution input.
Thus the method supplies a concrete research direction but not a proof of
slow S or Goldbach.
