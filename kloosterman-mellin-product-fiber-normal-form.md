# Kloosterman Cubic Mellin Product-Fiber Normal Form

## 1. Purpose

The remaining sixth-order problem is analytic: after `(USS3)`, one must
save `q^(-1/10+epsilon)` in the generic short box.  This note gives an exact
normal form for the relevant cubic Kloosterman row operator.  It does not
prove that saving.  It identifies it with a restricted uncertainty theorem
for rank-one product-character fibers and records the exact principal-
character correction.

Let `G=F_q^*`, `N=q-1`, and

`U(t,h)=K_q(th)/q`, `t,h in G`.                       `(PF1)`

For `a in ell^2(G^3)`, define the rowwise cubic map

`(V_3(U)a)(t)=sum_(h_1,h_2,h_3) a(h_1,h_2,h_3)
                         prod_(i=1)^3 U(t,h_i)`.       `(PF2)`

## 2. Exact Mellin factorization

Use the unitary Mellin transform

`(Ff)(chi)=N^(-1/2)sum_h f(h) conjugate(chi(h))`.     `(PF3)`

Put

`m_chi=sum_(a in G) K_q(a)/q conjugate(chi(a))
      =tau(conjugate(chi))^2/q`.                      `(PF4)`

Thus `|m_chi|=1` for `chi!=1`, while `m_1=q^(-1)`.  Let `D` be the
diagonal multiplier `D_(chi,chi)=m_chi`, let `R` invert every character,
and define

`(B_0b)(rho)=N^(-1)sum_(chi_1 chi_2 chi_3=rho)
                         b(chi_1,chi_2,chi_3)`.        `(PF5)`

Direct expansion gives the operator identity

`F V_3(U)=B_0 D^(tensor 3) R^(tensor 3) F^(tensor 3)`. `(PF6)`

Every product fiber in `(PF5)` has `N^2` points.  Distinct fibers are
disjoint, hence

`B_0 B_0^*=I_N`.                                     `(PF7)`

So the unphased product-fiber map is already a coisometry.  Mellin
diagonalization alone cannot create any negative power of `q`.

## 3. The exact principal-character defect

Write `delta=1-q^(-2)` and `w_chi=|m_chi|^2=1-delta 1_(chi=1)`.
The rows in `(PF6)` still have disjoint supports, so

`S:=V_3(U)V_3(U)^*`

is Mellin-diagonal.  Its eigenvalue at `rho` is

`s_rho=N^(-2)sum_(chi_1chi_2chi_3=rho)
                    prod_i w_(chi_i)`
`     =1-3delta/N+3delta^2/N^2
        -delta^3/N^2 1_(rho=1)`.                     `(PF8)`

In particular `S` is invertible and `s_rho=1+O(q^(-1))` uniformly.  Define

`C=S^(-1/2)B_0D^(tensor 3)`.                         `(PF9)`

Then `CC^*=I_N`.  The polar row-space projector of the full cubic frame is

`Pi_q=(R^3F^3)^* C^*C (R^3F^3)`.                    `(PF10)`

This is the Mellin product-fiber form of the projector previously defined
from `V_3(U)^*(V_3(U)V_3(U)^(-1))V_3(U)`.

## 4. Exact short-interval target

Let `E_I` extend functions on `I^3` by zero, and let `P` be any orthogonal
projector on the short tensor cube.  Since `C` is a coisometry, `(PF10)`
gives

`||Pi_q E_I P||
 =||C R^3F^3 E_I P||`.                              `(PF11)`

Equivalently, for `x` in the selected short sector one must control

`sum_rho s_rho^(-1) |N^(-1)
  sum_(chi_1chi_2chi_3=rho) prod_i m_(chi_i)
  (F^3E_Ix)(conjugate(chi_1),conjugate(chi_2),
            conjugate(chi_3))|^2`.                  `(PF12)`

For the distinct third-chaos projector `P=P_6`, `(DPA3)` is exactly

`||C R^3F^3E_IP_6|| << q^(-1+epsilon)`.              `(PF13)`

Thus the missing theorem is not cancellation of bare Jacobi phases.  It is
a largest-principal-angle estimate between the Gauss-rotated Mellin image
of the interval chaos and the `N` rank-one product fibers.  Replacing the
interval image by an arbitrary `H^3`-dimensional subspace is false, while
using only `(PF7)` gives norm one and no saving.

## 5. Consequences for possible proof tools

The normal form imposes three requirements on a useful estimate.

1. It must retain the interval projector after Mellin transformation.
2. It must retain the Gauss multipliers `m_chi`; their moduli alone contain
   no cancellation.
3. It must couple different points inside each product fiber strongly
   enough to control the largest angle, not merely its average trace.

Consequently ordinary Hausdorff--Young, Young convolution, product-fiber
Cauchy--Schwarz and Strassen restriction monotonicity cannot prove
`(PF13)`.  A viable route must be a Gauss-rotated multiplicative large
sieve, or an equivalent fourth-Schatten estimate after expanding two
copies of `(PF12)`.

## 6. Verification boundary

`verify_kloosterman_mellin_product_fiber.py` checks `(PF4)--(PF11)` on
sampled prime fields, including the full matrix factorization, the exact
eigenvalues `(PF8)`, polar normalization, and restricted-projector norm
identity for sampled coordinate sectors.  It does not prove `(PF13)`,
`(RSB3)`, `(FRL3)`, `(TSF6)` or slow Hypothesis S.
