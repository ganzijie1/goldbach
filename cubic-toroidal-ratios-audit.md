# Cubic Toroidal Moments versus the One-Swap Ratios Target

## 1. The relevant 2026 result

Fouvry--Kowalski--Michel--Sawin, *Bilinear forms with trace functions*,
arXiv:2511.09459v4, records a companion result for cubic toroidal moments

`M_(a,b,c)(q)=(q-1)^(-1)sum_chi`

` L(1/2,chi^a)L(1/2,chi^b)L(1/2,chi^c)`.               `(CTR1)`

The associated complete trace function is

`K_(a,b,c)(u;q)=q^(-1)sum_(x^a y^b z^c=u)e((x+y+z)/q)`. `(CTR2)`

When the corresponding sheaf has non-solvable geometric monodromy, their
Theorem 1.7 gives a power-saving asymptotic in the symmetric case and a
power-saving lower asymptotic in the stated general case. Theorem 1.8 proves
non-solvability for almost all setwise-coprime triples, with explicit
induced/solvable exceptions.

The same paper quotes Berta--zur Verth's theorem that a positive proportion
of characters can simultaneously have two central `L`-values nonzero and
normalized Gauss sum in any fixed positive-measure arc.

Primary source: https://arxiv.org/abs/2511.09459, Theorems 1.7--1.10.

## 2. Why this is closer than an ordinary fourth moment

The proof architecture is phase-sensitive. Approximate functional equations
create a multi-variable complete exponential sum, and geometric monodromy
controls products of its affine transforms. This is much closer to the
signed Gauss covariance `(GPC-R)` than a positive moment or a singular-value
large sieve.

It also shows why one should not stop at the rank-one Jacobi derivative. A
multi-variable completion can have non-solvable monodromy even when one
partially collapsed phase is a solvable Kummer character.

## 3. Exact mismatches with `(GPC-R)`

The published cubic theorem still does not prove the one-swap Ratios target.

1. `(CTR1)` has three numerator `L`-values. `(GPC-R)` has two numerator
   polynomials, two reciprocal/Mobius polynomials, and one explicit
   root-number phase.
2. The reciprocal truncation needed by the Goldbach Mellin step has exponent
   `delta>2`; the cubic approximate functional equations have conductor-
   scale numerator lengths and no inverse `L`-function tail.
3. `(CTR2)` is a complete three-variable sum with a verified non-solvable
   sheaf. The uncompleted one-swap phase
   `e(m n r bar(l)/q)` with Mobius weights is not that sheaf. After the
   character-shift derivative it reduces to a rank-one Kummer kernel, which
   is explicitly outside the non-solvable theorem.
4. Root-number angular equidistribution/nonvanishing is a counting theorem.
   It does not estimate the signed weighted covariance
   `sum_chi epsilon_bar(chi)X_chi Y_bar(chi)`.
5. The Ratios application needs exact diagonal and swapped main terms and
   uniform shifted control, not merely nonvanishing or a lower asymptotic.

## 4. A necessary correction: raw completion is torically self-dual

Completing the four raw one-swap variables does not by itself create the
desired non-solvable sheaf. For prime `q`, `c!=0`, and all nonzero additive
frequencies, the exact transform is

`sum_(m,n,r,l!=0)e_q(c m n r/l+h1m+h2n+h3r+h4l)`

` =q^2 e_q(h1h2h3/(c h4))+q+1`.                      `(CTR3)`

Thus the leading phase is Fourier self-dual inside the same rank-one toric
class. Its normalized magnitude is flat, and its geometric monodromy on the
dense torus remains solvable. The exact derivation and exhaustive checks are
in `toric-four-variable-fourier-duality.md`.

## 5. A viable import from the toroidal method

The genuinely new route suggested by `(CTR2)` is to avoid collapsing the
four one-swap variables too early. Decompose the two Mobius blocks into
bilinear pieces, complete enough variables to obtain a bounded-complexity
multi-variable sheaf, and then prove:

1. its geometric monodromy is non-solvable outside explicitly classified
   diagonal/swapped and deep-alignment strata;
2. the exceptional varieties have dimensions small enough to absorb all
   dyadic, conductor and Mellin costs;
3. prime-power conductor descent preserves a quantitative version of the
   stratification;
4. summing all completed pieces reconstructs the original signed Mobius
   coefficients without an absolute-value loss.

In view of `(CTR3)`, the first item must explicitly leave the rank-one toric
class after Mobius decomposition.  This local step is now achieved: the
split `r=uv` changes the complete phase to `mnuv/l`, whose dense-frequency
transform is exactly `q^2 Kl_2-q-1`.  The resulting rank-two Kloosterman
family has geometric monodromy `SL_2`.  The corrected global input is the
**five-variable broken-toric non-solvable completed Ratios estimate**
`(BNSCR-R5)`.  It must retain enough interval/coefficient structure to use
the local monodromy, because the complete Kloosterman matrix itself has
flat operator scale for arbitrary residue vectors.

## 6. Current verdict

The cubic toroidal work is a substantive methodological lead, not a theorem
that can be substituted into the proof.  The explicit local mechanism
breaking `(CTR3)` and the candidate sheaf are now identified in
`five-variable-kloosterman-activation.md`.  The key unproved tasks are an
exact long-Mobius bilinear decomposition, preservation of admissible ranges,
boundary and composite-conductor control, and full signed Ratios assembly.

This route is preferable to further coefficient-free character shifting:
the latter has an exact zero-mode obstruction, while `(BNSCR-R5)` creates
genuinely non-abelian monodromy before the phase is collapsed to rank one.
Raw four-variable completion alone cannot, and non-solvable monodromy alone
does not control arbitrary full-frequency coefficient vectors.
