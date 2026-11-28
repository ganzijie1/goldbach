# Cubic Volterra Simplex and Low-Mode Reduction

## 1. Reflection turns the cubic kernel into edge sums

Let

`F(u)=int_(0,u] sqrt(t(N-t)) d sigma_N(t)`,

and put `T=F(N-)`.  The weighted measure defining `F` is invariant under
`t -> N-t`.  Therefore, away from its finitely many atomic endpoints,

`F(N-u)=T-F(u)`.                                        `(CV1)`

The exact Goldbach--Hankel kernel is

`H(X,Y)=2pi [F(X)-F(N-Y)]/[XY] 1_(X+Y>=N)`.            `(CV2)`

Define the reflection-odd cumulative path

`g(u)=F(u)-T/2`.

Substitution of `(CV1)` into `(CV2)` gives the symmetric edge-sum form

`H(X,Y)=2pi [g(X)+g(Y)]/[XY] 1_(X+Y>=N)`.              `(CV3)`

Thus the zero-label cubic does not have an arbitrary three-variable kernel.
All arithmetic amplitude is carried by one one-dimensional path `g`.

## 2. Exact three-simplex formula

Since `H` is self-adjoint and Hilbert--Schmidt,

`Tr(H^3)=int H(X,Y)H(Y,Z)H(Z,X)
              dmu_N(X)dmu_N(Y)dmu_N(Z)`.

Using `(CV3)` gives

`Tr(H^3)=(2pi)^3 int_(Delta_N)
 [(g(X)+g(Y))(g(Y)+g(Z))(g(Z)+g(X))]
 /[X^2Y^2Z^2]
 dmu_N(X)dmu_N(Y)dmu_N(Z)`,                            `(CV3S)`

where

`Delta_N={X+Y>=N, Y+Z>=N, Z+X>=N}`.                  `(CV4)`

This is the cumulative-error version of `(C3D)`.  The two formulas are
equal by Fubini: `(C3D)` integrates the three rank-one source variables
first, while `(CV3S)` integrates the three Hardy variables first.

The identity

`(x+y)(y+z)(z+x)
 =(x+y+z)(xy+yz+zx)-xyz`                               `(CV5)`

shows exactly where a signed cubic cancellation could occur.  It also shows
why replacing all three factors by absolute values loses the terminal
information.

## 3. Terminal ramp plus a zero-mass path

On a central discretization with `M` cells, let `w_j` be the normalized
residual cell masses and `T=sum_j w_j`.  Write

`z_j=w_j-T/M`, `G_j=sum_(i<=j)z_i`.

Then

`F_j=(j/M)T+G_j`,

`g_j=T(j/M-1/2)+G_j`.                                  `(CV6)`

The first summand is a deterministic terminal ramp.  The second has zero
endpoint mass and has the Dirichlet sine expansion used in the
path-Laplacian compression.  Hence the all-zero cubic separates into:

1. the scalar terminal amplitude `T`;
2. finitely many low path-sine modes of `G`;
3. a high path-frequency remainder.

This split is exact and keeps the reflection parity: the ramp and `G` are
both odd about the midpoint after the standard boundary interpolation.

## 4. Schatten perturbation lemma

Let `A` and `B` be self-adjoint Hilbert--Schmidt operators and write
`a=||A||_HS`, `b=||B||_HS`.  Schatten Holder gives

`|Tr((A+B)^3)-Tr(A^3)|
 <=3a^2b+3ab^2+b^3`.                                   `(CV7)`

For the exterior energy

`E_2(C)=||wedge^2C||_HS^2
       =1/2[(Tr(C^2))^2-Tr(C^4)]`,

the same expansion gives an absolute constant `C_0` such that

`|E_2(A+B)-E_2(A)|
 <=C_0 b(a+b)^3`.                                      `(CV8)`

No dimension or rank enters either estimate.

Let `H_<=K` be the operator reconstructed from the terminal ramp and the
first `K` path modes, and let `H_>K=H-H_<=K`.  Whenever

`||H_>K||_HS=o(S(N))`, `||H_<=K||_HS=O(S(N))`,         `(CV9)`

formulas `(CV7)--(CV8)` imply

`Tr(H^3)=Tr(H_<=K^3)+o(S(N)^3)`,                       `(CV10)`

`E_2(H)=E_2(H_<=K)+o(S(N)^4)`.                         `(CV11)`

## 5. What the proved path compression supplies

The path-Laplacian estimate `(PLHF)` gives, for the zero-mass cumulative
path,

`M^(-1) sum_(k>K)|c_k|^2 <<(log N)^2/K^2`.            `(CV12)`

On every fixed central Hardy block, the multipliers `1/X`, `1/Y` and the
two measures in `(CV3)` are uniformly comparable after the package's usual
normalization.  Thus the established Hardy synthesis transfers `(CV12)` to
the Hilbert--Schmidt high-mode remainder.  Taking a sufficiently large fixed
power

`K=(log N)^B`                                          `(CV13)`

absorbs the fixed polylogarithmic synthesis and finite-diagram budgets.
Endpoint tightness and block-Schur decay handle the complementary boxes.

Consequently `(ZAT3)/(ZAE4)` may be tested on the terminal ramp plus only
polylogarithmically many cumulative sine modes.  This is consistent with,
but more explicit than, the earlier low-mode character lift: `(CV3S)` gives
the exact cubic polynomial to be estimated on that low-dimensional space.

## 6. Remaining arithmetic statement

The reduction does not make the low modes small.  After summation by parts,
they are the fixed-target weighted sums

`sum_(n<N) [Lambda(n)Lambda(N-n)-local model]
            (cos(pi k n/N)-1)`                         `(CV14)`

for `k<=K`, together with the terminal mode `k=0`, with the precise endpoint
weight inherited from `F`.  Dirichlet GRH does not bound their joint cubic
polynomial for every even `N`.

The new shortest projected frontier is therefore:

`polylog low-mode cubic + low-mode exterior energy`,   `(CV15)`

with exact polynomial `(CV3S)`, rather than the full continuum of Hardy
tests.  A fixed-modulus parity-sensitive estimate for `(CV14)` would close
these diagrams; geometric low-mode compression alone does not.

## 7. Verification

`verify_cubic_volterra_simplex.py` checks exact discrete analogues of
`(CV1)--(CV6)`, the triangle support and trace identity `(CV3S)`, cubic
low/high expansion, and the exterior polarization used in `(CV8)`.

