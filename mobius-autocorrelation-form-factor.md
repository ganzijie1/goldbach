# Mobius Autocorrelation Form Factor

## 1. A normalized spectral target

Let `f` be a finite sequence, extended by zero, and put

`E_f=sum_n |f(n)|^2`,

`r_f(a)=E_f^(-1)sum_n f(n)conjugate(f(n+a))`.         `(MAF1)`

Thus `r_f(0)=1`.  For an integer window `A`, define the triangular
low-shift form factor

`Q_A(f)=sum_(|a|<A)(1-|a|/A)|r_f(a)|^2`,             `(MAF2)`

and its connected part `K_A(f)=Q_A(f)-1`.

For the Mobius sequence on a dyadic interval, `E_f asymp X`, and the exact
centered-Gram identity in `local-u2-centered-shift-spectrum.md` becomes

`||V_A^*V_A-E_f I||_(S_2)^2=A E_f^2 K_A(f)`.         `(MAF3)`

Consequently `(CSG)` is exactly the form-factor estimate

`K_A(f_X) << A X^(-1+epsilon)`.                      `(MAQE)`

This is a quantitative arithmetic quantum-ergodicity statement: the power
density of the Mobius Fourier polynomial has random-scale energy in its
first `A` nonconstant Fourier modes.

## 2. Fourier and Fejer representations

For

`M_f(theta)=sum_n f(n)e(ntheta)`,                     `(MAF4)`

the normalized density

`rho_f(theta)=|M_f(theta)|^2/E_f`                    `(MAF5)`

has integral one and Fourier coefficients `r_f(a)`.  If

`D_A(theta)=sum_(h=0)^(A-1)e(htheta)`,                `(MAF6)`

then Parseval gives

`Q_A(f)=A^(-1)int_T int_T`

` |D_A(theta-phi)|^2 rho_f(theta)rho_f(phi)dtheta dphi`. `(MAF7)`

Thus `(MAQE)` says that, after the constant mode is removed, the two-point
power spectrum has no anomalous concentration at angular separation
`1/A`.  RH-type control of one Fourier polynomial bounds the global fourth
moment, but does not distribute that energy evenly among the first `A`
autorrelation modes.  This is why Dirichlet GRH alone does not imply
`(MAQE)` when `A=o(X)`.

## 3. Exact tensor law

For sequences on finite cyclic groups, let `f tensor g` be the product
sequence on the direct-product group.  Its normalized correlation factors:

`r_(f tensor g)(a,b)=r_f(a)r_g(b)`.                  `(MAF8)`

For a rectangular triangular window this gives the exact multiplicative
law

`Q_(A,B)(f tensor g)=Q_A(f)Q_B(g)`.                  `(MAF9)`

The connected form factor obeys

`K_(A,B)=K_A+K_B+K_AK_B`.                            `(MAF10)`

This supplies a genuine tensor-multiplicative spectral observable, unlike
the raw determinant incidence graph.  It is amplitude-sensitive only after
normalization and it is not an ordinary Strassen spectral point: direct
sums mix the energy normalizations and signed model subtraction remains an
external operation.

## 4. Random-sign calibration

Let `epsilon_1,...,epsilon_X` be independent Rademacher signs and use linear,
zero-extended shifts.  For every `a>0`,

`E |sum_(n<=X-a)epsilon_n epsilon_(n+a)|^2=X-a`.      `(MAF11)`

Therefore

`E K_A(epsilon)`

` =2X^(-2)sum_(a=1)^(A-1)(1-a/A)(X-a)`

` =A/X+O(1/X+A^2/X^2)`.                             `(MAF12)`

The target `(MAQE)` is exactly this random scale, up to `X^epsilon` and the
squarefree density of the Mobius coefficients.  It is not implied by
qualitative pseudorandomness or a logarithmic saving.

## 5. Shift-orbit purity and quantum decoupling

Normalize `psi_f=f/sqrt(E_f)` and let `T_h` be translation.  The uniform
orbit ensemble of its first `A` translates has density matrix

`Omega_A=A^(-1)sum_(h=0)^(A-1)|T_h psi_f><T_h psi_f|`. `(MAF13)`

Its purity is the normalized frame potential:

`Tr(Omega_A^2)=A^(-2)sum_(h,k)|<T_h psi_f,T_k psi_f>|^2`

`             =Q_A(f)/A`.                            `(MAF14)`

Hence

`K_A(f)=A Tr(Omega_A^2)-1`.                          `(MAF15)`

