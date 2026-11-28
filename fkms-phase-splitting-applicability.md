# FKMS Applicability to the Phase-Split Kernel

## 1. The exact kernel to be estimated

The phase-splitting identity in
`squarefree-cubic-fixed-kernel-reduction.md` reduces the common-parameter
geometry to the one-coordinate family

`A_nu(h,k)=q^(-1)`
` [e_q(-(h+k)/nu)K_q(hk/nu^2)-1]`, `nu!=0`.          `(FA1)`

The interval variables have length

`H=q^(1/5+o(1))`.                                    `(FA2)`

The issue is whether the October 2026 FKMS v4 theorems already give the
operator-valued cancellation required after the two full frequency sums.

## 2. The bilinear theorem is below threshold

FKMS Theorem 1.1 treats

`sum_(m~M,n~N) alpha_m beta_n K(mn)`                 `(FA3)`

with arbitrary `ell^2` coefficients under

`M,N>=q^delta`, `MN>=q^(3/4+delta)`.                 `(FA4)`

For fixed `nu`, the additive factor in `(FA1)` separates as
`e_q(-h/nu)e_q(-k/nu)`, so it may be absorbed into the two coefficient
sequences.  The Kloosterman argument is a constant multiple of `hk`.
Thus the theorem has the correct kernel shape for one fixed nonzero `nu`,
but its length condition becomes

`H^2=q^(2/5+o(1))<q^(3/4+delta)`.                    `(FA5)`

It gives no nontrivial bound at the required scale.

## 3. The trilinear theorem also misses

FKMS Theorem 1.3 treats monomial kernels

`K(j^a m^b n^c)`                                    `(FA6)`

and is nontrivial when the long variable satisfies `J>=q^delta` and the
other two lengths satisfy

`MN>=q^(1/2+delta)`.                                 `(FA7)`

Taking `j=nu`, `M=N=H` still gives only `MN=q^(2/5)`.
Moreover the factor `e_q(-(h+k)/nu)` is not separable among the three
variables.  It is a genuine rational three-variable Artin--Schreier twist,
not a coefficient that can be inserted into `(FA6)`.

One cannot repair the threshold by grouping `(h,k)` only by their product.
For example over `F_7`, the pairs `(1,2)` and `(3,3)` have the same product
`2`, but sums `3` and `6`.  At `nu=1` the Kloosterman factors in `(FA1)`
agree while their additive phases differ.  Hence `(FA1)` does not descend
to a one-variable function of `hk` after the phase is retained.

## 4. The short quadrilinear example has the wrong geometry

The example following FKMS Theorem 1.3 can be nontrivial for variables of
length `q^(1/6+delta)`, but its kernel is

`K(bar(m_1)n_1-bar(m_2)n_2)`.                        `(FA8)`

Its proof exploits the specific shift-difference geometry in `(FA8)` and
the associated two-variable stratification.  Formula `(FA1)` depends on
the pair of rational invariants

`(h+k)/nu`, `hk/nu^2`.                               `(FA9)`

No change of separated interval variables turns `(FA9)` into `(FA8)`:
the natural substitution `x=h/nu`, `y=k/nu` makes the trace kernel fixed,
but moves both interval supports to `nu^(-1)I` and changes the coefficients
to `a(nu x)a(nu y)`.  The separated coefficient hypothesis is lost.

## 5. Exact conclusion

The phase-splitting identity exposes a valid new route, but the cited FKMS
theorems do not close it.  A sufficient extension would have to do at
least one of the following:

1. prove a three-variable rational-trace estimate for `(FA1)` with one
   complete `nu` axis and two arbitrary `ell^2` axes of length `q^(1/5)`;
2. prove cancellation only after the three copies of `(FA1)` are coupled
   by the two-frequency convolution `(SF22)`;
3. exploit additional Veronese structure in the coefficient vectors,
   rather than treating the three tensor legs as arbitrary.

The second and third options are weaker than a standalone improvement of
the FKMS threshold and remain the better targets.  None is stated in the
published paper.

Primary source:

- E. Fouvry, E. Kowalski, P. Michel and W. Sawin, *Bilinear forms with
  trace functions*, arXiv:2511.09459v4,
  https://arxiv.org/abs/2511.09459

## 6. Verification

`verify_fkms_phase_splitting_applicability.py` checks all threshold
exponents, the `F_7` product-fiber non-descent witness and the algebraic
effect of the moving-support substitution.  It does not prove a new
trace-function estimate.
