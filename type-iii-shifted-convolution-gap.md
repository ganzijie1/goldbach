# Type-III Shifted-Convolution Gap

## 1. Test point

The first uncovered Heath--Brown face is the three-balanced pattern

`N^(1/3) * N^(1/3) * N^(1/3)`.                      `(T3G1)`

Any two-way grouping has lengths `M=q^(1/3)` and `L=q^(2/3)`.  This point is
outside the equal-length Blomer--Pascadi window.

## 2. The unequal Kloosterman theorem alone is still insufficient

Insert `(M,L,c)=(q^(1/3),q^(2/3),q)` into the explicit factor in their
Theorem 5.5.  The `F_0` contributions save `q^(-1/8)`, and several other
terms save `q^(-1/30)` or `q^(-1/45)`.  However, the term

`[(M^2+L^2)/q^(6/5)]^(1/6)`                         `(T3G2)`

has exponent

`[4/3-6/5]/6=1/45`.                                  `(T3G3)`

It grows rather than saves.  Thus the all-modulus unequal Kloosterman bound,
by itself, does not close the three-balanced Type-III face.

## 3. Why the published twisted-moment proof still succeeds

Blomer--Pascadi also use the shifted-convolution estimate

`q^o(1)[(L/M)^(1/4)q^(-1/4)
       +(L/M)^(1/2)q^(-1/2)+q^(-1/2+2theta)]`,       `(T3G4)`

with `theta=7/64`.  At the Type-III point the three exponents are

`-1/6`, `-1/3`, `-9/32`.                             `(T3G5)`

Hence this separate estimate saves `q^(-1/6+o(1))`.  Their final `1/90`
uniform saving comes from optimizing a portfolio of estimates; it is not a
corollary of one Kloosterman inequality.

## 4. Translation to the von Mangoldt energy

For `(VTK-E)`, the analogous Type-III block arises after Heath--Brown
decomposition of the four von Mangoldt factors and the determinant equation
`nm' plus_or_minus mn'=hN`.  To reuse `(T3G4)`, one needs a centered shifted-
convolution theorem for the resulting Möbius/logarithmic coefficient blocks,
uniform at the prescribed arbitrary even modulus and retaining the odd-twist
multiplier.

A sufficient form is: for every Type-III dyadic block, after zero-determinant
and local-density subtraction,

`E_TypeIII^circ <<N^(3-delta)`                       `(HB-SCIII)`

for some fixed `delta>0`.  Since `phi(N)=N^(1-o(1))`, this would be little-oh
of the threshold in `(VTK-E)`.

The classical shifted-convolution estimate in `(T3G4)` concerns Hecke
coefficients in a `GL(2)` moment.  It does not state `(HB-SCIII)` for four
von Mangoldt factors.  Transferring it requires the full Heath--Brown
coefficient decomposition and exact main-term matching, not just a change
of notation.

## 5. Consequence

The current automorphic route splits cleanly:

- balanced Type-II faces have a candidate Kloosterman power saving;
- fully short faces can be grouped into those Type-II regions;
- three-balanced Type-III faces require a new centered shifted-convolution
  input such as `(HB-SCIII)`;
- long-variable Type-I faces still require their own dispersion/GRH audit.

This identifies the first genuinely missing analytic estimate in the length
polytope, rather than attributing all remaining work to a generic Kuznetsov
step.

Primary source:

- Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic
  characters*, Sections 5--6: https://arxiv.org/abs/2607.24311

## 6. Status

The exponent substitutions `(T3G3)` and `(T3G5)` are exact.  The needed
von-Mangoldt shifted-convolution estimate `(HB-SCIII)` is not proved.

