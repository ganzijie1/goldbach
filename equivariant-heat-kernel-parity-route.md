# Equivariant heat-kernel route for the parity zero mode

## 1. The terminal statistic is an equivariant trace

Let `N>2`, `G=U_N`, and `d=phi(N)`. The argument applies in particular to
the even moduli required by Goldbach; `G` need not be cyclic. On `ell^2(G)`,
write `T_b` for multiplicative translation by `b` and put

`J=T_(-1)`.

Then `J` is a fixed-point-free involution. If `H` is the model-centered
two-residue covariance, its terminal parity statistic is

`Str_J(H)=Tr(JH)=sum_(a in G)H(a,-a)`.                `(EQT)`

This is the anti-diagonal quantity isolated in
`parity-cross-residue-klm-zero-mode.md`. In the character basis, `J` has
eigenvalue `chi(-1)`, so `(EQT)` is also the even-character energy minus the
odd-character energy.

## 2. Exact group twirling

Define the multiplicative translation average

`Tw(H)=1/d sum_(b in G)T_b H T_b^*`.                  `(TWL)`

Because `G` is abelian and `J` commutes with every `T_b`, cyclicity of trace
gives the exact identity

`Tr(J Tw(H))=Tr(JH)`.                                 `(ETI)`

The twirled operator is convolution: in generator coordinates
`G=Z/dZ`, there is a kernel `h` with

`Tw(H)(r,s)=h(s-r)`.

Consequently

`Tr(JH)=d h(d/2)`.                                    `(HKP)`

Thus no general residue matrix has to be reconstructed. The zero mode is one
off-identity value of the translation-averaged covariance kernel. The
published same-residue KLM statistic gives `h(0)` instead; positivity does not
relate `h(d/2)` to `h(0)` with a saving.

When `G` is cyclic there is an equivalent dual Sobolev formulation. Choose a
generator of `G` and enumerate the characters as `chi_k`, `0<=k<d`. If `lambda_k` is the
`chi_k` eigenvalue of `Tw(H)`, then

`Tr(JH)=sum_(k=0)^(d-1)(-1)^k lambda_k`.               `(NYQ)`

For the periodic forward difference
`Delta lambda_k=lambda_(k+1)-lambda_k`, iteration gives the exact identity

`sum_k(-1)^k lambda_k`

`=(-2)^(-r)sum_k(-1)^k Delta^r lambda_k`.              `(DSB)`

Hence

`|Tr(JH)|<=2^(-r)||Delta^r lambda||_1`.                `(DSI)`

This is the Nyquist-frequency version of off-diagonal kernel decay. It
suggests a second concrete input: a high-order variation/Sobolev estimate for
the model-centered zero energy as the character is twisted by one generator.
Ordinary large-sieve energy does not give `(DSI)` a saving, because a generic
sequence has `||Delta^r lambda||_1` of order `2^r||lambda||_1`.

## 3. What spectral geometry would prove

In the cyclic case choose a Cayley cycle on `G` and let

`L=2I-S-S^*`

be its graph Laplacian. If the centered covariance were a heat multiplier
`H=e^(-tL)`, then

`Tr(JH)=sum_(k=0)^(d-1)(-1)^k`

`* exp[-4t sin^2(pi k/d)] = d h_t(d/2)`.              `(EHT)`

The standard cycle heat-kernel bound gives, for times below the diffusive
scale,

`h_t(d/2) << t^(-1/2)exp(-c d^2/t)`.

For a general unit group, the same statement uses a symmetric Cayley graph
and the graph distance from the identity to `-1`; `(ETI)` and `(HKP)` remain
unchanged.

More generally, if the twirled kernel has propagation radius `R<d/2`, then
`h(d/2)=0` exactly. If it has an off-diagonal envelope

`|h(r)|<=A Phi(dist(0,r))`,

then `(HKP)` gives

`|Tr(JH)|<=d A Phi(d/2)`.                              `(ESL)`

After exact local-model subtraction, any envelope with
`d A Phi(d/2)=o(N S(N))` proves the compact zero-mode estimate `(PTZR)`.
A periodized completely bounded version would feed the full slow-S route.

## 4. Why this is not automatic from KLM or GRH

The twirl `(TWL)` is algebraic, not a smoothing operation. It makes `H`
translation invariant but does not make its convolution kernel local. A rank-
one constant kernel has the same pointwise diagonal as the identity after
normalization and has maximal value at `d/2`.

KLM large-height averaging does introduce an effective frequency
orthogonalization, which explains the proved large-height parity balance.
But its locality is in the logarithmic prime ratio and only after integration
over a window of length much larger than `N`; it does not imply a Cayley-graph
heat-kernel envelope for the fixed `t=0` covariance. Dirichlet GRH locates the
zero phases on the unit circle and likewise supplies no propagation estimate
in the residue group.

The OpenAI corpus has two superficially adjacent results, but neither supplies
this missing locality. Family 211 proves eigenvalue and heat-trace convergence
for random planar maps after an actual local random-walk geometry and its
scaling limit have been established; it does not turn an arbitrary arithmetic
covariance into a heat kernel. Family 231 proves factor-of-IID existence for
translation-invariant strongly Rayleigh/determinantal processes, but its scope
note supplies no finitary coding-radius bound, and the model-centered Goldbach
covariance is neither known to be determinantal nor a positive contraction.
Thus neither theorem implies `(ESL)`.

The new sufficient arithmetic theorem is therefore:

`the model-centered twirled residue covariance has`

`h_N(-1)=o(S(N))`                                     `(ESL0)`

with the exact normalization of `(PTZR)`, uniformly for every conductor.
This is equivalent to the scalar zero mode, but the heat-kernel formulation
suggests concrete proof mechanisms: a finite-propagation decomposition,
Combes--Thomas off-diagonal resolvent decay, or a Littlewood--Paley expansion
whose long-range blocks have summable trace amplitudes. Each mechanism would
need a genuinely arithmetic estimate; spectral geometry alone does not
create it.

## 5. Result

The parity zero mode is an equivariant heat-trace problem on the multiplicative
residue group. Exact twirling removes all non-convolutional matrix structure
without changing the target, and reduces the problem to one antipodal kernel
value. This is a cleaner spectral-geometric target than arbitrary covariance
tomography, but no audited theorem proves the needed off-diagonal locality.

`verify_equivariant_heat_parity.py` checks `(ETI)`, `(HKP)`, `(EHT)` and the
finite-propagation cancellation on cyclic unit groups.
