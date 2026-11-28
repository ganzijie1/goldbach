# Squarefree Geometric-Residue Jet Assembly

## 1. Local logarithmic derivatives

Let `U` be odd and squarefree. For each `p|U`, put

`epsilon_p=chi_(0,p)(-1) in {+1,-1}`

and let `H_p(s)` be the normalized conductor-one factor in
`conductor-one-geometric-residue-jet.md`. At `s=1/2`, define logarithmic
derivatives `ell_(j,p)=(partial_s^j log H_p)(1/2)`. The exact local jet
gives

`ell_(1,p)=2(p+1)/(p-1) log p`,                       `(SGRJ1)`

`ell_(2,p)=2(epsilon_p p-p-2)/[p(p-1)^2] log(p)^2`,  `(SGRJ2)`

`ell_(3,p)=2[-3epsilon_p p-3epsilon_p+2p^2-19p+27]`

`            /[(p-1)^3] log(p)^3`.                   `(SGRJ3)`

The parity dependence is confined to the small corrections in
`(SGRJ2)--(SGRJ3)`.

## 2. Exact squarefree product jet

Put

`H_U(s)=prod_(p|U) H_p(s)`, `L_j=sum_(p|U) ell_(j,p)`. `(SGRJ4)`

Then

`H_U(1/2)=prod_(p|U)(p-1)/p^2=phi(U)/U^2`,           `(SGRJ5)`

`H_U'(1/2)=H_U(1/2)L_1`,                             `(SGRJ6)`

`H_U''(1/2)=H_U(1/2)(L_1^2+L_2)`,                   `(SGRJ7)`

`H_U'''(1/2)=H_U(1/2)(L_1^3+3L_1L_2+L_3)`.          `(SGRJ8)`

Since every `H_p` is even,

`H_U^((j))(-1/2)=(-1)^j H_U^((j))(1/2)`.             `(SGRJ9)`

These are Bell-polynomial identities. They assemble the complete
squarefree finite-place germ without expanding exponentially many Leibniz
states.

## 3. Uniform size

For odd `p`, the coefficients in `(SGRJ1)--(SGRJ3)` are uniformly
bounded. In particular the elementary bounds

`|L_1|<=4 log U`, `|L_2|<=2(log U)^2`,

`|L_3|<=6(log U)^3`                                  `(SGRJ10)`

give

`|H_U^((j))(+/-1/2)|<=C_j phi(U)U^(-2)(log U)^j`,

`(C_0,C_1,C_2,C_3)=(1,4,18,94)`.                    `(SGRJ11)`

Thus the entire finite conductor residue jet has no positive power cost
and no `4^omega(U)` assembly loss.

This closes the squarefree finite-place part of Han Wu's geometric
residue. The remaining identity with the direct/swapped Ratios
projections lies in the Archimedean and global coefficient germ.

## 4. Verification

`verify_squarefree_geometric_residue_jet.py` differentiates random products
of the exact local BFW factors and compares them with `(SGRJ5)--(SGRJ9)`.
It also checks the stated local coefficient and global logarithmic bounds.
