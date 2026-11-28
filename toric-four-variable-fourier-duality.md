# Toric Four-Variable Fourier Duality of the One-Swap Phase

## 1. Full completion of the raw phase

Let `q` be prime, `G=F_q^*`, `c in G`, and

`K_c(m,n,r,l)=e_q(c m n r/l)`.                         `(TF1)`

For additive frequencies `h=(h1,h2,h3,h4)`, use the positive-sign Fourier
convention

`Khat_c(h)=sum_(m,n,r,l in G)K_c(m,n,r,l)`

`                         *e_q(h1m+h2n+h3r+h4l)`.     `(TF2)`

When every `hi` is nonzero, the transform is exact:

`Khat_c(h)=q^2 e_q(h1 h2 h3/(c h4))+q+1`.            `(TF3)`

Thus the leading transform is the same monomial inverse phase, with the
primal variables replaced by dual frequencies.

## 2. Elementary derivation of the exact algebraic identity

This is finite-field Fourier algebra, not an elementary Goldbach argument.
Sum `(TF2)` first over `m`.  Orthogonality on `G` gives `q-1` when

`c n r/l+h1=0`

and `-1` otherwise.  Hence

`Khat_c(h)=q A-B`,                                     `(TF4)`

where

`A=sum_(n,r in G)e_q(h2n+h3r-c h4 nr/h1)`,

`B=prod_(j=2)^4 sum_(x in G)e_q(h_jx)=-1`.            `(TF5)`

There is one exceptional value

`r0=h1 h2/(c h4)`.                                    `(TF6)`

Summing `A` over `n` gives

`A=q e_q(h3r0)+1`.                                    `(TF7)`

Substitution into `(TF4)` proves `(TF3)`.

## 3. Spectral and geometric meaning

The Newton exponents of the Laurent phase are

`(1,1,1,-1), e1, e2, e3, e4`.                         `(TF8)`

They form a four-dimensional simplex.  On the dense frequency torus, the
logarithmic critical equations have a unique solution; `(TF3)` is the exact
finite-field stationary-phase evaluation.  The normalized leading Fourier
transform has constant magnitude one and stays in the same rank-one toric
phase class.

Consequently, merely completing all four one-swap variables does **not**
produce the non-solvable sheaf required by the 2026 general bilinear
trace-function theorem.  It returns another solvable monomial phase.  This
is the four-variable counterpart of the flat reciprocal Kloosterman matrix
and the rank-one Jacobi collapse.

Tensor powers do not change the conclusion: `(TF3)` factorizes, the leading
normalized spectral radius remains one, and aligned coefficient arrays can
saturate the transform.

## 4. Boundary frequencies

Formula `(TF3)` assumes `h1h2h3h4!=0`.  When one or more frequencies vanish,
the exceptional-fiber count changes and lower-dimensional constant or
Kloosterman-type strata appear.  These strata must be retained in a Ratios
completion because Mobius Fourier coefficients have full support.  They
cannot be discarded as a measure-zero set in a finite sum.

The verifier evaluates every frequency, records the boundary values, and
checks `(TF3)` only on the dense torus.  No claim is made that all boundary
strata have the same formula.

## 5. Consequence for `(NSCR-R)`

The earlier non-solvable completion proposal must be sharpened.  A viable
completion cannot use only the raw monomial `mnr/l` plus four independent
linear Fourier terms.  To escape `(TF3)`, the Mobius decomposition or exact
main-term subtraction must create at least one genuine additional feature,
for example:

1. two algebraically independent Laurent monomials in the same completed
   phase;
2. a non-product incidence constraint that survives completion;
3. a family parameter whose affine transforms have non-solvable geometric
   monodromy after the diagonal/swapped strata are removed.

Call this stricter target `(BNSCR-R)`, the **broken-toric non-solvable
completed Ratios estimate**.  Before invoking a non-solvable trace theorem,
one must explicitly exhibit the phase feature that breaks the exact toric
self-duality `(TF3)` and verify the source theorem's monodromy hypotheses.

The first concrete mechanism is now known.  Splitting one numerator factor,
`r=uv`, produces the five-variable phase `mnuv/l`; its dense-torus Fourier
transform is exactly `q^2 Kl_2-q-1`.  This activates the classical
rank-two Kloosterman sheaf with geometric monodromy `SL_2`.  See
`five-variable-kloosterman-activation.md`.  What remains open is not the
identity of the candidate sheaf, but an exact Mobius bilinear decomposition
and a weighted global assembly that does not lose the local saving.

## 6. Reference-integrity matrix

| Requirement | Evidence | Status |
|---|---|---|
| Exact four-variable completion on nonzero frequencies | `(TF3)--(TF7)` | proved |
| Flat normalized leading magnitude | `(TF3)` | proved |
| Naive completion yields non-solvable monodromy | contradicted by toric self-duality | false |
| Boundary-frequency classification | exhaustive finite checks only | algebraic formulas still to organize |
| Broken-toric phase from a Mobius-factor split | five-variable transform is `q^2 Kl_2-q-1` | local mechanism proved |
| Weighted full-frequency/conductor assembly | complete Kloosterman matrix remains flat for arbitrary vectors | open `(BNSCR-R5)` |
| Full `(GPC-R)` | no implication from `(TF3)` alone | open |

## 7. Verification

`verify_toric_fourier_duality.py` checks `(TF3)` for every nonzero frequency
at primes through `13`, checks the intermediate identities `(TF4)--(TF7)`,
and exhaustively enumerates all boundary-frequency strata.
