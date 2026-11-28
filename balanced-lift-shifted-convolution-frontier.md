# Balanced-Lift Shifted-Convolution Frontier

## 1. Exact connected part of a prime replica

Retain the notation of `prime-replica-bounded-lift-theorem.md` and write

`lambda(chi)^k=sum_n b_n chi(n)`,                     `(BLS1)`

with `b_n` supported on `(P^k,(2P)^k]`.  Character orthogonality gives

`E_chi |lambda(chi)|^(2k)`

` =sum_n|b_n|^2`

`  +sum_(0<|h|<=H) sum_m b_(m+hq)bar(b_m)`,          `(BLS2)`

where missing coefficients are zero and

`H=floor(((2P)^k-P^k)/q)`.                            `(BLS3)`

The first line of `(BLS2)` is the unique-factorization pairing tensor.  The
second line is exactly the nonzero modular wraparound.  No inequality or
completion is used in this decomposition.

At a balanced crossing `P^k asymp q`, only `O(2^k)` shifts occur.  Thus the
bare modular tensor has been reduced to finitely many ordinary additive
shifted convolutions of prime-product coefficients.

## 2. Principal-character and integer-pairing projections

For prime `q`, all nonprincipal characters are primitive and

`1/(q-1)sum_(chi!=1)|lambda(chi)|^(2k)`

` =D_k+W_k-|sum_p a_p|^(2k)/(q-1)`,                  `(BLS4)`

where

`D_k=sum_n|b_n|^2`,

`W_k=sum_(0<|h|<=H)sum_m b_(m+hq)bar(b_m)`.          `(BLS5)`

Below the conductor `W_k=0`; the remaining rank-one subtraction in
`(BLS4)` is exact.  Above the conductor, bounding the positive moment does
not isolate the desired Ratios remainder.  One must project out the
principal mode, the integer pairings and, in the full `2/2` problem, the
second functional-equation or swapped main term.

This explains why the bounded-lift theorem is necessary but not sufficient:
it controls `|D_k+W_k|`, whereas the Ratios hypothesis asks for power
cancellation in a signed projection of `W_k` coupled to the unmarked
cofactor.

## 3. Linked two-sided coefficient form

Let

`c(n)=n^(-a)prod_(p|n)(1-p^(a-s))`,

`d(n)=n^(-b)prod_(p|n)(1-p^(b-t))`.                  `(BLS6)`

After smooth truncation and exact primitive orthogonality, the positive
congruence side is

`(q-1)sum_(u=v mod q)c(u)d(v)`

` -(sum_u c(u))(sum_v d(v))`.                        `(BLS7)`

Splitting the first sum into integer equality and nonzero lifts gives

`sum_(u=v mod q)c(u)d(v)`

` =sum_n c(n)d(n)`

`  +sum_(h!=0)sum_v c(v+hq)d(v)`.                    `(BLS8)`

The exact remaining analytic object is therefore a signed shifted
convolution of linked ratio coefficients, after the diagonal Euler product
and the swapped approximate-functional-equation contribution have both
been subtracted.  Marking balanced prime products makes the number of
outer shifts finite, but leaves the Möbius-linked cofactor inside each
correlation.

## 4. Comparison with proved shifted-convolution theorems

Spectral additive-divisor results establish genuine power-saving
asymptotics for special coefficients.  For example, Topacogullari proves
power-saving formulas for `d_3(n)d(n+h)` uniformly for
`h<<X^(2/3)`, and analogous results for `d_k(n)d(n+h)` in stated ranges.
These theorems use Kuznetsov and Voronoi summation, but they do not contain
two linked inverse-`L` factors or the Ratios swapped subtraction.

Evans proves Hardy--Littlewood asymptotics for correlations of products of
two primes with a restricted factor, but only for almost all shifts in a
long interval.  The Li--Liu/Gou--Wang--Xu application requires the specific
shift `hq` for every conductor `q`; an exceptional set of shifts cannot be
discarded.

Accordingly, none of these theorems proves the required projection of
`(BLS8)`.  They do identify the appropriate analytic machinery: a
coefficient-sensitive delta/Kuznetsov formula must be combined with the
linked Euler factors before absolute values, uniformly at the prescribed
conductor shifts.

Primary sources:

- B. Topacogullari, *The shifted convolution of divisor functions*,
  arXiv:1506.02608;
- B. Topacogullari, *The shifted convolution of generalized divisor
  functions*, arXiv:1605.02364;
- N. Evans, *Correlations of almost primes*, Math. Proc. Cambridge Philos.
  Soc. 174 (2023), 301--344,
  `https://doi.org/10.1017/S0305004122000251`.

## 5. A sufficient fixed-conductor theorem

For each balanced marked sector `J`, let `b_J(n)` be its integer-product
coefficient after the unmarked linked cofactor is included, and let
`Main_J(h;q)` denote the exact diagonal/swapped Euler-product projection.
A sufficient local statement is

`sum_(0<|h|<=H_J) [sum_m b_J(m+hq)bar(b_J(m))`

`                       -Main_J(h;q)]`

` <<q^(-omega) E_J`,                                  `(BLS9)`

for some fixed `omega>0`, where `E_J` is the natural diagonal energy, with
summable uniformity over sectors, shifts and Mellin heights.  Composite
conductors require the corresponding primitive divisor layers.

Equation `(BLS9)` is strictly narrower than a full abstract Ratios
Conjecture: it is a finite family of prescribed large-shift correlations
with explicit linked coefficients.  It is still unproved and retains
Goldbach-strength cancellation.  The next viable route is to derive
`(BLS9)` by a delta/Kuznetsov expansion that keeps the linked local factors
through the spectral transform.

## 6. Tensor interpretation

The OpenAI tagged construction keeps the prime factors and the integer
product register visible.  The reduction modulo `q` then decomposes into
the finite translations `n -> n+hq` in `(BLS2)`.  On the additive Fourier
side these translations are phases; a Kuznetsov/delta transform resolves
their non-Euclidean arithmetic spectrum.  Strassen tensor powers organize
the prime-product coefficients, while the spectral trace formula must
supply the signed saving in `(BLS9)`.

This division of labor is exact: Euclidean tensor geometry controls the
fiber multiplicities and sector assembly; automorphic spectral theory must
control the connected shifted correlations.

## 7. Verification

`verify_balanced_lift_shifted_convolution.py` checks `(BLS2)--(BLS5)` for
actual character families, reconstructs every nonzero lift `h`, and checks
the linked two-sided identity `(BLS8)` for finite coefficient sequences.
