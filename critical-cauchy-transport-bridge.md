# Critical Cauchy Transport Bridge

## 1. A long-range graph adapted to the Hardy feature

Let `V_R={1,...,R}` and join every pair `i<j` with conductance

`c_(ij)=|i-j|^(-2)`.                                    `(1.1)`

Write `L_R^C` for the resulting graph Laplacian.  For a zero-mass scalar
source `mu`, define

`||mu||_(C,-1/2)^2=mu^*(L_R^C)^+mu`.                   `(1.2)`

The notation records the low-frequency order of this graph.  On a cycle the
corresponding chordal kernel has eigenvalues proportional to
`k(R-k)/R^2`, hence to `|k|/R` at low frequency.  The path formulation (1.1)
avoids imposing a false periodic boundary condition on the Hardy feature.

The graph Beckmann inequality gives, for every Schatten norm,

`||sum_i mu_i K_i||_(S_p)
 <=||mu||_(C,-1/2)
   [sum_(i<j)||K_i-K_j||_(S_p)^2/|i-j|^2]^(1/2)`.      `(CT1)`

This is the same divergence factorization as `(GH-1)`, but with all long
edges retained.

## 2. Critical feature energy

Assume the normalized feature field is coordinatewise `1/2`-Holder:

`||K_i-K_j||_(S_p)^2<=L^2 |i-j|/R`.                   `(2.1)`

Then exactly

`sum_(i<j)||K_i-K_j||_(S_p)^2/|i-j|^2
 <=L^2 sum_(h=1)^(R-1)(R-h)/(R h)
 <=L^2 H_(R-1)`.                                      `(CT2)`

The logarithm is critical.  A kernel `|i-j|^(-2-epsilon)` has bounded
feature energy but a weaker low-frequency multiplier.  The endpoint kernel
`|i-j|^(-2)` gives the strongest Cauchy-order graph allowed by the
`1/2`-Holder estimate, at the price `H_(R-1) asymp log R`.

The normalized Li--Liu rank-one Hardy field satisfies (2.1) on every central
factor-two box.  Rank at most two for increments again makes the
`p=1,2,infinity` versions equivalent up to an absolute factor.

## 3. Spectral gap and the unweighted L2 consequence

For every vector `f` with `sum_i f_i=0`,

`f^*L_R^C f=sum_(i<j)|f_i-f_j|^2/|i-j|^2`

` >=(R-1)^(-2)sum_(i<j)|f_i-f_j|^2`

` =R/(R-1)^2 ||f||_2^2`.                              `(3.1)`

Therefore

`||mu||_(C,-1/2)^2<=(R-1)^2/R ||mu||_2^2`,            `(CT3)`

and `(CT1)--(CT3)` imply the completely explicit estimate

`||sum_i mu_i K_i||_(S_p)
 <=L sqrt(H_(R-1)(R-1)^2/R) ||mu||_2`

` <=L sqrt(R H_(R-1)) ||mu||_2`.                      `(CT-L2)`

For the nearest-neighbor path, the corresponding worst-case factor is of
order `R`.  The Cauchy graph replaces it by `sqrt(R log R)`.  This is a
genuine improvement at the lowest target frequencies, not merely a global
rescaling of all conductances.

The bound is sharp in order at the level of the two ingredients: a central
jump feature has Cauchy energy of logarithmic order, while the first smooth
source mode has inverse energy of order `R`.

### Exact chordal spectral formula

For the periodized diagnostic, take

`c_(ij)=[R^2 sin^2(pi(i-j)/R)]^(-1)`.                 `(3.2)`

The finite trigonometric identity

`sum_(h=1)^(R-1)
 [1-cos(2pi k h/R)]/sin^2(pi h/R)=2k(R-k)`            `(3.3)`

gives the exact eigenvalues

`lambda_k=2k(R-k)/R^2`, `0<=k<R`.                    `(3.4)`

With the unitary discrete Fourier transform, every zero-mass source obeys

`||mu||_(C,-1/2)^2
 =sum_(k=1)^(R-1) R^2|mu_hat(k)|^2/[2k(R-k)]`.        `(CT-F)`

At low frequency the multiplier is `asymp R/k`, rather than the path
multiplier `asymp R^2/k^2`.  If a stationary source has structure factor
`F(theta) asymp |theta|^alpha`, the Cauchy Green integral is locally of the
form

`int_0 F(theta) dtheta/theta`.                        `(3.5)`

