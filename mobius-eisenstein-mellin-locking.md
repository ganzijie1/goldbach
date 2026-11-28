# Mobius--Eisenstein Mellin Locking

## 1. Exact unweighted cancellation

Let

`f=-mu log=mu*Lambda`, `d_2=1*1`.                    `(MEM1)`

Commutativity and associativity of Dirichlet convolution give

`f*f*d_2`
` =(mu*Lambda)*(mu*Lambda)*(1*1)`
` =(mu*1)*(mu*1)*(Lambda*Lambda)`
` =Lambda*Lambda`.                                  `(MEM2)`

Thus the two logarithmic-Mobius arithmetic legs of a checkerboard and the
two-divisor Eisenstein coefficient do not form a genuinely new arithmetic
sequence once they are assembled at a common product.  They reconstruct the
two-prime von Mangoldt convolution exactly.

For a Dirichlet character `chi` and `Re(s)>1`, put

`F(s,chi)=sum_n f(n)chi(n)n^(-s)=(1/L(s,chi))'`,
`D(s,chi)=sum_n d_2(n)chi(n)n^(-s)=L(s,chi)^2`.

Then `(MEM2)` is equivalently

`F(s,chi)^2 D(s,chi)=(L'/L(s,chi))^2`.               `(MEM3)`

This removes the reciprocal `L` powers on a common Mellin parameter.  It
does not make the remaining log-derivative moment small.

## 2. Product--ratio Mellin coordinates

The actual double-Voronoi blocks generally carry a smooth weight in both
`A` and `m`.  Write it in product and ratio coordinates,

`W(A,m)=W_0(Am/X,A/(mR))`.

With Mellin variables `s,z`, the elementary factor is

`(Am)^(-s)(A/m)^(-z)=A^(-s-z)m^(-s+z)`.              `(MEM4)`

Consequently the long character factor is not `(MEM3)` in general, but

`F(s+z,chi)^2 D(s-z,chi)`
` =L'(s+z,chi)^2 L(s-z,chi)^2/L(s+z,chi)^4`.         `(MEM5)`

The reciprocal powers cancel exactly at the locked ratio frequency `z=0`.
For `z!=0`, `(MEM5)` is a shifted ratio with a double logarithmic
derivative, not an ordinary positive fourth moment.

After a divisor functional equation the second `L`-factor is reflected and
acquires its root-number and gamma quotient.  The same conclusion holds for
completed `L`-functions, but those archimedean and parity factors must be
kept; `(MEM5)` is not permission to delete them.

## 3. When the locking is exact in a weighted sum

If the fully reassembled transformed kernel depends only on `Am`, so that

`W(A,m)=W_1(Am/X)`,                                  `(MEM6)`

there is no ratio Mellin variable and `(MEM2)` applies coefficient by
coefficient under the product weight.  More generally, if a ratio
partition of unity can be summed before absolute values and before any
block-dependent estimate, its sum restores `(MEM6)`.

The present double-Voronoi weights have not been proved to satisfy this
locking criterion.  Bessel kernels, separate dyadic supports, conductor
layers and the local-density subtraction can retain `A/m`.  Applying
Cauchy or a blockwise absolute value before reassembly also destroys the
exact cancellation.

Hence `(MEM2)` cannot be inserted blindly into each checkerboard block.

## 4. Sharpened spectral alternative

There are now two precise routes for the long side of the extreme
checkerboard:

1. **Mellin locking.**  Prove that after summing dyadic ratio blocks and
   matching zero modes, the centered long kernel has the product-only form
   `(MEM6)`.  It then becomes a dyadic block of `Lambda*Lambda` and the
   remaining character observable is `(L'/L)^2`.
2. **Shifted-ratio control.**  Keep `z` and prove a connected fixed-modulus
   estimate for `(MEM5)`, paired with the short vector before absolute
   values, uniformly on the Mellin support and through the critical poles.

The first route is an exact kernel-compatibility question.  The second is a
strictly structured ratios theorem: its numerator and denominator shifts
are linked as `s-z` and `s+z`, and its coefficients are no longer arbitrary.
Neither follows from GRH, the Gao--Wu--Zhao mollified fourth moment, or an
ordinary Strassen spectral point.

For the actual divisor Voronoi transform, the dimensionless kernel is
`Psi(mr^2/A)`, so the second route is the one that survives termwise.  One
functional-equation conversion identifies it with an amplified mixed
derivative of the ordinary `2/2` Ratios family; see
`voronoi-ratio-kernel-amplified-ratios.md`.

## 5. Relation to the global frontier

Equation `(MEM2)` shows that calling the reassembled checkerboard a generic
negative moment is too pessimistic.  Conversely, it also shows the danger of
claiming a new proof from the cancellation: at exact locking it reconstructs
the original two-prime convolution, whose centered fixed-target control is
part of the Goldbach difficulty.

The useful gain is a sharper interface.  The missing analytic object is now
either a proof of product-only archimedean locking or a one-parameter linked
shifted-ratio estimate.  The other zero/one-Type-I logarithmic-Mobius faces,
nonunit terms and exact Voronoi main-term matching remain outside this
identity.  The Li--Liu slow spectral hypothesis is not proved.
