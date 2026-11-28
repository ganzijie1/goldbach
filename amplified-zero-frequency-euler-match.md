# Amplified Zero-Frequency Euler Match

## 1. Keep the amplifier coefficient separate from the Mellin geometry

After absorbing the linear amplifier into the reciprocal variable, write

`u=lh`, `c_u=sum_(lh=u)mu(l)l^(-t)p_h`.              `(AZE1)`

For the determinant `mz-nu=Delta`, Pascadi's Poisson zero frequency contains
`d=(u,z)` and the same two Mellin variables `w,r` as in `(ZRM3)--(ZRM6)`.
For a fixed amplifier label `h`, the important exponent is

`l^(-t)u^(-r)=l^(-t-r)h^(-r)`,                     `(AZE2)`

not `u^(-t-r)`.  Replacing the coefficient by `u^(-t)` would insert the
spurious factor `h^(-t)` and destroy the Ratios match.

## 2. Local zero-frequency factor with `p^c||h`

Put

`A=t+r`, `B=s-w+1-r`, `g=1-w`,                     `(AZE3)`

and let `k,j in {0,1}` be the valuations of the two Mobius variables `l,z`.
Up to the lift zeta factor, the local state is

`(-1)^(k+j)p^(-Ak)p^(-rc)p^(-Bj)`
` *p^(g min(c+k,j)).`                               `(AZE4)`

For `c=0`, summing the four states and the local lift series gives the
unamplified factor

`E_(p,0)`
` =[1-p^(-A)-p^(-B)+p^(-s-t)]/[1-p^(-w)].`          `(AZE5)`

For every `c>=1`, `min(c+k,j)=j`, hence

`E_(p,c)`
` =p^(-rc)[1-p^(-(t+r))][1-p^(-(s-r))]`
`   /[1-p^(-w)].`                                   `(AZE6)`

## 3. Equality with the amplified Ratios deformation

Use the unamplified identification

`A_R=r`, `B_R=1-w-r`, `S=s`, `T=t`.                 `(AZE7)`

Then the local numerator of `E_(p,0)` is

`N_p=1-p^(-B_R-S)-p^(-A_R-T)+p^(-S-T).`             `(AZE8)`

The deformation `(ARD10)` becomes

`rho_(p,c)`
` =p^(-rc)[1-p^(-(s-r))][1-p^(-(t+r))]/N_p.`        `(AZE9)`

Comparing `(AZE5)`, `(AZE6)` and `(AZE9)` proves the exact identity

`E_(p,c)=E_(p,0)rho_(p,c)`                          `(AZE-M)`

for every good prime and every `c>=1`.  At the swapped residue

`w=a+b-1`, `r=1-b`,                                 `(AZE10)`

the ordinary factor is `Z_q(1-b,1-a;s,t)` and the multiplier is precisely
the fixed-`h` swapped deformation in `(ARD14)`.  Arbitrary amplifier
coefficients then match by finite linearity.

Although `(AZE9)` is written as a quotient, its denominator cancels against
the numerator of `E_(p,0)`.  The actual deformed factor `(AZE6)` has no new
shift pole.  At the central real shifts its Ratios denominator is

`N_p=(1-p^(-1-eta))^2 !=0`,                          `(AZE11)`

and hence, for fixed `h`, `rho_h` is analytic on a sufficiently small shift
polydisc.  If `K(w,r)` is the unamplified Barnes/gamma kernel and
`(w_0,r_0)` is one of its simple residue points, then

`Res_(w=w_0)[K(w,r)E_h(w,r)]`
` =rho_h(w_0,r) Res_(w=w_0)[K(w,r)E_1(w,r)].`        `(AZE12)`

The same statement holds iteratively for the two-variable residue.  Mixed
shift differentiation subsequently acts on `rho_h` as required.  Thus the
amplifier creates no new contour poles or gamma coefficient: its residue
problem is inherited from the unamplified contour assembly.

## 4. Consequence and remaining work

There is no unidentified finite Euler factor in the amplified Poisson zero
frequency.  At all primes away from the conductor it agrees exactly with
the amplified swapped AFE diagonal, including arbitrary prime powers in the
amplifier label.  Labels with `(h,q)>1` vanish on the primitive character
side and are omitted.

This does not yet prove equality of the complete main terms.  It remains to

1. complete the unamplified two-sign Barnes/gamma contour assembly; the
   fixed-`h` residue then follows from `(AZE12)`;
2. assemble primitive inclusion-exclusion and nonunit strata at an
   arbitrary even conductor;
3. bound the residual contours and reciprocal tails uniformly at the
   critical boundary;
4. prove the centered amplified nonzero-frequency remainder `(AD2R)`.

Thus the amplified finite-prime zero-mode match is closed, but the Li--Liu
slow spectral hypothesis is not proved.
