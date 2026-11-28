# Automorphic Poincare-orbit route to scale-block covariance

## 1. A genuinely relevant fixed-modulus theorem

Grimmelt--Merikoski replace a Kloosterman-sum decomposition by a direct
spectral expansion of Poincare series on congruence quotients of
`SL_2(R)`. Their central geometry is the determinant equation

`ad-bc=1`,

with congruence conditions and a periodic orbit weight. One application is,
for square-free `q`, a smooth shifted-divisor correlation

`sum_n G(n/X)d(n)d(n+h)t(n)`

with arbitrary `t:Z/qZ->C`. The error has the schematic form

`X^(1/2+o(1)) q^(1/2) ||t||_2
 (|h|^theta+(X/q)^theta)`,                       `(GM)`

where `theta=7/64`, and would simplify under Selberg/Ramanujan. This is more
than a pointwise progression estimate: uniformity in `t` is equivalent by
duality to an `l2(Z/qZ)` estimate for the entire residue-error vector.

The method also retains interactions between many congruence-group orbits,
which is conceptually well matched to the scale matrix `(BAS)`.

## 2. The prime analogue that would help

For a pair of endpoint blocks `j,k`, define the centered, residue-indexed
Goldbach/Hardy block error `e_(N,jk)(a)` after the exact `D_N+K_N` model is
subtracted. A scalar theorem of the form

`|sum_a t(a)e_(N,jk)(a)|
 <= epsilon_N rho^|j-k| ||t||_2`                    `(PAO)`

for every periodic weight `t`, uniformly at the moving fixed modulus, would
give

`||e_(N,jk)||_2 <= epsilon_N rho^|j-k|`.

A Hilbert/Hardy-valued amplification compatible with the synthesis map would
then produce the block majorant in `(BAS)`, and summability in `|j-k|` would
assemble `(DFG)` without the `log log N` loss.

Thus `(GM)` supplies an unusually concrete model for the form and norm of the
desired theorem.

## 3. Why the published theorem does not apply

The determinant orbit is created by opening divisor functions. It describes
`d(n)d(n+h)`, a fixed-difference correlation. The unresolved zero-label term
is instead

`Lambda(n)Lambda(N-n)`

at a fixed sum. After Vaughan/Ramare decomposition, marked branches do create
divisor variables and some determinant/Kloosterman geometries; those branches
are already controlled by the connector modules. The recombined zero-label
`Lambda*Lambda` block has no exposed `ad-bc=1` orbit on which the Poincare
theorem can act.

There are three further mismatches:

1. `(GM)` is scalar and shifted; slow S needs a completely bounded or
   Hardy-valued fixed-sum covariance across scale pairs;
2. the theorem has a prescribed divisor main term, not the Li--Liu
   `D_N+K_N` zero/Gamma/Beta model;
3. its fourth-moment applications integrate in the spectral-height variable;
   they do not give the every-modulus, moving-frequency cross-character law
   `(C4RC)`.

Applying Cauchy--Schwarz or Vaughan's identity before exposing a determinant
does not resolve this: the former loses the fixed-total phase, while the
latter returns the same unmarked prime-prime remainder.

## 4. A concrete research program

The viable automorphic project is narrower than “use Kuznetsov”:

1. construct an orbit space whose points encode the reflected equation
   `n+m=N` together with the two endpoint-scale variables;
2. identify the exact constant-spectrum projection with `D_N+K_N`;
3. prove a spectral large sieve uniform in the orbit weight, with an error
   norm of the form `(PAO)`;
4. retain parity/complex-square phase and prove summable separation of the
   `j,k` scale orbits.

No such prime orbit formula is in the audited source. The Poincare-series
technology is a credible engine after step 1, but step 1 is precisely the new
arithmetic-geometric bridge.

## 5. Verdict

This route remains active, unlike a generic appeal to automorphic spectra.
It has a proven fixed-modulus, arbitrary-periodic-weight prototype and a norm
that matches the desired duality. It does not currently reach the zero-label
Goldbach block. Its next decisive milestone is an explicit reflected-prime
orbit identity, not another application of the existing shifted-divisor
theorem.

## 6. Primary sources

- L. Grimmelt and J. Merikoski, *Twisted correlations of the divisor function
  via discrete averages of SL2(R) Poincare series*, arXiv:2404.08502.
- Z. Zheng, *Primes in simultaneous arithmetic progressions*,
  arXiv:2512.22798.

