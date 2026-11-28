# Amplified Ratios Diagonal Deformation

## 1. Insert the linear amplifier before taking diagonals

After the functional-equation conversion in `(VRK10)`, write

`R_chi(a,b;S,T)`
` =L(a,chi)L(b,bar(chi))/[L(S,chi)L(T,bar(chi))].`   `(ARD1)`

Let

`P_chi=sum_(h<=H)p_h chi(h)`                         `(ARD2)`

and consider `R_chi overline(P_chi)`, as required in `(AD2R)`.  Expanding
the two reciprocal series gives the character phase

`chi(ml)bar(chi(nzh))`.                              `(ARD3)`

Consequently the direct AFE diagonal is

`ml=nzh`.                                            `(ARD4)`

In the dual AFE half the numerator variables interchange and the diagonal
is

`nl=mzh`.                                            `(ARD5)`

Thus the amplifier changes both diagonal equations, but it does not create
a third AFE main term.

## 2. Exact local deformation

Fix `p not|q`, put

`x=p^(-A), y=p^(-B), U=p^(-S), V=p^(-T)`,            `(ARD6)`

and let `c=v_p(h)`.  The local direct diagonal is

`D_c(x,y,U,V)`
` =sum_(i+k=j+r+c; i,j>=0; k,r in {0,1})`
`    x^i y^j(-U)^k(-V)^r.`                          `(ARD7)`

For `c=0`, this is the ordinary Ratios factor

`D_0=(1-yU-xV+UV)/(1-xy).`                          `(ARD8)`

For every `c>=1`, exact summation gives

`D_c=x^(c-1)(x-U)(1-xV)/(1-xy).`                    `(ARD9)`

Hence the amplifier deformation at `p^c||h` is

`rho_(p,c)(A,B;S,T)`
` =x^(c-1)(x-U)(1-xV)/(1-yU-xV+UV).`                `(ARD10)`

Define the finite multiplicative factor

`rho_h(A,B;S,T)=prod_(p^c||h)rho_(p,c)(A,B;S,T).`   `(ARD11)`

Primes dividing `q` do not occur: if `(h,q)>1`, then every primitive
character term in `(ARD2)` vanishes.

## 3. The two amplified main terms

Let `Z_q(A,B;S,T)` be the unamplified local product from `(AFE8)`.  For an
arbitrary finite amplifier set

`Z_(q,P)(A,B;S,T)`
` =sum_((h,q)=1) overline(p_h)`
`    Z_q(A,B;S,T)rho_h(A,B;S,T).`                   `(ARD12)`

The direct and dual exact-AFE diagonals are therefore

`phi^*(q) Z_(q,P)(a,b;S,T)`                         `(ARD13)`

and

`sum_(e=0,1) M_e(q)X_(q,e)(a)X_(q,e)(b)`
`  *Z_(q,P)(1-b,1-a;S,T).`                          `(ARD14)`

Equations `(ARD13)--(ARD14)` include arbitrary, nonmultiplicative
coefficients `p_h`; multiplicativity is used only after fixing one `h`.
They reduce to the two ordinary Ratios main terms when `P_chi=1`.

For the original differentiated quotient use

`a=s+z, b=1-s-z, S=s-z+A, T=1-s+z-B`               `(ARD15)`

and retain the functional-equation quotient

`G_(q,e)(B;s,z)=X_(q,e)(s+z)/X_(q,e)(s-z+B).`       `(ARD16)`

The amplified differentiated main model is the mixed `A,B` derivative of
the parity-resolved version of `(ARD13)--(ARD14)`, multiplied by `(ARD16)`.
Differentiation must act on `rho_h`, `Z_q`, and `G`; omitting any of these
terms loses genuine logarithmic local or archimedean contributions.

## 4. What this closes and what it does not

This proves the exact direct and swapped diagonal algebra for a finite
linear amplifier.  In particular, the amplifier-dependent main term and
all its good-prime Euler deformations are explicit; they are not an
additional conjectural constant.

It does not prove `(AD2R)`.  The following remain:

1. a power-saving estimate for the centered nonzero congruence classes,
   uniformly for `H<=q^(4/15)` and the unbalanced length polytope;
2. uniform reciprocal truncation and passage to the critical boundary;
3. the signed two-piece/positive-negative assembly `(TPA-Z)` relating the
   transformed determinant zero frequencies to the already present
   equality diagonals without double counting; their good-prime Euler
   factors are matched in `amplified-zero-frequency-euler-match.md`;
4. imprimitive and nonunit prime-power assembly for the original even
   character family.

Thus the amplifier main term is identified, while the amplified Ratios
remainder and the Li--Liu slow spectral hypothesis remain open.
