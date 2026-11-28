# GRH Goldbach-Multiple Average Audit

## 1. The theorem actually available

Write

`psi_2(n)=sum_(u+v=n)Lambda(u)Lambda(v)`,

`G_Q(Y)=sum_(n<=Y,Q|n)psi_2(n)`,

`G(Y)=sum_(n<=Y)psi_2(n)`.                              `(1.1)`

Goldston--Suriajaya prove, under GRH for Dirichlet characters modulo `Q`,
the smoothed formula

`F_Q(Y)=1/phi(Q)F(Y)+O(Y log Y log Q)`,                 `(GS-s)`

where `F_Q(Y)=sum_(Q|n)psi_2(n)exp(-n/Y)`. Their
unsmoothing argument, completed with the explicit constant in the later
Ikeda--Suriajaya paper, gives uniformly for `2<=Q<=Y`

`G_Q(Y)=1/phi(Q)G(Y)+O(Y log^3Y)`.                     `(GS-u)`

These are signed first-moment statements over Goldbach targets. They are not
second moments and they do not contain endpoint split vectors.

Primary sources:

- D. A. Goldston and A. I. Suriajaya, *On a smoothed average of the number
  of Goldbach representations*, https://arxiv.org/abs/2306.04807.
- K. Ikeda and A. I. Suriajaya, *The average number of Goldbach
  representations over multiples of q*, https://arxiv.org/abs/2405.04315.

## 2. The centering is not the Li--Liu centering

Let `M_Q(Y)` denote the cumulative fixed-total part of the exact Li--Liu
continuous model. Up to the stated endpoint convention it is the sum of the
singular-series densities `S(kQ)` over the lines `u+v=kQ`. The anchored
Hankel residual is

`A_Q(Y)=G_Q(Y)-M_Q(Y)`.                                 `(2.1)`

Insert `(GS-u)`:

`A_Q(Y)=[G_Q(Y)-G(Y)/phi(Q)]`

`       +[G(Y)/phi(Q)-M_Q(Y)]`.                        `(GA1)`

The theorem controls only the first bracket. The second bracket is a common
all-target mode, not part of its error term.

Under RH, the Fujii--Languasco--Zaccagnini formula is

`G(Y)=Y^2/2+H(Y)+O(Y log^3Y)`,

`H(Y)=-2sum_rho Y^(rho+1)/[rho(rho+1)]`.               `(2.2)`

Therefore comparison with the deterministic singular-series model requires
an additional theorem for

`H(Y)/phi(Q)+[Y^2/(2phi(Q))-M_Q(Y)]`.                  `(GA2)`

Neither `(GS-s)` nor `(GS-u)` bounds `(GA2)`. In particular, it is invalid to
replace `G(Y)/phi(Q)` by the `D_N+K_N` coefficient model inside their error
term.

The singular-series average has its own zeta-dependent explicit formula,
but at different exponents and with reciprocal-zeta coefficients. This does
not provide the uniform growing-modulus identity needed to cancel `(GA2)`.
See Goldston--Suriajaya, *A singular series average and the zeros of the
Riemann zeta-function*, https://arxiv.org/abs/2007.16099.

## 3. Scale budget

On GRH the safe envelope for the common Fujii wave is

`H(Y)<<Y^(3/2)(log Y)^B`.                              `(3.1)`

This is an upper-budget statement, not a lower bound and not a claim that no
special cancellation with `M_Q` can occur. It records what the cited theorem
leaves uncontrolled.

For a factor-two Hardy block `Y=Q^j`, the source normalization contributes
`Y^(-1)` and the restricted feature product contributes `asymp e^(-2j)`.
The unclosed common-mode budget is therefore

`e^(-2j)Y^(-1) * Y^(3/2)/phi(Q)`

`asymp e^(-2j)Q^(j/2-1)(log Y)^B`                     `(GA3)`

up to the usual `Q/phi(Q)` factor. It is already constant in the power of
`Q` at `j=2` and grows for every fixed `j>2`.

By contrast, the actual `(GS-u)` error contributes only

`e^(-2j)Y^(-1)*Y log^3Y=e^(-2j)log^3Y`.               `(GA4)`

Thus the attractive high-`j` decay in `(GA4)` cannot be used until `(GA2)`
has been matched. The common zero wave, not the theorem's stated remainder,
is the dominant unresolved term in the attempted application.

## 4. What the theorem does give

The theorem proves equidistribution of the signed cumulative Goldbach count
among the target class `0 mod Q`, relative to the all-target count. Taking a
difference at `Y` and `2Y` gives the same conclusion on a factor-two target
block, with error `O(Y log^3Y)`.

It can therefore close a relaxed scalar anchor whose model is defined to be
the all-target average `G(Y)/phi(Q)`. That is not the original Li--Liu
operator. Adding this common mode to the model changes `T_N`; one would still
have to prove that the added operator is `o(S(N))`.

The result also supplies no estimate for:

1. the energy `sum_q|E_Y(qQ)|^2` in `(OPT-L2)`;
2. split-prefix vectors inside each target line;
3. the Toeplitz difference sheet jointly centered with the Hankel sheet;
4. the individual critical target `q=1`.

The alternating example in
`fixed-progression-error-energy-interface.md` shows abstractly why a bounded
first moment cannot control the second moment.

## 5. Verdict

The GRH multiple-average theorem is a genuine fixed-modulus input, but it
does not eliminate the anchored masses needed by `(HLSA)` and does not prove
`(OPT-L2)`. It exposes a more precise possible subproblem:

`(CMA)`: match the all-target Fujii zero wave and the cumulative
`D_N+K_N` singular-series model, uniformly for the growing modulus and every
finite-window block, with feature-weighted error `o(S(N))`.

Even `(CMA)` would address only the scalar block mass. The low Cauchy band and
the vector fixed-progression energy remain separate phase-sensitive and
fourth-order obligations.

## 6. Verification

`verify_grh_goldbach_multiple_average_audit.py` checks the algebraic
decomposition `(GA1)`, dyadic differencing, the normalization exponents in
`(GA3)--(GA4)`, and finite first-moment/second-moment counterexamples. It does
not numerically test GRH or a Goldbach asymptotic.
