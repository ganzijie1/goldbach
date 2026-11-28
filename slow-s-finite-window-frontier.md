# Finite-Window Frontier for the Surviving Slow Hypothesis S

## 1. What the tail theorem removes

Assume global Dirichlet GRH and fix `A>4`.  Put

`X0=N^(A log log N)`, `R_A=1_(0<X<X0)`.

The result in `positive-tail-localization.md` proves

`||T_N-R_A T_N R_A||=o(S(N))`.                          `(1.1)`

Consequently the surviving qualitative form of Li--Liu Hypothesis S,

`||T_N||=o(S(N))`,

is equivalent to the finite-window statement

`||R_A T_N R_A||=o(S(N))`.                              `(FWS)`

This removes the infinite Hardy range.  It does not assume any prime-pair
conjecture.

## 2. Only logarithmically many scale blocks remain

Let

`I_(-1)=(0,1)`, `I_j=[N^j,N^(j+1))`

for `0<=j<=J_N`, where `J_N=ceil(A log log N)`, and let `Q_j` be
multiplication by `1_(I_j cap (0,X0))`.  These orthogonal projections sum to
`R_A`, and there are only `O_A(log log N)` of them.

Define the nonnegative block matrix

`b_jk(N)=||Q_j T_N Q_k||`.                              `(2.1)`

The operator-valued Schur test gives

`||R_A T_N R_A||
 <=max_j sum_k b_jk(N)`.                                `(2.2)`

Thus the following is a concrete sufficient arithmetic theorem:

`max_j sum_k ||Q_j T_N Q_k||=o(S(N))`.                  `(FBCC)`

In particular, the uniform block estimate

`||Q_j T_N Q_k||=o(S(N)/log log N)`                     `(2.3)`

would suffice.  Formula `(FBCC)` is weaker and allows a few larger blocks if
their row sums still vanish.

Each block has the explicit centered rectangle kernel from
`fourier-laplace-residual.md`.  Therefore `(FBCC)` is not an abstract new
hypothesis: it is an every-`N` family of finite weighted prime-covariance
inequalities.

## 3. The irreducible critical block

Let `Q_<N=1_(0<X<N)`.  The exact support calculation in
`goldbach-hankel-compression.md` gives

`Q_<N T_N Q_<N=-H_N^G`.                                `(3.1)`

No difference channel occurs in this block.  Its only off-diagonal channel
is the fixed-total relation

`n+m=N`,

centered by the singular-series model.  Hence `(FWS)` necessarily implies

`||H_N^G||=o(S(N))`.                                    `(3.2)`

Testing (3.2) at the Li--Liu Riesz vector yields the weighted binary Goldbach
asymptotic used in their argument.  Thus a proof of slow S already contains a
new every-even-`N` binary-prime theorem.  Spectral geometry can organize this
theorem, but it cannot manufacture the missing fixed-total cancellation from
GRH alone.

The weakest currently explicit sufficient statistic for this block is the
centered four-prime energy

`Tr((H_N^G)^2)=||H_N^G||_HS^2=o(S(N)^2)`.               `(3.3)`

This is stronger than (3.2), but it is an exact finite statistic.  Its
prime-side and zero-side forms are respectively recorded in
`projected-rg-high-trace-target.md` and
`projected-zero-fourth-moment.md`.

## 4. Re-audit of the closest fixed-modulus results

The weaker `o(1)` scale of slow S improves the required error over projected
R, but it does not remove the mismatch in the arithmetic object.

### Fixed-modulus fourth moments

Gao--Wu--Zhao, arXiv:2509.24690, prove a shifted/mollified fourth moment for
Dirichlet `L`-values at a fixed general modulus, with a power-saving error and
mollifier length at most `q^(1/22-epsilon)`:

`https://arxiv.org/abs/2509.24690`.

Gao--Zhao, arXiv:2507.18186, prove a twisted shifted fourth moment for certain
prime-power moduli and permit shifts of size `O(1/log q)`:

`https://arxiv.org/abs/2507.18186`.

These theorems concern products of `L`-values.  The exact statistic (3.3)
contains projected logarithmic derivatives `L'/L`, hence reciprocal `L`
factors and zero-pole sensitivity, for all odd characters of an arbitrary
even modulus.  It also has an `N`-dependent projection reaching
`N^(A log log N)`, far beyond the available mollifier length.  Cauchy
differentiation of an `L`-value moment does not create the missing reciprocal
factors.  Therefore neither fourth-moment theorem implies (3.3), even at the
slow-S scale.

