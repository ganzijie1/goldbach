# Quantitative Lebesgue Spectrum Audit for the Mobius Shift

## 1. Finite spectral measure

For a finite sequence `f_X`, extended by zero, put

`E_X=sum_n |f_X(n)|^2`,

`rho_X(theta)=|sum_n f_X(n)e(ntheta)|^2/E_X`.         `(QLS1)`

Then `rho_X(theta)dtheta` is a probability measure and its Fourier
coefficients are the normalized autocorrelations

`rhohat_X(a)=E_X^(-1)sum_n f_X(n)conjugate(f_X(n+a))=r_X(a)`. `(QLS2)`

The connected triangular form factor is therefore

`K_A(f_X)=sum_(0<|a|<A)(1-|a|/A)|rhohat_X(a)|^2`.    `(QLS3)`

For the Mobius sequence, the required estimate is

`K_A(mu_X)<<A X^(-1+epsilon)`.                       `(QLS)`

Thus the dynamical formulation is not merely that a limiting spectral
measure is Lebesgue.  It is a mesoscopic, quantitative flattening theorem
for all Fourier modes through the growing cutoff `A`.

## 2. What current Furstenberg-system results say

Frantzikinakis proves that ergodicity of a Liouville Furstenberg system
would imply the qualitative Chowla conjecture.  This is a rigidity theorem
for limiting correlations, with no finite-`X` rate uniform in a growing
shift.

The 2026 preprint of el Abdalaoui states that Mobius--Sarnak processes have
a countable Lebesgue component and cites the stronger consequence that every
potential spectral measure of the Mobius coordinate is absolutely continuous
with respect to Lebesgue measure.  Even granting the stronger statement in
full, absolute continuity supplies neither a flat density nor a convergence
rate.  A countable Lebesgue component is weaker still: it need not identify
the coordinate vector with that component.

These results live at the level of weak limits.  `(QLS)` lives at frequencies
that move with `X`, so it is not a formal consequence of them.

## 3. Exact moving-frequency counterexample

Let `k_j->infinity` and define probability densities on the circle by

`rho_j(theta)=1+cos(2pi k_j theta)`.                  `(QLS4)`

They are nonnegative because `rho_j(theta)=2cos^2(pi k_j theta)`, have
integral one, and satisfy `0<=rho_j<=2`.  Their
only nonzero Fourier coefficients are

`rhohat_j(0)=1`, `rhohat_j(k_j)=rhohat_j(-k_j)=1/2`. `(QLS5)`

For every fixed integer `a!=0`, `rhohat_j(a)=0` eventually.  Hence
`rho_j(theta)dtheta` converges weakly to Lebesgue measure; in fact it has a
unique Lebesgue weak limit and uniformly bounded densities.

Take `A_j=2k_j`.  Equations `(QLS3)--(QLS5)` give exactly

`K_(A_j)(rho_j)=2(1-k_j/A_j)(1/2)^2=1/4`.            `(QLS6)`

If `X_j=k_j^3`, then `A_j/X_j=2/k_j^2->0`.  Therefore `(QLS)` fails by an
unbounded factor although all weak spectral limits are Lebesgue and the
densities are uniformly bounded in `L^infinity` (and hence in every finite
`L^p`).

The obstruction is spectral energy escaping to a moving frequency.  This is
exactly what a fixed-shift correlation theorem or a qualitative dynamical
limit cannot see.

## 4. The theorem actually required

Let `P_A` denote projection onto Fourier modes `0<|a|<A`, with triangular
Fejer weights.  A usable Furstenberg-system theorem must be the finite-scale
estimate

`||P_A(rho_X-1)||_(L^2,Fejer)^2<<A X^(-1+epsilon)`  `(MQLS)`

uniformly for

`X^(9/143+epsilon)<=A<=X^(1/2)`.                     `(QLS7)`

This is exactly `(MAQE)`, not a consequence of naming the limiting spectrum.
A genuinely new dynamical route would need a quantitative mixing rate that
is uniform over a growing family of observables, or a spectral transfer
operator with a gap strong enough to prevent the moving-frequency example.

The block-Gram decomposition in
`mobius-parallelogram-mixing-frontier.md` makes the same requirement
anisotropic: local uniformity controls trace, while `(MQLS)` controls the
coherent all-block pointer.  The two formulations are Fourier and physical
space versions of the same missing theorem.

## 5. Scope and sources

This audit neither disputes nor reproves the cited qualitative dynamical
statements.  It proves that their stated conclusions, even strengthened to a
unique Lebesgue weak limit with uniformly bounded densities, are logically
insufficient for the growing-window form factor.

Primary sources:

- N. Frantzikinakis, *Ergodicity of the Liouville system implies the Chowla
  conjecture*, arXiv:1611.09338,
  `https://arxiv.org/abs/1611.09338`.
- E. H. el Abdalaoui, *On the spectral analysis of dynamical Mobius--Sarnak
  process and topological entropy of Mobius function*, arXiv:2607.29275,
  `https://arxiv.org/abs/2607.29275`.

`verify_quantitative_lebesgue_spectrum.py` checks the Fourier coefficients,
the exact positive-semidefinite Toeplitz sum-of-squares decomposition,
normalization and `L^2` norm, weak-limit stabilization on every fixed
Fourier window, the exact value `(QLS6)`, and the divergent gap from the
target `A_j/X_j`.
