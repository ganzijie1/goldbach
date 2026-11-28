# Target Green-Kernel Circle Identity

## 1. Exact path identity

Let `r_1,...,r_R` be a complex target-row residual with

`sum_(q=1)^R r_q=0`,

and define cumulative errors

`P_Q=sum_(q<=Q)r_q`, `1<=Q<R`.                        `(1.1)`

Introduce the two polynomials

`C(z)=sum_(q=1)^R r_q z^q`,

`P(z)=sum_(Q=1)^(R-1)P_Q z^Q`.

The zero-mass condition gives the exact factorization

`C(z)=(1-z)P(z)`.                                     `(1.2)`

Parseval therefore proves

`sum_(Q<R)|P_Q|^2
 =1/(2pi) int_(-pi)^pi
   |C(e^(i theta))|^2/|1-e^(i theta)|^2 d theta`.     `(TGK)`

The apparent singularity at `theta=0` is removable because `C(1)=0`. Its
size nevertheless records how rapidly the centered target polynomial
vanishes at the trivial target character. This is exactly the path
Laplacian Green energy in `(2D-cum)`.

## 2. Exact high/low frequency split

For `0<delta<=pi`, split the integral in `(TGK)`. On `|theta|>=delta`,

`E_high(delta)
 <=[4sin^2(delta/2)]^(-1)sum_q|r_q|^2`.               `(2.1)`

Thus any unweighted coefficient `L2` theorem controls all target frequencies
away from the trivial character. The remaining quantity is precisely

`E_low(delta)=1/(2pi)int_(|theta|<delta)
 |C(e^(i theta))|^2/[4sin^2(theta/2)] d theta`.        `(TGL)`

No estimate for `C(1)` alone controls `(TGL)`: centering makes `C(1)=0`
exactly, while the derivative `C'(1)=sum_q q r_q` may still be large. More
generally, `(TGL)` measures an entire shrinking neighborhood, not one moment.

The elementary Cauchy bound

`sum_(Q<R)|P_Q|^2
 <=R(R-1)/2 sum_(q=1)^R|r_q|^2`                       `(2.2)`

can lose `R^2` and hence does not solve the periodized scale problem.

## 3. Downsampled Goldbach coefficients

Let `c_n` be the smoothed minor-arc Goldbach coefficients at endpoint scale
`X`, and form the target subsequence

`r_q=c_(qN)-model_(qN)`.

If `A(w)=sum_n c_n w^n`, the exact roots-of-unity filter for its multiples of
`N` is

`B(z)=sum_q c_(qN)z^q
 =1/N sum_(a=0)^(N-1) A(omega_N^a z^(1/N))`.           `(3.1)`

The right side is independent of the chosen `N`th-root branch after the
average. Windowing to one period block and subtracting the exact model gives
the polynomial `C` in `(TGK)`.

Li--Liu's fourth-moment theorem and Parseval control

`sum_n|c_n|^2`,

hence the unweighted `sum_q|c_(qN)|^2` and the high-frequency term `(2.1)`.
They do not insert the Green multiplier in `(TGL)` and do not by themselves
control the model-subtracted low target frequencies.

## 4. Zero/character meaning

The point `z=1` is the trivial character of the target index `q`. Under the
explicit formula, `(TGL)` is a four-zero covariance with an additional
near-resonance condition on the combined zero phases. Ordinary GRH locates
the individual zeros but does not bound this resonant covariance.

This also clarifies why a standard `4/4` moment at fixed shifts is not quite
the final input: one needs uniformity as the target-frequency shifts approach
zero on the `1/R` scale, with the exact parity and major-arc centering.

## 5. Two remaining scalar estimates

After importing the unweighted fourth moment, the graph route separates into:

1. the target Green estimate `(TGL)` for the full row masses;
2. the analogous split Green estimate for the partial endpoint residuals
   inside each row.

Together, block-summed with the proven dimension-free feature energy, these
are `(BNS-BDH)` and imply P2H. The target part is now a one-variable singular
circle integral rather than a vague cross-target cancellation statement.

No bound for `(TGL)` at the required Li--Liu normalization is claimed here.
