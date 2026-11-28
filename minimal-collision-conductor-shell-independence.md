# Minimal-Collision Conductor-Shell Independence

## 1. Statement

Insert the BFW conductor-one matrix test into the last two columns of
Yang's minimal Godement section.  Let the inner `GL(2)` representation be
the unramified principal series induced from
`|.|^(nu_2)` and `|.|^(nu_3)`, with normalized spherical Whittaker vector
`W_nu(1)=1`.

On both regular Jacquet shells which can contribute to the conductor
crossing, the local finite-field operator is independent of
`nu_2-nu_3`:

- on the first negative shell, the moving-lattice incidence forces
  `D=HC^(-1) in GL_2(O)`, hence `W_nu(D)=1`;
- on the conductor-matched integral shell, right Iwasawa reduction has
  unit diagonal and
  `W_nu(D)=psi(D_12/D_22)=e_p(beta Yt)`, again with no Satake parameter.

Every deeper integral shell either vanishes by conductor-one additive
orthogonality or lies outside spherical Whittaker support.  These
vanishings are also uniform in the unramified inducing parameters.

Consequently the regular conductor crossing at the minimal-Eisenstein
collision is not an entrywise perturbation of the central matrix.  Once
the two shells are assigned by the exact local transfer, their centered
Gram-normalized block is the same

`T_p=(p-1)^(-1)P B_1P`

throughout the Cauchy family.  In particular the fourth-Schatten
cancellation cannot be destroyed by moving `nu` around a shrinking
collision contour.

## 2. Boundary channels

The statement is deliberately restricted to the regular conductor block.
Positive radial boundary shells may retain a Satake generating series,
but that series has already been resummed as

`L_p(1/2+a,sigma tensor theta)-1`.

On a shrinking contour `|nu_j|=O(1/log U)`, its Satake moduli are
`p^(O(1/log U))`.  The standard local-factor bounds therefore change by
at most `p^(O(1/log U))`, whose squarefree product is bounded as in the
shrinking-Cauchy lemma.  The exact Haar scalar and assignment of this
boundary channel remain part of `(YDRT)`.

## 3. Effect on `(YUCT)`

This closes the dangerous local-cancellation part of `(YUCT)`: the regular
finite conductor block is exactly independent of the colliding inner
Satake parameters, rather than merely close to it in entrywise norm.

It does not prove:

1. the recombination of Yang's two explicit Jacquet shells with the BFW
   transfer, if one insists on a direct coordinate proof rather than the
   closed relative-character theorem;
2. uniform Cauchy extraction for the complete global boundary family;
3. `(YDRT)`, the equality with the full Mobius--Ratios projection operator.

Thus this module leaves global/boundary and Archimedean `(YUCT)` content,
whose analytic estimates are closed by the subsequent finite-boundary and
Archimedean Gram modules, while exact same-test realization remains in
`(GATI)`,
not instability of the regular conductor matrix.

## 4. Inputs

The exact shell identities are proved in
`jacquet-whittaker-compact-shell.md`,
`integral-jacquet-conductor-matched-fourier.md`,
`integral-jacquet-generic-gauss-vanishing.md`, and
`integral-jacquet-nonunit-support-vanishing.md`.  The nesting into the
minimal section is `minimal-godement-nesting-reduction.md`.
