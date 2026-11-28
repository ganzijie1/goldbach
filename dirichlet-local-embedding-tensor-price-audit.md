# Dirichlet local embedding and the tensor-price localization barrier

## 1. The new local embedding theorem

The 2026 preprint *The Local Embedding Problem for Hardy Spaces of Dirichlet
Series* (arXiv:2609.11560) proves that, for every `2<p<infinity`,

`sup_theta int_theta^(theta+1)|P(1/2+it)|^pdt`

`<=C_p||P||_(mathscr H^p)^p`                          `(LEP)`

for every Dirichlet polynomial, with `C_p` independent of its number of
prime variables. Together with the classical endpoint, the finite-exponent
range is `p>=2`.

This is exactly the type of dimension-free fixed-window theorem absent from
the earlier literature audit. It therefore has to be tested against the
actual KLM coefficients, rather than dismissed because it is a generic
Hardy-space result.

Primary source: `https://arxiv.org/abs/2609.11560`.

## 2. The corrected KLM head as a critical-line polynomial

Put

`g_m(n)=cos(2pi mn/N)-1`.

Up to a unit phase and sign, the head of `(CER1)` is

`P_(N,m)(1/2+it)`,

where

`P_(N,m)(s)=sum_(n<=N,(n,N)=1)a_n n^(-s)`,

`a_n=sqrt(phi(N))/N * n Lambda(n)g_m(n)`.             `(DLE1)`

The Bohr correspondence gives the exact Hilbert norm

`||P_(N,m)||_(mathscr H^2)^2`

`=phi(N)/N^2 sum_(n<=N,(n,N)=1)n^2Lambda(n)^2g_m(n)^2`. `(DLE2)`

By the weighted prime number theorem,

`||P_(N,m)||_(mathscr H^2)^2`

`~A_m phi(N)Nlog N`,                                  `(DLE3)`

uniformly for fixed or polylogarithmic `m`, where

`A_m=int_0^1u^2[cos(2pi m u)-1]^2du`

`=1/2-15/(16pi^2m^2)>0`.                              `(DLE4)`

The corresponding KLM long-height head diagonal is

`phi(N)/N^2 sum_(n<=N)nLambda(n)^2g_m(n)^2`

`~B_m phi(N)log N`,                                   `(DLE5)`

with

`B_m=int_0^1u[cos(2pi m u)-1]^2du=3/4`.              `(DLE6)`

Thus the Hardy norm that controls a unit window is larger than the
long-height KLM density by

`(A_m/B_m+o(1))N`.                                    `(DLE7)`

For `m>=1`, `A_m/B_m` lies between about `0.540` and `2/3`. The loss is a
genuine factor `N`, not a logarithmic imperfection in Montgomery--Vaughan.

## 3. Higher exponents cannot repair the scale

The Bohr torus has probability measure, so for every `p>2`,

`||P||_(mathscr H^p)>=||P||_(mathscr H^2)`.           `(DLE8)`

Applying `(LEP)` and then Holder to a unit interval gives

`int_I|P(1/2+it)|^2dt`

`<=C_p^(2/p)||P||_(mathscr H^p)^2`.                  `(DLE9)`

Its right side is never smaller than the `H^2` scale `(DLE3)`. Therefore the
new theorem supplies a dimension-free localization but not the factor-`N`
cancellation needed to descend `(CEKLM)` to `(FWKLM)`.

The failure is coefficient-specific. Local embedding can still become useful
after an arithmetic decomposition proves a centered Bohr--Hardy norm smaller
than `(DLE3)`. It does not prove such a norm estimate itself.

## 4. Translation into the contractive tensor spectrum

For order-two tensors, every scale-sensitive contractive spectral point is a
Schatten power `F_p`. The Bohr `H^(2k)` moment of a Dirichlet polynomial is
also a positive `2k`-copy contraction, indexed by multiplicative product
equalities. Hence `(DLE8)` is the scalar shadow of the same positivity that
drives the contractive spectrum.

At `p=2`, the localization map costs asymptotically

`sqrt((A_m/B_m)N)` in norm.                            `(DLE10)`

The Crofton--Schatten log price per copy therefore contains

`1/2 log N+O_m(1)`.                                   `(DLE11)`

Tensor powers do not reduce it. If `L_N` denotes the localization map, then

`||L_N^(tensor r)||^(1/r)=||L_N||`,

and Schatten multiplicativity gives the same identity for every finite
`p`. Strassen regularization is thus orthogonal to the required cancellation:
it repeats the localization price rather than averaging it away.

## 5. Exact remaining positive route

The local embedding theorem identifies a sharper sufficient condition. If a
model-centered Dirichlet polynomial `Q_(N,m)` can be constructed such that

`||Q_(N,m)||_(mathscr H^p)^2=o(phi(N)log N)`           `(DLE12)`

for one fixed `p>=2`, uniformly for the required modes and with the terminal
anti-diagonal retained, then `(LEP)` yields the desired fixed-window saving.

But `(DLE12)` is a positive multiplicative `p`-moment cancellation theorem.
For the raw KLM polynomial it fails by `(DLE3)`. The model must therefore be
subtracted before the Bohr lift, at coefficient or connected-diagram level.
This agrees with the centered tensor conclusion of
`projective-injective-multicopy-audit.md` and makes the next arithmetic input
explicit.

## 6. Verdict

The 2026 local embedding theorem closes the functional-analytic part of unit
height localization. It does not close the arithmetic part: the actual KLM
coefficients pay an unavoidable `N` factor in global Bohr energy. OpenAI
Euclidean placement and Strassen tensor powers preserve that price.

The viable synthesis is now:

`centered Bohr high-moment saving -> local embedding -> FWKLM -> LC4`,

not

`CEKLM long mean -> local embedding -> LC4`.

`verify_dirichlet_local_embedding_price.py` checks `(DLE4)`, `(DLE6)`, the
finite von Mangoldt scaling in `(DLE7)`, `L^p` monotonicity and tensor-power
invariance of the localization price.
