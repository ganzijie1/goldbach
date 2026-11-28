# Volterra--Exterior Low-Rank Rigidity

## Exact triangular model

The reflected Goldbach--Hankel kernel is

`C_N(X,y)=2pi [F_N(X)-F_N(y)]/[X(N-y)] 1_(y<=X)`.

On a central interval the factors `1/X` and `1/(N-y)` are bounded invertible
diagonal multipliers.  After discretization and removal of those separable
weights, the structural matrix is

`C_F(i,j)=(F_i-F_j)1_(j<i)`.

This is a triangular Volterra commutator, not a classical Hankel matrix with
entries depending only on `i+j`.  Consequently the classical AAK theorem and
standard Hankel singular-value decay do not apply directly.  This distinction
is essential; importing AAK without the conjugation would be invalid.

## Rectangle decomposition

Put `d_k=F_k-F_(k-1)`.  Direct telescoping gives

`C_F=sum_(k=1)^(n-1) d_k u_k v_k^*`,

where `u_k=1_(i>=k)` and `v_k=1_(j<k)`.  Each increment is one rank-one
rectangle.  In the Goldbach problem, `d_k` is one cell of the centered
atomic-minus-continuous measure after the square-root endpoint weight.

For `1<=k<l<=n-1`, take rows `(l-1,l)` and columns `(k-1,k)`.  The resulting
minor satisfies the exact Plucker identity

`det C_F[(l-1,l),(k-1,k)] = d_k d_l`.              `(VEM)`

More generally, if `j_1<j_2<i_1<i_2`, then

`det[(F_(i_a)-F_(j_b))]_(a,b=1,2)
 =(F_(i_2)-F_(i_1))(F_(j_2)-F_(j_1))`.

Thus the exterior square directly measures products of separated increments,
without repeated-label terms.

## Exact and quantitative rigidity

Identity `(VEM)` proves

`rank C_F<=1  iff  at most one d_k is nonzero`.

If `E_2=||wedge^2 C_F||_HS^2`, then the selected minors give

`E_2 >= sum_(k<l)|d_k d_l|^2`.                     `(VER)`

Let `m=max_k|d_k|`, attained at `k_0`.  It follows that

`sum_(k!=k_0)|d_k|^2 <= E_2/m^2`.                  `(VSP)`

Hence the abstract rank-one escape in the fermionic audit is much narrower
for this operator: a near-rank-one triangular commutator forces its centered
increment sequence to be quantitatively close to one-sparse.

## Goldbach scale of the surviving spike

The endpoint feature estimate, applied symmetrically, gives for every
`1<=t<N`

`||a_t|| ||a_(N-t)|| <= C/N`.

One atomic Goldbach term therefore has operator norm at most

`C Lambda(t)Lambda(N-t)/N <= C log^2(N)/N`.

Against the projected-R scale

`delta_N=sqrt(S(N)/N) log^(3/2)(N)`,

the ratio is

`O(sqrt(log N)/(sqrt(S(N))sqrt(N)))=o(1)`.

A unit cell of the continuous model has the same `O(S(N)/N)` scale.  Thus
the one-sparse endpoint selected by exact rank-one rigidity is individually
too small to violate projected R for large `N`.

## Remaining quantitative connector

This does not yet finish the low-rank branch.  Inequality `(VSP)` controls the
`l2` mass of all nondominant increments, while a naive rank-one rectangle
triangle inequality charges their `l1` mass and loses a dimension factor.
The missing deterministic/arithmetic connector is a weighted estimate of the
form

`||sum_(k!=k_0)d_k u_k v_k^*||
 <= C_N (sum_(k!=k_0)|d_k|^2)^(1/2)`,              `(VLC)`

with `C_N` small enough after the Hardy weights, or a multiscale version that
charges separated rectangles through `(VER)` instead of absolute values.
Together, `(VLC)`, the one-cell bound and a sufficiently small exterior
energy would close the fermionic low-rank branch.

