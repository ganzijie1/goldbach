# Heath--Brown Mobius Decomposition and Hyper-Kloosterman Activation

## 1. An exact Mobius split without a rough-number remainder

For `x>=1` and `U>=sqrt(x)`, the `K=2` Heath--Brown identity for the
Mobius function is

`mu(r)=2 mu(r) 1_(r<=U)`

`      -sum_(a b d=r, a,b<=U)mu(a)mu(b)`             `(HB1)`

for every `r<=x`.  Therefore, on a dyadic block `R<r<=2R`, take
`U=sqrt(2R)`.  Once `R>2`, the first term is absent and

`mu(r)=-sum_(a b d=r, a,b<=sqrt(2R))mu(a)mu(b)`.     `(HB2)`

This is a coefficientwise identity, not an asymptotic decomposition.  It
has no Ramaré rough-number remainder and introduces two bounded Mobius
axes plus one unrestricted divisor axis.

The general identity is

`mu(r)=-sum_(1<=k<=K)(-1)^k binom(K,k)`

` *sum_(m1...mk n1...n_(k-1)=r, mi<=U)`

`        mu(m1)...mu(mk)`,                            `(HB3)`

valid when `U>=r^(1/K)`.  Formula `(HB1)` is its `K=2` case.  A modern
coefficientwise statement, including the correction to the number of
unrestricted factors, appears in the discussion of Heath--Brown's identity
in H. Helfgott and D. Thompson, *Summing the Mobius function: a faster
elementary algorithm*, Research in Number Theory 9 (2023), equation (2.1).
Robles, arXiv:2608.07198, Section 3.2, gives a recent finite Dirichlet-series
form and uses a fifth-order endpoint identity for `mu`.

The word "elementary" in the cited algorithm's title does not turn the
present program into an elementary Goldbach proof.  Here `(HB1)` is only an
exact coefficient decomposition feeding a trace-sheaf and spectral
estimate.

## 2. General monomial completion

Let `s>=3`, `q` be an odd prime, and

`K_c(x1,...,xs,y)=e_q(c x1...xs/y)`.                 `(HB4)`

For nonzero additive frequencies `h1,...,h_(s+1)`, define the full positive-
sign Fourier transform as usual.  Put

`T=h1...hs/(c h_(s+1))`.                             `(HB5)`

With the unnormalized hyper-Kloosterman convention

`Kl_(s-2),q(T)=sum_(z3...zs=T)e_q(z3+...+zs)`,       `(HB6)`

two orthogonality steps give the exact formula

`Khat_c(h)=q^2 Kl_(s-2),q(T)-(q+1)(-1)^s`.           `(HB7)`

For `s=3`, `(HB7)` is the rank-one toric self-duality.  For `s=4`, it is
the classical `Kl_2` activation.  For `s=5`, it becomes

`Khat_c(h)=q^2 Kl_(3),q(h1h2h3h4h5/(c h6))+q+1`.    `(HB8)`

The square-root scale is correct: Deligne's bound gives
`|Kl_(3),q(T)|<=3q`, so the leading size in `(HB8)` is at most `3q^3`, the
square root of a six-dimensional complete sum.

## 3. Application of `(HB2)` to the one-swap phase

Replacing one Ratios variable `r` by the exact convolution `abd` changes

`e_q(c m n r/l)` into `e_q(c m n a b d/l)`.          `(HB9)`

There are now five numerator variables and one denominator.  Formula
`(HB8)` shows that its dense-frequency completion is a rank-three
hyper-Kloosterman trace.  Katz's global monodromy theorem gives geometric
monodromy `SL_3` for the classical rank-three Kloosterman sheaf (outside
the standard small-characteristic qualifications).  This is a second,
stronger non-solvable realization of the broken-toric program.

Unlike the formal split `r=uv`, `(HB2)` is already an exact identity for the
actual Mobius coefficient.  It therefore resolves one requirement of
`(BNSCR-R5)`: the extra multiplicative variables can be generated without
discarding any integer in the dyadic block.

## 4. The remaining analytic obstruction

The identity does not automatically put the transformed variables in the
ranges required by a bilinear trace-function theorem.  After dyadic
decomposition,

`A B D asymp R`, `A,B<=R^(1/2+o(1))`.                `(HB10)`

