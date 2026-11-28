# Reflection Symmetry, Jet Moments, and Goldbach Rings

## 1. Purpose

The transport/path-Laplacian reduction leaves the terminal Goldbach mass
and at most `log^(1+epsilon)N` low split frequencies.  This note determines
which of those frequencies vanish for algebraic reasons, rewrites the
survivors as coefficients of derivative-square generating functions, and
audits the 2026 Goldbach-ring route.

## 2. Exact reflection cancellation in the path spectrum

Use `M` symmetric cells and write the mass-corrected residual weights as

`z_j=z_(M+1-j)`, `sum_(j=1)^M z_j=0`.                  `(2.1)`

Let

`G_j=sum_(i<=j)z_i`, `1<=j<M`.                         `(2.2)`

Then

`G_(M-j)=-G_j`.                                        `(2.3)`

Indeed, total mass zero and reflection symmetry turn the omitted tail into
the negative reflected initial segment.  For the Dirichlet path modes

`phi_k(j)=sqrt(2/M)sin(pi k j/M)`,                     `(2.4)`

reflection gives

`phi_k(M-j)=(-1)^(k+1)phi_k(j)`.                       `(2.5)`

Therefore

`c_k=<G,phi_k>=(-1)^k c_k`,

and hence

`c_k=0` for every odd `k`.                             `(RPC)`

Only the even path frequencies in `(PLHF)` require arithmetic control.

There is a second exact cancellation.  For every affine function
`ell(u)=a+bu`, symmetry gives

`sum_j z_j ell(j/(M+1))=0`.                            `(2.6)`

For the uncorrected measure of mass `m`, its affine moment is exactly
`m ell(1/2)`.  Thus all affine weighted Goldbach asymptotics reduce to the
single terminal-mass asymptotic; the first genuinely new split statistic is
quadratic.

## 3. Continuum interpretation of the surviving modes

For a symmetric zero-mass measure `nu` on `[0,1]`, let

`F(u)=nu([0,u])`.

Then `F(1-u)=-F(u)`.  Integration by parts gives, for `ell>=1`,

`int_0^1 F(u)sin(2pi ell u)du
 =1/(2pi ell) int_0^1 [cos(2pi ell u)-1]dnu(u)`.        `(3.1)`

The bracketed test is symmetric under `u->1-u`; odd path modes disappear
and even modes become smooth symmetric tests of the original Goldbach
measure.  This is the continuum counterpart of `(RPC)`.

## 4. The Euler-jet coefficient identity

Let

`A(z)=sum_(n>=1) a_n z^n`, `D=z d/dz`.                 `(4.1)`

For every integer `r>=0`, coefficient extraction gives the exact identity

`[z^N](D^r A(z))^2
 =sum_(n=1)^(N-1)[n(N-n)]^r a_n a_(N-n)`.              `(JET_r)`

For `a_n=Lambda(n)` this is the `r`th symmetric polynomial moment of the
weighted prime-pair measure.  No asymptotic or circle-method step is used.

Every polynomial invariant under `u->1-u` is a polynomial in

`x=u(1-u)`.                                            `(4.2)`

Consequently, for `Q(x)=sum_(r=0)^R q_r x^r`,

`sum_n a_n a_(N-n)Q(n(N-n)/N^2)
 =sum_(r=0)^R q_r N^(-2r)[z^N](D^rA)^2`.              `(4.3)`

On a fixed central interval, the surviving cosine tests in (3.1) are
analytic functions of `x=u(1-u)`.  Chebyshev approximation therefore turns
the remaining polylogarithmic low path spectrum into a polylogarithmic jet
of derivative-square coefficients `(JET_r)`, with the approximation degree
chosen to dominate the largest retained path frequency.

This creates a precise interface with tensor methods.  The vector

`J_R(A)=(A,DA,...,D^R A)`                              `(4.4)`

is a graded jet tensor, and its componentwise tensor square contains every
required symmetric polynomial moment.  Contractive Schatten/Crofton prices
can aggregate these components without losing absolute scale.  They still
need an arithmetic estimate for the centered coefficients; the jet identity
organizes the remaining data but does not estimate it.

## 5. A low-frequency jet target

