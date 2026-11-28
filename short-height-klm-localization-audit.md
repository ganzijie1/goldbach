# Short-height KLM localization audit

## 1. The exact window-length barrier

Let `A_(N,m)(t)` be the corrected centered even leading prime polynomial with
coefficient `g_m(n)=cos(2pi mn/N)-1` at `x=N`. The shifted
Montgomery--Vaughan theorem is uniform in the
window center `U` and gives

`int_(U-H)^(U+H)|A_(N,m)(t)|^2dt`

`=2H phi(N)(D_m+o(1))log N`

`+O(phi(N)Nlog N)`.                                  `(SHMV)`

The error does not shrink with `H`. Thus the relative error supplied by this
method is `O(N/H)`: it proves an asymptotic for `H/N->infinity`, is critical
at `H asymp N`, and says nothing at the fixed Mellin-window scale `H=O(1)`
needed by the compact Goldbach weights.

This is not a technical defect of centering the interval at zero. Multiplying
each Dirichlet coefficient by `n^(-iU)` proves the same estimate around every
`U`. Translation uniformity at long scale does not imply short-scale
regularity.

## 2. Why long means cannot recover the coherent point

For the exponential polynomial

`D_M(t)=sum_(j=1)^M exp(ijt/M)`,

one has `|D_M(0)|^2=M^2`, while long-window orthogonality gives

`(2H)^(-1)int_(-H)^H|D_M(t)|^2dt=M+O(M^2/H)`.

Taking `H>>M` makes the long mean asymptotic and still leaves a factor `M`
between the coherent point and the mean density. The KLM prime polynomial has
frequency spacing `asymp1/N` near its center, so `(SHMV)` has exactly this
geometry. Neither analyticity nor band limitation removes the factor without
a local `L2`, Carleson, or maximal-function estimate.

The fixed-window theorem actually needed is a model-centered version of

`int kappa(t) P_N(t)dt=o(N S(N))`,                   `(FWKLM)`

for every fixed smooth Mellin kernel `kappa` required by `(PTZR)`, uniformly
in every even `N`. Equivalently, one may prove a vanishing Carleson-box law
for the parity-differenced zero covariance down to boxes of height `O(1)`.
The prime nonprincipal asymptotic `(ERTKLM)`, the corrected even-composite
asymptotic `(CEKLM)`, and the auxiliary odd/sine asymptotics concern boxes of
height `H>=N log^(3+eta)N`; none implies `(FWKLM)`. The composite theorem uses
the explicit sparse-prime-power estimate for `R_4`, not the false printed
claim that this term vanishes.

## 3. Audit of nearby short-interval results

### Guth--Maynard large values

Guth--Maynard, *New large value estimates for Dirichlet polynomials*
(arXiv:2405.20552, revised 2026), bound the number of separated heights where
an arbitrary-coefficient polynomial is large. Their Theorem 1.1 improves the
critical `N^(3/4)` large-value regime and yields prime short-interval results.
It does not bound a distinguished deterministic height: `t=0` may be one of
the exceptional large values. It also does not retain the even--odd model
difference or the fixed-conductor reflection trace.

### Choi--Kumchev mean values

Choi--Kumchev, *Mean values of Dirichlet polynomials and applications to
linear equations with prime variables* (arXiv:math/0412227), prove strong
mean values after summing character families and integrating in height. Their
GRH comparison still has a length-`N` term, and their theorem averages moduli
and characters rather than isolating the fixed parity anti-diagonal. It does
not improve the `H asymp N` floor in `(SHMV)` for the selected target.

### Long logarithmic-derivative polynomials

Baluyot--Conrey--Irfan--Snaith, *Almost primes in short intervals and averages
of long Dirichlet polynomial approximations to `(zeta'/zeta)^k`*
(arXiv:2611.05000), connect long-polynomial mean squares to short-interval
variances. Their integer asymptotics use RH plus shifted-moment conjectures;
the arithmetic object is the multiplicative convolution `Lambda^{*k}` and an
averaged variance. The work supports the second-chaos architecture but does
not supply the unconditional/GRH-only, fixed-even-conductor, additive
reflection law `(FWKLM)`.

### Short zero windows

Banks--Loftus, *Unshared zeros of Dirichlet L-functions*
(arXiv:2607.22930), reach windows
`Delta>=T exp(-C sqrt(log T))` for a linear twisted discrete moment. The
conductor is fixed before the height limit and the statistic is not the
quadratic parity-differenced covariance. These windows remain macroscopic in
the height parameter and do not give the fixed box in `(FWKLM)`.

### Dirichlet-series local embedding

The 2026 solution of the local embedding problem for Hardy spaces of
Dirichlet series (arXiv:2609.11560) is genuinely closer: for every `p>=2` it
controls a unit critical-line interval by the global Bohr `mathscr H^p` norm,
uniformly in the active prime variables. It closes the generic
functional-analytic trace problem.

For the actual centered-even KLM head, however, the `mathscr H^2` norm is

`phi(N)/N^2 sum_(n<=N)n^2Lambda(n)^2g_m(n)^2`

`~A_m phi(N)Nlog N`,

whereas the KLM diagonal is only `~(3/4)phi(N)log N`. Thus local embedding
pays a factor asymptotic to `(4A_m/3)N`. Since `mathscr H^p` norms increase
for `p>2`, higher exponents do not improve the scale. The exact calculation
and its tensor-price interpretation are in
`dirichlet-local-embedding-tensor-price-audit.md`.

## 4. Consequence

The corrected composite large-height theorem is now established, but it is
not missing merely a better mean-value constant. It still needs a
qualitatively stronger localization input:
one of

1. a fixed-window parity-differenced zero-resolvent asymptotic;
2. a vanishing Carleson measure for the exactly centered covariance;
3. a prime-supported maximal theorem that excludes a coherent spike at the
   prescribed height;
4. an arithmetic off-diagonal/heat-kernel law such as `(ESL0)` strong enough
   to imply the fixed-window bound.

A fifth equivalent route is a coefficientwise model-centered Dirichlet
polynomial whose global Bohr `mathscr H^p` norm already saves the factor `N`;
the local embedding theorem would then transfer that arithmetic saving to the
unit window.

All four formulations must retain the complex square phase and exact local
model. Existing large-value, long-mean and averaged short-interval results do
not do so. This leaves `(FWKLM)` as the precise height-localization interface
between the corrected even KLM statistic and `(LC4)`.
