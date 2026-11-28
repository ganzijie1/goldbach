# Yang Dual-Slice Gauss Selector

## 1. Exact matrix identity on the dual slice

Yang's local type-I dual functional evaluates a Whittaker vector on

`g(z,y)=[[z,0,0],[0,z,0],[0,-y,1]]`.                 `(YDS1)`

Let `u_13(r)=I_3+rE_13`.  Direct multiplication gives

`g(z,y)u_13(r)=n_12(ry)n_13(rz)g(z,y)`.              `(YDS2)`

Yang's actual Whittaker definition (2.5) uses the standard generic
character

`theta(n)=psi(n_12+n_23)`.                            `(YDS3)`

The `n_13` in the printed equation (1.9) is a source typo: the map
`psi(n_12+n_13)` is not even a character of the nonabelian group `N_3`,
because multiplication adds the cross term `n_12 m_23` to the `(1,3)`
entry.  Equation (2.5), and the definition of a generic Whittaker model,
fix the intended coordinate unambiguously.

Hence every Whittaker function satisfies

`W(g(z,y)u_13(r))=psi(ry)W(g(z,y))`.                  `(YDS4)`

This is an exact identity in the local field, with no asymptotic or
stationary-phase argument.

## 2. Conductor-one Gauss projection

Let the residue field be `F_p`, let `chi` be nonprincipal, and choose
`r=a varpi^(-1)` with `a in F_p^*`.  Define

`W_chi=p^(-1/2)sum_(a in F_p^*)chi(a) pi(u_13(a/varpi))W`. `(YDS5)`

On a slice where `y` is integral, `(YDS4)` and the finite Gauss identity
give

`W_chi(g(z,y))`

`=p^(-1/2)tau(chi)bar(chi)(y)W(g(z,y))`               `(YDS6)`

when `y` is a unit, and zero when `y` lies in `varpi O`.  Since
`|tau(chi)|=sqrt(p)`, the multiplier in `(YDS6)` is a unit phase times a
multiplicative character.

The omitted fiber `y=0 mod varpi` is a genuine boundary orbit.  It is
not part of the regular character crossing and must join the finite-rank
boundary/residue sector.

## 3. Link with the BFW matrix test

The BFW test is obtained from a `K_0(varpi)` character by two unipotent
translations.  Its dual calculation contains the shifted linear factors
`x+1`, `y+1` and the incidence factor `xy-1`.  Equation `(YDS6)` supplies
one ramified character coordinate directly from Yang's dual slice.  It
does **not** by itself supply a shifted factor: that identification
requires carrying `y` through the maximal-parabolic Jacquet integral and
the BFW--Jacquet open-cell map.

Together with the isometric `Mat_2 -> Mat_(2x3)` Godement embedding, this
shows that the ramified selector is not merely guaranteed abstractly: one
of its Gauss-transform coordinates is literally the same unipotent
translation used by BFW.

To prove the complete `(MEU_p^diag)` identity one must first insert the
maximal-parabolic Jacquet integral, then unfold both matrix translations
and the `K_0(varpi)` character.  The target is
to recover, on the regular fibers,

`bar(xi(x))xi(x+1)bar(xi(y))xi(y+1)chi_0(xy-1)`.

No complete BFW kernel identity, `(MEU_p^diag)`, `(THCC)`, projected
Li--Liu hypothesis, or Goldbach theorem is claimed.

## 4. Verification

`verify_yang_dual_slice_gauss_selector.py` checks the matrix identity, the
failure of the printed `psi(n_12+n_13)` to be a group character, the
homomorphism law for `psi(n_12+n_23)`, and exact cyclotomic Gauss
projection for every nonprincipal character in the tested fields,
including the corrected vanishing boundary fiber.
