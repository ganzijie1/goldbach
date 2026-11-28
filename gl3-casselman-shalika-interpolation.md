# GL(3) Casselman--Shalika Interpolation

## 1. The two-variable spherical kernel

Let `pi_p` be an unramified tempered representation of `PGL(3,Q_p)` with
Satake parameters `alpha_1 alpha_2 alpha_3=1`.  Remove the standard
half-density from its spherical Whittaker function and write

`A_(a,b)=s_((a+b,b,0))(alpha_1,alpha_2,alpha_3)`,       `(CSI1)`

for `a,b>=0`.  Casselman--Shalika and the `A_2` character generating
identity give

`sum_(a,b>=0)A_(a,b)X^aY^b`

` =(1-XY)/[P_std(X)P_dual(Y)]`,                       `(CSI2)`

where

`P_std(X)=prod_(i=1)^3(1-alpha_i X)`,

`P_dual(Y)=prod_(i=1)^3(1-alpha_i^(-1)Y)`.            `(CSI3)`

Equivalently, if `h_a` is the complete symmetric function in the Satake
parameters and `h_b^vee` the one in their inverses, then

`A_(a,b)=h_a h_b^vee-h_(a-1)h_(b-1)^vee`.            `(CSI4)`

For a unitary central character `omega` the numerator in `(CSI2)` becomes
`1-omega XY`; the argument below is unchanged up to a unit phase.

## 2. A finite Hecke filter leaves only the linked difference

Let `W` denote the array `(A_(a,b))` extended by zero outside the dominant
quadrant.  Convolution by the degree-`(3,3)` polynomial

`D(X,Y)=P_std(X)P_dual(Y)`                             `(CSI5)`

satisfies the exact identity

`D*W=delta_(0,0)-delta_(1,1)`.                        `(CSI6)`

In the Whittaker model, multiplication by a monomial in `(X,Y)` is right
translation by the corresponding torus cocharacter.  Thus `(CSI6)` is an
explicit finite linear combination of torus translates of the spherical
vector.  Its coefficients are symmetric polynomials in the Satake
parameters, hence ordinary standard/dual spherical-Hecke eigenvalues; no
choice of individual Satake roots is required.

The numerator in `(CSI6)` is the linked determinant difference, not an
uncontrolled tail.  It is the same local structure retained by the exact
Ratios polynomial in
`godement-jacquet-linked-hankel-transfer-audit.md`.

## 3. Diagonal inversion costs only divisor complexity

If a desired finite coefficient array `c_(a,b)` already contains the
linked factor `1-XY`, `(CSI6)` realizes it directly after the two finite
Hecke filters.  Without that factor, the only inverse left is

`(1-XY)^(-1)=sum_(d>=0)X^dY^d`.                       `(CSI7)`

On integer indices this is common-divisor lifting.  The number of allowed
diagonal lifts at `(m,n)` is at most `tau((m,n))`, so on dyadic rectangles
the coefficient and Gram norms lose only `(mn)^epsilon`.  This is
qualitatively different from inverting the finite Motohashi crossing:
`(CSI7)` has divisor-length fibers, whereas the corrected output-dependent
crossing inverse costs a conductor quarter power.

Combining `(CSI6)--(CSI7)` with
`gl3-two-cocharacter-gram-bound.md` proves the following local-Hilbert
statement: every finite linked coefficient array on the `(m,n)` valuation
lattice has a Whittaker translate realization whose synthesis norm is its
natural `l2` norm times `(mn)^epsilon`, uniformly in tempered unramified
Satake parameters.

## 4. Remaining global issue

This closes the unramified local interpolation and Hilbert-Gram portions
of the candidate Yang type-I vector `(YMWV)`.  It does not yet prove that Yang's
regularized global Rankin--Selberg restriction functionals are continuous
in this Hilbert norm uniformly for the growing product of local filters.
Nor does it identify the global singular, dual, degenerate and residual
terms with all Ratios projections.  Those are now the two remaining analytic obligations;
the good-prime Whittaker coefficient construction is no longer open.

No `(YMWV)`, `(THCC)`, projected Li--Liu hypothesis, or Goldbach theorem is
claimed.

## 5. Source and verification

- W. Casselman and J. Shalika, *The unramified principal series of
  p-adic groups II: The Whittaker function*, Compositio Math. 41 (1980),
  207--231.
- I. G. Macdonald, *Symmetric Functions and Hall Polynomials*, Chapter I,
  for the `A_2` Schur/complete-symmetric identities.

`verify_gl3_casselman_shalika_interpolation.py` checks `(CSI2)--(CSI6)`
for exact trivial-Satake coefficients and for a dense grid of unitary
Satake triples, then verifies finite diagonal lifting and its divisor
fiber bound.
