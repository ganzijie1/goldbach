# Twisted Steinberg Kirillov--Kloosterman Normal Form

## 1. Whittaker basis of the Steinberg representation

Let `psi(x)=exp(2 pi i x/q)` for an odd prime `q`.  In the mean-zero
subspace of `ell^2(P^1(F_q))`, use the orthonormal basis `v_y`, `y in F_q`,
defined by

`v_y(s)=q^(-1/2)psi(ys), v_y(infinity)=0` for `y!=0`,

and

`v_0(s)=1/sqrt(q(q+1)), v_0(infinity)=-q/sqrt(q(q+1))`.

The upper unipotent subgroup is diagonal in this basis, while an upper
Borel matrix permutes the nonzero Whittaker labels with a phase.

## 2. Exact Bruhat--Borel factorization

Put

`D_r=[[r^2,0],[0,1]]`, `L=[[1,0],[1,1]]`,

`t_r=-r/(r+1)^2`,

`B_r=[[t_r,t_r(r+1)],[0,1]]`.

Then, projectively,

`G_r=D_r L B_r`.                                      `(TSKK1)`

Indeed, multiplying the right side by the scalar `-(r+1)^2` recovers
`[[r^3,r^3(r+1)],[r,-(r+1)]]` exactly.

The Borel factors act by

`rho(B_r)v_y=psi(-y(r+1))v_(-y(r+1)^2/r)`,

`rho(D_r)v_z=v_(z/r^2)`.                              `(TSKK2)`

## 3. The fixed Kloosterman matrix

Let `Kl(a)=sum_(u!=0)psi(u+a/u)`.  Directly applying
`L^(-1).s=s/(1-s)` gives

`<v_x,rho(L)v_y>`

` =q^(-1)psi(-x-y)Kl(xy)`, `x y!=0`,                 `(TSKK3)`

` =-sqrt(q+1)/q psi(-x)`, `x!=0,y=0`,

` =-sqrt(q+1)/q psi(-y)`, `x=0,y!=0`,

` =-1/q`, `x=y=0`.                                   `(TSKK4)`

This matrix is unitary because it is the Steinberg action of `L`; the
Kloosterman formula is an exact representation identity, not an entrywise
estimate.

## 4. Normal form of the curve coefficient

Let `K_delta(x,y)=<v_x,U_delta v_y>`.  Combining
`(TSKK1)--(TSKK4)` gives, for `x y!=0`,

`K_delta(x,y)=q^(-1) sum_(r!=0,-1) delta(r)`

` *psi(-x r^2+y(r+1)/r)`

` *Kl(-xy r(r+1)^2)`.                                 `(TSKK5)`

The zero-label row and column are the explicit one-variable sums

`K_delta(x,0)=-sqrt(q+1)/q`

` *sum_r delta(r)psi(-x r^2)`, `x!=0`,                `(TSKK6)`

`K_delta(0,y)=-sqrt(q+1)/q`

` *sum_r delta(r)psi(y(r+1)/r)`, `y!=0`,              `(TSKK7)`

`K_delta(0,0)=-q^(-1)sum_r delta(r)`.                 `(TSKK8)`

Thus the corrected square-root problem is a chirped Kloosterman transport
plus two explicit Gauss/Kummer boundary vectors.  This is the precise
interface for a nonabelian amplification or sheaf-theoretic estimate.

## 5. Untwisted boundary energies

For `delta=1`, orthogonality evaluates the boundary energies exactly:

`sum_(x!=0)|K_1(x,0)|^2`

` =(q+1)(q^2-q-4)/q^2`,                               `(TSKK9)`

`sum_(y!=0)|K_1(0,y)|^2`

` =(q+1)(2q-4)/q^2`.                                  `(TSKK10)`

Including `(0,0)` gives total column and row energies

`q+1-9/q` and `3-6/q`, respectively.                  `(TSKK11)`

The highly asymmetric boundary column has norm of order `sqrt(q)`.  It
cannot be discarded as a bounded-rank `O(1)` error when optimizing the
leading constant.  This explains why a core-block estimate alone does not
settle the full Steinberg or multiplicative-line compression norm.

## 6. Correct research target

The exact `2sqrt(q)` incidence endpoint is refuted at `q=113`.  Formulas
`(TSKK5)--(TSKK11)` instead support two viable questions:

1. prove `||K_delta||<=C sqrt(q)` with an explicit admissible `C` by
   treating the Kloosterman core and boundary vectors together;
2. identify the Satake and nonregular shell terms in the same Whittaker
   basis and test whether their zero-frequency contributions cancel
   `(TSKK6)--(TSKK8)` in the complete local operator.

Neither statement is claimed here.

## 7. Verification

`verify_twisted_steinberg_kirillov_kloosterman_normal_form.py` checks the
matrix factorization, the complete Whittaker basis, every entry of
`(TSKK3)--(TSKK8)` for all multiplicative twists over sampled prime
fields, and the exact untwisted boundary energies.
