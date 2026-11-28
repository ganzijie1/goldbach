# Cross-Disciplinary Routes to the Surviving Spectral Hypothesis

## 1. Target and selection rule

The surviving critical compression is the centered Goldbach--Hankel
operator `H_N^G`.  A cross-disciplinary method is useful only if it proves,
for every sufficiently large even `N`,

`||H_N^G||=o(S(N))`,                                      `(1.1)`

or a scalar statement which implies (1.1).  Average-in-`N` estimates,
positive uncentered energies, and random models without a deterministic
transfer theorem do not meet this quantifier.

The best new route found in this audit comes from one-dimensional optimal
transport and negative Sobolev energy.  The other routes below are reduced
to explicit missing hypotheses rather than rejected by analogy.

## 2. A quantitative optimal-transport bridge

Let `I=[a,b]`, let `mu` be a finite signed measure on `I`, and put

`m=mu(I)`, `M=||mu||_TV`.

Let `K:I->S_1(H)` take values in the trace-class operators and suppose

`sup_x ||K(x)||_1<=B`,

`||K(x)-K(y)||_1<=L|x-y|^alpha`, `0<alpha<=1`.          `(2.1)`

Define the mass-corrected measure

`nu=mu-m delta_b`.

Then `nu(I)=0`.  If `nu=nu_+-nu_-` is its Jordan decomposition, both parts
have mass `q=||nu||_TV/2<=M`, because `|m|<=M`.  Let `pi` be an optimal
transport plan between `nu_+` and `nu_-`.  The Bochner integral satisfies

`int K dnu=int_(I x I)(K(x)-K(y))dpi(x,y)`.

Consequently, by (2.1) and Jensen,

`||int K dmu||_1
 <=B|m|+L q^(1-alpha) W_1(nu_+,nu_-)^alpha`.           `(OT)`

This is valid for operator-valued `K`; no scalar dualization or epsilon net
is used.

In one dimension, if

`F_mu(t)=mu([a,t])`,

then the endpoint choice `delta_b` gives the exact identity

`W_1(nu_+,nu_-)=int_a^b |F_mu(t)|dt`.                  `(2.2)`

Indeed the correction atom changes only the terminal value, and the usual
one-dimensional earth-mover formula applies to the zero-mass measure `nu`.

For the Li--Liu scaled feature kernel `K_N(u)` on a fixed central interval,
`weak-hardy-littlewood-compactness-bridge.md` proves uniform bounds with
`alpha=1/2`.  The normalized Goldbach measure `mu_N` has uniformly bounded
total variation by the Selberg upper-bound sieve.  Therefore (OT) gives

`||H_(N,I)^G||_1/S(N)
 <<_I |m_N|+[int_I |F_N(t)|dt]^(1/2)`,                 `(OTCB)`

where

`m_N=mu_N(I)`, `F_N(t)=mu_N([a,t])`.                  `(2.3)`

Thus the single cumulative-discrepancy condition

`|m_N|+int_I |F_N(t)|dt ->0`                           `(TCD)`

for every even `N` proves the central projected slow-S estimate.  The
existing endpoint tightness estimate then proves `||H_N^G||=o(S(N))`.

This does not prove `(TCD)`: its mass term is already the constant-weight
binary Goldbach asymptotic.  Its gain is analytic compression.  Instead of
uniformity over the Hardy unit ball or all continuous scalar weights, one
must estimate one cumulative path and its terminal mass.

## 3. Negative Sobolev formulation

For the corrected zero-mass measure `nu_N=mu_N-m_N delta_b`, define the
one-dimensional negative Sobolev energy by

`||nu_N||_(H^-1_cum)^2=int_I |F_N(t)|^2dt`.            `(3.1)`

This is the Dirichlet inverse-gradient energy of `nu_N`; in Fourier
coordinates it is the phase-sensitive residual energy with frequency `k`
damped by `1/k^2`, up to the standard interval boundary convention.

Cauchy--Schwarz in (2.2) gives

`W_1(nu_+,nu_-)
 <=|I|^(1/2)||nu_N||_(H^-1_cum)`.                      `(3.2)`

Combining (OTCB) and (3.2),

