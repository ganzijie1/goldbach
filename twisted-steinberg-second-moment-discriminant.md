# Twisted Steinberg Second-Moment Discriminant

## 1. Steinberg character formula

Let

`U_delta=sum_(r!=0,-1)delta(r)St(G_r)`

be the Steinberg operator formerly used in `(TPSR-R)`, and put `d=q-2`.
The exact moment identities below remain valid although that sharp
endpoint is now known to be false.  For a nonidentity
projective matrix `g`,

`chi_St(g)=#Fix_(P^1(k))(g)-1=eta(Disc(g))`,           `(TSSM1)`

where `eta` is the quadratic character, extended by zero, and

`Disc(g)=tr(g)^2-4det(g)`.

Expanding the Hilbert--Schmidt norm therefore gives

`Tr(U_delta U_delta^*)`

` =q d+sum_(r!=u)delta(r/u)eta(Disc(G_rG_u^(-1)))`.    `(TSSM2)`

The diagonal contributes `chi_St(1)=q` for each of the `d` labels.

## 2. Exact discriminant factorization

Scalar denominators do not affect a quadratic character, so compute with
`G_r adj(G_u)`.  Its discriminant is

`(r-u)^2(r^2+ru+u^2)Q(r,u)`,                          `(TSSM3)`

where

`Q=r^4u^2+r^3u^3+4r^3u^2+2r^3u+r^2u^4+4r^2u^3`

`  +6r^2u^2+4r^2u+r^2+2ru^3+4ru^2+ru+u^2`.          `(TSSM4)`

For `r!=u`, the square factor disappears inside `eta`.  Thus the entire
second-moment correction is the explicit two-variable Kummer sum

`S_delta=sum_(r!=u)delta(r/u)`

`             *eta((r^2+ru+u^2)Q(r,u))`.             `(TSSM5)`

This removes all matrix-representation ambiguity from the first connected
word moment.

## 3. Tensor-spectral meaning

`Tr(U_delta U_delta^*)` is the order-two contractive Strassen point
`F_2(U_delta)`.  A square-root cancellation estimate

`S_delta=O(q)`                                         `(TSSM-R)`

would give the natural average singular-value scale

`F_2(U_delta)=q^2+O(q)`.

This controls the average singular-value scale but not the top norm: even
exact control of `F_2` allows one exceptional singular value of order `q`.
Growing Schatten moments remain relevant for a corrected square-root-scale
estimate, not for the refuted exact endpoint.  OpenAI Euclidean placement
can organize the word diagrams, while the cancellation in `(TSSM5)` and
its higher-word analogues remains the arithmetic input.

No estimate `(TSSM-R)` is claimed here.  Pointwise one-variable Weil
bounds followed by absolute summation give only `O(q^(3/2))`; obtaining
`O(q)` requires genuine two-variable cohomological cancellation or an
exact convolution identity.

## 4. Verification

`verify_twisted_steinberg_second_moment_discriminant.py` checks the symbolic
factorization `(TSSM3)--(TSSM4)`, the projective fixed-point character
formula, and the equality of the direct Hilbert--Schmidt norm with
`(TSSM2)--(TSSM5)` over sampled prime fields and character twists.