### Ratios theorem

Gou--Wang--Xu, arXiv:2611.18825, obtain a strong Dirichlet ratios theorem and
a conditional scalar Goldbach consequence:

`https://arxiv.org/abs/2611.18825`.

Its denominator shifts stay on `Re(s)=1/2+eta` for fixed positive `eta`, its
height range is logarithmic, and its conclusion is scalar.  Slow S uses the
moving boundary `eta=1/log N`, all heights, and a supremum over a Hardy unit
ball.  The precise quantifier mismatch is in
`ratios-to-hypothesis-s-audit.md`.

There is a proved exception for the projected critical block. The source's
formulas (3.10)--(3.17) already give the Goldbach asymptotic for every fixed
compact product weight `f(m/N)g(n/N)`, with precursor error
`N^(1-omega+2eta+epsilon)`. Any fixed central scalar weight is obtained by
taking `f=1` on its support and `g(v)=phi(1-v)`; support in `(0,1)` removes
all multiples `m+n=kN`, `k>=2`. Hence every fixed `omega_D>0` gives the
scalar weak Hardy--Littlewood convergence required by the compactness bridge.
Therefore

`Dirichlet GRH + RC_D(omega_D) => ||H_N^G||=o(S(N))`.  `(4.1)`

This is conditional projected slow S, not full S; the other finite-window
and cross-scale blocks are not covered. The merely qualitative ratios inputs
in the source's Appendix A also do not cover its Goldbach character argument,
which still requires a positive power saving.

The failure to extend the argument is quantitative, not just a missing
technical lemma. On a difference scale `X=N^j`, the continuous model occupies
`>>X/N` mutually singular lines `m=n+kN`; its coefficient total variation is
already `>>X/N`, and the restricted Hardy features do not suppress this
growth. Therefore the fixed-test partition argument would need mesh
`o((N/X)^2)` depending polynomially on `N`. See
`cross-scale-compactness-barrier.md`. Full S needs moving-resolution
uniformity or joint covariance cancellation across the shifts.

### GRH smooth approximation

Dong--Zhao--Zhou, arXiv:2611.11389, prove under GRH a uniform smooth-number
approximation for ordinary character sums in the range `q^a<=x<=q`:

`https://arxiv.org/abs/2611.11389`.

That result has neither the von Mangoldt weight nor the centered
cross-character fourth moment in (3.3), and its range does not cover the
full finite window.  It does not imply `(FBCC)`.

## 5. Exact current status

The following statements are now proved within the package:

1. fast admissible choices of the S parameter are false;
2. the surviving slow form is exactly `||T_N||/S(N)->0`;
3. under Dirichlet GRH, the part of `T_N` beyond
   `N^(A log log N)`, `A>4`, is `o(S(N))`;
4. only `O(log log N)` scale blocks remain;
5. the critical block is exactly the centered Goldbach-Hankel operator.

What is not proved is `(FBCC)`, already for its critical `j=k=0` component.
A complete proof would require at least one genuinely new fixed-total binary
prime covariance theorem, a matching fixed-modulus `L'/L` fourth-moment
theorem, or a weaker direct largest-eigenvalue estimate.  None of the audited
primary sources states such a result.

The stopped rough/success expansion does not weaken this endpoint. The exact
support rotation in `mixed-channel-support-diagonalization.md` is

`U=R_P+D_P=Lambda`, `V=R_P-a_P Lambda`.

It cancels all lifted rough endpoints and reconstructs the original binary
prime channel pointwise. Thus separate estimates for `RRG` and `RSD` cannot
avoid `(3.2)` unless they retain their joint cancellation. The best current
GRH exceptional-set theorem still permits `X^(1/2+epsilon)` exceptional
targets and is scalar; see `grh-exceptional-set-to-s-audit.md`.

For the projected critical block, the apparent operator-uniformity demand
can nevertheless be reduced. The scaled feature family
`N a_(Nu) tensor a_(N(1-u))` is uniformly trace-norm precompact on every
fixed central interval, and normalized Goldbach measures have uniformly
bounded total variation by the Selberg upper bound. Therefore scalar weak
Hardy--Littlewood convergence against every fixed continuous central weight
implies `||H_N^G||_1=o(S(N))`; see
`weak-hardy-littlewood-compactness-bridge.md`. This leaves a scalar
every-target binary theorem, not a separate Hardy-unit-ball theorem, but that
scalar theorem is still open under GRH alone.
