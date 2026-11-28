# BHKM Local Completion Tensor

## 1. Exact prime-local polynomial

This note uses the correction polynomial in BHKM, equation `defP`, and
does not replace it by a schematic Euler factor.  At a conductor prime
`p`, put

`x=p^(-s-z)`, `y=p^(-u-z)`, `t=p^(-v+z)`, `lambda=lambda_f(p)`.

Then the three BHKM correction pieces are exactly

`A_p=(1-x)(1-y)(1-lambda t+t^2)`,

`B_p=p x t(lambda-t)(1-y)`,

`C_p=p^2 x y t^2-p y t^2`,                         `(BLCT1)`

and

`P_p=A_p+B_p+C_p`.                                  `(BLCT2)`

Indeed, `pxt=p^(1-s-v)`, `p^2xyt^2=p^(2-s-u-2v)` and
`pyt^2=p^(1-u-2v+z)`.  Thus `(BLCT2)` is an identity of finite Laurent
polynomials, not an asymptotic statement.

## 2. What the three blocks restore

BHKM's opened Dirichlet series gives the following exact state table.

| block | source term | arithmetic role before/after the transforms |
|---|---|---|
| `A_p` | `T_p^(1)` | adds the Euler-factor-removed principal character to the primitive family; together they give the congruence block with `p` absent from `nmr` |
| `B_p` | `T_p^(2)` | uses `lambda_f(pr)` and jointly lifts `n` and `r` by `p`; after adding it, only the condition `p not|m` remains |
| `C_p` | `T_p^(3)` | after the first Poisson transform gives the complementary restriction `p not|n`; after the second Poisson and Voronoi transforms it supplies precisely the missing `p|m` terms |

The middle row uses the prime-power Hecke identity

`lambda_f(p^(e+1))=lambda_f(p)lambda_f(p^e)-lambda_f(p^(e-1))`.

BHKM equations `poisson2`, `tilde3`, `main2` and the paragraph following
`main2` are essential here: `C_p` is not an error term.  It cancels the
last coprimality condition in the transformed main term.  The polar terms
`P_p^(1)` and `P_p^(2)` remain separate.

## 3. Squarefree tensorization

For a squarefree conductor `U`, expanding

`prod_(p|U)(A_p+B_p+C_p)`                          `(BLCT3)`

gives exactly `3^omega(U)` local states.  Hence

`3^omega(U)=U^o(1)`.                                `(BLCT4)`

The same is true for any fixed finite refinement separating the two polar
terms.  Thus composite-conductor completion creates divisor complexity,
not a power-sized count of boundary strata.  This statement is purely
algebraic; it does not assert orthogonality of the three states.

## 4. Critical-line coefficient budget

On `Re(s)=Re(u)=Re(v)=1/2`, `Re(z)=0`, one has
`|x|=|y|=|t|=p^(-1/2)`.  If

`|lambda_f(p)|<=2p^theta`, `0<=theta<=1/2`,

then the triangle inequality applied separately to `(BLCT1)` gives

`|A_p|<=(1+p^-1/2)^2(1+2p^(theta-1/2)+p^-1)`,

`|B_p|<=(2p^theta+p^-1/2)(1+p^-1/2)`,

`|C_p|<=1+p^-1/2`,

and therefore, for every odd `p`,

`|A_p|+|B_p|+|C_p|<=16p^theta`.                    `(BLCT5)`

Over squarefree `U`, the correction envelope is consequently

`<=16^omega(U)U^theta=U^(theta+o(1))`.              `(BLCT6)`

If a completed local state is either passed through the corrected pointed
fourth-price crossing or extracted into an explicitly matched main/residual
distribution, the remaining regular envelope is

`U^(-(1/4-theta)+o(1))`.                            `(BLCT7)`

At `U=X=q^(143/277)`, after the mandatory `H^(-1)=q^(-9/554)`, the
available exponent is

`omega_theta=1/2-(143/277)(3/4+theta)`.             `(BLCT8)`

For the unconditional GL(2) exponent `theta=7/64`,

`omega_(7/64)=999/17728=0.05635...>0`.              `(BLCT9)`

Thus the known Hecke-eigenvalue loss does not exhaust the corrected
output-dependent endpoint budget.  The older larger exponent used the
unmodulated `p^(-1/2)` kernel and is withdrawn.  This is a feasibility
statement, not the missing spectral identity.

## 5. Remaining exact theorem

The next obligation is a local distribution dictionary, not another size
estimate.  For every tensor state in `(BLCT3)`, one must prove which part
lands in

`J_sing`, `J_dual`, `-J_degen`, `J_degen^dagger`,
`R_dual^+-R_dual^-`, or `-(R_I^+-R_I^-)`

in Yang's type-I formula, and then identify that term with the Ratios
direct, zero or swapped projection.  In particular, BHKM's two polar terms
cannot be merged into `C_p` or bounded away.

No `(YMWV)`, `(THCC)`, projected Li--Liu hypothesis, or Goldbach theorem is
claimed.

## 6. Verification

`verify_bhkm_local_completion_tensor.py` checks the polynomial identity,
the prime-power Hecke recurrence, all squarefree state counts, the
critical-line bounds and the exact endpoint fractions.
