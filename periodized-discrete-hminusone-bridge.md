# Periodized Discrete H-minus-One Bridge

## 1. Graph divergence factorization

Let `G=(V,E)` be a finite connected graph with an arbitrary orientation and
incidence matrix `B`. Give every edge a conductance `c_e>0`, and put

`C=diag(c_e)`, `L_G=B C B^*`.                          `(1.1)`

Let `mu=(mu_v)` be a real signed source with `sum_v mu_v=0`. For any flow
`F` satisfying

`B F=mu`,                                              `(1.2)`

and any compact operator field `K_v`, discrete integration by parts is

`sum_v mu_v K_v=sum_e F_e(K_(head(e))-K_(tail(e)))`.   `(1.3)`

For every Schatten norm `S_p`, `1<=p<=infinity`, consequently

`||sum_v mu_v K_v||_(S_p)
 <=[sum_e |F_e|^2/c_e]^(1/2)
   [sum_e c_e||K_(head(e))-K_(tail(e))||_(S_p)^2]^(1/2)`. `(1.4)`

The minimum flow energy is

`min_(BF=mu)sum_e |F_e|^2/c_e=mu^*L_G^+mu`,           `(1.5)`

attained by `F=C B^*L_G^+mu`. Define

`||mu||_(H^-1(G,c))^2=mu^*L_G^+mu`,

`D_G^(p)(K)=sum_e c_e||K_(head(e))-K_(tail(e))||_(S_p)^2`. `(1.6)`

Then

`||sum_v mu_vK_v||_(S_p)
 <=||mu||_(H^-1(G,c)) D_G^(p)(K)^(1/2)`.              `(GH-1)`

For nonzero total mass `m`, choose a base vertex `v_0`, apply `(GH-1)` to
`nu=mu-m delta_(v_0)`, and add `|m|||K_(v_0)||_(S_p)`.

This is an operator-valued graph Beckmann inequality. It uses a scalar
arithmetic flow and a deterministic Schatten-ideal feature energy; no
epsilon net or entrywise absolute summation is present.

## 2. Dimension-free rectangular scaling

Take the Cartesian grid with `R` rows and `C` columns. Give horizontal edges
conductance `1/R` and vertical edges conductance `1/C`. Suppose the operator
field is coordinatewise `1/2`-Holder on the normalized unit square:

`||K_(i,j+1)-K_(i,j)||_(S_p)^2<=L_v^2/(C-1)`,

`||K_(i+1,j)-K_(i,j)||_(S_p)^2<=L_u^2/(R-1)`.         `(2.1)`

There are `R(C-1)` horizontal and `(R-1)C` vertical edges, so exactly

`D_G^(p)(K)<=L_u^2+L_v^2`.                             `(2.2)`

The feature price is independent of both grid dimensions. This is the point
at which the Euclidean placement matters: total variation counts all cells,
whereas the squared edge increments telescope at their natural transverse
conductances.

The normalized Li--Liu Hardy feature on every central factor-two endpoint
box has precisely (2.1). The exact Gram kernel is uniformly bounded and
Lipschitz in each scalar coordinate; taking a Hilbert-space square root gives
the `1/2`-Holder vector estimate, and the rank-one trace-norm inequality
passes it to `K`. The same argument used in the projected compactness bridge
therefore gives a dimension-free `D_G^(p)(K)` on each normalized period
block. Since every rank-one feature increment has rank at most two, the
`p=1,2,infinity` versions differ by at most an absolute factor here. In
particular, `p=infinity` bounds the required operator norm directly, with no
effective-rank loss.

## 3. Explicit two-dimensional cumulative energy

The graph pseudoinverse need not be left abstract. Let `mu_(i,j)` have total
zero and define row masses

`r_i=sum_(j=1)^C mu_(i,j)`.                            `(3.1)`

First remove the row mean and route it horizontally:

`H_(i,j)=-sum_(b<=j)(mu_(i,b)-r_i/C)`, `j<C`.          `(3.2)`

Then route the row masses vertically, spread uniformly across columns:

`V_(i,j)=-(1/C)sum_(a<=i)r_a`, `i<R`.                 `(3.3)`

The resulting flow satisfies `BF=mu`. With the conductances of Section 2,

`||mu||_(H^-1(G,c))^2
 <=R sum_(i=1)^R sum_(j<C)|H_(i,j)|^2
   +sum_(i<R)|sum_(a<=i)r_a|^2`.                      `(2D-cum)`

The first term is the squared cumulative split discrepancy inside every
target row. The second is the squared cumulative error across target rows.
Interchanging rows and columns gives a second bound; the smaller orientation
may be used.

Thus the new arithmetic object is not an arbitrary matrix norm. It is one
explicit family of partial Goldbach/progression discrepancies with the
correct collective target cancellation.

## 4. Periodized Li--Liu application

On a dyadic finite-window block, use coordinates

1. target cell `q`, representing `qN`;
2. normalized endpoint split `u`;
3. Toeplitz/Hankel sheet.

After the exact `D_N+K_N` subtraction, let `mu_N` be the signed scalar cell
source and `K_N` the corresponding normalized rank-one Hardy feature. The
two sheets must be placed in one graph, with bridge edges where their local
models are jointly centered. This retains the cancellation in (2.3) of
`periodized-toeplitz-hankel-covariance.md`; separating the sheets before the
flow factorization is not allowed.

