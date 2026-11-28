# Mellin-Zero to Quotient-Frequency Interface

## 1. Mellin height becomes additive block frequency

On a factor-two target block write `q=R+j`, `0<=j<R`. A zero term in an
explicit formula carries a Mellin wave of the form

`f_tau(j)=(1+j/R)^(i tau)`.                            `(MZ1)`

Against the additive block mode `e(-kj/R)`, its phase derivative is

`tau/[R(1+j/R)]-2pi k/R`.                             `(MZ2)`

Stationary phase therefore places its principal Fourier mass in

`|tau|/(4pi) <= |k| <= |tau|/(2pi)`                   `(MZ3)`

up to endpoint leakage and bounded discretization. Thus Mellin height and
quotient-circle frequency have the same order. The shrinking Cauchy band is
not unrelated to the `L`-function spectrum: it selects low effective heights
in the target-block explicit formula.

## 2. Second-chaos resonances

The Goldbach residual is quadratic in prime explicit-formula fields. Products
of Mellin waves obey the exact identity

`f_(tau_1)(j)f_(tau_2)(j)=f_(tau_1+tau_2)(j)`.        `(MZ4)`

Correlations similarly produce height differences. Consequently the low
additive band receives not only individually low zeros but also high pairs
with

`|tau_1+tau_2| small` or `|tau_1-tau_2| small`.       `(MZ5)`

Conjugate symmetry makes such resonances unavoidable at the raw level. The
exact `D_N+K_N` model must remove its prescribed diagonal/common terms before
any bound is asserted; all remaining near-resonant pairs are connected
second-chaos data.

## 3. Why GRH alone does not imply `(PF-CAR)`

Dirichlet GRH locates every nontrivial zero on `Re rho=1/2`. It controls the
size exponent of each explicit-formula term, but it says nothing by itself
about:

1. spacing and multiplicity of ordinates `tau`;
2. cross-character alignment of zero ordinates;
3. the weighted number of pairs in the resonant bands `(MZ5)`;
4. cancellation after the exact Goldbach model is subtracted.

The Carleson target `(PF-CAR)` is precisely a statement about the cumulative
weight of these combinations near effective height zero. A family of waves
with the correct GRH size but coherent equal effective heights can place all
of its spectral mass in the first quotient mode and violate the required
linear density.

This is a logical insufficiency statement, not evidence against GRH and not a
claim that actual Dirichlet zeros have the coherent configuration.

## 4. A zero-spectral sufficient input

After deriving the exact smoothed explicit formula for the joint target/split
residual, group every surviving zero combination by effective height `lambda`
and coefficient vector `a_lambda`. A natural sufficient theorem is the local
spectral measure bound

`sum_(|lambda|<=T)||a_lambda||_H^2
 + connected cross terms at resolution T
 <<[X^2(log X)^A/N] T`                                `(ZCAR)`

after converting `T` to block frequency by `(MZ3)`. The wording "connected"
is essential: diagonal squares alone do not control coherent pairs with the
same effective height.

An exact `(ZCAR)` transfer would imply `(PF-CAR)` by the Mellin-to-additive
Fourier map, with controllable nonstationary tails. Conversely, a violation
of the zero-combination density would appear as excess low quotient-frequency
mass.

This identifies the additional spectral information beyond GRH: a weighted,
cross-character pair/second-chaos correlation theorem uniform in a growing
modulus and in the moving target frequency. Fixed-height Ratios input such as
`RC_D` addresses the critical scalar projection, but not this whole Carleson
family without a uniform moving-frequency and variational extension.

## 5. What remains to make the transfer rigorous

1. write the smoothed explicit formula with the exact Li--Liu `D_N+K_N`
   subtraction and all imprimitive/nonunit terms;
2. identify which conjugate and principal zero pairs are already contained in
   the model;
3. prove uniform stationary/nonstationary estimates from Mellin height to
   cyclic quotient frequency;
4. establish `(ZCAR)` for the surviving connected coefficient vectors;
5. remove smoothing while retaining the target/split Hilbert norm.

Until these steps are closed, `(MZ1)--(MZ5)` explain the spectral mechanism
but do not constitute a proof of `(PFBDH)` or slow S.

## 6. Verification

`verify_mellin_zero_quotient_frequency.py` samples Mellin waves on factor-two
blocks, checks that their largest additive Fourier coefficient lies in the
stationary range `(MZ3)` up to a fixed endpoint allowance, verifies the exact
product law `(MZ4)`, and demonstrates that arbitrarily high opposite heights
produce the same low-frequency resonant wave.
