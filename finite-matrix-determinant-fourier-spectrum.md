# Finite Matrix Determinant Fourier Spectrum

## 1. Exact local transform

Let `p` be prime, let `e_p(x)=exp(2 pi i x/p)`, and use the entrywise pairing

`<Y,X>=y_11 x_11+y_12 x_12+y_21 x_21+y_22 x_22`.   `(MDF1)`

For `delta in F_p^*`, define the Fourier transform of the determinant fiber

`F_delta(Y)=sum_(X in Mat_2(F_p), det X=delta)e_p(<Y,X>).` `(MDF2)`

Add a Lagrange multiplier for the determinant constraint:

`F_delta(Y)=p^(-1)sum_(t in F_p)e_p(-t delta)`

` *sum_(a,b,c,d)e_p(t(ad-bc)+y_11a+y_12b+y_21c+y_22d).` `(MDF3)`

For `t!=0`, the two bilinear Gaussian sums factor exactly as

`sum_(a,d)e_p(tad+y_11a+y_22d)=p e_p(-y_11y_22/t)`,

`sum_(b,c)e_p(-tbc+y_12b+y_21c)=p e_p(y_12y_21/t)`. `(MDF4)`

Consequently

`F_delta(Y)=p^3 1_(Y=0)`

` +p sum_(t!=0)e_p(-delta t-det(Y)/t)`.               `(MDF5)`

After `t -> -t`, this gives the rank decomposition

`F_delta(Y)=p^3-p`,                  if `Y=0`,

`F_delta(Y)=-p`,                     if `rank(Y)=1`,

`F_delta(Y)=p Kl_p(delta,det Y)`,    if `rank(Y)=2`,  `(MDF6)`

where

`Kl_p(A,B)=sum_(t!=0)e_p(At+B/t)`.                   `(MDF7)`

The zero value agrees with the exact fiber size

`#SL_2(F_p)=p(p^2-1)`.                               `(MDF8)`

## 2. Spectral scales and multiplicities

There are

`(p^2-1)(p+1)`                                      `(MDF9)`

rank-one matrices and

`p(p-1)^2(p+1)`                                     `(MDF10)`

invertible matrices.  Every nonzero determinant fiber has size `(MDF8)`.
The exact Kloosterman second moment is

`sum_(D!=0)|Kl_p(delta,D)|^2=p^2-p-1`.               `(MDF11)`

Together, `(MDF6)--(MDF11)` give Parseval:

`sum_Y |F_delta(Y)|^2=p^4 #SL_2(F_p)=p^5(p^2-1)`.   `(MDF12)`

Weil's bound gives, on the regular rank-two channel,

`|F_delta(Y)|<=2p^(3/2)`.                            `(MDF13)`

After normalization by the fiber mass `p(p^2-1)`, the regular multiplier is
at most

`2sqrt(p)/(p^2-1)=2p^(-3/2)(1+O(p^(-2)))`.          `(MDF14)`

The rank-one multiplier is exactly `-1/(p^2-1)`.  Thus the local spectrum
splits into one mass mode, an explicit singular rank-one channel, and a
Kloosterman-controlled regular channel.

## 3. Relation to the matrix-space Motohashi route

The three branches in `(MDF6)` are the finite-field shadow of the orbit
decomposition in Han Wu's matrix-space formula:

1. `Y=0` is the total-mass/polar mode;
2. `rank(Y)=1` is an explicit degenerate matrix orbit;
3. `rank(Y)=2` is the regular orbit carrying Kloosterman oscillation.

This supplies a concrete good-prime local candidate for the test-transfer
lemma `(MST)` in `matrix-space-motohashi-wraparound-route.md`.  At a prime
`p` not dividing the integer determinant `hq`, one can impose a fixed unit
determinant and know its complete additive spectrum exactly, rather than
treating the matrix incidence as an arbitrary tensor.

It is not the conductor-prime model.  At `p=q`, the determinant equation

`det X=hq`                                             `(MDF15)`

reduces to `det X=0 (mod q)`.  The quotient `h` is visible only at the next
`q`-adic layer (or deeper when `q|h`).  The required conductor test is a
valuation-one shell such as

`det X in q Z_q^x`,                                   `(MDF16)`

with the residue of `det X/q` retained.  Its finite approximation lives at
least on `Mat_2(Z/q^2 Z)`, not on the nonzero determinant fibers in
`Mat_2(F_q)`.  Diagonalizing `(MDF16)` is a separate local obligation.

## 4. The weighted theorem still required

The Ratios test is not the flat fiber indicator.  It carries linked Euler
weights, smooth dyadic cutoffs, primitive conductor projectors and the two
Mobius signs.  For

`F_(delta,w)(Y)=sum_(det X=delta)w(X)e_p(<Y,X>)`,     `(MDF17)`

an arbitrary weight can concentrate on one matrix and destroy every saving.
The useful local theorem must exploit the actual linked factorization of
`w`, project out the zero and rank-one channels explicitly, and retain a
regular rank-two bound compatible with the global `l2` coefficient energy.

Nor may `(MDF14)` simply be multiplied over all primes.  CRT tensorization
is exact only for the finite local test, while the integer support and the
growing ramification set determine whether the resulting adelic Schwartz
norm is affordable.  This is precisely the uniform-test-norm obligation in
`(MST)`.

Accordingly, `(MDF6)` proves a new good-prime local spectral
diagonalization and identifies both the weighted extension and the distinct
valuation-one conductor shell that remain.  It does not prove `(MST)`, the
fixed-conductor Ratios remainder or the projected Li--Liu hypothesis.

## 5. Verification

`verify_finite_matrix_determinant_fourier.py` checks `(MDF3)--(MDF12)` in
exact cyclotomic arithmetic for every determinant and every dual matrix over
`F_2,F_3,F_5,F_7`.  It also checks the rank multiplicities and second-moment
identities on a wider prime grid.
