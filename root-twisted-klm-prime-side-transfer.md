# Even-root-twisted KLM prime-side transfer

## 1. Corrected transformed polynomial

Let `q` be an odd prime and `m!=0 mod q`.  After the terminal/principal
component is separated, the relevant characters are even and nonprincipal.
For them

`c_m(chi)=sqrt(q)chi(m)epsilon(conjugate(chi))`.

The exact synthesis is

`sum_(chi even nonprincipal)c_m(chi)chi(n)`

`=(q-1)cos(2pi mn/q)+1`.                             `(ERT1)`

Inserting these weights into the smoothed KLM explicit formula turns its
leading prime term into the cosine polynomial

`h_(m,q)(n)=cos(2pi mn/q)+1/(q-1)`,                  `(ERT2)`

up to the same overall normalization and harmless conjugation conventions
as in the original proof.  The `1/(q-1)` term is the exact correction for
removing the principal character.  It is lower order in the diagonal below.

The full path-measure test is `cos(2pi mn/q)-1`.  Its missing constant is not
discarded: it is the principal/terminal component already separated before
`(ERT1)`.

## 2. Mean square at the target scale

Montgomery--Vaughan mean value applies to the two KLM prime pieces.  At
`x=q`, the diagonal is governed by

`q^(-2)sum_(n<=q)n Lambda(n)^2h_(m,q)(n)^2`

`+q^2sum_(n>q)Lambda(n)^2h_(m,q)(n)^2/n^3`.

For `1<=m<=log^A q`, the weighted prime number theorem and partial summation
give, uniformly,

`=(C_m^cos+o(1))log q`,                              `(ERT3)`

where

`C_m^cos=1/4+int_1^infinity cos^2(2pi m u)u^(-3)du`.

Here `int_0^1 u cos^2(2pi m u)du=1/4`; the exact constant correction in
`(ERT2)` contributes only `o(log q)`.  Also
`C_m^cos=1-C_m^sin`, because the two tail integrals add to `1/2` and both
head integrals equal `1/4`.

Consequently the leading-prime mean square has the same family scale as the
old sine calculation, with `C_m^cos` in place of `C_m^sin` and no character-
dimension loss.

## 3. Explicit-formula terms

At prime modulus every nonprincipal character is primitive, so the
imprimitive correction vanishes.  The principal pole is absent because the
principal character was removed explicitly.  Even root-number orthogonality
gives the same square-root-sized auxiliary character sums as the odd
calculation, with cosine in place of sine.  Thus the KLM zero-tail comparison
and auxiliary estimates give, under Dirichlet GRH, a large-height asymptotic

`F_(q,m)^ER(q,T)`

`~C_m^cos/pi * phi(q)^2/q * Tlog q`,                 `(ERTKLM)`

uniformly for

`1<=m<=log^A q`,

`q(log q)^(3+eta)<=T<=exp(sqrt(q))`.

This is the corrected prime-modulus, nonprincipal-even analogue of the old
odd/sine calculation.  The odd/sine asymptotic remains a valid side theorem,
but it is not the path-mode connector.

## 4. Why `(ERTKLM)` does not prove `(LC4)`

`(ERTKLM)` evaluates a positive, uncentered, large-height zero-pair statistic.
The Goldbach target still requires all of the following:

1. control of the separated principal/terminal component;
2. exact matching and subtraction of the singular-series/Beta model;
3. a fixed-window or fixed-height saving for the centered cross terms;
4. composite-conductor bookkeeping at the actual even target.

The first item already contains the fixed-target binary Goldbach error.  The
second and third do not follow from a positive mean-square asymptotic.  Thus
the corrected parity does not turn the large-height theorem into a proof of
the spectral hypothesis.

## 5. Status

The prime-modulus root-number mechanism survives the parity correction and
still avoids generic tomography: one even root-number statistic per nonzero
mode suffices after the terminal mode is separated.  The composite and
fixed-window extensions remain open.  The exact algebraic parity identities
are checked by `verify_gauss_root_number_connector.py`.