The representation can be made exact despite the atomic prime term and the
continuous model. On a common endpoint partition, retain a prime vertex and
a model vertex in each occupied cell. Give the model vertex the cell mass and
the normalized Bochner average of the feature over that cell; its product is
the exact model integral. Join the two vertices by an intra-cell edge and
join adjacent cells as above. The graph theorem allows arbitrary compact
`K_v`, so no quadrature replacement is made. Refining the partition gives
the equivalent continuous Beckmann formulation whenever the displayed
energies stay bounded.

Define the periodized two-dimensional source condition `(P2H)` by

`sum_(blocks) [
 B_b|m_b|+||nu_b||_(H^-1(G_b,c_b))
 D_(G_b)^(infinity)(K_b)^(1/2)]
 =o(S(N))`,                                            `(P2H)`

where `m_b` is the block mass, `nu_b=mu_b-m_b delta_(v_b)`, and the sum is
the same row-summable finite-window block sum used in `(RCTS)`.

By `(GH-1)`, block Schur summation, and the proved remote-tail localization,

`(P2H) => ||T_N||=o(S(N))`.                            `(4.1)`

This is a new scalar sufficient route to slow S. It is not claimed proved
arithmetically. Its advantage over `(PCB-RE)` is that the missing input is a
quadratic scalar flow energy with an explicit cumulative upper bound
`(2D-cum)`, rather than a completely bounded estimate for arbitrary matrix
coefficients. Its disadvantage is that it may be stronger than necessary
for the one fixed Hardy feature field.

For the critical `q=1` Goldbach row, the mass term in `(P2H)` is still the
binary Goldbach error. Hence the bridge cannot evade the every-target core.
For the higher period blocks, however, it permits cancellation across both
split positions and target multiples and avoids the `X/N` total-variation
loss proved in `cross-scale-compactness-barrier.md`.

There is still a sharp scale warning. At endpoint scale `X`, there are
`R asymp X/N` target rows. If their normalized scalar errors merely have
independent square-root size `X^(-1/2)`, then

`E sum_(q<=R)|sum_(a<=q)e_a|^2 asymp R^2/X asymp X/N^2`. `(4.2)`

This is constant at `X=N^2` and grows beyond it. Therefore separate
square-root Ratios estimates, even with random-sign heuristics, do not prove
`(P2H)` throughout the finite window. The condition demands a genuine
cross-target anticorrelation or a stronger low joint-frequency theorem. It
is a concrete scalar replacement for the periodized covariance problem, not
an elementary consequence of GRH.

## 5. Fourier interpretation

The Cartesian weighted Laplacian diagonalizes in path cosine modes. Its
eigenvalues are

`lambda_(k,l)=R^(-1)4sin^2(pi l/(2C))
              +C^(-1)4sin^2(pi k/(2R))`.              `(5.1)`

Therefore `(P2H)` damps high joint target/split frequencies by
`lambda_(k,l)^(-1)`. Formula `(2D-cum)` gives a physical-space version that
does not require choosing Fourier phases. This is the two-dimensional
periodized analogue of the one-dimensional path-Laplacian compression.

## 6. Relation to tensor geometry and current frontier

Equation (1.4) is exactly a Euclidean tensor routing price: the source flow
and the feature increments are two Hilbert legs paired edgewise. Contractive
local maps cannot increase either price, so the factorization can be inserted
before the Crofton--Schatten high-trace closure. Ordinary Strassen spectral
points still discard scalar size; the scale-sensitive Schatten/Crofton price
records the negative `H^-1` energy.

The new bridge does not prove the missing arithmetic estimate. It replaces
the vague phrase "collective cancellation across targets" by the concrete
source energy `(2D-cum)`. A successful continuation can now target either:

1. `(P2H)` directly by a parity-twisted Ratios/zero-resolvent theorem;
2. a sieve/dispersion bound for the two cumulative terms in `(2D-cum)`;
3. `(PCB-RE)`, which remains the more flexible completely bounded route.

The closest variational and average-order literature is audited in
`variational-bdh-to-p2h-audit.md`. In particular, interval 2-variation only
controls the row path `H^-1` energy with a sharp factor equal to the number
of split cells. Existing variational BDH therefore does not supply `(P2H)`.

Primary references for the flow/Laplacian framework:

- Robertson--Kohli--Mishne--Cloninger, *On a Generalization of Wasserstein
  Distance and the Beckmann Problem to Connection Graphs*:
  https://arxiv.org/abs/2312.10295
- Fontan--Altafini, *On the properties of Laplacian pseudoinverses*:
  https://arxiv.org/abs/2109.14587

## 7. Verification

`verify_periodized_hminusone_bridge.py` checks incidence/divergence,
pseudoinverse minimal energy, operator-valued integration by parts, the
trace-, Hilbert--Schmidt- and operator-norm Cauchy bounds, explicit cumulative
flows, dimension-free Holder feature energy, and Cartesian Laplacian
eigenvalues.

`verify_variational_bdh_p2h_barrier.py` checks the sharp variation-to-prefix
inequality, its two-block extremal-order family, the complex-valued version,
and the path-Laplacian pseudoinverse identity.
