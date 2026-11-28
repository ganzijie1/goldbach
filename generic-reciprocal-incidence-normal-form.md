# Generic Reciprocal-Incidence Normal Form

## 1. Exact change of variables

After removing `nu=0`, the canceled `z=1` branch, and the exceptional
solutions `z^2=-1`, the remaining one-coordinate block is

`G_nu=q^(-1)sum_(z!=0,1; z^2!=-1)`
` |p_((z-1)/nu)><p_((z^(-1)-1)/nu)^T|`.              `(GRI1)`

Put

`alpha=(z-1)/nu`, `beta=(z^(-1)-1)/nu`.              `(GRI2)`

Then `alpha beta (alpha+beta)!=0`, and the inverse map is

`nu=-(alpha+beta)/(alpha beta)`
`   =-(alpha^(-1)+beta^(-1))`,
`z=-alpha/beta`.                                      `(GRI3)`

Thus `(nu,z)` with `nu z(z-1)!=0` is in bijection with
`(alpha,beta)` satisfying `alpha beta(alpha+beta)!=0`.  Moreover

`z^2=-1 <=> alpha^2+beta^2=0`.                        `(GRI4)`

This turns the conic canonical relation into a reciprocal-sum incidence
relation with no square roots.

## 2. Six-frequency incidence operator

Let `Omega=(F_q^*)^3` and write

`s(alpha)=alpha_1^(-1)+alpha_2^(-1)+alpha_3^(-1)`.    `(GRI5)`

Define the generic incidence matrix on `ell^2(Omega)` by

`H_lambda^gen(alpha,beta)`
` =1_(s(alpha)+s(beta)=-lambda)`
`  prod_(i=1)^3 1_(alpha_i+beta_i!=0)`
`                 1_(alpha_i^2+beta_i^2!=0)`.        `(GRI6)`

The first deletion in each coordinate is exactly `nu_i!=0`; the second
deletes the exceptional conic divisor.

Let the normalized short Fourier restriction be

`Phi_I(h,alpha)=q^(-1/2)e_q(alpha h)`,
`h in I`, `alpha in F_q^*`.                            `(GRI7)`

Substituting `(GRI2)--(GRI3)` into the shared condition
`nu_1+nu_2+nu_3=lambda` gives the exact operator identity

`C_lambda(G,G,G)`
` =q^(-2) Phi_I^(tensor 3) H_lambda^gen`
`                    (Phi_I^T)^(tensor 3)`.           `(GRI8)`

Indeed the right side has coefficient `q^(-2)q^(-3)=q^(-5)` for each
six-frequency incidence, matching the three `q^(-1)` rank-one blocks and
the external `q^(-2)` phase convolution.

Consequently `(GCB4)` is exactly the reciprocal Fourier-incidence theorem

`||q^(-2)Phi_I^(tensor 3)H_lambda^gen`
`             (Phi_I^T)^(tensor 3)||_(S_4)^4`
` <<q^(-8+epsilon)`.                                  `(RFI4)`

There is no remaining normalization ambiguity between the conic and
incidence formulations.

## 3. Spectrum before interval compression

The undeleted matrix

`H_lambda(alpha,beta)=1_(s(alpha)+s(beta)=-lambda)`   `(GRI9)`

has a completely explicit spectrum.  Let

`N_u=|{alpha in Omega:s(alpha)=u}|`.                  `(GRI10)`

Additive orthogonality gives

`N_0=(q-1)(q-2)`,
`N_u=q^2-3q+3` for `u!=0`.                            `(GRI11)`

The matrix maps the constant vector on the `u`-fiber to the constant vector
on the `-lambda-u` fiber.  Its only nonzero singular values are therefore

`sqrt(N_u N_(-lambda-u))`, `u in F_q`.                `(GRI12)`

For `lambda!=0`,

`rank H_lambda=q`,
`||H_lambda||_op=q^2-3q+3`.                           `(GRI13)`

Thus the uncompressed normalized incidence operator `q^(-2)H_lambda` has
norm `1+O(q^(-1))`.  This is the reciprocal-frequency version of the unit
singular space in `affine-reflection-fiber-rigidity.md`.  Complete-field
incidence, ordinary tensor rank, and scale-free Strassen spectral points
cannot supply the missing `q^(-2)` compressed norm.

## 4. Where the short interval actually enters

The interval does not restrict `alpha` or `beta` to an interval.  It enters
through the dense Fourier Gram kernel

`K_I(alpha,alpha')`
` =(Phi_I^*Phi_I)(alpha,alpha')`
` =q^(-1)sum_(h in I)e_q((alpha'-alpha)h).             `(GRI14)`

For a proper nonempty interval in a prime field, `(GRI14)` is nonzero for
every `alpha!=alpha'`.  Expanding the fourth Schatten norm in `(RFI4)`
therefore produces a weighted four-cycle of reciprocal-sum fibers with
twelve dense Dirichlet kernels.  It is not the unweighted number of
solutions with `alpha_i,beta_i in I`.

