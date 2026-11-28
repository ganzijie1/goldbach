# Primitive Projector Annihilates the Additive Zero Mode

## 1. Exact primitive kernel

For `q>1`, define on residue classes

`K_q^*(u,v)=sum_(chi mod q primitive)chi(u)bar(chi(v)).` `(PZA1)`

Every character is extended by zero off the units.  Primitive
inclusion--exclusion gives the exact formula

`K_q^*(u,v)=1_((uv,q)=1)`
` *sum_(d|q, u congruent v mod d)mu(q/d)phi(d).`       `(PZA2)`

The outer unit condition is essential: characters induced from `d` to `q`
also vanish on integers sharing a prime with `q`.

For fixed unit `v`, the number of unit residues `u mod q` satisfying
`u congruent v mod d` is `phi(q)/phi(d)`.  Hence

`sum_(u mod q)K_q^*(u,v)`
` =phi(q)sum_(d|q)mu(q/d)=0`                         `(PZA3)`

for every `q>1`.  The identity is also immediate by interchanging sums in
`(PZA1)`: every primitive character modulo `q>1` is nonprincipal.

Thus the additive Fourier coefficient at frequency zero vanishes exactly:

`Khat_q^*(0,v)=0.`                                  `(PZA-Z)`

## 2. Parity and amplifier stability

The parity-weighted kernel is

`sum_chi^* chi(-1)chi(u)bar(chi(v))=K_q^*(-u,v).`   `(PZA4)`

Consequently the even and odd projectors

`K_(q,+)=[K_q^*(u,v)+K_q^*(-u,v)]/2`,
`K_(q,-)=[K_q^*(u,v)-K_q^*(-u,v)]/2`                `(PZA5)`

both have zero row sum.  A fixed amplifier label replaces `v` by `vh`, so

`sum_u K_(q,+/-)(u,vh)=0`                           `(PZA6)`

whenever `(h,q)=1`; if `(h,q)>1`, the entire character term is zero.
Therefore the primitive, parity-resolved and linearly amplified character
averages have no additive zero-frequency channel.

## 3. Euclidean and tensor interpretation

On `ell^2(U_q)`, normalize the character vectors by `phi(q)^(-1/2)`.  Then

`Pi_q^*=K_q^*/phi(q)`                               `(PZA7)`

is the orthogonal projector onto the span of primitive characters.  The
constant vector is in `ker(Pi_q^*)`.  The parity projectors are orthogonal
subprojectors, and multiplication of the column variable by a unit `h` is
a unitary permutation.  Hence amplifier twisting preserves both the
Euclidean norm and the missing constant direction.

For coprime conductors, tensor products satisfy

`(Pi_q^* tensor Pi_r^*)(1 tensor 1)=0`.              `(PZA8)`

This is the precise OpenAI/Strassen-compatible content of the zero-mode
closure: Hilbert placement and tensor powers preserve the exact centered
projector.  They do not estimate any nonzero Fourier coefficient.

## 4. Relation to the Poisson assembly

If primitive inclusion--exclusion is retained before additive Poisson
summation, `(PZA-Z)` removes the zero frequency separately in each AFE half,
parity sector and amplifier label.  No swapped Ratios main term is added in
that channel, so the double-counting problem in `(TPA4)` disappears.

This does not automatically prove cancellation of the zero terms obtained
by first splitting into fixed integer determinants and then applying
Pascadi's theorem to every determinant separately.  Those zero terms use a
different decomposition.  To import the fixed-determinant bound one must
either:

1. keep the primitive projector through the determinant/Poisson transform
   and show that its aggregate zero term is `(PZA-Z)`; or
2. work entirely in the additive-conductor formulation, where the zero mode
   is absent from the start.

The second route is already compatible with the nonzero-frequency
conductor descent and double-Voronoi modules.  Remaining difficulties are
the nonunit/imprimitive layers of the original even family and power-saving
control of the surviving nonzero modes.  The Li--Liu slow spectral
hypothesis is not proved.

