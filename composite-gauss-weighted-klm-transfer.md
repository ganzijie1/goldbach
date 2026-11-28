# Composite centered-even KLM transfer

## 1. Correct weight at the actual even conductor

Let `N>2` be even, `1<=m<=log^A N`, and

`c_m(chi;N)=sum_(a in U_N)e(ma/N)conjugate(chi(a))`.

Define

`d_m^+(chi)=1_(chi(-1)=1)[c_m(chi;N)-c_0(chi;N)]`,

`w_m(chi)=d_m^+(chi)/sqrt(phi(N))`.                  `(CEW)`

Finite Fourier orthogonality gives, for every `(n,N)=1`,

`sum_(chi mod N)w_m(chi)chi(n)`

`=sqrt(phi(N))[cos(2pi mn/N)-1]`.                    `(CES)`

The principal coefficient is
`d_m^+(chi_0)=c_N(m)-phi(N)`, where `c_N` is the Ramanujan sum.  All
nonprincipal coefficients have the conductor-layer decomposition proved in
`composite-conductor-gauss-layer-decomposition.md`.

## 2. Residue-linearity and the imprimitive correction

The even projection has the exact residue-probe representation

`w_m(chi)=1/(2sqrt(phi(N))) sum_(a in U_N)`

`[e(ma/N)-1][conjugate(chi(a))+conjugate(chi(-a))]`. `(CER)`

Kandhil--Languasco--Moree state `R_4(a)=0` for every individual residue probe,
using on the correction support `(n,N)>1` the assertion

`sum_(chi mod N)conjugate(chi(a))chi*(n)=0`.

Here `chi*` is the primitive character inducing `chi`.  With the standard
extension of primitive characters, this assertion is false for general
composite modulus. For `N=4`, `a=1`, `n=2`, the principal character is induced
from conductor one and contributes `chi*(2)=1`, while the other primitive
character vanishes at two.  The displayed character sum is therefore one,
not zero.

Squarefreeness does not repair the assertion: for `N=6`, `a=5`, `n=2`, the
principal conductor-one character and the conductor-three character add
rather than cancel. For the centered-even mode itself, direct finite sums
give nonzero corrections already at `(N,m,n)=(4,1,2)` and `(6,1,2)`.

Consequently `R_(4,m)=0` cannot be imported from the printed argument. The
term must be retained. It can, however, be evaluated by grouping the
characters by primitive conductor. Put

`A_N(a;n)=sum_(chi:chi(n)!=chi*(n))conjugate(chi(a))chi*(n)`.

Primitive-character orthogonality and Mobius inversion give the exact formula

`A_N(a;n)=sum_(d|(N,n-a), rad(N/d)|rad(n))phi(d)`.   `(CEA)`

Only prime powers matter after multiplication by `Lambda(n)`. If `n=p^k`
with `p|N`, put `D=N/p^(v_p(N))`. Since `a` is a unit, `(CEA)` collapses to

`A_N(a;p^k)=phi(D)1_(a=p^k mod D)`.                 `(CEAP)`

For the normalized centered-even weight, the resulting correction
coefficient is

`B_m(p^k)=phi(D)/sqrt(phi(N))`

`*sum_(a in U_N, a=p^k mod D)[cos(2pi ma/N)-1]`.    `(CEB)`

The reduction `U_N -> U_D` has fibers of size `phi(N)/phi(D)`, hence

`|B_m(p^k)|<=2sqrt(phi(N))`.                         `(CEBB)`

Thus the printed zero is false, but the corrected term is sparse and small
enough in mean square.

## 3. Leading prime polynomial

Insert `(CEW)` into the smoothed KLM explicit formula.  Put

`g_m(n)=cos(2pi mn/N)-1`.

The leading term is exactly

`R_(1,m)(x,t)=-sqrt(phi(N)/x) [`

`sum_(n<=x,(n,N)=1)Lambda(n)g_m(n)(x/n)^(-1/2+it)`

`+sum_(n>x,(n,N)=1)Lambda(n)g_m(n)(x/n)^(3/2+it)]`. `(CER1)`

At `x=N`, Montgomery--Vaughan mean value gives

`int_(-T)^T|R_(1,m)(N,t)|^2dt`

`=2T phi(N)S_(m,N)+O(phi(N)Nlog N)`,                 `(CEMV)`

where

