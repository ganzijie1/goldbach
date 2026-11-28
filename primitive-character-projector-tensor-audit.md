# Primitive-Character Projector Tensor Audit

## 1. Finite tensor behind a truncated ratio

Fix a modulus `q`. After truncating the Dirichlet series with a smooth
weight, collect the numerator/reciprocal-denominator coefficients by their
unit residue classes:

`x_q(a)=sum_(n equiv a mod q)c_n`, `y_q(b)=sum_(m equiv b mod q)d_m`.

For a primitive character put

`A_chi=sum_(a in U_q)x_q(a)chi(a)`,
`B_(bar chi)=sum_(b in U_q)y_q(b)bar chi(b)`.          `(PC1)`

Then the primitive-character part of a `2/2` ratio is the finite bilinear
form

`sum_(chi mod q)^* A_chi B_(bar chi)
 =sum_(a,b in U_q)x_q(a)K_q(a,b)y_q(b)`,              `(PC2)`

where

`K_q(a,b)=sum_(chi mod q)^*chi(a)bar chi(b)`.         `(PC3)`

Primitive-character Mobius inversion gives the exact residue formula

`K_q(a,b)=sum_(d|q, d|(a-b))phi(d)mu(q/d)`.           `(PC4)`

Thus the finite tensor in the Ratios problem is completely explicit before
any analytic estimate is made.

## 2. It is a flat orthogonal projector

Regard every character as a vector in `l2(U_q)`. Distinct characters are
orthogonal with squared norm `phi(q)`. Therefore

`K_q^2=phi(q)K_q`, `K_q^*=K_q`,                      `(PC5)`

and

`P_q^*=K_q/phi(q)`                                   `(PC6)`

is the orthogonal projector onto the primitive-character subspace. Its rank
is

`phi^*(q)=sum_(d|q)mu(q/d)phi(d)`.                    `(PC7)`

Every nonzero singular value of `K_q` is exactly `phi(q)`. Hence

`rank(K_q)=phi^*(q)`,

`F_p(K_q)=phi^*(q)phi(q)^p`                           `(PC8)`

for every order-two contractive spectral point `F_p=sum sigma_j^p`.
Ordinary Strassen restriction keeps only the first line of `(PC8)`.

## 3. Parity changes no positive spectral price

Let `J_q f(a)=f(-a)`. The parity-twisted kernel is

`K_q^-(a,b)=sum_chi^*chi(-1)chi(a)bar chi(b)
            =K_q(-a,b)=(J_qK_q)(a,b)`.               `(PC9)`

The reflection `J_q` is unitary and commutes with `P_q^*`. Consequently

`K_q^-` and `K_q` have identical singular values, Schatten prices,
projective/injective matrix prices and ordinary Strassen rank. Tensor powers
remain flat projectors:

`(P_q^*)^(tensor r)` has rank `phi^*(q)^r`.            `(PC10)`

No tensor regularization of this order-two kernel distinguishes the ordinary
ratio from the parity supertrace.

## 4. The missing datum is an angle, not a tensor price

Put `xtilde_q=bar(x_q)`, so the bilinear expression in `(PC2)` is the Hilbert
matrix coefficient `<P_q^*xtilde_q,P_q^*y_q>` (and the parity-twisted one has
`J_q` on either commuting side). For vectors of equal norm, the matrix
coefficient of `J_qP_q^*` can range
from zero to the full Cauchy--Schwarz bound while every spectral datum of the
kernel stays fixed. Explicitly, take a unit vector `u` in the primitive-even
range. Then

`<u,J_qP_q^*u>=1`;                                   `(PC11)`

take orthogonal unit vectors `u,v` in that range and

`<u,J_qP_q^*v>=0`.                                   `(PC12)`

The same phenomenon holds between even and odd blocks with sign `+1` or
`-1`. Euclidean placement can record an angle once the vectors are supplied,
but the projector spectrum cannot force that angle to be small.

For the differentiated, model-centered ratio, the exact missing estimate can
therefore be stated as an arithmetic angular law

`|<P_q^* xtilde_q, J_q P_q^* y_q>-Main_q(x_q,y_q)|
 <=q^(-omega)||P_q^*xtilde_q||||P_q^*y_q||`           `(PCA-R)`

on the required logarithmic-height contours, uniformly for every primitive
conductor layer dividing the target. Large-sieve/Schatten estimates control
the two norms; they do not supply the factor `q^(-omega)`.

## 5. Consequence for the OpenAI/Strassen program

The OpenAI Euclidean theory remains useful after `(PCA-R)`: it can route the
conductor layers, numerator placements and finitely many fixed cosine tests
with controlled entropy. Strassen multiplication also propagates a proved
power saving through tensor products. Neither operation creates the angular
saving in `(PCA-R)`.

Promoting `(PC2)` to a copied-label higher-order tensor does not help. The
primitive characters become orthogonal copy labels, so every connected
replica invariant reduces to a sum of coefficient moduli. Coherent phase
returns only after contracting with the distinguished arithmetic boundary
vectors `x_q,y_q`, exactly where `(PCA-R)` is required.

This identifies the precise division of labor:

`arithmetic angular saving (PCA-R)`

`-> Euclidean routing across conductor/profile labels`

`-> parity-inverted Ratios error`

`-> fixed-cosine law and projected slow S`.

## 6. Verification

`verify_primitive_character_projector_tensor.py` checks `(PC4)--(PC10)` for
all moduli through 96, including noncyclic unit groups, and constructs the
full/zero matrix-coefficient stress examples `(PC11)--(PC12)` whenever the
relevant primitive parity space has dimension at least two.
