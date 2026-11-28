# Conductor-One Geometric-Residue Jet

## 1. BFW's exact normalized local factor

Let `p` be an odd conductor prime, let `q=p`, and let `chi_0` have
conductor exponent one. Put

`epsilon=chi_0(-1) in {+1,-1}`.                      `(CGRJ1)`

BFW Section 4.2.2 gives the normalized local factor
`H_p(s,0)=tilde(H)_p(s,0)` explicitly in terms of the two local inverse
zeta factors

`Z_+(s)=1-p^(-1/2-s)`, `Z_-(s)=1-p^(-1/2+s)`.        `(CGRJ2)`

Specializing their formula to conductor exponent `n_p=1` gives an even
function of `s`. The local factor in the parity term is
`chi_0(1)+chi_0(-1)=1+epsilon`.

## 2. Exact endpoint jet

Direct differentiation of the published formula gives

`H_p(+/-1/2)=(p-1)/p^2`,                             `(CGRJ3)`

`H_p'(+/-1/2)=+/- 2(p+1)log(p)/p^2`,                 `(CGRJ4)`

`H_p''(+/-1/2)`

`=2[epsilon p+2p^3+4p^2+p-2]log(p)^2`

`  /[p^3(p-1)]`,                                     `(CGRJ5)`

and

`H_p'''(+/-1/2)`

`=+/- 2[3epsilon p^2+3epsilon p+4p^4+14p^3`

`        -13p^2+13p-12]log(p)^3/[p^3(p-1)^2]`.       `(CGRJ6)`

The signs in `(CGRJ4)` and `(CGRJ6)` follow from evenness. In particular,
the value and first derivative are independent of parity. Parity first
appears in the second derivative.

## 3. Consequence for the geometric degenerate term

BFW write

`DG(Psi)=sum_(sign=+/-) sign Res_(s=sign/2) DG(s,Psi)`, `(CGRJ7)`

and prove that their global endpoint poles have order at most four. A
residue at a pole of order at most four depends on the local holomorphic
factor only through derivatives of order `0,1,2,3`. Therefore
`(CGRJ3)--(CGRJ6)` determine the entire conductor-one finite-place
contribution to both geometric residues, including every parity term and
every logarithmic derivative.

This removes an unspecified finite Haar/Jacobi constant from the Han
Wu--BFW geometric-residue channel. It does not yet identify the resulting
global Laurent coefficient with the direct and swapped Ratios
projections: the good-prime factors, Archimedean jet and global test
normalization must be inserted in the same germ.

No full residue match, Motohashi wrapper, projected Li--Liu hypothesis or
Goldbach theorem is claimed.

## 4. Source and verification

The source is BFW equations defining `DG`, `tilde(H)_p`, the four cases for
`tilde(h)^(k,l)` and the closed formula immediately following them in
Section 4.2.2. `verify_conductor_one_geometric_residue_jet.py` symbolically
differentiates that exact closed formula, proves evenness, and checks
`(CGRJ3)--(CGRJ6)`.