This distinction prevents a false transfer from reciprocal-set energy to
the required operator theorem.

## 5. Reciprocal-energy literature audit

Bourgain--Garaev's
[Sumsets of reciprocals in prime fields and multilinear Kloosterman sums](https://arxiv.org/abs/1211.4184)
proves that, for an interval `J` and fixed `k`, the number `J_(2k)` of
solutions to equality of two `k`-term reciprocal sums obeys

`J_(2k)(J)`
` <<(|J|^(2k^2/(k+1))+|J|^(2k)/q)|J|^o(1)`.          `(GRI15)`

At `k=3` the first exponent is `9/2`.  This is a strong theorem for
variables supported on `J`.  In `(RFI4)`, however, all six reciprocal
variables range over `F_q^*`; the short interval occurs in the Fourier
weights `(GRI14)`.  Applying `(GRI15)` would require a new weighted
transference theorem that moves a sharp Fourier projection through the
nonlinear inversion map.  The cited paper does not state such a result.

Rudnev--Wheeler's
[Incidence bounds with Mobius hyperbolae in positive characteristic](https://arxiv.org/abs/2104.10534)
controls positive incidences between Cartesian point sets and families of
Mobius hyperbolae.  It likewise does not estimate the signed twelve-kernel
cycle in `(RFI4)`.  Moreover the full correlated transformations here
preserve the reciprocal-sum fibers and lie in the proper generalized
dihedral subgroup already identified in the affine-reflection audit, so an
ambient `SL_2` expansion hypothesis is unavailable.

These results remain relevant ingredients for a future proof, but neither
is an ungated implication to `(RFI4)`.

## 6. Positive finite-field restriction still loses the reflection

Let `C` be the fiber-sum matrix

`C(s,alpha)=1_(s(alpha)=s)`.                           `(GRI16)`

Then

`H_lambda=C^T J_lambda C`,
`X=Phi_I^(tensor 3)C^T`,
`q^(-2)Phi_I^(tensor 3)H_lambda(Phi_I^T)^(tensor 3)`
` =q^(-2)XJ_lambda X^T`.                              `(GRI17)`

The reciprocal-sum fibers are two-dimensional finite-field hypersurfaces,
so finite-field Stein--Tomas theory is a natural comparison.  In
particular, Fraser--Rakhmonov's
[improved L2 restriction theorem](https://arxiv.org/abs/2505.09293)
can use averaged Fourier decay of a positive surface measure.  Such a
theorem controls the extension matrix `X` or the positive Gram `XX^*`; it
does not retain the bilinear reflection `J_lambda` in `(GRI17)`.

The loss is quantitative.  Schatten Holder gives only

`||XJ_lambda X^T||_(S_4)<=||X||_(S_8)^2`.            `(GRI18)`

Standard complete sixth Kloosterman correlation gives

`||X||_(S_2)^2 asymp H^3`, `rank X<=H^3`.             `(GRI19)`

For singular values `sigma_j`, the power-mean inequality forces

`||X||_(S_8)^8=sum_j sigma_j^8`
` >=(sum_j sigma_j^2)^4/(rank X)^3 >>H^3`.            `(GRI20)`

Therefore the positive route `(GRI18)` has an unavoidable factor
`H^3=q^(3/5)` at the fourth-Schatten level.  This does not disprove
`(RFI4)`; it proves that a positive restriction estimate for individual
fibers cannot establish it without an additional cross-fiber cancellation
theorem that sees `J_lambda`.

## 7. New minimal interface

The surviving local problem can now be stated without Kloosterman sums,
Salie sums, square-root branches, or moving phase labels:

> Prove the fourth-Schatten bound `(RFI4)` for the dense short-Fourier
> compression of the explicitly deleted reciprocal-sum incidence matrix
> `(GRI6)`.

A theorem of this form would imply `(GCB4)`, hence `(NTS4)`, `(TSF6)` and
the local six-linear estimate.  It would still need the global gates in
`local-tensor-to-slow-s-interface.md` before implying slow Hypothesis S.

## 8. Verification boundary

`verify_generic_reciprocal_incidence_normal_form.py` checks over sampled
prime fields:

1. the bijection `(GRI2)--(GRI4)`;
2. the exact compressed operator identity `(GRI8)`;
3. the fiber counts `(GRI11)` and all singular values `(GRI12)`;
4. full support of the short-interval Fourier kernel `(GRI14)`;
5. the factorization `(GRI17)` and the Schatten power-mean obstruction;
6. the `k=3` exponent in `(GRI15)`.

The verifier proves finite algebra only.  It does not prove the uniform
weighted estimate `(RFI4)`, `(GCB4)`, `(NTS4)`, `(TSF6)`, `(TIF6)` or slow
Hypothesis S.
