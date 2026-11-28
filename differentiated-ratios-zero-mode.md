# Differentiated Ratios Zero-Mode Bridge

## 1. The unamplified ratio and its derivative

For the no-amplifier block, define

`Q_chi(A,B;s,z)`
` =L(s+z,chi)^2/[L(s-z+A,chi)L(s-z+B,chi)].`         `(DRZ1)`

In the absolute half-plane,

`partial_A partial_B Q_chi|_(A=B=0)`
` =L(s+z,chi)^2 L'(s-z,chi)^2/L(s-z,chi)^4`,         `(DRZ2)`

which is the long Voronoi ratio kernel from `(VRK6)`.

Apply the functional equation to the second quotient in `(DRZ1)`.  With
`a=s+z`, `b=1-s-z`, `S=s-z+A`, `T=1-s+z-B`, one obtains

`Q_chi(A,B;s,z)`
` =G_(q,e)(B;s,z)`
`  *L(a,chi)L(b,bar(chi))/[L(S,chi)L(T,bar(chi))]`,  `(DRZ3)`

where

`G_(q,e)(B;s,z)=X_(q,e)(s+z)/X_(q,e)(s-z+B)`.       `(DRZ4)`

The root numbers cancel.  Differentiating `(DRZ3)` differentiates both the
Ratios factor and `G`; the latter terms are the required gamma/conductor
derivatives and may not be discarded.

## 2. Exact main-term function

The exact AFE calculation gives the parity-resolved primitive `2/2` Ratios
main function

`M_(q,e)(a,b;S,T)`
` =M_e(q)[Z_q(a,b;S,T)`
`  +X_(q,e)(a)X_(q,e)(b)Z_q(1-b,1-a;S,T)].`         `(DRZ5)`

The first term is the direct diagonal.  The second is the swapped diagonal,
including the conductor powers and gamma quotients.  Summing `(DRZ5)` over
`e` before inserting `G` recovers the unconverted function

`M_q=phi^*(q)Z_q+H_q Z_q(1-b,1-a;S,T).`             `(DRZ6)`

The separate Poisson-zero calculation proves that its finite Euler factors
agree prime by prime with the swapped term.

Therefore the required parity-resolved AFE main model for `(DRZ2)` is not a
new unknown constant.  It is exactly

`sum_(e=0,1) partial_A partial_B`
` [G_(q,e)(B;s,z) M_(q,e)(a,b;S,T)]|_(A=B=0).`       `(DRZ-M)`

The parity sum must be taken after multiplication by `G_(q,e)`.  In general
`G_(q,0) != G_(q,1)`, so multiplying the already combined `M_q` by one
gamma quotient would give incorrect archimedean coefficients.

## 3. Why differentiation is legitimate

Work first with `Re(S),Re(T)>1/2+eta` and choose circles
`|A|=|B|=c/log q` that avoid zeros.  The AFE kernels, local Euler products
and gamma quotients are analytic on this polydisc.  Cauchy's formula permits
termwise differentiation and costs only `(log q)^2`.  Since all direct and
swapped identities hold as analytic identities in the shifts, their mixed
derivatives agree automatically.

This proves the equality-diagonal target formula at a fixed
right-half-plane regularization.  It does not by itself prove that the
signed sum of Poisson zero frequencies from the nonzero determinant layers
equals that target: the direct and dual equality diagonals are already
present in the exact two-piece AFE, so adding a separately identified
swapped zero mode would double count it.  A fixed-determinant proof therefore
requires the signed assembly `(TPA-Z)` in
`two-piece-afe-poisson-assembly-audit.md`.  The primitive-first additive
route instead annihilates its zero mode exactly by `(PZA-Z)`.  This module
does not provide uniform passage through critical zeros as `eta->0` or
bound the reciprocal truncation tails.

## 4. Scope of the closure

For the primitive, unamplified local block, the direct diagonal, swapped
diagonal, finite Euler factors, gamma derivatives and parity coefficients
are all fixed by `(DRZ-M)`.  Combined with Pascadi/Bettin--Chandee, this
removes the zero-mode ambiguity from the balanced point
`(alpha,beta)=(1,0)` before the critical-line limit.

The following remain outside this bridge:

1. a nontrivial amplifier, whose twist changes the diagonal equations and
   local Euler factors;
2. imprimitive characters and nonunit prime-power strata in the original
   even-character family;
3. uniform smoothed reciprocal truncation and the limit `eta->0`;
4. the highly unbalanced checkerboard cone and the other Vaughan faces.

Thus the parity-resolved AFE diagonal model is proved.  The signed global
Poisson assembly and the Li--Liu slow spectral hypothesis are not.

Source modules:

- `zero-frequency-swapped-ratios-euler-match.md`;
- `exact-afe-two-diagonal-ratios-main.md`.
- `two-piece-afe-poisson-assembly-audit.md`.