`||H_(N,I)^G||_1/S(N)
 <<_I |m_N|+||nu_N||_(H^-1_cum)^(1/2)`.               `(H-1CB)`

This is the precise PDE/microlocal route.  A proof needs a vanishing
fixed-target inverse-gradient energy after the singular-series model is
subtracted.  A heat trace or elliptic estimate for an unrelated positive
operator is insufficient; it must control the arithmetic source `nu_N` in
(3.1).

## 4. Path-Laplacian frequency compression

The negative Sobolev target can be reduced further.  Divide a fixed central
interval into `M asymp N` cells.  Let `w_1,...,w_M` be the normalized atomic
Goldbach residuals, including the continuous model cell masses, and let

`m=sum_j w_j`, `z_j=w_j-m/M`.                          `(4.1)`

Then `sum_j z_j=0`.  Put

`G_j=sum_(i<=j)z_i`, `1<=j<M`.                         `(4.2)`

If `B` is the path incidence matrix, then `z=BG` and

`||z||_2^2=<G,L_path G>`, `L_path=B^*B`.               `(4.3)`

The Dirichlet path Laplacian on `M-1` vertices has the exact sine
eigenvectors

`phi_k(j)=sqrt(2/M)sin(pi k j/M)`

and eigenvalues

`lambda_k=4sin^2(pi k/(2M))`, `1<=k<M`.                `(4.4)`

Writing `c_k=<G,phi_k>`, (4.3) gives

`sum_k lambda_k|c_k|^2=||z||_2^2`.                    `(4.5)`

Consequently the normalized high-frequency cumulative energy satisfies

`1/M sum_(k>K)|c_k|^2
 <=||z||_2^2/(M lambda_(K+1))
 <<M||z||_2^2/K^2`.                                   `(4.6)`

On the central interval, the Selberg upper-bound sieve and
`Lambda(n)<=log N` give

`sum_n [Lambda(n)Lambda(N-n)/(NS(N))]^2
 <<(log N)^2/(NS(N))`.                                `(4.7)`

The model cells contribute `O(1/N)`, and `|m|=O(1)` by the same upper
bound.  Hence

`||z||_2^2<<(log N)^2/N`                              `(4.8)`

uniformly in even `N`.  Combining (4.6)--(4.8),

`1/M sum_(k>K)|c_k|^2<<(log N)^2/K^2`.                `(PLHF)`

Taking `K=(log N)^(1+epsilon)` makes the entire high path spectrum vanish.
Therefore `(H-1CB)` only needs:

1. the terminal mass `m_N=o(1)`;
2. vanishing total energy in the first `log^(1+epsilon)N` path-sine modes.

Each low cumulative-path mode is, after integration by parts, a smooth
`cos(2pi m u)-1` weighted fixed-total Goldbach sum.  This is
still a binary arithmetic problem, but it is a polylogarithmic family rather
than the full Hardy unit ball.  Neither high Mellin frequencies nor arbitrary
microscopic test functions remain in this projected route.

## 5. Additive combinatorics and Gowers uniformity

On a finite cyclic group, with normalized Fourier transform, put

`R_f(N)=E_x f(x)f(N-x)`.

Fourier inversion and Parseval give the exact identities

`R_f(N)=sum_xi hat(f)(xi)^2 e(xi N)`,

`E_N |R_f(N)|^2=sum_xi |hat(f)(xi)|^4=||f||_(U^2)^4`.
                                                               `(4.1)`

Thus `U^2` uniformity controls the root-mean-square fixed-sum error when the
target `N` is averaged.  It gives no bound for a prescribed `N`; passing
from `L^2_N` to `L^infinity_N` costs the full number of possible target
frequencies in the worst case.

This is also why the quantitative linear-equations-in-primes theorem does
not settle the critical block.  That theorem assumes that no two linear
parts are linearly dependent.  The Goldbach forms

`psi_1(n)=n`, `psi_2(n)=N-n`

have linear parts `1` and `-1`, so they violate the hypothesis exactly.
The 2026 short-interval Gowers theorem improves the interval scale but does
not remove this fixed-sum degeneracy.

A usable additive-combinatorial advance would have to be a maximal,
fixed-target strengthening of (4.1), for example

`sup_(N in A_X)|R_f(N)|=o(1)`                          `(MGF)`

