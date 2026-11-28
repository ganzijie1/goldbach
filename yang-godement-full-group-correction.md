# Yang Godement Full-Group Correction

## 1. The domain forced by the Godement section

Yang's maximal-parabolic Godement section (6.1) has the form

`f(g)=c(g) int_(GL_2(F)) Phi((0,g')g)`

`                    sigma(g'^(-1))v m(g') dg'`,       `(YGFC1)`

where `m(g')` contains the determinant character and modulus.  Let
`lambda_sigma` be the Whittaker functional and put

`W_v(x)=lambda_sigma(sigma(x)v)`.

Applying the continuous linear functional `lambda_sigma` to `(YGFC1)`
gives, in its absolute-convergence region,

`W_f(g)=c(g) int_(GL_2(F)) Phi((0,g')g)`

`                    W_v(g'^(-1)) m(g') dg'`.          `(YGFC2)`

The integration domain remains the full group.  No quotient is introduced
by applying a linear functional.

The printed `G'(F_v)/N'(F_v)` in Yang (6.3) therefore cannot be the literal
domain of the displayed formula.  This is also visible intrinsically.  With
Yang's convention

`W_v(n(u)x)=psi(-u)W_v(x)`,                            `(YGFC3)`

right replacement `g' -> g'n(r)` sends

`W_v(g'^(-1)) -> W_v(n(-r)g'^(-1))=psi(r)W_v(g'^(-1))`,

whereas `Phi((0,g'n(r))g)` has no compensating transformation law for an
arbitrary Schwartz function `Phi`.  Hence the displayed integrand is not a
function on `G'/N'`.

This correction is source-critical but local: it does not question Yang's
global reciprocity identities, whose later calculations return to full
`G'(F_v)` integrals.  It says only that (6.3), as printed, must be read as
the full-group Whittaker image of (6.1).

## 2. Exact corrected matrix reduction

On the inverse-transposed long-Weyl slice, put

`h(z,y)=[[z,0],[-y,1]]`, `z!=0`.

The block embedding proved in
`maximal-eisenstein-hankel-reduction.md` gives

`Phi((0,g')g_0(z,y))=Psi(g'h(z,y))`.                  `(YGFC4)`

Thus the corrected section-Whittaker value is

`W_f(g_0(z,y))=c(z,y) int_(GL_2) Psi(g'h(z,y))`

`             W_v(g'^(-1)) M(z,y,g') dg'`.             `(YGFC5)`

For fixed `(z,y)`, set

`C=g'h(z,y)`.

Right invariance of Haar measure and `det h=z` give

`g'=C h(z,y)^(-1)`, `g'^(-1)=h(z,y)C^(-1)`,

`det g'=det(C)/z`, `dg'=dC`.                          `(YGFC6)`

Consequently

`W_f(g_0(z,y))=c(z,y) int_(GL_2) Psi(C) W_v(h(z,y)C^(-1))`

`             M(z,y,C h(z,y)^(-1)) dC`.               `(YGFC7)`

This is the standard Godement--Jacquet matrix pattern: a Schwartz function
on `Mat_2`, inversion of the matrix variable, and a Whittaker coefficient.
The full type-I dual period still requires the two-variable
maximal-parabolic Jacquet integral before the outer `z,y` Tate integrals.
That layer changes the matrix and is treated in
`maximal-parabolic-jacquet-matrix-reduction.md`.

## 3. Consequences for the proof frontier

The previous quotient-convention ambiguity is eliminated.  In particular:

1. no `N_2\GL_2` measure or guessed open-Bruhat representative is needed;
2. the candidate shell must be derived after inserting the
   maximal-parabolic Jacquet integral, not from `W_v(g'^(-1))` on a guessed
   quotient section;
3. the one-shell lemma in `ramified-whittaker-gauss-shell.md` remains valid,
   but its application to Yang is still conditional until the Jacquet and
   outer Tate variables are unfolded;
4. `(GJH_p)` must compare the complete Jacquet--Godement--Tate integral,
   including its first-column cutoff, with the two Fourier convolutions in
   Jacquet's standard Hankel operator, modulo diagonal gamma factors and
   projected boundary divisors.

No `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu hypothesis, or
Goldbach theorem is claimed.

## 4. Verification

`verify_yang_godement_full_group_correction.py` checks over sampled prime
fields that:

- the displayed quotient integrand has explicit right-`N` non-invariance;
- `C=g'h(z,y)` is a bijection of `GL_2`;
- the inverse and determinant identities in `(YGFC6)` hold exactly;
- the embedded `2 x 3` matrix collapses to `[0|C]` after the corrected
  change of variables.
