# Tensor Asymptotic Spectra and the Li-Liu Goldbach Operator

## Current conclusion

The ordinary Strassen asymptotic spectrum and the spectrum of the Li-Liu
operator are different mathematical objects.

- A Strassen spectral point is a monotone semiring homomorphism on tensor
  restriction classes.
- The Li-Liu spectrum is the sequence of real eigenvalues of a compact
  self-adjoint Hilbert-Schmidt operator `T_N`.
- OpenAI's Euclidean geometry concerns the placement of tensor parties in an
  external real Hilbert space. It does not put a norm on the tensor
  coefficients and does not measure singular values of a represented matrix.

This distinction produces a rigorous obstruction to a direct proof of
Hypothesis S or R using ordinary tensor spectral points.

There is now a stronger obstruction specific to R.  Liu, Hexagon
`2611.00788v1`, gives a claimed Maier--Buchstab construction for which, under
Dirichlet GRH, the norm of the original Li--Liu operator exceeds the R
threshold by arbitrary fixed powers of `log N`.  The exact matrix entry and
Hardy normalization check out; see `hypothesis-r-counterexample-audit.md`.
Accordingly, the trace-moment discussion below is retained as an exact
spectral reformulation, not as a viable plan to prove R.

## 1. The scalar-orbit obstruction

Let `T` be a nonzero finite tensor over a field and let `c` be a nonzero
scalar. Multiplying one local identity map by `c` gives a restriction

`cT <= T`.

Multiplying the same leg by `c^(-1)` gives the reverse restriction

`T <= cT`.

Consequently every Strassen spectral point `F` satisfies

`F(cT) = F(T)`.

The same conclusion holds for every OpenAI Euclidean price at a fixed
placement, because the price is a logarithm of such a spectral point.

By contrast, for a bounded operator on a Hilbert space,

`||cT||_op = |c| ||T||_op`.

Therefore no quantity determined only by the ordinary Strassen spectrum of an
unnormed tensor can give a finite, scale-sensitive upper bound for its operator
norm. This is not a missing estimate; it is an invariance mismatch.

For order-two tensors the obstruction is stronger. Under arbitrary invertible
local maps, finite matrices are classified by rank. Matrices of the same rank
can have arbitrarily different singular values and operator norms.

## 2. Consequence for the Goldbach spectral hypotheses

Under the assumed Dirichlet-GRH, Li-Liu construct `T_N` and prove

`c_phi S(N) - G(N) = <T_N v_N, v_N>`.

Their spectral product gives the exact equivalences

`Hypothesis R(N) <=> ||T_N||_op <= delta_N`,

where

`delta_N = sqrt(S(N)/N) (log N)^(3/2)`,

and, for the width in Hypothesis S,

`Hypothesis S(N;h) <=> ||T_N||_op <= S(N) / (2 h(N) sqrt(1-eta_N))`.

The existing GRH estimate is only `||T_N||_op <= O((log N)^2)`. The missing
result is an absolute analytic cancellation estimate. Ordinary tensor prices
cannot see the scale that this estimate must control.

## 3. A norm-sensitive Strassen replacement

The useful part of Strassen's framework is the preordered semiring blueprint,
not the unnormed restriction category.

Replace finite vector spaces by finite Hilbert spaces and arbitrary local maps
by contractions. For an order-two tensor represented by a matrix `A`, define

`F_p(A) = ||A||_(S_p)^p = Tr(|A|^p)`, for `1 <= p < infinity`.

Then:

1. `F_p(A direct_sum B) = F_p(A) + F_p(B)`;
2. `F_p(A tensor B) = F_p(A) F_p(B)`;
3. `F_p(L A R) <= F_p(A)` when `L` and `R` are contractions;
4. `F_p(I_r) = r`.

Thus `F_p` has exactly the spectral-point laws in a norm-sensitive restriction
theory. Moreover,

`||A||_op = lim_(p->infinity) F_p(A)^(1/p)`.

For compact self-adjoint `T_N`, even integers give

`F_(2m)(T_N) = Tr(T_N^(2m)) = sum_j |mu_j(N)|^(2m)`.

This turns the spectral hypotheses into trace-moment targets.

### Target for Hypothesis S

It is enough to find integers `m=m(N)` tending to infinity and prove

`Tr(T_N^(2m))^(1/(2m)) = o(S(N))`.

More quantitatively, the right side must be at most

`S(N) / (2 h(N) sqrt(1-eta_N))`.