The universal Welch/rank bound `Tr(Omega_A^2)>=1/A` explains the exact
diagonal term.  `(MAQE)` asks for the matching upper bound

`Tr(Omega_A^2)<=1/A+X^(-1+epsilon)`,                 `(MAF16)`

or equivalently a Renyi-2 effective rank

`rank_eff(Omega_A)>=A/(1+A X^(-1+epsilon))`.         `(MAF17)`

This opens a quantum-information route: prove that the shift label is
decoupled from the centered prime-divisibility environment.  Existing
decoupling theorems would require a conditional collision-entropy input;
that input is essentially `(MAQE)` and is not supplied by Euclidean tensor
prices or GRH.  The reformulation is exact but does not evade the arithmetic
estimate.

## 6. Function-field evidence and the missing number-field input

Keating--Rudnick calculate short-interval Mobius variance over `F_q[T]` by
turning the family into Frobenius conjugacy classes and applying Katz
equidistribution, after which the variance is a unitary-matrix integral.
Kurlberg--Rosenzweig prove square-root cancellation for generic very short
function-field Mobius/Chowla correlations.  These results support a
unitary-form-factor model for `(MAQE)` but do not transfer to integers.

For integers, a sufficient replacement would be one of:

1. a number-field equidistribution theorem for the relevant family of
   reciprocal-`L` Frobenius surrogates;
2. a weighted zero-pair theorem strong enough to make distinct length-`A`
   Mobius blocks asymptotically orthogonal;
3. a direct dispersion/high-trace theorem proving `(MAQE)` for
   `A=X^(2-1/rho)`.

Ordinary pair correlation of zero ordinates is not enough as stated: the
coefficients of `1/L(s,chi)` introduce reciprocal derivatives and the
short-shift projector introduces a Fejer kernel.  Both weights must be part
of the theorem.

Nathan Ng proves, conditional on RH and the Gonek--Hejhal negative-moment
conjecture for `zeta'(rho)`, a weak Mertens mean square and a limiting
distribution for `e^(-y/2)M(e^y)`.  This still does not imply `(MAQE)`: a
one-time logarithmic limiting law does not determine the Fejer-weighted
covariance of two moving blocks.  The required zero theorem must control
cross terms

`1/[zeta'(rho)conjugate(zeta'(rho'))]`

with the shift-window kernel, uniformly at `A=X^alpha`.  Current conditional
negative-moment bounds over large zero subfamilies do not state that pair
correlation.

Pearce--Crump's 2026 Dirichlet-family result assumes GRH and simple zeros
and proves conductor-uniform lower bounds for
`sum_(0<gamma<=T)|L'(rho,chi)|^(-2)` and for a related weighted negative
moment.  Lower bounds establish that reciprocal-derivative mass is
substantial; they give neither the upper bound nor the signed off-diagonal
covariance with the Fejer kernel required above.  The paper conjectures the
full asymptotics, including family averages, rather than proving this
weighted pair statistic.

## 7. Scope

`(MAQE)` closes only the character-diagonal product-shift collision.  The
off-diagonal PBK/Kloosterman covariance remains the separate `(THCC)`
obligation.  The form factor is therefore a new precise research interface,
not a proof of the projected Li--Liu hypothesis.

Primary sources:

- J. P. Keating and Z. Rudnick, *Squarefree polynomials and Mobius values in
  short intervals and arithmetic progressions*, arXiv:1504.03444,
  `https://arxiv.org/abs/1504.03444`.
- P. Kurlberg and L. Rosenzweig, *Prime and Mobius correlations for very
  short intervals in F_q[x]*, arXiv:1802.01215,
  `https://arxiv.org/abs/1802.01215`.
- N. Ng, *The distribution of the summatory function of the Mobius
  function*, arXiv:math/0310381,
  `https://arxiv.org/abs/math/0310381`.
- H. M. Bui, A. Florea and M. B. Milinovich, *Negative discrete moments of
  the derivative of the Riemann zeta-function*, arXiv:2310.03949,
  `https://arxiv.org/abs/2310.03949`.
- A. Pearce--Crump, *Negative discrete second moments of Dirichlet
  L-functions*, arXiv:2606.25094,
  `https://arxiv.org/abs/2606.25094`.

`verify_mobius_autocorrelation_form_factor.py` checks `(MAF3)`, the Fejer
identity, tensor multiplicativity, the orbit-purity identity, and the exact
Rademacher second moment.
