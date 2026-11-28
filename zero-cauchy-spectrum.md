# Zero-Cauchy Spectrum of the Goldbach Residual

## 1. Exact GRH expansion

Let `chi*` be the primitive character inducing an odd character `chi` modulo
`N`. Under the assumed Dirichlet-GRH, write its nontrivial zeros as

`rho=1/2+i gamma_(chi*)`.

Li-Liu Lemmas 3.3-3.4 give, for `Re(s)>0`,

`g_chi(s)=(L'/L)(1/2+s,chi)=Z_chi(s)+a_chi(s)`,

where

`Z_chi(s)=sum_gamma [1/(s-i gamma)-1/(3/2-i gamma)]`

and `a_chi` is the explicit sum of the completed Gamma-factor difference and
the finite Euler corrections from primes dividing `N` but not the conductor.
The paired zero series is locally uniformly absolutely convergent.

Define the Hardy-space vectors

`r_gamma(s)=[1/(s-i gamma)-1/(3/2-i gamma)]/(1+s)`,

`a_chi^H(s)=a_chi(s)/(1+s)`, and

`z_chi=sum_gamma r_gamma+a_chi^H`.

Then the positive correlation operator is exactly

`P_N=(2/phi(N)) sum_(chi odd) z_chi tensor z_chi`.

Consequently

`T_N=(2/phi(N)) sum_(chi odd) z_chi tensor z_chi-D_N-K_N`.

This is an exact zero-side representation, not a random-matrix model.

## 2. Matrix-valued pair correlation target

For Hardy vectors `h,k`, define

`PC_N(h,k)=(2/phi(N)) sum_(chi odd)
             <h,z_chi> conjugate(<k,z_chi>)`.

Opening `z_chi` produces the within-character zero-pair sum

`sum_(gamma,gamma') <h,r_gamma> conjugate(<k,r_gamma'))`,

plus the explicit Gamma/Euler cross terms. The desired R inequality is
equivalent to

`|PC_N(h,k)-<D_Nh,k>-<K_Nh,k>|
 <= delta_N ||h|| ||k||`

for every pair `h,k`. For self-adjoint `T_N`, the diagonal version `h=k` is
already equivalent by polarization/variational principles.

Thus R asks for an operator-valued, fixed-modulus pair-correlation theorem for
the zero Cauchy transforms. S asks for the same theorem at its larger
threshold.

## 3. Relation to an explicit or trace formula

The ordinary explicit formula is first order: a linear statistic of zeros is
identified with a linear statistic of prime powers. Here `P_N` squares the
logarithmic derivative before averaging over characters. The required bridge
is therefore second order. It must simultaneously retain

1. pairs of zeros belonging to the same inducing character;
2. imprimitive Euler corrections;
3. the odd-character projector;
4. the diagonal prime-power operator `D_N`;
5. the signed continuous Beta model `K_N`;
6. uniformity over the full Hardy unit ball.

A Kuznetsov, Petersson, Selberg, or relative trace formula becomes relevant
only if it supplies this complete second-order identity with a remainder in
operator norm. A scalar pair-correlation statistic for one test function is
not sufficient.

For degree-one Dirichlet `L`-functions, the ordinary spectral/geometric bridge
is essentially Poisson summation and the Weil explicit formula. Importing a
GL(2) Kuznetsov formula without first creating Kloosterman sums from the
fixed-modulus residual does not address the stated operator.

## 4. What GRH contributes and what it does not

GRH provides:

- all poles `s=i gamma` lie on the boundary line `Re(s)=0`;
- holomorphy of each `z_chi` in the Li-Liu strip;
- local zero counting sufficient for convergence and the baseline Carleson/
  Hilbert-Schmidt estimates.

GRH does not provide:

- simplicity or separation of the ordinates;
- bounds on common ordinates across different characters;
- pair correlation or higher correlations within the family;
- concentration of the centered covariance in operator norm.

This is why moving the zeros to a self-adjoint spectral line does not by
itself prove Hypothesis R for the separate Goldbach spectral determinant.

## 5. Spectral geometry and de Branges audit

### Spectral geometry

To use a geometric Laplacian, one would need a common family of operators
whose spectra are the ordinates `gamma_(chi)` and whose geometric trace side
reproduces `D_N+K_N`. Even a Hilbert-Polya realization for each character would
not automatically control the covariance between their resolvents. No such
common geometric realization is currently available.

### de Branges or canonical systems

For a self-dual real entire function, a de Branges realization can convert
zero geometry into positivity of a reproducing-kernel space. General odd
Dirichlet characters are not individually self-dual; `chi` and `conjugate chi`
are paired by the functional equation. More importantly, positivity for each
individual zero set would still give only an uncentered bound. R requires the
small signed difference between the family covariance and `D_N+K_N`.

Accordingly, de Branges theory may help construct individual spectral
representations, but a new family-level covariance theorem would still be
required.

## 6. Tensor interpretation

After truncation, the opened zero-pair expression is a tensor network with
indices for characters, two zero ordinates, and Hardy test coordinates.
OpenAI's Euclidean placement can price the routing of the shared character
label and the two zero labels. Ordinary spectral points still ignore the
amplitudes of the Cauchy kernels. The contractive Schatten spectrum retains
those amplitudes, but bounding its value is exactly the matrix-valued
pair-correlation problem above.
