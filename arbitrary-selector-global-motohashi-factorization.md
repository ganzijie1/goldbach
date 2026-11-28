# Arbitrary-Selector Global Motohashi Factorization

## 1. The conductor-one selector space

Let `q` be an odd prime and let `chi_0` range over the nontrivial
multiplicative characters of `F_q^*`.  Balkanova--Frolenkov--Wu use the
local matrix-space tests

`Psi_(chi_0)=L_(n(varpi^(-1)))R_(n(varpi^(-1)))phi_(chi_0)`, `(AGM1)`

`phi_(chi_0)(X)=chi_0(x_4/x_1)1_(K_0(varpi))(X)`.       `(AGM2)`

The map `K_0(varpi)->F_q^*`, `X->x_4/x_1`, has uniform fibers.  Hence

`<phi_(chi_0),phi_(chi_1)>=c_q 1_(chi_0=chi_1)`.       `(AGM3)`

The two translations in `(AGM1)` preserve additive Haar measure on
`Mat_2`, so the same orthogonality holds for the `Psi_(chi_0)`.  Therefore
the synthesis map

`B_q:b=(b_(chi_0))->sum_(chi_0)b_(chi_0)Psi_(chi_0)`   `(AGM4)`

is a scaled isometry.  In particular, an arbitrary superposition of local
selectors is allowed before applying the global Motohashi distribution;
there is no `l1` summation over `chi_0`.

## 2. Exact Euler-factor crossing

Fix common factorizable tests away from `q`, and form the global test

`Psi_b=sum_(chi_0)b_(chi_0)Psi_(chi_0) tensor Psi^q`.  `(AGM5)`

Han Wu's fourth-moment projection is a product of local Mellin integrals.
BFW compute its conductor-one factor exactly as

`g'_q(chi,chi_0)=c'_q K_q(chi,chi_0)`,                `(AGM6)`

where `K_q` is the finite Motohashi crossing matrix proved in
`steinberg-kloosterman-convolution-bound.md`; the Haar scalar `c'_q` is
independent of both characters.  Linearity and the Euler product therefore
give

`M_4(Psi_b)=sum_chi W_chi sum_(chi_0)`

`                 c'_q K_q(chi,chi_0)b_(chi_0)`.     `(AGM7)`

Here `W_chi` contains every Archimedean factor, every good-prime local
factor and the global fourth `L`-value.  Its dependence on `chi` is
arbitrary for the operator argument.  Equation `(AGM7)` is the exact
global matrix factorization

`C_q=D_W (c'_q K_q) B_q`.                             `(AGM8)`

It is stronger than applying a scalar Motohashi formula separately to
each selector.

## 3. Centering and whitening

For every conductor-one selector, the continuous degenerate term vanishes:

`cond(pi(|.|^s,|.|^(-s)) tensor chi_0^(-1))=2>1`.     `(AGM9)`

Thus `DS(Psi_b)=0` for every superposition.  The remaining geometric
degenerate term is linear in `b` and consists of Han Wu's two residues

`Res_(s=1)M_4(Psi_b|1,s)-Res_(s=0)M_4(Psi_b|1,s)`.    `(AGM10)`

Remove these two coherent channels, the principal character and the exact
boundary/parity direction.  Normalize the regular conductor operator by
the flat double-Mellin scale:

`T_q=(q-1)^(-2)P_0K_qP_0`.                            `(AGM11)`

The proved local theorem gives

`||T_q||<=2sqrt(q)/(q-1)`.                            `(AGM12)`

Let `G_W=D_W^*D_W` and `G_B=B_q^*B_q`.  On their supports,

`G_W^(-1/2)D_W` and `B_qG_B^(-1/2)` are partial
isometries.  Consequently the whitened global regular crossing satisfies

`||G_W^(-1/2) C_q G_B^(-1/2)||`

` <=2sqrt(q)/(q-1)`.                                  `(AGM13)`

All good-prime Hecke--Mobius factors may be absorbed into `W_chi` or into
additional synthesis columns.  Their sizes cancel in the corresponding
Gram whitening.  This proves the arbitrary-selector, fixed-conductor part
of `(MCGF)` with wrapper exponent zero.

## 4. What is still not proved

Equation `(AGM13)` does not yet prove `(THCC)`.  Two arithmetic
identifications remain:

1. embed the two concrete length-`X` Ratios coefficient legs and the
   `0<|h|<=H` determinant register into the row and selector synthesis
   spaces of `(AGM8)` without changing their Gram operators by more than
   `H^14`;
2. prove that the two distributions in `(AGM10)`, including parity and
   ramified Euler corrections, are exactly the direct and swapped Ratios
   projections already subtracted in the target.

The displayed norm `(AGM13)` belongs to the unmodulated regular kernel.
The actual output-dependent shell uses the corrected `q^(-1/4)` block, so
the first item is now a test-embedding problem with the stricter `H^14`
budget, not an arbitrary-selector or global `l1` problem.  The second is an
explicit residue calculation.
No `(THCC)`, projected Li--Liu hypothesis or Goldbach theorem is claimed.

## 5. Sources and verification

- H. Wu, *On Motohashi's Formula*, arXiv:2001.09733, the full Schwartz
  test space, Euler-factorized fourth-moment projection and the formulas
  for `DG` and `DS`.
- O. Balkanova, D. Frolenkov and H. Wu, *On Weyl's Subconvex Bound for
  Cube-Free Hecke Characters: Totally Real Case*, arXiv:2108.12283,
  the conductor-one tests, selector lemma and exact local dual weight.

`verify_arbitrary_selector_global_motohashi_factorization.py` checks the
selector Gram matrix, exact superposition, diagonal-weight whitening and
the normalized regular crossing bound on all sampled prime fields.