### Target for Hypothesis R

Formally, it would be enough to prove

`Tr(T_N^(2m))^(1/(2m)) <= (1+o(1)) delta_N`

with an error that can be removed as `m` grows, or an exact uniform family of
moment bounds whose limit is at most `delta_N`.

The opposite-shift lower bound indicates that this target is false.  The
surviving trace program must instead use the local moments
`<T_N^k e_N,e_N>` of the normalized Goldbach vector; see
`goldbach-visible-spectrum.md`.

## 4. Where OpenAI's Euclidean tensor geometry may still help

The mean-width theorem can organize the communication cost of a tensor network
used to expand `Tr(T_N^(2m))`. It may help identify efficient decompositions,
shared character labels, or unavoidable routing costs. It does not itself
bound the arithmetic coefficients of those networks.

The OpenAI manuscript itself does not connect its ordinary prices to absolute
Schatten size.  The new construction in
`crofton-schatten-euclidean-price.md` supplies a scale-sensitive bridge:
integrate each cut flattening's log Schatten price over Crofton hyperplanes.
It retains tensor additivity, contractive monotonicity, and the exact
mean-width shared-label formula, and its two-site high-`p` limit is operator
norm.  It is an energy rather than a Strassen spectral point because direct
sums obey log-sum-exp instead of exact additivity.  The bridge organizes the
network but does not supply the missing arithmetic connected-correlation
decay.

## 5. Next proof obligation

Expand `Tr(T_N^(2m))` using

`T_N = P_N - D_N - K_N`.

The decisive task is to classify the closed words in `P_N`, `D_N`, and `K_N`
and prove cancellation of the non-model words uniformly in `N` and `m`. The
candidate tools are character orthogonality, a spectral large sieve,
Kuznetsov/Petersson trace formulas, and cumulant or cluster expansions.

Full Hypothesis R is now contradicted by the audited opposite-shift
construction.  Hypothesis S is a parameterized family: fast admissible
choices of `h` are contradicted by the same construction, while the surviving
slow-`h` target is `||T_N||/S(N)->0`.  The tensor framework has clarified this
norm-sensitive target but has not supplied the missing arithmetic
cancellation.

## 6. Exact global and local moment reductions

Write the weighted residual kernel as

`k_N(s,z) = E_N(s,conj(z))/((1+s)(1+conj(z)))`.

Since `T_N` is Hilbert-Schmidt, every even power `T_N^(2m)` is trace class.
Its trace has the cyclic integral representation

`Tr(T_N^(2m)) = int prod_(j=1)^(2m) k_N(z_j,z_(j+1)) dz_1...dz_(2m)`,

with `z_(2m+1)=z_1`. Define

`rho_N(m)=Tr(T_N^(2m))^(1/(2m))`.

The compact self-adjoint spectral theorem gives

`rho_N(m)=(sum_j |mu_j(N)|^(2m))^(1/(2m)) -> ||T_N||`.

Thus the high even moments are not merely sufficient: their infimum is exactly
the norm appearing in Hypotheses S and R.

There is also a weaker, projected vector-local profile.  Proposition 7.4
shows that `U_H^(-1)v_N` is supported in `[N/3,2N/3]`, so

`<T_Nv_N,v_N>=-<H_N^G U_H^(-1)v_N,U_H^(-1)v_N>`.

The local moments of `H_N^G` at this projected vector bound the same quadratic
form.  This removes the opposite-shift cross-scale block exactly, rather than
assuming near-orthogonality. It does not prove full S or R, so the objectives
must remain explicitly separated.

## 7. Spectral methods admitted and their test

Spectral geometry, spectral graph theory, automorphic spectra, resolvent
methods, noncommutative probability, de Branges theory, and newly defined
spectra are all admissible. Each candidate must pass the same test: derive an
inequality for the cyclic residual integral or the local spectral measure.
The detailed comparison is in `candidate-spectral-tools.md`.

The most promising current route is a connected trace expansion. In the
identity `T_N=P_N-D_N-K_N`, the exact diagonal `D_N` and Beta model `K_N` were
designed to remove the main parts of the character correlation `P_N`.
Estimating all three separately destroys that information. A viable proof
must group closed words before applying absolute values, then use character
orthogonality and, if a suitable transform is derived, a spectral large sieve
or Kuznetsov/Petersson formula to bound the connected remainder.

## 8. Fixed-prime pair correlation does not close the gap

