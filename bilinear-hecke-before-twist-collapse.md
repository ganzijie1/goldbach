# Bilinear Hecke Structure Before Twist Collapse

## 1. The length identity

Let the unresolved reciprocal length be

`X=q^rho=sqrt(q) H`, `H=q^(rho-1/2)`.                `(BHT1)`

After expanding a mollifier square and applying the Hecke relation, a
single modified-Hecke twist has support

`r<=R=X^2=q H^2`.                                    `(BHT2)`

The standard level-`q` spectral large-sieve scale for one coefficient
sequence of length `R` is

`q+R asymp qH^2`                                     `(BHT3)`

as soon as `rho>1/2`.  Relative to the natural family size `q`, the
single-twist collapse therefore loses `H^2`.

The original rectangular Mobius--Kloosterman audit found a smaller and more
specific deficit: the centered determinant block needs to recover `H` and a
fixed power.  Hence converting `(m,n)` to `r=mn/d^2` before using the trace
formula squares the geometric overlength and discards one potentially useful
copy of the determinant-frequency register.

## 2. Required bilinear theorem

The relevant object must retain

`sum_(m,n~X) a_m conjugate(a_n) K_f(m,n;q,H)`        `(BHT4)`

through the spectral transformation, where `K_f` still contains the signed
nonzero determinant lift and the direct/swapped projections.  A sufficient
bound must exploit the bilinear product energy before replacing `(m,n)` by a
single ideal `r`.

This is not the usual spectral large sieve and not Yang's pointwise
`lambda_pi^*(r)` estimate.  It is a bilinear, centered, vector-valued
reciprocity statement.  Its two indispensable properties are:

1. cost at most one factor `H` from the rectangle, rather than `H^2` from
   the collapsed support `R`;
2. a further fixed power saving after the Poisson-zero, diagonal, Eisenstein,
   and swapped components are removed.

The local Hecke C-star barrier shows that this cannot hold as a uniform
operator norm over the full product spherical dual.  It may still hold after
the global automorphic family average and the signed centering in `(BHT4)`.

## 3. Tensor interpretation

The multiplication map

`(m,n,d) -> r=mn/d^2`                                `(BHT5)`

is a many-to-one tensor contraction.  Its coefficient `l2` norm is benign by
the divisor bound, but its output support has length `X^2`.  Ordinary
Strassen spectral points evaluated after `(BHT5)` see the one-index support
`R` and cannot reconstruct which factor carried the determinant phase.
Accordingly the phase-sensitive spectral estimate must precede this
contraction.

This identifies the next proof obligation more narrowly than a general
negative moment: derive a pre-collapse bilinear symmetric-reciprocity formula
whose centered dual side preserves the determinant frequency.

## 4. Verification

`verify_bilinear_hecke_twist_collapse.py` checks `(BHT1)--(BHT3)` on rational
exponent grids, including the exact `143/277` frontier, and verifies finite
Hecke-product support and fiber multiplicities.
