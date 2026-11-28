# Operator-valued large sieve amplification does not create centering

## 1. Large sieve as a Gram spectral bound

Write a scalar large-sieve synthesis as a matrix `A`. The usual inequality is
exactly a bound for

`||A||^2=lambda_max(A^*A)`.

Boca--Radziwill study the full spectrum of the classical large-sieve matrix.
In the critical regime `N asymp Q^2`, its normalized empirical spectrum has a
nondegenerate limiting distribution. This is consistent with the aspect-ratio
audit: a critical large-sieve Gram matrix does not become a scalar identity in
operator norm merely because its trace or top eigenvalue is controlled.

## 2. Hilbert-valued amplification is norm-neutral

Let `K` be any Hilbert space. Applying the same scalar large-sieve transform
to `K`-valued coefficients gives

`A_K=A tensor I_K`.

Singular values of a finite-dimensional amplification are the singular values
of `A`, each repeated `dim K` times. Hence

`||A tensor I_K||=||A||`.                              `(LSA)`

The completely bounded norm of this scalar matrix map is therefore its
ordinary norm. Vector-valued or operator-valued wording does not improve the
large-sieve constant and does not perform the `D_N+K_N` subtraction.

Likewise, if `G=A^*A` and `B` is a scalar model Gram matrix, then

`||(G-B) tensor I_K||=||G-B||`.                        `(LSC)`

Amplification faithfully transports a centered estimate; it cannot create
one.

## 3. Why noncommutative Khintchine does not apply for free

Noncommutative Khintchine and matrix Bernstein inequalities gain from
independent mean-zero random coefficients. At a fixed modulus the complete
odd-character family is the deterministic Fourier resolution

`A_N=2V_NP_-V_N^*`.

There is no independent sampling variable after the character sum is taken.
Randomizing signs would estimate a different operator and an average/high-
probability statement, not the fixed arithmetic covariance. Derandomization
would require a discrepancy theorem respecting the prescribed parity signs
and model, already ruled out by the universality barrier without arithmetic
input.

## 4. Conductor averages do not repair the quantifier

Recent optimal large sieves for fixed-order Hecke characters improve moments
and zero-density estimates by averaging a family ordered by conductor. That
is valuable for family statistics. Slow S asks for every specified growing
modulus and a fixed-total target. An average over conductors or moduli cannot
exclude a sparse sequence of bad moduli, so it cannot imply the required
little-oh statement.

## 5. The only useful strengthened large sieve

The needed result is not “operator-valued large sieve” in the formal sense,
but a **centered arithmetic large sieve**:

`||2P_-V_N^*V_NP_- - B_N'||=o(S(N))`,                 `(CALS)`

or its local scale majorant `(BAS)`. This must exploit the prime/Hardy entries
and the exact prescribed model. Once `(CALS)` is proved, `(LSA)` guarantees
dimension-free Hilbert amplification; before it is proved, `(LSA)` guarantees
nothing beyond the scalar bound.

This cleanly separates two tasks:

- functional analysis supplies free amplification of an existing scalar
  operator estimate;
- number theory must supply the centered fixed-modulus estimate itself.

## 6. Verdict

No hidden gain arises from changing the codomain of the classical large sieve.
The critical large-sieve spectrum is nontrivial, and tensor amplification
preserves its norm exactly. The route remains viable only in the explicitly
centered forms `(CALS)/(BAS)`.

## 7. Primary sources

- F. P. Boca and M. Radziwill, *Limiting distribution of eigenvalues in the
  large sieve matrix*, arXiv:1609.05843.
- A. de Faveri, *Optimal large sieve for fixed order characters*,
  arXiv:2610.04045.

