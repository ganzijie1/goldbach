# Arithmetic-Geometry Configuration-Space Model for PCE5

## 1. Updated source audit

This note rereads revision 24 of the Feishu document *Arithmetic Algebraic
Geometry Frontier Tool Catalogue*, token
`XIyxd9hcPoYqpBxPBfYcEELdnIg`, after the exact cumulant target `(PCE5)` and
reciprocal-cone normal form became available.

The updated catalogue does not itself contain an estimate proving `(PCE5)`.
It does, however, identify the correct way to keep the collision
cancellation inside one geometric object: derived categories, etale
cohomology and the six-functor formalism applied to a configuration-space
open immersion.

## 2. One object for the full ordered-distinct kernel

Let `B=G_m^2` have parameters `(t,s)`, let `X=B times G_m`, and let
`F` be the normalized Kloosterman correlation sheaf whose trace at
`(t,s,z)` is

`w_z(t,s)=U_q(t,z) conjugate(U_q(s,z))`.                `(AGC1)`

On the fivefold relative product `X_B^5`, remove all ten pairwise
diagonals:

`U=Conf_5(G_m/B)={z_i!=z_j for i!=j}`.                 `(AGC2)`

For the open immersion `j:U->X_B^5`, define

`G_5=j_!(F external_tensor ... external_tensor F)`.    `(AGC3)`

The Frobenius trace of `(AGC3)` is exactly

`1_(z_1,...,z_5 pairwise distinct) prod_i w_(z_i)(t,s)`. `(AGC4)`

Thus compactly supported pushforward along the five physical coordinates
produces the full ordered-distinct kernel `D_5(t,s)` as one trace object.
The boundary stratification of the diagonal arrangement is indexed by set
partitions.  Inclusion-exclusion in the derived Grothendieck group has
coefficient

`mu(pi)=prod_(C in pi)(-1)^(|C|-1)(|C|-1)!`,           `(AGC5)`

which is exactly the Newton/Mobius combination in
`punctured-fivefold-cumulant-kernel.md`.  Therefore `(AGC3)`, unlike seven
separate trace estimates, preserves the cancellation by construction.

## 3. Why six operations do not yet prove the norm bound

The target uses only `z_i in I`, where `|I|=q^(1/5+o(1))`.  The interval
indicator is not a bounded-complexity algebraic sheaf as `q` grows.  If

`Ihat(xi)=sum_(z in I)e_q(-xi z)`,

Fourier inversion gives the exact expansion

`D_(5,I)(t,s)=q^(-5)sum_(xi in F_q^5)prod_j Ihat(xi_j) T_(t,s)(xi)`, `(AGC6)`

where

`T_(t,s)(xi)=sum_(z in Conf_5(F_q))prod_j w_(z_j)(t,s)`
`                                      e_q(sum_j xi_j z_j)`.        `(AGC7)`

Each fixed `xi` is a bounded-complexity six-functor trace problem, and
Deligne weights can bound its nonconstant part.  But taking absolute values
over all `q^5` frequencies loses the same collective cancellation as
splitting the Newton channels.  The required estimate is a family theorem
that retains the `ell^2` geometry of the Dirichlet-kernel coefficients and
the operator norm in `(t,s)`.

This isolates the missing arithmetic-geometric input:

**Configuration-space short-support large sieve `(CSLS5)`.**  Prove the
`(PCE5)` operator bound for the family `(AGC7)` after summation with the
actual coefficients in `(AGC6)`, without termwise absolute values.

`(CSLS5)` is equivalent in strength to the local theorem already sought; it
is a geometric research specification, not a proof or a weaker corollary.

## 4. Updated catalogue classification

### Directly useful

- **Etale cohomology, six operations and derived fiber products:** construct
  `(AGC3)`, its adjoint Gram correspondence and the boundary triangle.
- **Galois representations and monodromy:** identify constant constituents
  and give fixed-frequency square-root bounds.
- **Geometric Satake/Tannakian categories:** construct canonical invariant
  projectors for the `SL_2` Kloosterman monodromy instead of overcounting all
  pairings.
- **Independence of ell and motives:** can make the decomposition uniform in
  the auxiliary coefficient prime; they do not supply the short-support
  norm.

### Useful for later global assembly

- Condensed/solid mathematics can organize conductor limits and completed
  coefficient spaces.
- Shtuka, Langlands and spectral action can organize automorphic
  realizations and parameter decompositions.
- Perfectoid, diamond, prismatic and p-adic Hodge tools are appropriate for
  varying p-adic level or integral comparison, not for the present
  `ell!=q` short prime-field estimate.

### No current quantitative interface

Taylor--Wiles patching, modularity lifting, Chabauty, Selmer varieties,
Arakelov heights, unlikely intersections, arithmetic dynamics and
anabelian geometry answer different questions.  They do not imply a
coefficient-sensitive finite-field operator saving.

## 5. Consequence for the proof route

The optimized catalogue improves the *packaging* of the connected kernel:

`partition Mobius sum = boundary expansion of j_! on Conf_5`. `(AGC8)`

It does not remove the analytic bottleneck.  The most precise combined
route is now:

`rank-four reciprocal-cone decoupling`
` + configuration-space family large sieve (CSLS5)`
` => (PCE5)=(PRF5)=(RHG14)`.                           `(AGC9)`

Neither input in `(AGC9)` is currently proved.  K26 and slow Hypothesis S
therefore remain unproved.

The cone's radial sum can also be evaluated exactly before applying this
configuration-space projector. Projective reciprocal coordinates satisfy
`sum_i y_i=0`, and the surface Fourier transform at `x` is `qN_x-n_5`,
where `N_x` counts the additional equation `sum_i x_i/y_i=0`. This realizes
the trace family as a generically three-dimensional projective-torus point-
count problem. See `projective-reciprocal-cone-incidence.md`.
