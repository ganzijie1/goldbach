# Jacquet Lattice Shell Classification

## 1. The inverse BFW lattice

The proof uses a unit beta representative.  By
`jacquet-central-beta-normalization.md`, all shell valuations are
scale-free valuations of `alpha=gamma/beta`, and the unit condition is on
`R=rho/beta`.

For a regular conductor-one translated matrix

`C=[[c_11,varpi^(-1)b_12],[varpi b_21,c_22]]`,

with unit determinant `Delta`, one has

`C^(-1)=Delta^(-1)`

` [[c_22,-varpi^(-1)b_12],[-varpi b_21,c_11]]`.       `(JLSC1)`

Thus, if `Cq in O^2` and `u=Cq`, then

`q_1=Delta^(-1)(c_22u_1-varpi^(-1)b_12u_2)`,

`q_2=Delta^(-1)(-varpi b_21u_1+c_11u_2)`.            `(JLSC2)`

It follows immediately that

`v(q_1)>=-1`, `v(q_2)>=0`.                            `(JLSC3)`

Both bounds are sharp.  They are the two elementary-divisor bounds of
the lattice `C^(-1)O^2`, whose invariant factors are
`varpi^(-1),varpi`.

## 2. Consequences for Jacquet valuations

For

`q=(-gamma/beta,(rho-gamma y)/beta)^t`

with unit `beta,rho`, `(JLSC3)` gives

`v(alpha)>=-1`,

`rho-gamma y in O`.                                  `(JLSC4)`

Therefore no shell with `v(alpha)<-1` can contribute to the regular BFW
block.  If `v(alpha)=-1`, the second condition in `(JLSC4)` forces
`v(y)>=1`: a term of negative valuation cannot cancel the unit `rho`.
Consequently every negative-valuation contribution has exactly the form

`gamma=varpi^(-1)a`, `y=varpi Y`,                    `(JLSC5)`

already treated by `bfw-jacquet-lattice-incidence.md` and
`jacquet-whittaker-compact-shell.md`.

The remaining `v(alpha)>=0` family is integral in the first Jacquet
coordinate.  It may contain several radial pairs `(v(alpha),v(y))`; this
note does not discard them.  What it proves is that the nontrivial
additive conductor direction has only the single shell `(JLSC5)`.  Hence
there is no unexamined deeper negative shell carrying another finite
Fourier operator.

No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 3. Verification

`verify_jacquet_lattice_shell_classification.py` enumerates regular
residue matrices and rational integral vectors `u`, forms `q=C^(-1)u`,
checks `(JLSC2)--(JLSC3)`, verifies sharpness, and directly tests the
valuation obstruction in `(JLSC4)--(JLSC5)`.
