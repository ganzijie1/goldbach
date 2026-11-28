# Five-Variable Kloosterman Activation after a Bilinear Split

## 1. Exact completed kernel

Let `q` be an odd prime, `G=F_q^*`, `c in G`, and

`K_c(x1,x2,x3,x4,y)=e_q(c x1 x2 x3 x4/y)`.          `(FK1)`

For additive frequencies `h1,...,h5`, define

`Khat_c(h)=sum_(x1,x2,x3,x4,y in G) K_c(x1,x2,x3,x4,y)`

`              *e_q(h1x1+h2x2+h3x3+h4x4+h5y)`.     `(FK2)`

Write

`Kl_q(A,B)=sum_(z in G)e_q(Az+B/z)`.                 `(FK3)`

When `c h1 h2 h3 h4 h5 != 0`, one has the exact identity

`Khat_c(h)=q^2 Kl_q(h3,h4 h1 h2/(c h5))-q-1`.       `(FK4)`

Thus splitting one numerator variable in the four-variable toric kernel
changes its complete dual from a rank-one phase into a rank-two classical
Kloosterman trace.

## 2. Derivation

Sum `(FK2)` over `x1`.  The exceptional equation is

`c x2 x3 x4/y+h1=0`,

so `y=-c x2 x3 x4/h1`.  Orthogonality on `G` gives

`Khat_c(h)=q A-1`,                                    `(FK5)`

where

`A=sum_(x2,x3,x4 in G)e_q(h2x2+h3x3+h4x4`

`                              -c h5 x2x3x4/h1)`.     `(FK6)`

Now sum over `x2`.  The second exceptional equation is

`x3x4=h1h2/(c h5)=H`.                                `(FK7)`

It follows that

`A=q sum_(x3x4=H)e_q(h3x3+h4x4)-1`

` =q Kl_q(h3,h4H)-1`.                                `(FK8)`

Substitution of `(FK8)` into `(FK5)` proves `(FK4)`.

This is exact finite-field Fourier algebra inside the analytic/spectral
route.  It is not an elementary Goldbach argument.

## 3. Why this breaks the four-variable toric obstruction

For the unsplit phase `c m n r/y`, the dense-torus transform is the single
dual monomial

`q^2 e_q(h1h2h3/(c h4))+q+1`.

Formula `(FK4)` is qualitatively different.  After normalization by the
square-root scale `q^(5/2)`, its leading term is

`q^(-1/2) Kl_q(h3,h4 h1 h2/(c h5))`.                 `(FK9)`

The Weil bound gives `|Kl_q(A,B)|<=2 sqrt(q)` for `AB!=0`.  More
importantly, as its multiplier varies this is the trace function of the
rank-two Kloosterman sheaf.  Katz's monodromy computation gives geometric
monodromy `SL_2` for the classical rank-two family in odd characteristic.
This is a genuinely non-solvable group, rather than the rank-one toric
class found in the four-variable audit.

The relevant source is N. Katz, *Gauss Sums, Kloosterman Sums, and
Monodromy Groups*, especially the global-monodromy analysis of Kloosterman
sheaves.  The source establishes the sheaf-theoretic statement; `(FK4)` is
the package's direct algebraic reduction to that source.

There is an essential operator warning.  Let

`C_(a,b)=Kl_q(a,b)`, `a,b in G`.                       `(FK9a)`

Direct orthogonality gives

`C C^*=q^2 I-(q+1)J`.                                `(FK9b)`

Hence the singular value on constants is `1`, while every vector
orthogonal to constants has singular value exactly `q`.  Equivalently,
the normalized trace matrix `C/sqrt(q)` has operator norm `sqrt(q)`, not a
power saving.  Non-solvable monodromy supplies cancellation for suitable
incomplete, averaged or geometrically independent families; it does not
contract arbitrary full-residue coefficient vectors.  This exact spectrum
is why the support and coefficient hypotheses in the bilinear trace
theorems cannot be skipped.

## 4. Connection to the Ratios/Mobius variables

The one-swap phase has the form `e_q(c m n r/l)`.  A genuine bilinear
decomposition `r=uv` changes it to

`e_q(c m n u v/l)`,                                   `(FK10)`

which is exactly `(FK1)`.  On coprime squarefree support,
`mu(uv)=mu(u)mu(v)`, so a Ramare-, Vaughan- or Heath--Brown-type
decomposition can in principle expose two coefficient axes compatible with
the five-variable transform.

This identifies a concrete broken-toric mechanism for `(BNSCR-R)`:
non-solvable monodromy is not inserted speculatively; it is activated by
one additional independent multiplicative factor in an actual Mobius
variable.

## 5. What is not yet proved

Formula `(FK4)` does **not** prove `(GPC-R)`, `(DMTC-R)` or the projected
spectral hypothesis.  The following steps remain:

1. construct an exact bilinear Mobius identity on every dyadic Ratios block,
   including the coprimality and squareful correction terms;
2. keep both factor ranges long enough that completion does not lose more
   than the Kloosterman saving;
3. treat zero additive frequencies and imprimitive/composite conductors;
4. apply a trace-function bilinear theorem with its coefficient norms,
   exceptional automorphisms and conductor dependence checked;
5. assemble all blocks with the primitive-character projector, Gauss phase,
   Mellin shifts and exact one-swap main-term subtraction.

In particular, the reciprocal Mobius Fourier vectors have full additive
support.  If their product convolution is replaced by an arbitrary residue
vector, `(FK9b)` returns the flat complete-operator scale and erases the
geometric saving.  A proof must retain interval localization or a stronger
coefficient property through the full frequency assembly.

The key unresolved quantitative question is whether the bilinear
decomposition and completion costs leave a positive power on the critical
`rho>=3/5` face.  The local complete kernel now has the right non-abelian
geometry, but the global Ratios weights have not yet been shown to enter a
published theorem's admissible range.

## 6. Updated target

The broken-toric target can now be made precise:

`(BNSCR-R5)`  Decompose at least one actual Mobius reciprocal block into
two independent factors, reduce its dense-frequency completion by `(FK4)`,
and prove that the resulting weighted `Kl_2` family, together with every
boundary and conductor-descended term, contributes `O(q^(1-omega))` after
the full Ratios normalization for some fixed `omega>0`.

This replaces the earlier open-ended request to "find a non-solvable
phase".  The phase and its monodromy are now explicit; only the uniform
weighted assembly remains open.

## 7. Reference-integrity matrix

| Requirement | Evidence | Status |
|---|---|---|
| Exact five-variable transform | `(FK4)--(FK8)` | proved |
| Square-root complete-sum scale | Weil bound applied to `(FK4)` | proved |
| Non-solvable dense-torus family | classical rank-two Kloosterman sheaf, geometric monodromy `SL_2` | sourced |
| Arbitrary full-frequency contraction | contradicted by `(FK9b)` | false |
| Actual source of the extra variable | formal split `r=uv`, `(FK10)` | identified, not yet globally implemented |
| Exact Mobius bilinear decomposition with all errors | no package theorem yet | open |
| Critical weighted trace estimate | `(BNSCR-R5)` | open |
| Full projected spectral hypothesis | requires all preceding assembly steps | open |

## 8. Verification

`verify_five_variable_kloosterman_activation.py` checks `(FK4)--(FK8)` on
dense frequency grids, checks the Weil scale for all nonzero Kloosterman
parameters and the exact Gram spectrum `(FK9b)` at the tested primes, and
enumerates all 31 zero/nonzero boundary support patterns at a small prime.
