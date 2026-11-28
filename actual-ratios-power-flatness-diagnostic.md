# Actual One-Swap Power-Flatness Diagnostic

## 1. Purpose and status

`jacobi-wiener-khinchin-factorization.md` isolates the sufficient condition
`(APSF-R)`: power-saving `L2` flatness of the nonzero additive power spectrum
of the reciprocal-permuted Ratios residue vector.

This note tests whether that flatness appears automatically from the actual
one-swap coefficient pattern.  It is a numerical diagnostic, not an
asymptotic theorem and not a replacement for the exact Ratios main-term
projection.

## 2. Coefficients tested

At a prime `q`, the test uses:

- two numerator blocks of length `sqrt(q)` with critical weight `n^(-1/2)`;
- two reciprocal blocks of length `R=q^delta` with coefficient
  `mu(n)n^(-1/2)`;
- a smooth compact dyadic bump on every block;
- the exact residue product `m n r bar(l) mod q`;
- subtraction of the principal multiplicative component.

The statistic is

`Flat(z)=(q-1) sum_(h!=0)(p_h-P/(q-1))^2/P^2`,          `(ARF1)`

where `p_h=|uhat(h)|^2`, `u_x=z_(1/x)`, and
`P=sum_(h!=0)p_h`.  Condition `(APSF-R)` would require `(ARF1)` to decay like
`q^(-2omega)` after the full main-term projection.

## 3. Results

| `q` | `delta` | `R` | `Flat(z)` | peak / mean |
|---:|---:|---:|---:|---:|
| 101 | 0.5 | 10 | 0.6461 | 3.339 |
| 101 | 1.0 | 101 | 0.7795 | 3.453 |
| 101 | 1.5 | 1,015 | 0.7132 | 3.823 |
| 101 | 2.0 | 10,201 | 0.5550 | 2.792 |
| 211 | 0.5 | 15 | 0.5594 | 2.937 |
| 211 | 1.0 | 211 | 1.1124 | 4.911 |
| 211 | 1.5 | 3,065 | 0.8343 | 5.020 |
| 211 | 2.0 | 44,521 | 1.0315 | 4.974 |
| 401 | 0.5 | 20 | 0.8023 | 4.461 |
| 401 | 1.0 | 401 | 0.7789 | 4.795 |
| 401 | 1.5 | 8,030 | 0.9987 | 4.973 |
| 401 | 2.0 | 160,801 | 1.0235 | 6.099 |

The values remain at the random-spectrum scale `Flat(z)asymp1`.  There is no
observed power decay, including at the reciprocal threshold `delta=2`.

## 4. Consequence for the proof route

The experiment does **not** disprove `(APSF-R)` after exact diagonal and
one-swap subtraction; that projection was not implemented here.  It does
show that neither Mobius signs, long reciprocal blocks nor removal of the
principal multiplicative character automatically produces the required
flatness.

Accordingly:

1. `(JWK4)--(JWK5)` remain exact and useful diagnostics;
2. `(APSF-R)` is demoted from the primary route to a strong sufficient
   condition;
3. the main target returns to the signed off-diagonal aggregate `(JACM-R)`,
   where different character shifts may cancel without each shift being
   small in mean square;
4. any future claim that the exact Ratios projection creates power-flatness
   must exhibit that projection and rerun the statistic, rather than appeal
   to generic pseudorandomness.

## 5. Reproduction

`diagnose_actual_ratios_power_flatness.py` constructs the four coefficient
blocks, performs the multiplicative residue convolutions and inverse
permutation, and prints the table above.
