# Heath--Brown Type-I Kloosterman Bridge on the Prime Dense-Frequency Stratum

## 1. Statement of the local bridge

Let `q` be an odd prime and let the `K=2` Heath--Brown split replace one
Mobius variable by `r=abd`.  On dyadic intervals write

`A B D asymp R`,                                              `(HTI1)`

and complete the five variables `(m,n,a,b,l)` while leaving the unweighted
divisor variable `d` on its original interval.  On the stratum where all
five additive frequencies are nonzero, the resulting sum is a Type-I sum
for the normalized rank-two Kloosterman trace.

Assume Dirichlet GRH and the critical Ratios normalization: the two
numerator blocks have length at most `q^(1/2+o(1))` and critical weights,
while the reciprocal weights have real part `1/2+eta`.  For every fixed
`gamma>0` in a compact subinterval of `(0,1/2)`, every block

`D=q^(gamma+o(1))`                                           `(HTI2)`

has **raw additive-phase** dense-frequency contribution

`<<q^(1/2+gamma/2-gamma/ell+3/(4ell^2)+epsilon)`

`  *(A B L)^(-eta) D^(-eta)`,                               `(HTI3)`

provided `ell>=2` is fixed and

`10q^(1/ell)<=D<=q^(1/2+1/(2ell))`.                         `(HTI4)`

Here `L` is the dyadic length of the other Mobius reciprocal block.  The
balanced `A,B,D asymp R^(1/3)` face lies in the theorem's range whenever
`R^(1/3)` satisfies `(HTI4)`.  This supplies a genuine localization bridge,
but its exponent must still be multiplied by the Gauss reconstruction
factor `phi(q)/sqrt(q)=q^(1/2+o(1))` before comparison with `(GPC-R)`.

## 2. Exact five-variable completion

For fixed `d` and nonzero frequencies `h_m,h_n,h_a,h_b,h_l`, the exact
completion formula is

`sum_(m,n,a,b,l in F_q^*) e_q(cmnabd/l`

`  +h_m m+h_n n+h_a a+h_b b+h_l l)`

`=q^2 Kl_q(h_a,h_b h_m h_n/(c h_l d))-q-1`.          `(HTI5)`

After `z -> h_a^(-1)z`, the leading term is

`q^(5/2) K(h_a h_b h_m h_n/(c h_l d))`,              `(HTI6)`

where `K(t)=q^(-1/2)Kl_q(1,t)` is the weight-zero trace function of the
rank-two Kloosterman sheaf.  Its geometric monodromy is `SL_2` in odd
characteristic, hence it satisfies the non-solvability hypothesis in the
Fouvry--Kowalski--Michel--Sawin theorem.

Five-variable Fourier inversion contributes `q^(-5)`.  Thus `(HTI6)` has
the front factor `q^(-5/2)`.

## 3. The completion loss cancels exactly

Let the five nonzero-frequency Fourier vectors be denoted by
`F_m,F_n,F_a,F_b,F_l`, and group them by

`s=h_a h_b h_m h_n/h_l`:

`alpha(s)=sum_(h_a h_b h_m h_n/h_l=s)`

`          F_a(h_a)F_b(h_b)F_m(h_m)F_n(h_n)F_l(h_l)`. `(HTI7)`

Multiplicative Fourier transform on `F_q^*` gives, for every nonprincipal
character `chi`,

`alpha_tilde(chi)=G_a(chi)G_b(chi)G_m(chi)G_n(chi)G_l(chi)`

` *A_chi B_chi M_chi N_chi L_(bar chi)`,              `(HTI8)`

where every `G_j` is a Gauss factor of modulus `sqrt(q)`.  Consequently

`||alpha||_2^2`

` =q^5/(q-1) sum_(chi!=1)|A_chi B_chi M_chi N_chi L_(bar chi)|^2`

`  + principal-frequency term`.                      `(HTI9)`

The principal character has Gauss factor `-1`, not `sqrt(q)`, and is
smaller after the GRH Mobius bounds below.  The factor `q^(5/2)` in
`||alpha||_2` cancels the Fourier factor `q^(-5/2)` exactly.  No unproved
"norm-preserving outer assembly" is used here.

## 4. The remaining coefficient moment

Gao--Zhao Lemma 2.6 gives, under GRH,

`|L(1/2+epsilon+it,chi)|^(-1)<<(q(1+|t|))^epsilon`.    `(HTI10)`

Perron inversion with a smooth dyadic cutoff therefore gives, uniformly on
fixed-polynomial conductor and length ranges,

`sum_(n asymp X)mu(n)chi(n)W(n/X)`

` <<q^epsilon X^(1/2+epsilon)`.                        `(HTI10a)`

Partial summation yields, for every smooth dyadic Mobius block of length
`Y=q^(y+o(1))`,