This includes highly unbalanced pieces such as `A=B=1`, `D asymp R` and
balanced pieces with `A,B asymp R^(1/2)`, `D asymp 1`.  Every piece must be
controlled; a favorable balanced subfamily is not enough.

There is a second obstruction.  Full additive completion replaces the
Mobius interval coefficients by Fourier vectors with full support.  The
2025 Fouvry--Kowalski--Michel--Sawin Type-II theorem applies to a gallant
trace function such as normalized `Kl_3` and is nontrivial when its two
**interval variables** satisfy, in simplified exponent form,

`M>=q^delta`, `M N>=q^(3/4+delta)`.                  `(HB11)`

Their trilinear theorem is nontrivial under

`J>=q^delta`, `M N>=q^(1/2+delta)`.                  `(HB12)`

On full residue intervals the theorem can be applied formally, but its
pointwise-trivial saving is already limited by an exact Mellin spectrum.
For the normalized rank-`r` trace

`K_r(t)=q^(-(r-1)/2) Kl_(r),q(t)`,                    `(HB13)`

multiplicative character factorization gives

`sum_(t in G)K_r(t)chi(t)`

`       =q^(-(r-1)/2) tau(chi)^r`.                   `(HB14)`

For every nonprincipal `chi`, the modulus in `(HB14)` is exactly `sqrt(q)`.
Thus the full multiplicative convolution operator has a flat nonprincipal
spectrum at its natural complete scale.  Arbitrary full-support Fourier
vectors may align with these modes.  The general bilinear theorem does not
by itself create the additional `q^(-omega)` required after the Ratios
normalization.

One must therefore either:

1. keep two or three dyadic variables uncompleted so that `Kl_3` remains as
   a trace kernel on their original interval supports; or
2. prove a new coefficient-sensitive theorem for the multiplicative
   convolution of the full Mobius Fourier vectors.

The naive form of the first option is now ruled out.  Completing only
`(m,n,l)` while retaining the Heath--Brown factors gives exactly
`q^2 1_(cabdh6=h1h2)-q-1`; summing that incidence with the Heath--Brown
coefficients reconstructs the original Mobius value.  See
`partial-completion-incidence-collapse.md`.  A shift or amplification must
be inserted before partial completion.  The second option is a genuine new
global frequency-assembly statement.  Thus the hyper-Kloosterman monodromy
is proved locally, but its admissible Type-II/III placement remains open.

## 5. Refined target

Call the remaining statement `(HBK-R)`:

After `(HB2)` and dyadic decomposition of `(a,b,d)`, partition every block
into Type I/II/III forms such that either the normalized `Kl_3` Type-II
condition `(HB11)` or trilinear condition `(HB12)` holds after all
completion costs, while the complementary unbalanced blocks are controlled
by the one-variable Mobius--trace estimate or the GRH progression tail.
The total, including zero frequencies and conductor descent, must be
`O(q^(1-omega))` after the Ratios normalization.

Proving `(HBK-R)` would supply the presently missing weighted assembly in
`(BNSCR-R5)`.  Neither the exact identity nor the monodromy theorem alone
proves it.

## 6. Reference-integrity matrix

| Requirement | Evidence | Status |
|---|---|---|
| Exact Mobius factorization on each dyadic block | `(HB1)--(HB3)` | proved/sourced |
| General monomial Fourier transform | `(HB7)` | proved |
| Rank-three completed one-swap kernel | `(HB8)--(HB9)` | proved |
| Non-solvable geometric monodromy | Katz's rank-three Kloosterman sheaf, `SL_3` | sourced |
| Uniform favorable dyadic ranges | contradicted by unbalanced pieces in `(HB10)` | false without further decomposition |
| Direct full-interval FKMS saving beyond complete spectral scale | flat Mellin eigenvalues `(HB14)` | unavailable for arbitrary coefficients |
| Complete critical Ratios estimate | `(HBK-R)` | open |

## 7. Verification

`verify_heath_brown_hyperkloosterman.py` checks `(HB1)` coefficientwise,
checks `(HB7)` for `s=3,4,5` on dense deterministic frequency grids, checks
the intermediate orthogonality identities and Mellin spectrum `(HB14)`, and
verifies all 63 boundary-frequency support patterns for the six-variable
`s=5` kernel.
