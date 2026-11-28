# Fixed Derivatives and Linked-Coefficient Zeros

## 1. The tempting simplification

For one linked quotient write

`L(s+z,chi)/L(s-z+A,chi)`

` =sum_n c_A(n;z)chi(n)n^(-s-z)`,                    `(FDL1)`

where

`c_A(n;z)=product_(p|n)(1-p^(2z-A)).`                `(FDL2)`

At the locked Mellin frequency `z=0`, every prime divisor contributes a
simple zero at `A=0`.  Consequently

`partial_A^k c_A(n;0)|_(A=0)=0` if `omega(n)>k`.     `(FDL3)`

Thus a fixed derivative really does compress the linked coefficient at the
single locked frequency.  In particular,

`partial_A partial_B [L(s)^2/(L(s+A)L(s+B))]|_0`

` =(L'/L(s))^2`

` =sum_n (Lambda*Lambda)(n)chi(n)n^(-s)`.            `(FDL4)`

The coefficient in `(FDL4)` is supported on products of two prime powers,
so it has at most two distinct prime divisors.

## 2. Why this does not truncate the actual ratio kernel

For the Voronoi ratio kernel the Mellin variable is not fixed at zero.  At
`A=0`, `(FDL2)` is

`c_0(n;z)=product_(p|n)(1-p^(2z)).`                  `(FDL5)`

For a generic point on the vertical `z`-contour, none of these factors
vanishes.  Integers with arbitrarily many distinct prime factors therefore
survive even before differentiating.  More explicitly,

`partial_A partial_B [L(s+z)^2/`
` (L(s-z+A)L(s-z+B))]|_0`

` =[L(s+z)/L(s-z)]^2 [L'/L(s-z)]^2`.                `(FDL6)`

The last factor is sparse in the sense of `(FDL4)`, but the shifted linked
ratio in front of it has dense coefficients for generic `z`.

The actual Bessel/Voronoi weight is recovered from an integral over an
entire vertical line.  A single point `z=0` has no mass in that integral,
and rapid decay as `|Im z|` grows does not concentrate the weight into a
window shrinking with `q`.  Hence fixed differentiation alone does not
replace the shifted `2/2` Ratios remainder by a finite-prime-factor sum.

## 3. Exact condition under which the simplification would work

The sparse reduction is valid if the assembled archimedean kernel has
Mellin support equal to a finite linear combination of delta derivatives at
`z=0`; equivalently, on each compact ratio interval it is a fixed-degree
polynomial in the logarithm of the ratio.  The actual smooth Bessel kernel
does not have this form.

Approximating a general analytic ratio kernel to a power error `q^(-omega)`
typically requires a number of Mellin/logarithmic modes growing with
`log q`.  That would demand a growing derivative order and is not a
fixed-derivative theorem.  A valid shortcut would therefore need one of:

1. exact product-only Mellin locking after all dyadic blocks and zero modes
   are reassembled;
2. a new `q`-dependent Mellin concentration identity for the centered
   kernel;
3. direct uniform control of the dense shifted factor in `(FDL6)`.

The first is the kernel identity already isolated in
`mobius-eisenstein-mellin-locking.md`; the third is the amplified
differentiated Ratios target `(AD2R)`.  No present source proves the second.

## 4. Verification

`verify_fixed_derivative_linked_zero_audit.py` checks the exact vanishing
order of `(FDL2)` at `z=0`, generic nonvanishing away from locking, and the
two-prime-factor support implication for `Lambda*Lambda` on finite ranges.

This is a boundary audit, not a power-saving Ratios proof.