It is finite for every `alpha>0`; the uncorrelated case `alpha=0` has only
a logarithmic divergence.  Thus `(C2H)` asks for weak hyperuniformity at the
trivial target character, whereas path `(P2H)` asks for the much stronger
class-I threshold `alpha>1`.

## 4. Two-dimensional target/split grid

On an `R x C` target/split grid, put conductance

`C^u_((i,j),(i',j))=C^(-1)|i-i'|^(-2)`

on vertical long edges and

`C^v_((i,j),(i,j'))=R^(-1)|j-j'|^(-2)`                `(4.1)`

on horizontal long edges.  If

`||K_(i,j)-K_(i',j)||^2<=L_u^2|i-i'|/R`,

`||K_(i,j)-K_(i,j')||^2<=L_v^2|j-j'|/C`,              `(4.2)`

then the complete feature price is dimension-free up to critical logs:

`D_C(K)<=L_u^2 H_(R-1)+L_v^2 H_(C-1)`.                `(CT4)`

If a row-mass source is spread uniformly over the `C` split cells, its
two-dimensional negative energy is exactly the one-dimensional quantity
`r^*(L_R^C)^+r`.  Hence `(CT3)` loses only `R`, rather than the `R^2`
loss of the path Green kernel.  The analogous statement holds row by row
for zero-mass split residuals, with `C` in place of `R`.

## 5. New sufficient arithmetic condition

Use the exact prime/model cell source from `(P2H)`, retaining the Toeplitz
and Hankel sheets in one graph.  Replace the nearest-neighbor graph in each
finite-window block by (4.1).  Let `nu_b` be the zero-mass part after its
block mass has been anchored exactly as in `(P2H)`.  Define `(C2H)` by

`sum_b [B_b|m_b|+
 ||nu_b||_(C,-1/2) D_C(K_b)^(1/2)]=o(S(N))`.           `(C2H)`

Then the graph Beckmann inequality, block Schur summation and the proved
remote-tail localization give

`(C2H) => ||T_N||=o(S(N))`.                            `(5.1)`

An immediately checkable stronger condition is obtained from `(CT3)`:
after the exact row/split decomposition, require the block sum of

`sqrt(log(2+R_b)+log(2+C_b))`

times

`[sqrt(R_b)||rowmass_b||_2
 +sqrt(C_b)||splitres_b||_2]`                          `(C2-L2)`

with the actual Hardy and model normalizations to be `o(S(N))`, together
with the anchored mass terms.  This uses ordinary coefficient `L2` energies,
not a singular path-resolvent fourth moment.

## 6. What this changes, and what it does not

The earlier scale warning for the path graph used independent normalized
row errors of variance `X^(-1)` and `R asymp X/N`.  Their expected path
energy is `R^2/X asymp X/N^2`.  On the exactly diagonalizable chordal
Cauchy cycle, the eigenvalues are `2k(R-k)/R^2`; hence

`E ||r||_(C,-1/2)^2
 =X^(-1) sum_(k=1)^(R-1) R^2/[2k(R-k)]`

` asymp R log R/X asymp log R/N`.                     `(6.1)`

The feature energy contributes another `O(log R)`.  Thus the expected
operator price is `O(log R/sqrt(N))` per block, uniformly in the endpoint
scale `X`.  This removes the artificial quadratic-scale breakdown of the
nearest-neighbor route.  Equation (6.1) is only a benchmark for isotropic
errors; the deterministic theorem remains `(CT1)--(CT4)`.

This calculation is a diagnostic, not an independence assumption.  To use
Li--Liu's additive fourth moment one still has to:

1. match its major coefficient to the exact `D_N+K_N` cell model;
2. obtain the endpoint-cutoff/split-cell `L2` energy, not only the full
   convolution coefficient;
3. retain every fixed even `N` and the anchored critical block mass.

The published fourth moment supplies only part of `(C2-L2)`.  Consequently
`(C2H)` strictly weakens the low-frequency price in `(P2H)` and is better
matched to an ordinary coefficient `L2` input, but it is not claimed proved
arithmetically.  Without such an `L2` input the two conditions are not
globally ordered: the Cauchy multiplier is larger at high frequency and its
feature energy carries the critical logarithm.

## 7. Verification

`verify_critical_cauchy_transport_bridge.py` checks the complete-path
Laplacian, the spectral-gap inequality, pseudoinverse energy, the critical
Holder feature bound, the exact chordal-cycle spectrum and Fourier energy,
and the
two-dimensional row-mass reduction on deterministic and random examples.
