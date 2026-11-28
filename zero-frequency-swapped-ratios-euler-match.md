# Zero Frequency Matches the Swapped Ratios Euler Product

## 1. Two Mellin variables are necessary

The partial skeleton in `pascadi-zero-frequency-euler-skeleton.md` retained
the lift divisibility but suppressed the archimedean determinant integral.
To compare with the Ratios main term one must Mellin-transform both.

For the positive determinant shift `Delta=kq`, Pascadi's zero frequency is

`d/(lz) mu(l)l^(-t)mu(z)z^(-s) I_Delta(l,z)`,        `(ZRM1)`

where `d=(l,z)`, `d|k` for a prime conductor below the modulus, and

`I_Delta(l,z)=int f((x+Delta)/(Pz))g(x/(Pl))dx.`     `(ZRM2)`

Let `w` be the Mellin variable dual to `Delta`.  Direct changes of variables
give

`int_(Delta>0) I_Delta(l,z) Delta^(w-1)dDelta`

` =P^(w+1)lz int_(zu>lv)(zu-lv)^(w-1)f(u)g(v)dudv.` `(ZRM3)`

The lift condition contributes

`sum_(k>=1,d|k)(kq)^(-w)=q^(-w)d^(-w)zeta(w).`       `(ZRM4)`

Use the Mellin--Barnes identity

`(A-B)_+^(w-1)=1/(2pi i) int_(r)`

` Gamma(r)Gamma(w)/Gamma(r+w) A^(w-1+r)B^(-r)dr.`   `(ZRM5)`

With `A=zu`, `B=lv`, the reciprocal arithmetic exponents become

`l^(-t-r)`, `z^(-s+w-1+r)`, `d^(1-w)`.              `(ZRM6)`

## 2. Exact local Euler factor

The four squarefree Mobius states at `p` now give

`E_p(w,r;s,t)`

` =[1-p^(-t-r)-p^(-(s-w+1-r))+p^(-s-t)]/(1-p^(-w)).` `(ZRM7)`

The cancellation in the last exponent is exact:

`p^(-t-r)p^(-s+w-1+r)p^(1-w)=p^(-s-t).`             `(ZRM8)`

Gou--Wang--Xu define the local ordinary-Ratios factor by

`Z_p(A,B;s,t)`

` =[1-p^(-A-t)-p^(-B-s)+p^(-s-t)]/(1-p^(-A-B)).`   `(ZRM9)`

Set

`A=r`, `B=1-w-r`.                                    `(ZRM10)`

Then `(ZRM7)` and `(ZRM9)` give the exact identity

`prod_(p not|q) E_p(w,r;s,t)`

` =Z_q(r,1-w-r;s,t) zeta_q(w)/zeta_q(1-w).`         `(ZRM11)`

All primes dividing `q` are omitted on both sides.  Thus primitive
conductor corrections agree before any contour shift.

## 3. The swapped residue

The swapped numerator placement in the primitive `2/2` Ratios formula is

`Z_q(1-b,1-a;s,t).`                                  `(ZRM12)`

At the two Mellin values

`w=a+b-1`, `r=1-b`,                                  `(ZRM13)`

equation `(ZRM10)` gives

`A=1-b`, `B=1-w-r=1-a`.                              `(ZRM14)`

Therefore the finite-prime part of Pascadi's Poisson zero frequency matches
the swapped Ratios Euler product prime by prime.  The extra factor is

`zeta_q(a+b-1)/zeta_q(2-a-b).`                       `(ZRM15)`

It is precisely the factor on which the zeta functional equation acts when
the `w` contour is moved.  The gamma quotient in that functional equation,
the Barnes factor in `(ZRM5)`, and the two approximate-functional-equation
kernels must still be combined with the parity-dependent conductor factors
`H_q(a,b)`.  This is now an archimedean residue calculation; no unidentified
finite Euler factor remains.

Negative determinant shifts yield the reflected Barnes kernel and the same
finite-prime identity after interchanging the two numerator placements.

## 4. Consequence and remaining work

The finite arithmetic part of the zero-frequency/swapped-main matching is
proved.  The remaining steps are:

1. choose compatible AFE kernels for both numerator factors;
2. move the `w,r` contours and compute the residues at `(ZRM13)`;
3. verify that the combined gamma/conductor coefficient is exactly
   `H_q(a,b)` for both parities;
4. bound the shifted residual contours uniformly on the logarithmic-height
   box and through composite primitive conductor layers.

No full Ratios asymptotic or projected Li--Liu hypothesis is claimed.

## 5. Primary sources and verification

- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917v1, Corollary 1.5 and Theorem 5.3,
  `https://arxiv.org/abs/2611.34917`.
- H. Gou, V. Y. Wang and M. W. Xu, *Landau's problems through ratios of
  L-functions*, arXiv:2611.18825, equations (2.1)--(2.2) and (3.2),
  `https://arxiv.org/abs/2611.18825`.

`verify_zero_frequency_swapped_euler_match.py` checks the Mellin exponent
algebra, every local Euler state, the finite-product form of `(ZRM11)`, the
bad-prime omission and the swapped residue map `(ZRM13)--(ZRM14)`.