The exact identities and rigidity statement are verified in
`verify_volterra_exterior_rigidity.py`.  Related AAK results concern genuine
Hankel operators; see [Pushnitski--Yafaev on sharp Hankel singular values](https://arxiv.org/abs/1412.0551)
and [Lacroce--Panangaden--Rabusseau on the limits of extending AAK](https://arxiv.org/abs/2206.00172).

### Why a single-cell stability constant is false

A direct finite-dimensional stress test compares the Frobenius distance of
`C_F` to the best unrestricted rank-one matrix with its distance to the best
single-jump rectangle.  The largest sampled ratios are:

| dimension | 8 | 16 | 32 | 64 | 128 |
|---:|---:|---:|---:|---:|---:|
| ratio | 5.23 | 7.73 | 11.13 | 15.87 | 22.54 |

The extremizer in every case is two adjacent jumps, and the growth is about
`2sqrt(n)`.  Therefore a dimension-free stability theorem with one cell is
false.  This is geometric collinearity of neighboring rectangles, not a
failure of `(VEM)`.

### Cluster concentration replacement

Short adjacent clusters are harmless at a larger deterministic scale, so the
right replacement is localization rather than one-cell approximation. Put
`w_k=|d_k|^2`, `W=sum_k w_k`, and

`E_L=sum_(j-k>=L) w_k w_j`.

A weighted averaging identity gives

`sum_k w_k sum_(|j-k|>=L)w_j = 2E_L`.

Hence some center `k_0` satisfies

`sum_(|j-k_0|>=L)w_j <= 2E_L/W`.                   `(VCC)`

Thus all but `2E_L/W` of the squared increment mass lies in one interval of
length `2L-1`.  Every term in `E_L` is one of the selected exterior minors,
so the fermionic energy controls this localization exactly.

This produces a sharper two-part connector. Choose
`L=o(sqrt(N/log N))`; the trivial bound for a central block of `2L` cells is
`O(L log^2 N/N)=o(delta_N)`. It remains to assemble the outside mass in
`(VCC)` using the Hardy rectangle Gram matrix. This avoids the false
dimension-free single-cell statement and replaces it by a multiscale
cluster estimate whose main block is already subthreshold.

For the normalized unweighted model `A(d)=C_F(d)/n`, Cauchy--Schwarz gives
the deterministic estimate

`||A(d)|| <= ||A(d)||_HS <= sqrt(n)||d||_2/2`.       `(VLA)`

Indeed, each interval sum is bounded by its length times the increment
square sum, and for a fixed increment there are at most `n^2/4` crossing
intervals, each of length at most `n`. Central Hardy weights change only the
absolute constant. Applying `(VLA)` to the mass outside the interval from
`(VCC)` gives

`||A(d_out)|| <= sqrt(n E_L/(2W))`.                 `(VFC)`

Consequently a concrete sufficient condition for the low-rank branch is

`E_L=o(delta_N^2 W/N)`

for some `L=o(sqrt(N/log N))`, after the physical Goldbach normalization is
inserted. The short cluster is then `o(delta_N)` by the trivial cell bound,
and `(VFC)` makes the outside part `o(delta_N)`. This is a distance-truncated
antisymmetric four-prime energy, strictly more structured than the full
Hilbert--Schmidt target.

The stress test is reproduced by `explore_volterra_rankone_stability.py`.

### Arithmetic scale audit of `(VFC)`

The sufficient condition is algebraically correct but too strong on raw unit
Goldbach cells. Using the actual von Mangoldt atoms, coprimality restriction,
singular-series model and normalized increments of `F_N`, with
`L=floor(sqrt(N/log N))`, gives:

| N | L | `E_L/(delta_N^2 W/N)` | far-pair fraction |
|---:|---:|---:|---:|
| 1,000 | 12 | 8.75 | 0.9660 |
| 10,000 | 32 | 66.71 | 0.9880 |
| 100,000 | 93 | 614.91 | 0.9972 |

The ratio moves rapidly in the wrong direction. Squaring individual cell
increments retains the negative continuous model on almost every empty cell
and the sparse positive atoms separately; it discards the cumulative
arithmetic cancellation before the Hardy operator can use it. Therefore raw
unit-cell `(VFC)` is rejected as a proof route.

The exact minor and cluster identities remain valid. A potentially useful
variant must first aggregate or nonorthogonally compress increments at Hardy,
Mellin or wavelet scales and only then form exterior products. That weighted
multiresolution version returns to the genuine interval Goldbach-discrepancy
problem; it is not supplied by the algebraic rigidity theorem.

### Mesoscopic block window

Block aggregation passes the same scale diagnostic. Let `B` consecutive unit
increments be summed before squaring, let `n_B=ceil(N/B)`, and write `W_B`
and `E_B` for the block squared mass and its separated pair energy. The
normalized assembly condition becomes

`E_B=o(delta_N^2 W_B/n_B)
    =o(delta_N^2 W_B B/N)`.                         `(BVFC)`

For a central interval of length `B=N^(1/2+o(1))`, Brun--Titchmarsh for the
prime terms and the elementary prime-power count give

`sum_(k in I)Lambda(k)<<B`.

Since `Lambda(N-k)<=log N` and each reflected feature pair has norm `O(1/N)`,
one block has operator norm `O(B log N/N)`. Choosing

`B_N=sqrt(N)(log N)^theta`, `0<theta<1/2`,

makes its ratio to `delta_N` at most
`O((log N)^(theta-1/2))=o(1)` (uniform positivity of the singular series is
used). Thus there is a genuine window in which aggregation occurs before the
exterior square while each possible dominant block remains subthreshold.

Using representative block sizes near `sqrt(N)(log N)^(1/4)` gives:

| N | B | blocks | `(BVFC)` ratio | far-pair fraction |
|---:|---:|---:|---:|---:|
| 1,000 | 32 | 33 | 0.120 | 0.913 |
| 10,000 | 128 | 80 | 0.417 | 0.955 |
| 100,000 | 512 | 197 | 0.858 | 0.983 |

These ratios are below one but increase over the tested range, so they are
compatibility evidence only. In the generic many-block regime
`E_B` is comparable to `W_B^2/2`; a clean arithmetic candidate is therefore

`W_B=o(delta_N^2 B_N/N)`.                          `(BFM)`

This is a fixed-target mesoscopic mean square for centered Goldbach counts
over the split variable. No audited theorem currently proves `(BFM)` for
every even `N`. The contribution of the exterior route is to identify the
balanced block scale and the exact mean-square threshold, not to supply the
missing prime correlation.

One scale is not a complete operator decomposition. Zero-sum oscillations
inside every block create horizontal and vertical strips invisible to the
block masses. Thus `(BFM)` is not sufficient by itself. The existing path-
Laplacian estimate `(PLHF)` already removes frequencies above
`K=(log N)^(1+epsilon)`. After exact model and normalization matching, `(BFM)`
is a candidate low-frequency input to pair with `(PLHF)`, but its Fejer
window reaches `N/B_N` frequencies, far more than the polylogarithmic family
that remains. It is therefore stronger than the minimal low-mode target.

### Relation to the existing multiscale frontier

For a fixed even target `N`, define the centered block mass

`D_I=sum_(n in I)Lambda(n)Lambda(N-n)-model_I`.

Up to the explicit square-root endpoint and Hardy normalizations, `W_B` is
`sum_(I in D_B)|D_I|^2`. It is therefore one selected split-variable scale of
the multiscale energy `(MS-G)` and the split half of `(P2H)`. It is strictly
weaker than full slow-S input in three respects: only one target `N`, one
mesoscopic scale `B_N`, and the projected fixed-total channel are retained.

It is still outside current theorems. Variational BDH concerns a linear prime
error and averages moduli; Li--Liu's additive fourth moment averages target
coefficients and lacks the fixed-`N` block model; almost-all short-interval
Goldbach theorems permit the selected `N` to be exceptional. Opening `W_B`
produces the same four-von-Mangoldt fixed-total correlation, but with a much
more specific block kernel than the full Hilbert--Schmidt target.

### Shifted partitions and the Fejer interface

On a cyclic discretization of length `M` divisible by `B`, let `W_(B,r)` be
the sum of squared block masses for the partition shifted by `r`,
`0<=r<B`. Every cyclic interval of length `B` occurs once among all shifted
partitions, so

`(1/B)sum_(r=0)^(B-1)W_(B,r)
 =(1/B)sum_(a=0)^(M-1)|sum_(j=0)^(B-1)d_(a+j)|^2`.  `(BSP)`

Hence some shift is no larger than this sliding Selberg energy. If
`D_m=sum_n d_n exp(-2pi i mn/M)` and
`K_B(m)=sum_(j=0)^(B-1)exp(-2pi i mj/M)`, Parseval gives

`RHS(BSP)=(1/(MB))sum_m |D_m|^2 |K_B(m)|^2`.         `(BFE)`

The block target `(BFM)` is therefore a Fejer-weighted low-frequency theorem
for the fixed-target split residual. This places it exactly inside the
hyperuniform multiscale interface: it asks for cancellation before taking
absolute squares, at frequencies `|m|/M` up to about `1/B`. Boundary cells
only add the already-subthreshold endpoint terms.

Neither the RH Goldbach-covering result nor variational BDH gives `(BFE)`.
The former averages different target coefficients; the latter averages
moduli and concerns a linear prime error. The identity does, however, show
that the partition may be shifted optimally and that no particular grid
alignment is part of the conjectural input.

The closest additional source checks also miss the quantifiers:

- [Harm, *On the Goldbach problem with restricted primes*](https://arxiv.org/abs/2605.19566)
  treats three primes and restricts one small summand;
- [Cully-Hugill--Dudek, *An explicit mean-value estimate for the PNT in intervals*](https://arxiv.org/abs/2206.00433)
  obtains Goldbach numbers in short intervals of the target variable;
- [Coppola, *On the Modified Selberg Integral*](https://arxiv.org/abs/1006.1229)
  averages short sums of a linear arithmetic function over interval centers.

None gives a block square sum for the fixed-target product
`Lambda(n)Lambda(N-n)` with its singular-series centering.

### Circle-method form

Let `e(x)=exp(2pi i x)` and

`S_N(alpha)=sum_(n<N)Lambda(n)e(n alpha)`.

For the unweighted fixed-total residual, the discrete Fourier coefficient in
the split variable is exactly

`D_m=int_0^1 S_N(alpha-m/N)S_N(alpha)e(-N alpha)d alpha
      -model_m`.                                      `(BFC)`

Indeed, integration imposes `n+k=N`, while the frequency shift contributes
`e(-mn/N)`. The square in `(BFE)` therefore opens into a centered shifted
four-prime correlation, but only for low shifts `|m|` of order at most
`N/B_N=sqrt(N)(log N)^(-theta)` and with the Fejer weight.

The zero shift `m=0` already contains the total fixed-`N` Goldbach error.
Thus `(BFM)` cannot follow from a theorem that permits the selected target to
be exceptional. A usable analytic input is a fixed-target, low-shift fourth
moment for `(BFC)` with the exact major-arc model. This is the circle-method
equivalent of the mesoscopic exterior target.

The same necessity is visible directly. With `n_B` blocks,

`|sum_I D_I|^2 <= n_B sum_I|D_I|^2 = n_B W_B`.

Since `n_B=N/B+O(1)`, `(BFM)` forces the normalized total fixed-target error
to be `o(delta_N)`. Therefore any proof of `(BFM)` already contains a
pointwise binary-Goldbach theorem at the selected even `N`; an average over
targets, moduli, or interval centers cannot supply it without a new
de-exceptionalization argument.

The scale audit is reproduced by `explore_volterra_increment_energy.py`.

## Verdict

Exterior algebra classifies exact low rank and yields a valid cluster
concentration theorem. Raw unit-cell `(VFC)` fails, but mesoscopic aggregation
at `B_N=sqrt(N)(log N)^theta`, `0<theta<1/2`, is scale-compatible and reduces
the coarse branch to `(BFM)`. This is a stronger-than-minimal fixed-target
interval binary-prime mean square that still needs `(PLHF)` for intrablock
oscillations, not a proof of the spectral target.

A broader factor-structure scan reinforces the caveat. With `theta=1/4`,
the `(BVFC)` ratios at
`N=2000,5000,10000,20000,50000,100000,200000,510510` are

`0.067, 0.296, 0.321, 0.212, 0.561, 0.735, 0.839, 1.288`.

Thus the highly composite target `510510` already crosses one. Taking
`theta=0.4` lowers the sampled ratios at
`N=10000,100000,200000,510510` to
`0.216,0.605,0.547,0.689`, but the deterministic block margin then decays
only as `(log N)^(-0.1)`. There is no numerical basis for a uniform theorem;
the test establishes only that block aggregation removes the immediate scale
contradiction present at unit resolution.
