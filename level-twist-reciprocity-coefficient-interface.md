# Level--Twist Reciprocity and the Coefficient Interface

## 1. What Blomer--Khan exchange exactly

For coprime levels/twists `r,l`, Blomer--Khan define a completed spectral
moment `M_(r,l)` containing Maa{ss}, holomorphic and Eisenstein spectra,
ramified local correction factors and explicit analytic-continuation
residues.  Their theorem has the exact form

`M^+_(r,l)(s,w;h)=N_(r,l)(s,w;h)`

`       +sum_(sign=+,-) M^sign_(l,r)(s',w';T^sign h).` `(LTR1)`

For the minimal `GL(3)` Eisenstein datum and `s=w=1/2`, the cuspidal
weight is a corrected version of

`L(1/2,pi)^4 lambda_pi(l)/L(1,Ad^2 pi).`             `(LTR2)`

The apparent modified twist in the general formula is

`Lambda_pi(l;w)=sum_(ab=l)mu(a)a^(-w)lambda_pi(b).`  `(LTR3)`

At `w=1/2`, divisor recombination gives the exact identity

`sum_(ab=l) Lambda_pi(a;1/2)a^(-1/2)(a/b)^(1/2)`

` =lambda_pi(l).`                                    `(LTR4)`

Thus `(LTR1)` genuinely moves a large Hecke twist from one spectral level
to the other; the main terms and continuous spectrum are part of the
identity rather than later error terms.

## 2. The completed Kloosterman-fraction spectrum

In the proof-level fixed-multiplier problem, completion and Kuznetsov
produce blocks of the schematic form

`sum_(pi of level c) W_pi lambda_pi(q Delta)`

`                  *sum_h gamma_h lambda_pi(h).`     `(LTR5)`

Here `c` is assembled from amplifier primes and complementary divisors,
whereas the Goldbach conductor prime `q` is coprime to `c Delta`.  Hence

`lambda_pi(q Delta)=lambda_pi(q)lambda_pi(Delta).`   `(LTR6)`

Hecke multiplication also gives

`lambda_pi(Delta)sum_h gamma_h lambda_pi(h)`

` =sum_h gamma_h sum_(d|(Delta,h))`

`                    lambda_pi(Delta h/d^2).`        `(LTR7)`

This is a finite Hecke polynomial, but its coefficients are arbitrary
Poisson/Kuznetsov weights and vary with the amplifier block.

## 3. Why the published reciprocity is not a black box

Applying `(LTR1)` in reverse with level `c` and twist `q` would remove the
large factor in `(LTR6)` only if the rest of the spectral weight in
`(LTR5)` were the completed fourth-moment weight `(LTR2)`.  It is not:
`(LTR7)` replaces `L(1/2,pi)^4`, rather than multiplying it.

Inserting

`1=L(1/2,pi)^4 L(1/2,pi)^(-4)`                      `(LTR8)`

does not repair the mismatch.  The inverse factor is an infinite Euler
product and is singular at central zeros.  A finite Mobius polynomial is
only a truncation; expanding it twist by twist and applying `(LTR1)`
pointwise loses the coefficient `l1` norm and does not identify the polar
terms with the direct/swapped Ratios projections.

The obstruction is therefore not that level--twist reciprocity is absent.
It is that the available reciprocity is tied to a complete automorphic
`L`-value weight, while the desired block carries an arbitrary finite
Hecke vector produced after Cauchy--Schwarz and completion.

## 4. Minimal extension

Call `(LTRC)` the following coefficient-compatible reciprocity statement:

1. accept a finite two-leg Hecke polynomial `P_pi` with its natural `l2`
   coefficient norm before the multiplication in `(LTR7)`;
2. exchange the prime twist `q` and the small spectral level `c` with a
   conductor-uniform transform of `P_pi`;
3. retain Maa{ss}, holomorphic and Eisenstein components and subtract the
   complete polar distribution before absolute values;
4. identify that polar distribution with the direct, zero-frequency and
   swapped Ratios terms.

Blomer--Khan prove these features for the special `L^4` vector.  BHKM and
Yang prove related completed reciprocity identities for other special
moment vectors.  Han Wu's matrix-space pre-trace formula accepts arbitrary
Schwartz tests, but the needed conductor-uniform local test and norm bound
are precisely `(MST)/(GJ-MST)`.  None of these sources states `(LTRC)` for
the coefficient vector `(LTR7)`.

Consequently `(LTRC)` is an equivalent automorphic formulation of the
fixed-multiplier target `(FMT15/16)` at the current block.  It explains how
the large `q Delta` index could be moved rather than bounded pointwise, but
does not prove that transfer.

No `(LTRC)`, projected Li--Liu hypothesis, or Goldbach theorem is claimed.

## 5. Primary source and verification

- V. Blomer and R. Khan, *Twisted moments of L-functions and spectral
  reciprocity*, Duke Math. J. 168 (2019), Theorem 1 and Proposition 1,
  arXiv:1706.01245, `https://arxiv.org/abs/1706.01245`.
- V. Blomer, P. Humphries, R. Khan and M. B. Milinovich, *Motohashi's
  fourth moment identity for non-archimedean test functions and
  applications*, GAFA 30 (2020), arXiv:1902.07042,
  `https://arxiv.org/abs/1902.07042`.

`verify_level_twist_coefficient_interface.py` checks the divisor
recombination behind `(LTR4)`, the Hecke product linearization `(LTR7)` and
all finite support bounds on exhaustive rational grids.
