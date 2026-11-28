# The Damped Zero-Frame Spectrum

## 1. From Cauchy kernels to exponential waves

Use the logarithmic scale `t=-xi=log X>=0`. For a critical zero ordinate
`gamma`, the zero term in `g_chi(s)/(1+s)` is

`r_gamma(s)=[1/(s-i gamma)-1/(3/2-i gamma)]/(1+s)`.

With the Laplace convention

`F(s)=int_0^infinity f(t) exp(-st) dt`,

partial fractions give the exact inverse

`f_gamma(t)=exp(i gamma t)/(1+i gamma)
 -exp(-t)[1/(1+i gamma)+1/(3/2-i gamma)]`.

The first term is a nonharmonic Fourier wave. The remaining term decays on a
fixed unit scale and can be included exactly in the Gamma/Euler correction.
The Hardy norm uses the damping measure

`[exp(-2 alpha_N t)+exp(-2 beta t)] dt`,

whose long component has effective observation length

`1/alpha_N=log N`.

## 2. A new diagnostic spectrum

For a finite multiset of ordinates `Gamma` and `alpha>0`, define the damped
zero-frame operator

`F_(Gamma,alpha): ell2(Gamma) -> L2(R_+,exp(-2alpha t)dt)`

by

`F_(Gamma,alpha)c
 =sum_(gamma in Gamma) c_gamma exp(i gamma t)/(1+i gamma)`.

Its positive Gram matrix is

`G_(Gamma,alpha)(gamma,gamma')
 =1/[(1+i gamma)(1-i gamma')]
   *1/[2alpha-i(gamma-gamma')]`.

Call the eigenvalues of this matrix the **damped zero-frame spectrum**. It is
a scale-sensitive spectrum of the zero configuration at resolution `alpha`:

- repeated ordinates give repeated identical columns;
- gaps much smaller than `alpha` give nearly parallel columns;
- gaps much larger than `alpha` give weak off-diagonal interaction;
- the top eigenvalue measures the worst coherent zero cluster.

For the Goldbach operator the relevant resolution is
`alpha=alpha_N=1/log N`, precisely the mean zero-spacing scale for conductor
near `N` at bounded height.

## 3. Exact weighted Gram identity

The main-wave identity follows from

`int_0^infinity exp(-2alpha t)
 exp(i(gamma-gamma')t) dt
 =1/[2alpha-i(gamma-gamma')]`.

Adding the fixed `beta` weight and the decaying terms in `f_gamma` produces
explicit rational Cauchy corrections. Thus the norm and all Schatten moments
of a truncated zero Cauchy frame can be computed directly from the ordinates,
without sampling the Hardy boundary.

This gives a rigorous finite-dimensional approximation tool. Passing to the
full zero set requires the local zero-count bounds already used by Li-Liu.

## 4. What nonharmonic Fourier inequalities can prove

Montgomery-Vaughan's Hilbert inequality and Ingham-type theorems control the
Gram norm when the frequencies have a quantitative minimum gap. At the
Goldbach scale, a bound

`|gamma-gamma'| >= c/log N`

within each relevant cluster would keep the nonharmonic frame constants under
control, with constants depending on `c`. These theorems can therefore rule
out norm growth caused solely by well-separated waves.

They do not prove R for three reasons:

1. GRH gives no minimum gap, simplicity, or cross-character separation;
2. a frame upper bound controls the uncentered `P_N`, while R concerns
   `P_N-D_N-K_N` at a much smaller scale;
3. even optimal spacing does not identify the exact Beta covariance model.

The original primary reference for the weighted Hilbert inequality is H. L.
Montgomery and R. C. Vaughan, *Hilbert's Inequality*, Journal of the London
Mathematical Society 8 (1974), 73-82,
https://doi.org/10.1112/jlms/s2-8.1.73.

## 5. Family-level centered spectrum

For each odd character `chi`, form the full damped frame vector by summing its
zero waves and adding the explicit correction vector. Averaging the resulting
rank-one operators gives `P_N`. Define the centered family operator

`ZC_N=(2/phi(N)) sum_(chi odd) z_chi tensor z_chi-D_N-K_N`.

The exact zero-Cauchy expansion proves

`ZC_N=T_N`.

Therefore its eigenvalues are not a surrogate: they are exactly the Li-Liu
eigenvalues. The new damped frame spectrum is useful because it decomposes
their possible size into three inspectable mechanisms:

- zero clusters and multiplicities;
- deterministic Gamma/imprimitive corrections;
- mismatch between the zero covariance and the Beta prime-pair model.

The third mechanism remains the core unresolved arithmetic term.

## 6. Computational implication

A certified finite experiment should truncate by zero height, construct the
analytic Cauchy Gram matrix above, and bound the omitted tail using the local
zero count. This is preferable to direct boundary quadrature because the
Gram entries are exact functions of zero ordinates. Certification still needs
rigorous zero enclosures for every inducing character and a tail estimate at
the full-operator level.
