# BFW Kernel in Two-Fourier Normal Form

## 1. Shifted-character vector

Let `k=F_q`, let `e` be a nontrivial additive character, and extend every
multiplicative character by zero at the origin.  For nonprincipal `chi`
define

`A_chi(x)=bar(chi)(x)chi(x+1)`.                         `(BFTF1)`

Then the regular BFW crossing is

`K_q(chi,psi)=sum_(x,y in k) A_chi(x)A_chi(y)psi(xy-1)`. `(BFTF2)`

The exclusions `x,y!=0,-1` and `xy!=1` are automatic under zero
extension for nonprincipal `chi,psi`.

## 2. Exact Gauss--Fourier factorization

For nonprincipal `psi`, put

`tau(bar(psi))=sum_(a in k^x)bar(psi)(a)e(a)`,

`Ahat_chi(t)=sum_(y in k)A_chi(y)e(ty)`.                `(BFTF3)`

Finite Fourier inversion gives

`psi(s)=tau(bar(psi))^(-1)`

`       sum_(a in k^x)bar(psi)(a)e(as)`                `(BFTF4)`

for every `s in k`, including `s=0` under zero extension.  Substitution
into `(BFTF2)` yields the exact normal form

`K_q(chi,psi)=tau(bar(psi))^(-1)`

` sum_(a in k^x)bar(psi)(a)e(-a)`

` sum_(x in k)A_chi(x)Ahat_chi(ax)`.                   `(BFTF5)`

Thus the five-factor kernel is a composition of:

1. the multiplicative shift `chi(x+1)/chi(x)`;
2. additive Fourier transform in one unipotent coordinate;
3. the incidence dilation `t=ax`;
4. the second shifted-character pairing;
5. a Gauss-normalized Mellin transform in `a`.

This is the finite residue-field analogue of Jacquet's factorization

`H_Std=F_(-eps_1,1/2) o psi(e^(-alpha_1))`

`      o F_(-eps_2,1/2)`.                              `(BFTF6)`

Equation `(BFTF5)` fixes all conjugations and the sign of the middle
additive phase.  To finish `(GJH_p)`, one must show that the two
multiplicative Fourier convolutions descending from Yang's concrete
Godement section reduce to `(BFTF5)` under the BFW--Jacquet open-cell
map, rather than to its transpose or complex conjugate.  Natural Gram
whitening would tolerate diagonal phases but not a different regular
operator.

## 3. Norm identities

The shifted vector has

`sum_x |A_chi(x)|^2=q-2`,

`Ahat_chi(0)=-1`,

`sum_t |Ahat_chi(t)|^2=q(q-2)`.                        `(BFTF7)`

These identities show that `(BFTF5)` uses the full nontrivial Fourier
mass; it is not a rank-one or zero-frequency approximation.

No Yang/BFW local equality, `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`,
projected Li--Liu hypothesis, or Goldbach theorem is claimed.

## 4. Verification

`verify_bfw_kernel_two_fourier_normal_form.py` checks `(BFTF2)--(BFTF7)`
for every pair of nonprincipal multiplicative characters over the sampled
prime fields.