on the admissible even targets after the exact local model is removed.
For the von Mangoldt residual, `(MGF)` is already binary-Goldbach strength.

## 6. Noncommutative probability and local laws

Recent strong-convergence theorems control operator norms of polynomials in
random matrices built from independent entry arrays.  Recent anisotropic
sample-covariance local laws allow dependent coordinates, but retain
independent sample columns and assume optimal concentration of every
quadratic form

`|x^*Ax-Tr(Sigma A)| <= stochastic scale * ||A||_F`.   `(5.1)`

The critical Goldbach operator is deterministic.  Randomizing the target
`N`, a character, or a residue class can produce an ensemble, but a local
law for that ensemble yields an averaged or high-probability statement,
not the required every-`N` conclusion.

Moreover, the deterministic analogue of (5.1) for the Goldbach feature
vector is

`sup_(||A||_*<=1)
 |sum_n [Lambda(n)Lambda(N-n)-model_N(n)]
         <A b_(N,n/N),b_(N,1-n/N)>|
 =o(S(N)N)`.                                          `(ACQC)`

By trace/operator duality this is the same centered covariance norm already
encoded by `H_N^G`.  A random-matrix theorem becomes useful only after an
arithmetic derandomization proves `(ACQC)` or at least `(TCD)`; assuming
quadratic-form concentration would assume the missing estimate.

Traffic and free-probability expansions may still organize the connected
moments.  They do not create independence for the zero-label reflected
prime pair.

## 7. Spectral graph theory

For fixed `N`, the reflection graph on the endpoint labels has edges

`n <-> N-n`.

It is a matching (with at most one central loop), so its reflection matrix
is an involution with spectrum contained in `{+1,-1}`.  There is no
expansion parameter to improve.  Weighting the matching by the prime-pair
residual merely returns the Goldbach--Hankel matrix.

Passing instead to the additive Cayley graph diagonalizes convolution, but
its eigenvalues are `hat(f)(xi)` while the Goldbach coefficient is the
phase-sensitive inverse transform of `hat(f)(xi)^2`.  Singular values,
conductance, a usual expander gap, and nonbacktracking energies discard this
square phase.  A graph route must therefore retain an oriented complex
connection and prove cancellation of its holonomy sum; that condition is
precisely the fixed-target estimate in (4.1), not an ordinary gap theorem.

## 8. Route ranking

1. **Optimal transport / negative Sobolev energy:** gives the new exact
   bridge `(OTCB)`, while `(PLHF)` removes all but polylogarithmically many
   low path frequencies.  This is the best analytic wrapper, but its
   low-frequency arithmetic estimate is open.
2. **Additive combinatorics:** existing Gowers theorems give target-averaged
   control; a maximal fixed-target theorem `(MGF)` would be sufficient and
   genuinely new.
3. **Noncommutative probability:** useful for connected-moment bookkeeping;
   the required anisotropic concentration `(ACQC)` is equivalent to the
   missing covariance bound unless independently derandomized.
4. **Spectral graph theory:** ordinary expansion is structurally blind to
   the reflection phase; only a phase-sensitive connection spectrum could
   contribute, and it again requires fixed-target arithmetic cancellation.

The transport route is therefore the next concrete research target:
estimate the terminal mass and the cumulative `H^-1` energy of the centered
Goldbach measure for each even `N`, rather than attack the full Hardy unit
ball directly.

## 9. Primary sources audited

- Tao--Teravainen, *Quantitative bounds for Gowers uniformity of the Mobius
  and von Mangoldt functions*, arXiv:2107.02158.
- Matomaki--Pandey--Pliego--Teravainen--Wang, *Higher order uniformity of the
  primes and cancellation of the Mobius function in shorter intervals*,
  arXiv:2610.09567.
- Xiang--Zhang, *Strong Convergence for a General Class of Random Matrix
  Models*, arXiv:2608.04824.
- Fan--Ma--Paquette--Wang, *Anisotropic local law for non-separable sample
  covariance matrices*, arXiv:2602.17960.
- Ma--Misiakiewicz, *The anisotropic local law for sample covariance matrices
  under quadratic-form concentration*, arXiv:2609.09440.