`S_(m,N)=N^(-2)sum_(n<=N,(n,N)=1)n Lambda(n)^2g_m(n)^2`

`+N^2sum_(n>N,(n,N)=1)Lambda(n)^2g_m(n)^2/n^3`.

The ordinary weighted prime number theorem and partial summation give,
uniformly for `m<=log^A N`,

`S_(m,N)=(D_m+o(1))log N`,                           `(CED)`

`D_m=3/4+int_1^infinity[cos(2pi m u)-1]^2u^(-3)du`.

Indeed,

`int_0^1 u[cos(2pi m u)-1]^2du=3/4`.

Primes dividing `N` and prime powers are lower order after normalization; no
prime number theorem in progressions with modulus `N` is used.

## 4. Principal pole and auxiliary terms

Parseval on `U_N` gives

`sum_chi|d_m^+(chi)|^2`

`=phi(N)sum_(a in U_N)|cos(2pi ma/N)-1|^2<=4phi(N)^2`.

Hence `||w_m||_2<=2sqrt(phi(N))` and `||w_m||_1<=2phi(N)`.  The KLM
`R_2` term consequently satisfies, at `x=N`,

`int_(-T)^T|R_(2,m)|^2dt<<Tlog^2(NT)`.

The trivial-zero part of `R_3` is
`O(phi(N)^2/N)` in mean square.  Unlike the old odd projection, `(CEW)` has a
principal component.  Its pole contribution has mean square

`O(|w_m(chi_0)|^2N)=O(phi(N)N)`.                    `(CEP)`

This is lower order than `phi(N)Tlog N` as soon as `T/N` grows by any fixed
positive power of `log N`.  Cross terms are absorbed by Cauchy--Schwarz.

The KLM zero-tail comparison uses the `l1` norm of the character weight and
contributes

`O(phi(N)^2log T log^2(NT))`.                        `(CET)`

For `R_4`, the head and tail coefficient squares satisfy

`sum |b_n|^2 <<phi(N)log^2(N)/N`,

and the Montgomery--Vaughan error weight satisfies

`sum n|b_n|^2<<phi(N)log^2 N`.                       `(CER4)`

Indeed, sum `(CEBB)` over `p^k` with `p|N`, using the geometric sums of
`p^k` and `p^(-3k)`. Therefore

`int_(-T)^T|R_(4,m)(N,t)|^2dt`

`<<phi(N)(T/N+1)log^2 N`,                            `(CER4M)`

which is lower order than `phi(N)Tlog N`. All auxiliary terms are therefore
lower order uniformly for

`N(log N)^(3+eta)<=T<=exp(sqrt(N))`.

## 5. Corrected composite theorem

Under Dirichlet GRH, for fixed `A,eta>0`, uniformly for every even `N`,

`1<=m<=log^A N`,

`N(log N)^(3+eta)<=T<=exp(sqrt(N))`,

the centered-even two-sided zero-pair form satisfies

`F_(N,m)^CE(N,T)`

`~D_m/pi * phi(N)Tlog N`.                            `(CEKLM)`

The proof uses the corrected estimate `(CER4M)`, not the false printed
cancellation. This closes the large-height composite calculation for the
actual centered-even path mode. The old odd/sine calculation remains a
separate quadrature theorem and requires the same replacement of its
composite `R_4=0` step by a weighted sparse-prime-power estimate.

## 6. What `(CEKLM)` does not prove

`(CEKLM)` is a positive, uncentered, height-averaged asymptotic. It does not:

1. identify its diagonal with and cancel the exact singular-series/Beta
   model in the Goldbach operator;
2. control the coherent fixed Mellin height or a window of length `O(1)`;
3. show the principal/terminal Goldbach coefficient is small pointwise;
4. imply `(LC4)` or the surviving spectral hypothesis.

The shifted mean-value error remains `O(phi(N)Nlog N)`, so the proof stops at
windows `H>>N`.  The fixed-window target `(FWKLM)` and the terminal
parity-difference law remain the analytic frontier.

## 7. Verification

`verify_composite_gauss_layers.py` checks the generalized conductor formula,
Plancherel, `(CES)`, `(CER)`, the centered-even energy identity, the exact
conductor sum `(CEA)`, its prime-power fiber collapse `(CEAP)--(CEB)`, and
explicit counterexamples to the claimed zero, including cyclic and noncyclic
unit groups.