Let `M_r(N)` denote `(JET_r)` with `a_n=Lambda(n)` after the same local
coprimality restriction used in `H_N^G`, and let `M_r^model(N)` be the exact
singular-series integral

`S(N) int_0^N [t(N-t)]^r dt`.                          `(5.1)`

A sufficient low-frequency input is a Chebyshev-stable bound on the centered
jet vector through

`R_N=O(log^(1+epsilon)N)`,                             `(5.2)`

strong enough that every bounded symmetric test of oscillation at most
`R_N` has error `o(S(N)N)`.  Call this `(LFJ)`.

Together with the terminal mass (`r=0`), `(RPC)`, `(PLHF)`, and `(OTCB)`,
`(LFJ)` proves the projected slow-S estimate.  Notice that `r=0` is already
the weighted binary Goldbach asymptotic.  Higher jets do not remove that
base case.

## 6. What the Goldbach ring does and does not supply

Nelson's 2026 binary Goldbach ring is

`G=k[x_p:p odd prime]/(x_p x_q-x_p' x_q' : p+q=p'+q')`,

with bidegree `deg(x_p)=(p,1)`.  Its degree-two component has the exact
interpretation

`dim_k G_(N,2)=1` if `N` is a sum of two odd primes, and `0` otherwise.
                                                               `(6.1)`

Thus proving nonvanishing of every `G_(N,2)` is exactly Goldbach, not a
weaker algebraic surrogate.

The paper proves affine rigidity of maps respecting all binary prime
relations, describes Betti growth, and obtains depth/projective-dimension
results.  These concern relations among representations that already exist.
They do not force the degree-two Hilbert component in a missing weight to be
nonzero.  The paper states this distinction explicitly.

Its infinite dual Koszul Conjecture B.5 begins by choosing primes

`q+1=p_1+p_2`                                           `(6.2)`

for every odd prime `q>=5`.  That premise is a Goldbach assertion for the
even numbers `q+1`; it cannot be used as an independent proof of them.
Localization likewise identifies monomials only after multiplication by a
common monomial and does not permit cancellation back in `G`.

The useful new connection is therefore structural rather than decisive:
the Goldbach ring classifies exact additive phase relations.  If a future
inverse theorem turns a large centered low-frequency jet into a coherent
phase on many prime-pair fibers, Nelson's affine-rigidity theorem would force
that phase into the already-subtracted linear/major-arc model.  A single
fixed-total fiber does not provide the cross-weight coherence needed for
that inverse step.

## 7. Function-field and automorphic comparison

Sawin--Shusterman break parity over `F_q[T]` because Mobius values on special
subspaces become trace functions and Frobenius supplies cancellation.  The
same proof covers the function-field Goldbach analogue.  Integer Dirichlet
GRH has no trace-function realization of the fixed-total Mobius assembly,
so it does not transfer `(JET_r)` or `(LFJ)`.

Automorphic shifted-convolution formulas handle divisor functions and fixed
`GL_m` coefficients through Kuznetsov/dispersion estimates.  Opening both
von Mangoldt factors in `(JET_r)` instead produces growing Mobius divisor
variables and the parity-sensitive equation `dm+e ell=N`.  No audited trace
formula absorbs that assembly uniformly for `r<=R_N`.

## 8. Net reduction

After the new exact symmetries, the projected route requires only:

1. the terminal centered Goldbach mass;
2. even path frequencies up to `log^(1+epsilon)N`;
3. equivalently, a Chebyshev-stable centered Euler jet `(LFJ)` of comparable
   polylogarithmic degree.

Odd path modes and every affine split statistic vanish or reduce to the
terminal mass exactly.  The Goldbach-ring and function-field results explain
the algebraic phase structure but do not prove the remaining base mass or
jet estimates.

## 9. Primary sources audited

- Michael Nelson, *Additive Relations and Betti Growth in Goldbach Rings*,
  arXiv:2611.14580.
- Will Sawin and Mark Shusterman, *On the Chowla and twin primes conjectures
  over F_q[T]*, arXiv:1808.04001.
- Yujiao Jiang and Guangshi Lu, *Additive divisor problem for multiplicative
  functions*, arXiv:2204.08221.

