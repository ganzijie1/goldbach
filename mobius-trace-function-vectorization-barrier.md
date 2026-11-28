# Mobius Trace-Function Vectorization Barrier

## 1. Prime-modulus scalar input

For a prime `v`, a nonzero residue `a (mod v)`, and a smooth interval of
length `X asymp v`, the function

`u -> e_v(a bar(u))`                                  `(MTF1)`

is a bounded-conductor nonexceptional rational trace function.  Fouvry--
Kowalski--Michel Theorem 1.7 therefore gives, for every `delta<1/24`,

`sum_(u asymp X) mu(u)W(u/X)e_v(a bar(u))`

` << X v^(-delta+epsilon).`                          `(MTF2)`

The result is uniform in nonzero `a`; the conductor of the rational phase
is bounded independently of `a`.  In the rectangular Ratios block,
`a=qjk`, `j,k asymp H`, and `H^2<X asymp v`, so `a` is nonzero modulo `v`
when `v` is prime and `v!=q`.

## 2. Why the published scalar theorem does not improve the strip

The normalized product-frequency coefficient has the form

`gamma_a=H^(-1) sum_(jk=a)c_jd_k`,                   `(MTF3)`

with

`||gamma||_2<<q^o(1)`, but `||gamma||_1<<Hq^o(1)`.  `(MTF4)`

Applying `(MTF2)` separately for every product value `a` necessarily uses
the second norm in `(MTF4)`.  After the two critical reciprocal weights and
the sum over prime moduli `v asymp X`, this gives the model bound

`K_prime,scalar << H X^(1-delta-2eta+epsilon).`       `(MTF5)`

The centered Ratios target before later Mellin cost is

`K<<q^(1/2-omega+2rho eta)`, `X=q^rho`,

`H=X/q^(1/2)`.                                       `(MTF6)`

At `eta=0`, `(MTF5)` can beat `q^(1/2)` only when

`rho(2-delta)<1.`                                    `(MTF7)`

With the limiting FKM exponent `delta=1/24`, this is

`rho<24/47=0.510638...`,                             `(MTF8)`

which is weaker than the already proved Pascadi exact-Mellin boundary

`143/277=0.516245...`.                               `(MTF9)`

Thus scalar Mobius--trace cancellation cannot be multiplied by the product
energy after taking absolute values.  Doing so would count the same
cancellation twice.

## 3. The vector-valued theorem that would be useful

Suppose one could prove a vector-valued extension retaining `(MTF3)` before
absolute values,

`sum_(v asymp X) beta_v sum_(u asymp X)mu(u)u^(-s)`

` *sum_a gamma_a e_v(a bar(u))`

` <<X^(1-delta-2eta+epsilon)||gamma||_2`,             `(MTF-V)`

with the diagonal/zero/swapped projections removed.  The factor `H` would
then disappear, and the range condition would become

`rho(1-delta)<1/2.`                                  `(MTF10)`

For `delta=1/24`, this reaches

`rho<12/23=0.521739...`.                             `(MTF11)`

This would be a genuine, but still short, extension of `143/277`.  It is
not Theorem 1.7: `(MTF-V)` couples a structured family of trace functions,
a varying modulus, and a signed Ratios projection.

## 4. Composite-modulus obstruction

The actual modulus variable `v` is weighted by `mu(v)` and is therefore
squarefree, not prime.  The quoted FKM theorem is for a fixed prime modulus.
Writing `v=pr` and applying CRT turns `(MTF1)` into a tensor product of
local trace functions, but applying the prime theorem to one factor only
gains `p^delta`.  To recover `v^delta`, one would need a squarefree-modulus
tensor trace theorem whose conductor loss is uniform through all CRT
factors and which preserves the product-frequency `l2` norm.

A largest-prime-factor decomposition does not suffice: squarefree integers
with no factor `p>=v^kappa` have positive density for fixed `kappa<1`, so
they cannot be discarded with a power saving.  The Korolev--Shparlinski
extension below `p^(3/4)` gives only logarithmic saving and is likewise too
weak for `(MTF6)`.

The next trace-function route is therefore precisely a squarefree-modulus,
vector-valued version of `(MTF-V)`, not the existing scalar prime-modulus
theorem.  No full Ratios asymptotic or projected Li--Liu hypothesis is
claimed.

## 5. Primary sources and verification

- E. Fouvry, E. Kowalski and P. Michel, *Algebraic trace functions over
  the primes*, arXiv:1211.6043v3, Theorem 1.7,
  `https://arxiv.org/abs/1211.6043`.
- M. A. Korolev and I. E. Shparlinski, *Sums of algebraic trace functions
  twisted by arithmetic functions*, arXiv:1804.01337v2, Theorem 2.1,
  `https://arxiv.org/abs/1804.01337`.

`verify_mobius_trace_function_vectorization.py` checks the product-register
norms, both exponent thresholds, their ordering against `143/277`, and the
required saving as a function of `rho`.
