# Projective Reciprocal-Cone Incidence Model

## 1. Eliminating the radial variable exactly

Let

`V={xi in (F_q^*)^6: sum_i xi_i^(-1)=0}`.             `(PCI1)`

The scalar dilation action of `F_q^*` preserves `V`.  Coordinate inversion
identifies its projectivization with

`P={ [y_1:...:y_6] in P^5(F_q): y_i!=0, sum_i y_i=0 }`. `(PCI2)`

Every class has the unique representative `y_6=1`, so

`|P|=((q-1)^5+1)/q=:n_5`.                             `(PCI3)`

For a physical label vector `x in (F_q^*)^6`, define the projective
incidence count

`N_x=#{[y] in P: sum_i x_i/y_i=0}`.                   `(PCI4)`

Writing every reciprocal-cone point as `xi_i=lambda/y_i` and summing
`lambda in F_q^*` gives the exact identity

`sum_(xi in V)e_q(sum_i x_i xi_i)=qN_x-n_5`.          `(PCI5)`

Indeed a projective point satisfying the second equation contributes
`q-1`; every other point contributes `-1`.

Combining `(PCI5)` with the reciprocal-hypersurface Fourier formula yields

`Gamma(x)=q^(-5)(qN_x-n_5)-q^(-6)`                   `(PCI6)`

for nonzero physical labels.  Thus every pairwise-distinct entry of the
one--five matrix is an explicitly normalized point-count discrepancy for
the family

`sum_i y_i=0`, `sum_i x_i/y_i=0`                     `(PCI7)`

inside the projective torus.

## 2. Arithmetic-geometric meaning

The first equation cuts out a four-dimensional projective torus
hyperplane.  The second cuts a generically three-dimensional fibre
depending linearly on the physical parameters `x_i`.  Compactly supported
etale cohomology of this family recovers the Kloosterman correlation trace;
its constant constituents are the main term in `(PCI6)`.

The physical collision puncture has a separate parameter-space origin:
`x_2,...,x_6` must be pairwise distinct.  It is therefore natural to combine
the projective family `(PCI7)` with the configuration-space `j_!` object in
`arithmetic-geometry-configuration-space-pce5.md`.

This gives a concrete two-map diagram for the remaining kernel:

`projective incidence fibre -> physical Conf_5 -> (t,s) row Gram`. `(PCI8)`

The six-functor formalism can construct the pushforwards and remove constant
summands canonically.  A monodromy/discriminant analysis can stratify the
exceptional `x`-locus.  Neither operation alone proves equidistribution on
the prescribed interval box.

## 3. The exact remaining estimate

After `(PCI6)`, `(PRF5)` asks for an operator large sieve for the centered
point-count errors

`E_x=qN_x-n_5-q^(-1)`                                 `(PCI9)`

on `x=(h,z_1,...,z_5)` with all `z_j in I` pairwise distinct and arbitrary
`ell^2` coefficients in `h`.  The harmless displayed constant follows the
normalization in `(PCI6)` and can be kept separately.

This formulation suggests two arithmetic-geometric tasks:

1. compute the geometric generic monodromy and the complete discriminant
   stratification of `(PCI7)` over the physical configuration space;
2. prove a coefficient-sensitive large sieve for the resulting family on
   a box of side `q^(1/5)`, preserving the configuration-space projector.

The discriminant of this family is now explicit. It is the degree-16 norm
of the signed square-root hyperplane and is not contained in the physical
collision divisor. Nevertheless its short-box submatrix is already at the
`(PRF5)` target scale by Schwartz--Zippel and the uniform fixed-tuple
Katz--Deligne bound. The open large sieve may therefore be posed only on
the smooth complement; see `projective-incidence-discriminant.md`.

Fixed-fibre Deligne bounds on the remaining smooth box still stop at the
known `q^(1/10)` deficit after column counting. The new point-count formula
and singular-stratum removal are exact interfaces, not a proof of `(PCE5)`.

## 4. Verification and status

`verify_projective_reciprocal_cone_incidence.py` checks `(PCI1)--(PCI5)` by
exact phase-residue counts, including the projective normalization and all
dilation orbits.  `(PCE5)=(PRF5)=(RHG14)`, K26 and slow Hypothesis S remain
unproved.
