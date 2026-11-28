# Ratios Conjecture to Goldbach-Hankel Bridge

## 1. The closest current conditional theorem

Gou, Wang, and Xu (arXiv:2611.18825) assume Dirichlet GRH and a uniform
`2/2` Ratios Conjecture over primitive Dirichlet characters:

`sum_(chi mod q)^* L(a,chi)L(b,conj chi)/[L(s,chi)L(t,conj chi)]
 =M_q(a,b;s,t)+O(q^(1-omega_D+epsilon)(1+T)^B)`.

They prove, for every even `N`,

`sum_(m+n=N) Lambda(m)Lambda(n)
 =N S(N)+O_epsilon(N^(1-omega_D+epsilon))`.                  `(1)`

The conjectured maximal saving is `omega_D=1/2`. Thus `(1)` conditionally
proves Goldbach for all sufficiently large even `N`; proper-prime-power pairs
are smaller than the main term, and the remaining finite range is covered by
the existing computation.

This theorem does **not** follow from GRH alone. The ratios hypothesis contains
family-level negative-moment and correlation information absent from the
locations of individual zeros.

## 2. Why this theorem hits the correct channel

Character orthogonality gives

`1_(N divides m+n)
 =1/phi(N) sum_(chi mod N) chi(-1)chi(m)conj(chi(n))`.

The parity twist `chi(-1)` is recovered by applying the functional equation
to both numerator factors in the ratios average. This directly addresses the
sum channel that fixed-prime pair correlation and ordinary zeta ratios miss.

The paper then uses

`w(v)=exp(20(1-v))[sin(pi(v-1))/(pi(v-1))]^2`,

which satisfies `w(1)=1` and `w(k)=0` for every integer `k>=2`. Consequently a
sum initially supported on `N | m+n` is projected exactly onto `m+n=N`. Its
double Mellin transform is

`Gamma(s-lambda)Gamma(t-mu)/Gamma(s+t-lambda-mu)
 * w_tilde(s+t-lambda-mu)`.

The beta/gamma quotient cancels the exponential loss in the parity inversion.
This is the same Mellin-beta geometry that appears in the Li-Liu residual and
in the Fourier-Laplace Goldbach compression; it is not a merely analogous
method.

Uniformly for `0<=lambda,mu<=omega`, they obtain

`sum_(m+n=N) Lambda(m)Lambda(n)/(m^lambda n^mu)
 =S(N)N^(1-lambda-mu)B(1-lambda,1-mu)
  +O_epsilon(N^(1-omega+2eta+epsilon))`.                    `(2)`

Thus ratios statistics already control a concrete two-parameter slice of the
Goldbach reflected Gram form.

## 3. Why the published ratios theorem does not prove Li-Liu R

At maximal saving, `(1)` and `(2)` have error `N^(1/2+epsilon)` for every
fixed `epsilon>0`. The necessary Li-Liu compression test has error

`O(sqrt(S(N)N)(log N)^(3/2))`.

An `N^epsilon` loss cannot be replaced by a fixed power of `log N` when the
implied constant is allowed to depend arbitrarily on `epsilon`. Therefore the
published Ratios Conjecture, even with `omega_D=1/2`, proves conditional
Goldbach but not the displayed R-scale estimate.

There is, however, an exact quantitative epsilon-removal lemma. If the ratios
error at `omega_D=1/2` were known uniformly for `0<epsilon<=epsilon_0` with

`C(epsilon) <= C epsilon^(-K)`,

then choosing `epsilon=1/log q` would give

`C(epsilon) q^(1/2+epsilon)
 <= e C q^(1/2)(log q)^K`.

Thus polynomial dependence on `1/epsilon` converts the published power-form
hypothesis into a polylogarithmic square-root estimate. Exponential or
unspecified dependence does not. After including the stated height factor
`(1+T)^B` on `T=O(log q)` and Mellin/derivative losses, R would require the
sum of these log exponents to be at most `3/2` (up to the singular-series
factor).

At the sharp R scale there is a second quantifier gap. Formula `(2)` is uniform over a compact
two-parameter family of Mellin powers. Li-Liu R is an operator-norm statement,
equivalently uniform over the full unit ball of an `N`-dependent two-weight
Hardy space. Passing from `(2)` to that unit ball requires a Mellin synthesis
theorem with explicit norm and logarithmic loss. Pointwise density of power
weights is not enough; the constants must remain summable.

For qualitative **projected slow S**, this gap is removed by a later
compactness argument. The source's compact product-weight formula (3.17)
already contains every fixed central Goldbach weight; any fixed conductor
power saving gives scalar weak convergence. Uniform Selberg total variation
and compactness of the scaled Hardy feature family then give trace-norm
`o(S(N))`. See
`scalar-ratios-to-projected-s.md`. This does not reach the R scale or the
nonprojected blocks of full S.

### Primary-source epsilon audit

The downloaded 46-page source of Gou--Wang--Xu states Hypothesis 1.1 with

`O_(eta,epsilon)(q^(1-omega_D+epsilon)(1+T)^B)`

for every fixed `eta` and `epsilon`. In the Goldbach proof, fixed powers of
`log q` are explicitly absorbed into `q^epsilon`, and the final step chooses
`eta` sufficiently small in terms of `epsilon`. No bound is stated for the
dependence of the implied constant or the admissible `eta` on `epsilon`.

Consequently one cannot set `epsilon=1/log q` in the published hypothesis or
proof. The formal identity `q^epsilon=e` at that choice does not control the
simultaneously varying constant. This confirms that the epsilon-removal
condition above is an additional quantitative hypothesis, not an omitted
corollary of the source.

## 4. A sufficient strengthened ratios hypothesis

Define `RC_D^op(1/2,A)` to be the same differentiated primitive-character
ratios formula, but with:

1. error `O(q^(1/2)(log q)^A)` on the logarithmic height box;
2. the error interpreted as a bounded bilinear form on the Mellin image of
   the Li-Liu Hardy unit ball, rather than only at individual shifts;
3. compatible bounds for the imprimitive, diagonal, and continuous beta-model
   subtractions.

After the exact parity projection and the fixed-total entire filter, this
would give

`||Q_<N T_N Q_<N||
 <= C N^(-1/2)(log N)^(A+C_M)`,

where `C_M` is the explicit loss of Mellin synthesis and the two numerator
derivatives. If `A+C_M<=3/2` (with the singular-series normalization restored),
the critical Goldbach compression satisfies Hypothesis R. Applying the same
operator-valued estimate to the other congruence channels would prove full R.

This is a precise new spectral target: improve a scalar Ratios Conjecture to
an operator-valued, polylogarithmic-error ratios theorem. It is stronger than
GRH and stronger than the current `q^(1/2+epsilon)` ratios prediction.

## 5. Function-field confirmation

The same paper proves unconditionally, for fixed odd `q>10^200` and uniformly
over monic polynomial targets `N` of degree `d`,

`sum_(deg F=d-1) Lambda(F)Lambda(N-F)
 =q^(d-1)S_q(N)+O_q(q^(23d/24))`.

Unlike the earlier large-extension-field restriction, this includes
sufficiently large prime fields. The proof uses Sawin's estimates for
factorization functions in squarefree progressions plus a discriminant
cohomology argument. It confirms that ratios/cohomological cancellation is a
viable parity-breaking mechanism, but the exponent `23/24` is far from the
square-root exponent required by the Li-Liu norm scale.
