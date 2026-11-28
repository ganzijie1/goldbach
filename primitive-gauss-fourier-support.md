# Primitive Gauss--Fourier Support

## 1. Fourier transform of the primitive projector

Let `K_q^*` be `(PZA1)` and use the unnormalized additive transform

`Khat_q^*(h,v)=sum_(u mod q)K_q^*(u,v)e(-hu/q).`     `(PGF1)`

Interchanging the primitive-character and residue sums gives

`Khat_q^*(h,v)`
` =sum_(chi mod q primitive)bar(chi(v))`
`   *sum_(u mod q)chi(u)e(-hu/q).`                   `(PGF2)`

For a primitive character,

`sum_u chi(u)e(-hu/q)=tau(chi)bar(chi(-h))`          `(PGF3)`

when `(h,q)=1`, and it is zero when `(h,q)>1`.  Therefore

`Khat_q^*(h,v)=1_((h,q)=1)`
` *sum_chi^* tau(chi)bar(chi(-hv)).`                 `(PGF4)`

In particular

`Khat_q^*(h,v)=0` for `(h,q)>1`,                    `(PGF-S)`

including `h=0`.  The inverse transform uses only full-conductor unit
frequencies:

`K_q^*(u,v)=q^(-1)sum_(h in U_q)Khat_q^*(h,v)e(hu/q).` `(PGF5)`

The same statement holds in each parity sector and after a unit amplifier
twist `v -> vh_0`.

## 2. Exact energy scale

Since `K_q^*/phi(q)` is an orthogonal projector and
`K_q^*(v,v)=phi^*(q)` for unit `v`,

`sum_(u mod q)|K_q^*(u,v)|^2=phi(q)phi^*(q).`        `(PGF6)`

Parseval then gives

`sum_(h in U_q)|Khat_q^*(h,v)|^2`
` =q phi(q)phi^*(q).`                               `(PGF7)`

Thus primitive projection removes zero and reduced-conductor frequencies
exactly, but it does not make the surviving unit spectrum small.  Its
average squared coefficient is of natural size
`q phi(q)phi^*(q)/phi(q)`.

## 3. Consequence for the checkerboard architecture

There are two possible orders of operation.

1. Expanding all-character orthogonality first produces additive layers
   `r=(h,q)` and requires conductor descent.
2. Decomposing into primitive conductor layers first produces `(PGF4)`;
   every frequency in that layer is already a unit at the full primitive
   conductor.

The second order is exact and is better aligned with the Ratios hypothesis,
which is stated over primitive characters.  It removes the additive zero
mode and all nonunit frequency layers before Voronoi or
Bettin--Chandee/Pascadi estimates are applied.  Consequently the existing
unit/gcd-one nonzero-frequency estimates apply directly to each primitive
layer, subject to their length-polytope restrictions.

This does not remove:

1. omitted Euler factors and the induction from primitive conductor `q` to
   the original even modulus `N`;
2. the highly unbalanced checkerboard cone;
3. the centered amplified nonzero-frequency Ratios remainder;
4. the other logarithmic-Mobius Vaughan faces.

## 4. Tensor interpretation

The additive DFT is a unitary change of Euclidean coordinates after
normalization by `q^(-1/2)`.  Equation `(PGF-S)` says the primitive projector
lands in the unit-frequency coordinate subspace, orthogonal to the constant
and every reduced-conductor coordinate.  Tensor products preserve this
support exactly.  Hence OpenAI Hilbert placement and Strassen tensor powers
can carry the full-conductor restriction without loss, but `(PGF7)` proves
they cannot create a power saving on the surviving unit spectrum.

The spectral hypothesis remains open because its hard part is precisely
the arithmetic cancellation inside that surviving spectrum.

