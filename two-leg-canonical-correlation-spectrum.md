# Two-Leg Canonical-Correlation Spectrum

## 1. Keep the two spectral legs separate

Let `A:E->H` and `B:F->H` be injective synthesis maps into a common Hilbert
space.  Their Gram and cross-Gram operators are

`G_A=A^*A`, `G_B=B^*B`, `C=A^*B`.                    `(CC1)`

On the supports of the Gram operators define the whitened cross operator

`W(A,B)=G_A^(-1/2) C G_B^(-1/2)`                     `(CC2)`

and its largest canonical correlation

`kappa(A,B)=||W(A,B)||_op`.                           `(CC3)`

The block Gram matrix

`[[G_A,C],[C^*,G_B]]=[A B]^*[A B]`                  `(CC4)`

is positive semidefinite.  Its Schur complement gives

`C^*G_A^(-1)C<=G_B`,                                 `(CC5)`

so `0<=kappa(A,B)<=1`.  More importantly, for all coefficient vectors
`x,y`,

`|<Ax,By>|<=kappa(A,B)
  sqrt(<G_Ax,x><G_By,y>)`.                            `(CC6)`

Thus `kappa` measures the angle between two coefficient-sensitive spectral
subspaces after their individual large-sieve scales have been removed.  It
does not collapse the legs through Hecke multiplication.

If `P_0` is the orthogonal projection onto the diagonal, Poisson-zero,
Eisenstein and swapped main-term space, replace `A,B` by

`A_c=(I-P_0)A`, `B_c=(I-P_0)B`.                       `(CC7)`

Centering is then performed before absolute values, as required by the
Ratios problem.  Formula `(CC4)` remains positive for the residual maps.

## 2. Spectral laws

For two independent systems,

`W(A_1 tensor A_2,B_1 tensor B_2)
 =W(A_1,B_1) tensor W(A_2,B_2)`,                      `(CC8)`

because Gram operators, cross-Gram operators and positive inverse square
roots all tensorize.  Hence

`kappa(A_1 tensor A_2,B_1 tensor B_2)
 =kappa(A_1,B_1)kappa(A_2,B_2)`.                      `(CC9)`

For orthogonally tagged direct sums,

`W(A_1 direct_sum A_2,B_1 direct_sum B_2)
 =W(A_1,B_1) direct_sum W(A_2,B_2)`,                 `(CC10)`

and therefore

`kappa(A_1 direct_sum A_2,B_1 direct_sum B_2)
 =max(kappa(A_1,B_1),kappa(A_2,B_2))`.                `(CC11)`

Thus `kappa` is a max-times, or tropical, spectral quantity for paired
Hilbert correspondences.  It is invariant under invertible changes of
coordinates within either coefficient leg and under common unitaries on
the spectral space.  Unlike an ordinary Strassen price, it retains which
two subspaces are being compared.

Tensor regularization is again single-letter:

`kappa(A^(tensor n),B^(tensor n))^(1/n)=kappa(A,B)`.  `(CC12)`

The formalism can propagate a proved angular saving but cannot create it.

## 3. Exact reformulation of the rectangular missing factor

In the notation of
`rectangular-mobius-kloosterman-relative-trace.md`, use the spectral index
`omega=(v,chi)` and, after the exact main-term projection, form vectors

`U_c(omega)=(I-P_0)
 [beta_v tau(chi)/phi(v) * U_chi]`,

`V_c(omega)=(I-P_0)[J_chi K_chi]`.                   `(CC13)`

Up to the fixed conjugation convention in finite Mellin inversion, the
centered form is

`K_centered=<U_c,V_c>`.                               `(CC14)`

The flat large-sieve argument is exactly `(CC6)` with `kappa<=1` and

`||U_c||||V_c||<<X^(1-2eta+o(1))`.                   `(CC15)`

The required estimate `(MKR12)` is therefore implied by

`kappa(U_c,V_c)
 <<q^(1/2-rho-omega+4rho eta+epsilon)`.               `(CC16)`

On the critical line `eta=0`, since `H=X/sqrt(q)=q^(rho-1/2)`, this becomes

`kappa(U_c,V_c)<<H^(-1)q^(-omega+epsilon)`.           `(CC17)`

This identifies the missing factor `H` as an angular, not a dimensional,
gain.  A single-Hecke-twist collapse replaces the two subspaces by one
length-`qH^2` coefficient space and destroys this geometry before the trace
formula can estimate it.

For a family of Mellin windows or determinant frequencies, use synthesis
maps whose columns are the corresponding `U_c` and `V_c` vectors.  Then
`(CC6)` controls every linear combination at once; this is the
operator-valued form needed to avoid an `l1` sum over separated windows.

## 4. Automorphic form of the candidate theorem

In a rebuilt pre-Cauchy Kuznetsov formula, let the two synthesis maps have
columns

`A_f(X;s)=sum_m mu(m)m^(-s)W_1(m/X)lambda_f(m)`,

`B_f(X;t)=sum_n mu(n)n^(-t)W_2(n/X)lambda_f(n)`,      `(CC18)`

with the determinant-frequency/Bessel register kept as part of the common
spectral coordinate and with the exact direct/swapped projections removed.
The linked quotient algebra in
`hecke-linked-ratio-coefficient-compression.md` gives conductor-epsilon
column square mass if numerator and reciprocal legs remain on the same
form.  The remaining theorem can now be stated without ambiguity:

`(THCC)  kappa(A_c,B_c)<<H^(-1)q^(-omega+epsilon)`    `(CC19)`

uniformly on the required critical windows, or the shifted version `(CC16)`.

This is stronger than an uncoupled negative second moment and different
from a standard spectral large sieve.  It is a centered principal-angle
estimate between two arithmetic Hecke--Mobius subspaces.  Possible analytic
engines include a pre-collapse bilinear spectral reciprocity formula, a
relative trace formula on the fixed-determinant `SL_2` orbit, or a
coefficient-sensitive Kuznetsov theorem.  Ordinary positive tensor spectra
may assemble `(THCC)` once proved, but do not imply it.

No bound in `(CC16)--(CC19)` is proved here.  The contribution is an exact,
scale-normalized target that preserves both Hecke legs and the determinant
frequency and explains precisely where the missing `H` must arise.

## 5. Verification

`verify_two_leg_canonical_correlation.py` checks in exact rational
arithmetic:

- block-Gram positivity and the projection identity behind `(CC5)`;
- canonical correlations for rational one-dimensional subspaces;
- max-additivity for orthogonal tagged sums;
- tensor multiplicativity and single-letter regularization;
- the exponent identity converting `(CC16)` to `(CC17)` at `eta=0`.

