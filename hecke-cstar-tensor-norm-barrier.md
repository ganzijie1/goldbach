# Hecke C-Star Tensor-Norm Barrier

## 1. Squarefree Mobius data as a local tensor

At an unramified PGL(2) prime, write `T_p` for the normalized spherical
Hecke generator.  On the tempered spherical dual its eigenvalue ranges over

`lambda_p=alpha_p+alpha_p^(-1) in [-2,2]`.            `(HCT1)`

Ignoring only a global smooth cutoff, a squarefree Mobius polynomial has the
local tensor form

`M_P=product_(p in P)(1-a_p T_p)`,

`a_p=p^(-1/2-eta)`.                                  `(HCT2)`

Its coefficient Hilbert norm is exactly

`||M_P||_(coeff,2)=product_(p in P)(1+a_p^2)^(1/2).` `(HCT3)`

For fixed `eta>0`, `(HCT3)` stays bounded as `P` grows because
`sum_p p^(-1-2eta)<infinity`.

## 2. The tempered operator norm is not the coefficient norm

The universal tempered spherical spectrum allows the local choice
`lambda_p=-2` at every prime.  Hence

`||M_P||_(C*_temp)>=product_(p in P)(1+2a_p).`       `(HCT4)`

Since `1/2+eta<1` for the relevant small shifts,

`sum_p p^(-1/2-eta)=infinity`,                       `(HCT5)`

whereas `sum_p a_p^2<infinity`.  Therefore

`||M_P||_(C*_temp)/||M_P||_(coeff,2)->infinity`.     `(HCT6)`

This remains true after removing the non-tempered trivial representation:
the witness in `(HCT4)` lies on the tempered boundary.  A local Kunze--Stein,
Haagerup, or spherical-transform estimate cannot uniformly replace the
tensor's `l1` behavior by its coefficient `l2` mass.

## 3. Consequence for Euclidean/Strassen spectral points

The evaluation in `(HCT4)` is multiplicative over primes, exactly as an
ordinary Strassen spectral point is multiplicative under tensor product.
Thus a local asymptotic-spectrum price sees

`product_p |1-a_p lambda_p|`,                         `(HCT7)`

not the globally averaged arithmetic cancellation between the `lambda_p`.
No choice of Euclidean tensor flattening changes `(HCT6)`; all local factors
are already rank two and simultaneously diagonal in the Satake transform.

This does not disprove a global automorphic estimate.  A fixed-conductor
automorphic family does not freely realize every prescribed local sign at an
unbounded set of primes.  It proves a narrower but decisive statement: the
missing vector-valued bound in
`symmetric-spectral-reciprocity-mollifier-audit.md` cannot follow from a
prime-by-prime operator norm or an ordinary multiplicative tensor spectral
point.  It must use a global trace formula, a family average, and the centered
direct/swapped subtraction together.

## 4. Verification

`verify_hecke_cstar_tensor_barrier.py` expands the squarefree coefficient
tensor, checks `(HCT3)--(HCT4)` against exhaustive local sign evaluations,
and records the growing tempered-operator/coefficient-norm ratio on finite
prime sets.
