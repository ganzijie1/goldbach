# Unit-R Shell Character Modulation

## 1. Character labels

Retain

`nu=xi omega' omega_sigma`,

`theta=chi xi omega'`

from the central-beta and scalar ledgers.  Let

`r=c_11/b_12 in k^x`                                  `(URSCD1)`

be the BFW projective matrix coordinate.  All characters below are
extended by zero at zero.

## 2. The normalized `v(alpha)=-1` shell

The incidence relation is

`R=a(r+Y)`.                                           `(URSCD2)`

After inserting the alpha, R and y characters, the shell kernel at fixed
`C` is

`K_-(r)=sum_(a in k^x)sum_(Y in k)`

` bar(nu)(a)theta(a(r+Y))xi(Y)`.                      `(URSCD3)`

Set `Y=ru`.  Then

`K_-(r)=(theta xi)(r)`

` *[sum_a bar(nu)(a)theta(a)]`

` *[sum_u theta(1+u)xi(u)]`.                         `(URSCD4)`

Hence `K_-=0` unless `theta=nu`; in the matching case it is a Jacobi
scalar times the single multiplicative character `(theta xi)(r)`.  It is
a modulation in the matrix projective coordinate and therefore a unitary
translation of Mellin character labels, not a scalar diagonal.

## 3. The normalized `v(alpha)=0` shell

For the conductor-matched shell, `R=aY` in the residue field.  The slack
coordinate is bijective with `t in k^x`, and the spherical phase is
`e(Yt)`.  Its complete finite kernel is therefore

`K_0=sum_(a,Y,t in k^x)`

` bar(nu)(a)theta(aY)xi(Y)e(Yt)`.                     `(URSCD5)`

Since `Y!=0`,

`sum_(t in k^x)e(Yt)=-1`.                             `(URSCD6)`

Consequently

`K_0=-[sum_a bar(nu)(a)theta(a)]`

`       *[sum_Y (theta xi)(Y)]`.                     `(URSCD7)`

This vanishes unless

`theta=nu`, `theta xi=1`.                             `(URSCD8)`

When nonzero, it is a character-dependent scalar independent of `C`.

## 4. Local consequence

The `g=0` shell is scalar, while the `g=-1` shell is a single norm-one
character relabeling.  They do not create an additional dense residue
operator, but the relabeling must be composed explicitly with the BFW
matrix kernel.  To finish
`(GJH_p)`, one still has to:

1. match these diagonal Jacobi/Gauss scalars with the natural synthesis
   Grams and the source normalization;
2. include the positive-R diagonal Satake series;
3. assign nonregular matrix divisors and distributional `alpha=0`
   residues to the projected boundary sector.

No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 5. Verification

`verify_unit_R_shell_character_diagonalization.py` exhausts all character
triples and projective residues over sampled prime fields, checking
`(URSCD3)--(URSCD8)` against direct finite sums.
