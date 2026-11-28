# Gauss--Hankel Unitarity and the Weighted Principal-Angle Spectrum

## 1. The aggregate Gauss--Hankel transform is exactly unitary

Let `X=widehat(F_q^*)`, `N=q-1`, and define

`H_lambda(eta,zeta)=N^(-1)tau(eta zeta)`
`                       *conjugate((eta zeta)(lambda))`. `(GH1)`

Character orthogonality gives

`sum_zeta tau(eta zeta)conjugate(tau(eta' zeta))`
` =N^2 1_(eta=eta')`.                                  `(GH2)`

Indeed, opening the two Gauss sums forces their additive variables to be
equal, after which the remaining multiplicative character sums to zero
unless `eta=eta'`.  Therefore

`H_lambda H_lambda^*=I_X`.                             `(GH3)`

The matrix is also symmetric.  Its generic entries have modulus
`sqrt(q)/N`, while the unique principal-product entry in each row has
modulus `1/N`.  Thus it is an exact unitary and an almost complex-Hadamard
matrix, not merely a bounded arithmetic kernel.

## 2. Product aggregation is a coisometry

For a Mellin triple `alpha=(chi_1,chi_2,chi_3)`, put
`eta_alpha=chi_1chi_2chi_3`.  Define

`(Bz)(eta)=N^(-1)sum_(eta_alpha=eta)z(alpha)`.          `(GH4)`

Every product fiber has `N^2` elements, so

`BB^*=I_X`.                                             `(GH5)`

Unitarize the exceptional principal Kloosterman multiplier and put
`a_alpha=prod_i tilde m_(chi_i)`, `A=diag(a_alpha)`.  The generic full
nonzero-twist Mellin tensor is

`K_lambda=A B^*H_lambda B A`.                          `(GH6)`

Hence it is a rank-`N` partial isometry: its nonzero singular values are
all one.  The actual factors `m_1=q^(-1)` and the `t=0` row create explicit
principal-character hyperplanes and a rank-one term; they are the
previously separated degenerate channels.

Equation `(GH6)` explains why an ordinary Strassen spectral point cannot
produce decay before interval compression.  The full generic tensor has a
flat nonzero singular spectrum.

## 3. Interval compression is a weighted bilinear angle

Let `E_I=M^(tensor 3)P_I^(tensor 3)` be the interval Mellin isometry and
include the twist orbit in the diagonal unitary `D_lambda`.  Put

`L_lambda=B A D_lambda E_I`.                            `(GH7)`

Up to the explicit degenerate terms, the restricted flattening is exactly

`M_(lambda,I)=L_lambda^T H_1 L_lambda`.                `(GH8)`

Take a thin singular-value decomposition

`L_lambda=R Sigma Q^*`.                                `(GH9)`

Then the nonzero singular values of `M_(lambda,I)` are those of

`Sigma K Sigma`, `K=R^T H_1R`.                        `(GH10)`

The unweighted matrix `K` is a bilinear principal-angle operator between
the aggregate image and its Gauss--Hankel transport.  The factors `Sigma`
record how strongly each direction is reached by the interval compression.
Both are indispensable.

## 4. Bare Euclidean angles are the wrong target

Let `V_I` be the additive cubic row map, so that

`M_(lambda,I)=V_I^TD_lambda V_I`.

Writing `V_I=R Sigma Q^*` gives the same weighted-angle form.  Direct
diagnostics at `lambda=1`, `H=round(q^(1/5))`, are:

| `q` | `H` | `||R^TD_lambda R||` | `||M||/||V||^2` | `q^2||V||^2` | `q^2||M||` |
|---:|---:|---:|---:|---:|---:|
| 1009 | 4 | 0.998672 | 0.192681 | 16.1581 | 3.11337 |
| 5003 | 5 | 0.999818 | 0.124986 | 19.8136 | 2.47642 |
| 10007 | 6 | 0.999598 | 0.075687 | 22.2958 | 1.68750 |

Thus the bare subspaces contain an almost perfectly aligned direction.
A theorem asserting `||R^TD_lambda R||=o(1)` is false even in these finite
sections.  The aligned direction has insufficient singular weight to
dominate `(GH10)`; the actual saving is weighted.

This distinguishes the two roles in the tensor program:

1. OpenAI Euclidean placement identifies `R` and the shared aggregate wire;
2. the contractive/Strassen replacement must retain `Sigma` and estimate
   their joint holonomy.

Discarding `Sigma` strengthens the target in the wrong direction.

## 5. A dyadic weighted-holonomy criterion

Partition the singular values into dyadic bins `P_j`, and let `s_j` be the
upper endpoint of bin `j`.  Since `K` is complex symmetric, the standard
block Schur test gives

`||Sigma K Sigma||`
` <=4 max_j sum_k s_j s_k ||P_j K P_k||`.              `(GH11)`

Consequently the following coefficient-uniform theorem implies `(TSF6)`:

`max_j sum_k (q s_j)(q s_k)||P_j K P_k||<<q^epsilon`. `(WGH)`

This is the **weighted Gauss--Hankel holonomy theorem**.  It allows a
near-unit angle on low-weight bins and asks for cancellation only where the
two singular weights can contribute at the target scale.  It is weaker and
better aligned than a uniform principal-angle gap.

The Schatten-four target `(NTS4)` is the positive fourth moment of the same
weighted matrix `Sigma K Sigma`.  Thus `(WGH)` and `(NTS4)` are two
norm-sensitive formulations of the same remaining interaction; neither is
visible to the ordinary scale-free asymptotic spectrum.

## 6. Verification and status

`verify_gauss_hankel_weighted_angle.py` checks `(GH2)--(GH6)` over sampled
prime fields, verifies the weighted SVD identity `(GH10)` for random
compressions, and checks the block Schur estimate `(GH11)`.

The finite diagnostics falsify a bare-angle route but support the weighted
one.  They do not prove `(WGH)`, `(NTS4)`, `(TSF6)` or the Li--Liu spectral
hypothesis.