`sum_(n asymp Y)mu(n)chi(n)n^(-1/2-eta)W(n/Y)`

` <<Y^(-eta)q^epsilon`,                               `(HTI11)`

after choosing the auxiliary epsilon smaller than the fixed exponent
budget.  This is a direct inverse-`L` consequence; it is not obtained by
Fourier-inverting Ye's progression theorem.

Apply `(HTI11)` to `a,b,l`.  The remaining numerator moment is

`1/(q-1) sum_chi |M_chi N_chi|^2<<q^epsilon`.         `(HTI12)`

Indeed character orthogonality turns it into the multiplicative energy
`m_1 n_1 == m_2 n_2 (mod q)`.  Since both numerator lengths are at most
`q^(1/2+o(1))`, the products occupy only `q^(1+o(1))`; the standard divisor
bound for each of the boundedly many differences by a multiple of `q`
gives `(HTI12)` with the critical weights included.  Hence

`q^(-5/2)||alpha||_2<<(A B L)^(-eta)q^epsilon`.       `(HTI13)`

This is the rigorous replacement for the conditional interface `(UP9)`.

## 5. FKMS Type I and the exponent budget

Theorem 1.3(1) of Fouvry--Kowalski--Michel--Sawin applies to

`sum_(s in F_q^*) alpha(s) sum_(d asymp D) K(s d^(-1))`. `(HTI14)`

It allows a general subset of size `M` and the monomial exponent `-1` in
the interval variable.  With `M=q-1`, its bound is

`q^epsilon ||alpha||_2 q^(1/2)D`

` *(q^(1+3/(2ell))/(qD^2))^(1/(2ell))`                `(HTI15)`

`<<q^(1/2+3/(4ell^2)+epsilon)D^(1-1/ell)||alpha||_2`.

Partial summation inserts `d^(-1/2-eta)`, changing the power of `D` to
`1/2-eta-1/ell`.  Combining `(HTI13)` and `(HTI15)` proves `(HTI3)`.

After the two Mellin displacements, the raw additive exponent is

`E=1/2+gamma/2-gamma/ell+3/(4ell^2)`

`  +eta(2-rho-lambda)+epsilon`,                       `(HTI16)`

where `R=q^rho`, `L=q^lambda`, and `gamma=log_q D`.  At the balanced
critical point `rho=3/5`, `gamma=1/5`, for example
`ell=6` gives the geometric exponent

`1/2+1/10-1/30+1/48=0.5875`,                          `(HTI17)`

before the reciprocal and Mellin factors.  However the corresponding
character-family exponent is

`E_character=E+1/2`,                                  `(HTI18)`

because exact Gauss reconstruction multiplies the additive phase sum by
`phi(q)/sqrt(q)`.  At `(HTI17)` this starts at `1.0875`, and the Mellin term
is unfavorable when `rho+lambda<2`.  Thus the published Type-I estimate
does **not** close the balanced Ratios core at this normalization.

Primary sources:

- Fouvry, Kowalski, Michel and Sawin, *Bilinear forms with trace
  functions*, arXiv:2511.09459v4, Theorem 1.3(1) and Remark 1.4.
- Gao and Zhao, *Mean squares of quadratic twists of the Mobius function*,
  arXiv:2212.09241v2, introduction and Lemma 2.6.
- Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*, for the
  `SL_2` monodromy of the classical Kloosterman sheaf.

## 6. Exact scope and remaining strata

This lemma supplies `(SHIFT-HBK)` on the prime, unit, dense-frequency
Type-I stratum, but the saving is too small for `(HBK-CORE)` after `(HTI18)`.
It is not a proof of `(GPC-R)` or of the projected spectral hypothesis.  The
following pieces remain separate:

1. one or more zero additive frequencies in `(HTI5)`, where the sheaf can
   collapse to an incidence or a lower-rank phase;
2. `D<10q^(1/ell)`, including fixed and subpower divisor factors;
3. `D>q^(1/2+1/(2ell))`, where Theorem 1.3(1) is not stated;
4. prime powers and arbitrary composite primitive-conductor layers;
5. an additional saving of more than `q^(7/80+o(1))` at the balanced
   example `(HTI17)`, before the positive Mellin deficit is charged;
6. exact matching of constant terms and exceptional strata with the
   diagonal and one-swap Euler products.

These are boundary and conductor problems, not a defect in the dense
critical-core estimate.  They must be proved before any global claim.

## 7. Verification

`verify_heath_brown_typei_kloosterman_bridge.py` checks the exact partial
completion `(HTI5)`, the normalized Kloosterman reduction, the additive-to-
multiplicative convolution and Parseval identities including the exceptional
principal character, and the exponent calculation `(HTI15)--(HTI17)`.
