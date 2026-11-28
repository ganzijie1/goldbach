# Triangle Thickening and the Deconvolution Barrier

## 1. Fourier diagonalization of a thickened product fiber

Let `X` be a finite abelian group of order `N`, let `T_rho` be arbitrary
operators, and let `w:X->C`.  Define

`Q_w=sum_(rho,sigma,tau)`
` w(rho sigma tau) T_rho tensor T_sigma tensor T_tau`. `(TD1)`

With

`what(chi)=sum_(g in X)w(g)conjugate(chi(g))`,

`S_chi=sum_(rho in X)chi(rho)T_rho`,                   `(TD2)`

Fourier inversion gives the exact factorization

`Q_w=N^(-1)sum_chi what(chi) S_chi^(tensor 3)`.        `(TD3)`

For the exact product-one selector `delta_1`, every Fourier multiplier is
one:

`Q_(delta_1)=N^(-1)sum_chi S_chi^(tensor 3)`.          `(TD4)`

Thus thickening does not alter the hard tensor blocks; it only multiplies
them by the link spectrum `what(chi)`.

## 2. Link spectrum and a lazy thickening

Fixing one vertex, the weighted link is

`L_(w,rho)(sigma,tau)=w(rho sigma tau)`.               `(TD5)`

Its singular values are exactly `|what(chi)|`, up to the Fourier
normalization convention.  In particular, take

`w_epsilon=(1-epsilon)delta_1+epsilon u`,
`u(g)=N^(-1)`.                                         `(TD6)`

Then

`what_epsilon(1)=1`,
`what_epsilon(chi)=1-epsilon`, `chi!=1`,               `(TD7)`

so every nonconstant link mode has gap `epsilon`.  At the tensor level,

`Q_(w_epsilon)=(1-epsilon)Q_(delta_1)+epsilon Q_u`.    `(TD8)`

This is an exact identity, not an estimate.

## 3. Deconvolution restores the suppressed exponent

Suppose `what(chi)!=0` for every `chi` and let `v*w=delta_1`.  Then

`vhat(chi)=what(chi)^(-1)`.                            `(TD9)`

Since every Fourier coefficient is bounded by the `ell^1` norm,

`||v||_1>=max_chi |what(chi)|^(-1)`.                  `(TD10)`

Hence a thickening that suppresses all nonconstant modes to size at most
`lambda` costs at least `lambda^(-1)` when the exact fiber is recovered.
For `(TD6)`, equality is visible directly:

`Q_(delta_1)=[Q_(w_epsilon)-epsilon Q_u]/(1-epsilon)`. `(TD11)`

Choosing a power-saving link multiplier cannot create a net power saving
unless the coefficient family is known to avoid the modes on which the
inverse is large.  Such avoidance is precisely a new arithmetic holonomy
statement.

## 4. The normalized expander-mixing ceiling

Even a perfectly mixing dense triangle complex gives only the generic
normalized `L^2` scale.  For a scalar field `E` with unnormalized
`||E||_2=1`, the normalized vertex norm is `N^(-1/2)`.  A three-linear
mixing inequality therefore restores to the unnormalized bound

`N^2(N^(-1/2))^3=N^(1/2)`.                            `(TD12)`

The subgroup example from the Gauss-ambiguity audit realizes the sharper
coherence-dependent obstruction.  If `K` has order `L`,
`mu=L^(-1/2)` and `E=mu(1_K-delta_1)`, then

`||E||_2<1`, `||E||_infinity=mu`,

`(E*E*E)(1)=mu^3(L-1)(L-2) asymp mu^(-1)`.            `(TD13)`

With only the proved Gauss coherence `mu=q^(-3/10+o(1))`, this abstract
ceiling is `q^(3/10+o(1))`, far above `(GACT3)`.  To reduce the generic
mixing loss in `(TD12)` to constant size would require nonconstant link
multipliers `lambda<=N^(-1/2)`.  By `(TD10)`, exact-fiber deconvolution then
costs at least `N^(1/2)`, cancelling the gain.

## 5. Consequence for the spectral program

Triangle thickening is a valid reorganization but not a source of the
missing `q^(1/10)` arithmetic saving.  A successful thickened argument must
prove that the actual Gauss-rotated interval coefficients have negligible
mass on precisely the small-multiplier modes.  Fourier factorization
`(TD3)` shows that this is equivalent to a coefficient-sensitive estimate
for the blocks `S_chi^(tensor 3)`, hence to `(LHTG)/(GACT3)` rather than to
ordinary link expansion.

OpenAI Euclidean placement can record the multiplier mode and Strassen
direct sums can package all modes, but an asymptotic root does not remove
the reciprocal deconvolution price in `(TD10)`.

## 6. Verification and status

`verify_triangle_thickening_deconvolution.py` checks `(TD3)--(TD11)` for
random scalar and matrix operator families on cyclic groups, compares the
complete link singular spectrum with `|what|`, and verifies the subgroup
scaling `(TD13)`.

This audit rules out exponent-free recovery from generic thickened-link
mixing.  It does not prove `(LHTG)`, `(GACT3)`, `(TIF6)` or the Li--Liu
spectral hypothesis.
