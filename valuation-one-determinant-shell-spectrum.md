# Valuation-One Determinant Shell Spectrum

## 1. The correct conductor-local shell

Let `N=p^2`, let `h in F_p^*`, and define

`S_h={X in Mat_2(Z/NZ): det X=p h (mod N)}`.          `(VDS1)`

This is the finite conductor-local model of the integer equation
`det X=hq`: reduction modulo `p` is singular, while the quotient by `p` is
retained modulo `p`.  For the entrywise pairing put

`G_h(Y)=sum_(X in S_h)e_N(<Y,X>)`.                   `(VDS2)`

The fibres `S_h` are pairwise disjoint.  Hence arbitrary weighted shell
tests `w_h`, with `supp(w_h) subset S_h`, satisfy

`||sum_h c_h w_h||_2^2=sum_h |c_h|^2||w_h||_2^2`.    `(VDS2a)`

Thus the determinant-lift label is an exact orthogonal register in this
finite local Gram norm; its cardinality creates no local `l1` or
`sqrt(H)` loss.  This does not by itself identify a global direct sum in
Han Wu's rank-two kernel.  Rational determinant scaling is compensated at
all adelic places, as audited in
`adelic-determinant-register-compensation.md`.

Using a determinant Lagrange multiplier `t (mod N)`, split the multiplier
sum into `t=0`, `t=pu` with `u!=0 (mod p)`, and `t` a unit modulo `N`.
The same two bilinear Gaussian sums as in the good-prime calculation give

`G_h(Y)=p^6 1_(Y=0)`

` +1_(p|Y) p^4 sum_(u!=0)e_p(det(Y/p)/u)`

` +p^2 sum_(t in (Z/NZ)^x)e_N(p h t+det(Y)/t)`.      `(VDS3)`

Every term in `(VDS3)` is exact.

## 2. Rank and depth decomposition

Write `D=det Y (mod p^2)`.  Lifting a unit `t_0 (mod p)` to
`t=t_0+pk` shows:

1. If `D` is a unit, the final sum in `(VDS3)` vanishes exactly.  Hence
   `G_h(Y)=0` whenever `Y (mod p)` has rank two.
2. If `D=pb` with `b!=0 (mod p)`, then

   `sum_(t unit)e_N(pht+D/t)=p Kl_p(h,b)`,            `(VDS4)`

   so every rank-one lift with first determinant digit `b` has

   `G_h(Y)=p^3 Kl_p(h,b)`.                            `(VDS5)`

3. If `Y (mod p)` has rank one and `D=0 (mod p^2)`, the unit sum is the
   Ramanujan sum `c_(p^2)(ph)=-p`, giving

   `G_h(Y)=-p^3`.                                    `(VDS6)`

4. If `Y=pZ`, then `D=0 (mod p^2)` and

   `G_h(pZ)=p^6 1_(Z=0)`

   ` +p^4 R_p(det Z)-p^3`,                           `(VDS7)`

   where `R_p(0)=p-1` and `R_p(d)=-1` for `d!=0`.

At zero this gives the exact shell size

`#S_h=p^3(p-1)(p+1)^2`.                              `(VDS8)`

Thus the conductor-local spectrum is supported only on singular dual
reduction.  The rank-two dual channel vanishes; the first regular
oscillation occurs on rank-one reduction through the Kloosterman parameter
`b=det(Y)/p`.

## 3. Normalized scales

By Weil's bound, the Kloosterman branch in `(VDS5)` is at most

`2p^(7/2)`.                                          `(VDS9)`

Relative to `(VDS8)`, this is

`2sqrt(p)/[(p-1)(p+1)^2]=2p^(-5/2)(1+O(p^(-1))).`   `(VDS10)`

The deepest branch `Y=pZ` can be as large as order `p^5`, only a factor
`p^(-1)` below the mass.  It is therefore a genuine degenerate channel and
must be matched to the polar/direct/swapped projections, not included in a
blanket regular-orbit estimate.

For a nonprincipal multiplicative character `chi` of `F_p^x`, put

`tau(chi)=sum_(x!=0)chi(x)e_p(x)`.

On the rank-one branch `det Y=pb`, `b!=0`, a second Mellin transform gives

`sum_(h!=0)chi(h)G_h(Y)`

` =p^3 bar(chi)(b)tau(chi)^2`.                       `(VDS11)`

For `b=0` this transform vanishes, and every deep branch `(VDS7)` also
vanishes because it is independent of `h`.  The nonprincipal lift-label
transform therefore isolates the Kloosterman channel and removes all flat
deep-degenerate channels exactly.

Equivalently, let `P_h` remove constants in the lift-label coordinate.
Every `Y=pZ` column and every shallow `b=0` column is annihilated by `P_h`.
On `h,b in F_p^x`, put `K(h,b)=Kl_p(h,b)`.  Equation `(VDS11)` says that
the multiplicative character bases on the two sides anti-diagonalize `K`.
For every nonprincipal `chi`,

`|tau(chi)^2|=p`.

Therefore

`||P_h K P_b||_(2->2)=p`,                             `(VDS12)`

and the centered shallow conductor block, including its factor `p^3`, has
exact normalized norm

`p^4/[p^3(p-1)(p+1)^2]`

` =p/[(p-1)(p+1)^2]=p^(-2)(1+O(p^(-1))).`           `(VDS13)`

This is stronger than the entrywise Weil estimate because it uses the full
lift-label transform.  It applies to the flat shell.  The output-dependent
Ratios/BFW weight changes this Kloosterman convolution into the quartic
incidence block, whose currently proved normalized gain is only
`p^(-1/4+o(1))`.

## 4. Consequence for `(MST)`

Equations `(VDS3)--(VDS7)` close the flat conductor-shell Fourier problem
that remained after the good-prime audit.  They also identify the correct
local transfer of the quotient `h`: it becomes the first argument of the
rank-one Kloosterman family.

The remaining local problem is weighted.  Linked Euler factors and Mobius
coefficients do not define an arbitrary weight at the conductor, but their
global truncation and primitive projector can couple to the singular
`Y=pZ` channel.  A complete local fundamental lemma must prove that the
actual conductor test has `(VDS3)` as its flat component, identify all deep
degenerate contributions with the two Ratios main terms, and bound the
weighted rank-one Kloosterman channel in the norm required by the global
matrix-space trace formula.

No such weighted global assembly is proved here.  In particular, the
local fibers cannot be inserted into the BFW test by intersecting supports:
the determinant valuation is carried through the outer torus variables of
the global kernel.  The result is an exact conductor-local spectral
diagonalization, not `(MST)` or the projected Li--Liu hypothesis.

## 5. Verification

`verify_valuation_one_determinant_shell.py` checks `(VDS3)--(VDS8)` in exact
cyclotomic arithmetic by direct enumeration for all `h` and all dual
matrices modulo `4` and `9`, and checks the closed branch formulas on larger
prime grids.  `verify_valuation_one_determinant_fourier_spectrum.py`
independently checks the shell orthogonality and `(VDS11)` on sampled dual
orbits through `p=5`.
