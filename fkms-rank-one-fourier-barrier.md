# FKMS Bilinear Trace Theorem and the Rank-One Fourier Barrier

## 1. Why the 2026 theorem looks relevant

Fouvry--Kowalski--Michel--Sawin prove arbitrary-coefficient bilinear bounds

`sum_(m~M)sum_(n~N) alpha_m beta_n K(mn)`            `(FKB1)`

below the Polya--Vinogradov range.  Their simplified Theorem 1.1 is
nontrivial when `M,N>=q^delta` and `MN>=q^(3/4+delta)`.  Corollary 1.4 also
allows a fractional-linear change in one variable, superficially matching
the inverse `u -> inverse(u)` in the Ratios kernel.

## 2. The monodromy hypothesis fails here

The main theorem assumes that the middle-extension sheaf of `K` is
geometrically irreducible with non-solvable geometric monodromy.  Our fixed-
modulus kernel is

`K(x)=e_v(x)`, `K(a inverse(u))=e_v(a inverse(u)).`   `(FKB2)`

This is a rank-one Artin--Schreier sheaf.  Its geometric monodromy is
abelian, hence solvable.  The non-solvable Type II theorem and its
fractional-linear corollary do not apply.  Section 11.12 of the paper treats
rank-one kernels only after a separate classification of geometrically
trivial parameter loci; it does not state Theorem 1.1 for `(FKB2)`.

## 3. Exact arbitrary-coefficient bound for this kernel

The failure is structural rather than merely terminological.  On
`F_v^x`, inversion is a permutation.  The matrix

`F_(a,u)=e_v(a inverse(u))`, `a,u in F_v^x`,          `(FKB3)`

is a Fourier matrix with the zero row and column removed.  Its Gram matrix
is

`F F^*=v I-J`.                                       `(FKB4)`

Consequently its singular values are `sqrt(v)` with multiplicity `v-2`
and `1` once.  For arbitrary coefficients,

`|sum_(a,u)gamma_a alpha_u e_v(a inverse(u))|`

` <=sqrt(v)||gamma||_2||alpha||_2.`                  `(FKB5)`

This is sharp.  In the Ratios normalization, `v~X`,
`||gamma||_2=q^o(1)`, and
`||mu(u)u^(-1/2-eta)||_2<<X^(-eta+epsilon)`.  Thus one
fixed modulus contributes at best `X^(1/2-eta+epsilon)`.  Summing the
`X` moduli with weights `v^(-1/2-eta)` gives

`X^(1-2eta+epsilon)`,                                `(FKB6)`

exactly the flat bound already obtained by multiplicative-character
diagonalization.

The new non-solvable-sheaf theorem therefore cannot be used to claim the
vector estimate `(MTF-V)`.  A gain beyond `(FKB6)` must correlate the two
Mobius variables across the varying moduli and retain the signed
direct/zero/swapped subtraction.  It cannot come from a stronger
arbitrary-coefficient estimate for one fixed Fourier kernel.

## 4. Primary source and verification

- E. Fouvry, E. Kowalski, P. Michel, and W. Sawin, *Bilinear forms with
  trace functions*, arXiv:2511.09459v4, Theorems 1.1 and 1.3,
  Corollary 1.4, and Section 11.12,
  `https://arxiv.org/abs/2511.09459`.

`verify_fkms_rank_one_fourier_barrier.py` checks `(FKB4)`, the exact singular
value spectrum through its Gram eigenvectors, inversion permutation, and the
normalization leading to `(FKB6)`.
