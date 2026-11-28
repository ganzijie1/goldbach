# Fourth-Moment Minor Arcs to P2H Audit

## 1. The new fourth-moment input

Huixi Li and Zhixin Liu prove the following under the quasi-Riemann
hypothesis `(Q_Theta)` for every fixed `1/2<=Theta<11/12`:

`int_(minor arcs)|S_w(alpha)|^4 d alpha
 <<_(w,Theta) X^(5/2)(log X)^100`.                    `(1.1)`

Dirichlet GRH is the special case `Theta=1/2`, so the theorem is available
under the standing assumption in this project. Additive orthogonality gives
the exact coefficient identity

`sum_n |R_(+,minor)(n;X)|^2
 =sum_h |R_(-,minor)(h;X)|^2
 =int_(minor arcs)|S_w(alpha)|^4 d alpha`.             `(1.2)`

This is materially closer to P2H than a scalar Goldbach average: it is a
four-von-Mangoldt energy and controls all target coefficients in mean square.

Primary source:

- H. Li and Z. Liu, *Fourth moments of prime exponential sums and exceptional
  sets for sums and differences of primes*,
  https://arxiv.org/abs/2610.26756

## 2. What follows immediately

Sampling only targets `n=qN` cannot increase the coefficient energy. Hence

`sum_q |R_(+,minor)(qN;X)|^2
 <=X^(5/2)(log X)^100`.                               `(2.1)`

This is an unconditional implication of their theorem once `(Q_Theta)` is
assumed. It is an `L2` target-row-mass estimate. It does not select a single
target and it does not sum partial endpoint convolutions.

There is also an exact spectral consequence. For a zero-mean row-mass vector
`r=(r_1,...,r_R)`, let `L_R` be the path Laplacian with eigenvalues

`0=lambda_0<lambda_1<=...<=lambda_(R-1)`.

Writing `Pi_(>=K)` for projection onto modes `K,...,R-1`,

`||Pi_(>=K)r||_(H^-1)^2
 <=lambda_K^(-1)||r||_2^2
 <=[4sin^2(pi K/(2R))]^(-1)||r||_2^2`.                `(HF-1)`

Thus an unweighted fourth-moment estimate supplies a quantitative bound for
the high target-frequency part after the arithmetic coefficient has been
identified with the jointly centered row mass. Whether that bound is
`o(S(N)^2)` still depends on the block normalization and cutoff; the published
`X^(5/2)` scale is not automatically small enough.

## 3. Why it does not prove P2H

### 3.1 The inverse Laplacian is singular at low frequency

The full target term is

`||r||_(H^-1)^2=sum_(k=1)^(R-1)|rhat_k|^2/lambda_k`.  `(3.1)`

Since `lambda_1 asymp R^(-2)`, an unweighted `L2` theorem can lose `R^2` on
the lowest mode. The estimate `(1.1)` supplies no cancellation between
neighboring targets `qN` that would remove this loss. The high-frequency
bound `(HF-1)` becomes useful only after the low modes have been handled by a
separate argument.

Equivalently, the desired coefficient theorem is a fourth moment with a
singular target-resolvent multiplier concentrated near the resonances
`N alpha in Z`, not the unweighted integral in `(1.1)`.

### 3.2 Full convolution is not split-prefix energy

`R_(+,minor)(n;X)` is the coefficient of the full smoothed convolution. The
horizontal P2H term contains every partial convolution

`sum_(m<=y)[Lambda(m)Lambda(n-m)-model_n(m)]`,          `(3.2)`

squared and summed over `y` and `n=qN`. Passing from the full coefficient to
all cutoffs requires a maximal/variational bilinear fourth-moment theorem.
The factor-`C` barrier in `variational-bdh-to-p2h-audit.md` shows that even
ordinary interval variation is not automatically strong enough for the
path `H^-1` energy.

### 3.3 The centering and smoothing must match

The paper separates major and minor arcs for a fixed smooth weight. P2H uses
the exact `D_N+K_N` subtraction, both Toeplitz and Hankel sheets, and a family
of finite-window blocks. Before `(2.1)` can be inserted into P2H, one must
prove that the paper's major coefficient and smoothing tails reproduce that
exact model to the required block-summable error. This matching is not part
of the published theorem.

### 3.4 Mean square permits exceptional fixed targets

The theorem proves a square-root-size exceptional set, not the every-even-`N`
claim. The surviving Li--Liu spectral hypothesis is itself an every-`N`
operator assertion. An average over target integers therefore cannot close
its lowest target mode.

## 4. The precise strengthened input

Two additions to `(1.1)` would meet the graph route:

1. a target-resolvent-weighted fourth moment controlling the path/cycle
   multiplier `lambda^(-1)` after sampling `n=qN`;
2. a bilinear endpoint-cutoff version controlling the partial sums `(3.2)`
   with the exact major-arc/zero centering.

In coefficient form this is the `(BNS-BDH)` condition of
`variational-bdh-to-p2h-audit.md`. In frequency form it is a parity-sensitive
fourth moment with the graph Green kernel inserted. These are two expansions
of the same negative-Sobolev covariance, not separate conjectures.

## 5. Verdict

The Li--Liu fourth-moment theorem supplies the unweighted target `L2` input
and, through `(HF-1)`, an explicit bound for modes above any chosen spectral
cutoff after model matching. The known scale need not make those modes
negligible in every P2H block. It does **not** control the singular low target
modes or the split-prefix energy, so it does not prove P2H or slow S.

This narrows the arithmetic frontier from an unrestricted fourth moment to a
low-frequency, graph-resolvent-weighted, partial-convolution fourth moment.