Travor Zihao Liu's 2026 fixed-prime theorem proves that a scalar zero form
factor is equivalent, beyond the ramp, to smooth Hooley variance. This is the
closest available fixed-modulus result, but it uses all primitive characters
and therefore sees the difference relation `n-m=kq`. The Li-Liu operator uses
odd characters and has the signed projector

`1_(n=m mod N)-1_(n=-m mod N)`.

The second term is the sum relation `n+m=kN`; at the first critical boundary
it is `n+m=N`. Liu's conditional plateau still assumes a smooth
Hardy-Littlewood theorem for fixed differences and does not estimate this
fixed-total Goldbach channel. It also treats each fixed test function rather
than a largest eigenvalue over an `N`-dependent Hardy unit ball. The full
comparison is in `fixed-prime-pair-correlation-bridge.md`.

## 9. Exact Goldbach-Hankel subproblem

In Fourier-Laplace coordinates, compress `T_N` to `0<X,Y<N`. Positive
off-diagonal congruences, all difference-model terms, and all sum terms with
`k>=2` vanish. The remaining identity is

`Q_<N T_N Q_<N=-H_N^G`,

where `H_N^G` is the signed reflected-frame operator generated by the
centered measure

`sum_(n<N) Lambda(n)Lambda(N-n) delta_n - S(N) dt`.

After endpoint balancing, `H_N^G` has the same nonzero spectrum as the
explicit self-adjoint reflected Gram operator

`G_N^(1/2) M_(epsilon_N) J_N G_N^(1/2)`.

If `F_N` denotes the cumulative square-root-weighted centered Goldbach
measure, reflection of the second variable also gives

`H_N^G=[M_(F_N),A_N]R_N`,

where `A_N` is an explicit two-weight Hardy-Volterra operator and `R_N` is
unitary reflection. Hence the same norm is a Hardy commutator norm. This opens
a weighted-BMO route, but existing one-weight central-BMO theorems neither
cover these `N`-dependent reflected weights nor provide the shrinking
`delta_N` constant.

The feature Gram kernel is elementary and closed form. Details are in
`goldbach-hankel-compression.md`, while the two congruence support lemmas are
machine-checked in `GoldbachChannelCompression.lean`.

Li--Liu Proposition 7.4 further shows that the complete arithmetic Riesz
vector lies in this block. Consequently,

`||H_N^G||<=delta_N`.

is both necessary for full R and sufficient for the same sharp weighted
Goldbach error. It does not imply full R because the blocks above scale `N`
and their interactions remain. The weaker `||H_N^G||=o(S(N))` already
suffices for eventual Goldbach positivity. This projected operator is the
cleanest current interface for spectral graph theory, spectral geometry,
frame theory, tropical cycle diagnostics, and certified finite sections.

## 10. Current parity-breaking inputs

Three newer inputs sharpen the frontier without proving R.

First, Gou--Wang--Xu prove under Dirichlet GRH and a primitive-character
`2/2` Ratios Conjecture that

`sum_(m+n=N) Lambda(m)Lambda(n)
 =N S(N)+O_epsilon(N^(1-omega_D+epsilon))`.

Their parity-twisted character projection and entire Mellin weight isolate
`m+n=N` exactly. At the conjectural maximum `omega_D=1/2`, this proves
Goldbach conditionally, but `N^(1/2+epsilon)` does not imply R's
`sqrt(N)log^(3/2)N` scale, and the scalar Mellin family does not control the
full Hardy unit ball. See `ratios-to-hankel-bridge.md`.

Second, OpenAI's ordinary two-point Chowla theorem gives an unconditional
power-of-logarithm saving for fixed nonproportional affine forms. This is real
integer parity cancellation, but the source explicitly provides no
uniformity for coefficients growing with the cutoff. Its block proof uses
`M=exp(103L)` against displacement `h exp(100L)`, with
`L=(log X)^(1/A)` and `A>=1000`; it therefore does not reach a reflection
unfolded as a shift of order `X`. See `openai-chowla-bridge.md`.

Third, folding the endpoints gives a local `2x2` covariance matrix at each
prime. Its eigenvalues are explicit and its avoidance-density ratios multiply
to the Goldbach singular series. Finite prime sets tensorize exactly by CRT.
This produces the reflection-local covariance spectrum in
`reflection-local-covariance-spectrum.md`, with its algebraic normalization
checked in `ReflectionLocalCovariance.lean`. Extending that finite tensor model
through the parity range remains the global obstruction.
