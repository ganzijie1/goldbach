# Pascadi Trilinear Amplifier Routing Audit

## 1. Where the amplifier enters the determinant

After the short character vector is expanded, a typical amplified Ratios
congruence has the determinant lift

`m z-n l h=Delta`,                                   `(PTA1)`

where `m,n` are smooth numerator variables, `z,l` are reciprocal variables,
and `h` is the short amplifier label.

Fix `z,l,h` and apply Poisson summation to `n`.  The congruence class is

`n congruent -Delta inverse(lh) mod z`,              `(PTA2)`

so the nonzero Poisson frequency `k` contributes

`e(-k Delta inverse(lh)/z)`.                         `(PTA3)`

Pascadi's trilinear Kloosterman-fraction theorem estimates

`sum_(u,v,a) alpha_u beta_v nu_a e(vartheta a inverse(u)/v)`. `(PTA4)`

Comparing `(PTA3)` and `(PTA4)`, the external linear variable `a` is the
Poisson frequency `k`, not the original amplifier `h`.  The amplifier lies
inside the inverse variable `u=lh`.

## 2. Why multiplicativity does not reroute it

For units modulo `z`,

`inverse(lh)=inverse(l)inverse(h) mod z`.             `(PTA5)`

This is not `h inverse(l)` except on exceptional order-two residue classes.
Therefore the `h`-sum cannot be inserted as Pascadi's numerator average by
renaming variables.

Additive reciprocity gives

`inverse(u)/z + inverse(z)/u congruent 1/(uz) mod 1`, `(PTA6)`

with `u=lh`.  It changes `(PTA3)` to a phase modulo the product `lh`, plus a
separable Archimedean correction, but still keeps `h` inside the modulus.
It does not create a linear `h` numerator in `(PTA4)`.

## 3. The valid use of the theorem

The safe routing is exactly the coefficient absorption

`c_u=sum_(lh=u)a_l p_h`.                             `(PTA7)`

Then `(PTA3)` is a bilinear Kloosterman-fraction form in `u,z`, or a
trilinear form whose third variable is the Poisson frequency `k`.  The
`l2` norm of `c_u` is controlled by `(AAB2)`, but its support length is the
product `LH`.  Applying Pascadi's unbalanced theorem now requires an exact
translation of:

1. `M=LH` and `N=Z` into its unbalanced Kloosterman-fraction parameters;
2. the Poisson-frequency range into its `A` parameter;
3. every exceptional-spectrum term back to the centered determinant scale;
4. its local zero frequencies to the explicit amplified AFE diagonals.

The AFE-side diagonal deformation is now explicit prime by prime; see
`amplified-ratios-diagonal-deformation.md`.  What remains in item 4 is the
signed two-piece/positive-negative assembly `(TPA-Z)` and its conductor
compatibility, not an unknown Euler factor.  A sectorwise identification
without this assembly would double count the swapped AFE diagonal.

That translation is not stated by the published equal-length determinant
corollary.  The general unbalanced Kloosterman-fraction theorem is a
candidate input, not an already proved `(AD2R)` estimate.

## 4. Consequence for the exponent frontier

The condition `H<=N^(1/14)` in Pascadi's simplest balanced trilinear theorem
cannot be applied with `H=q^(2beta)`: its third length is the Poisson
frequency, not the character amplifier.  Hence it does not close a strip
`beta<=1/56` of the extreme checkerboard.

The rigorously proved local gain remains the no-amplifier balanced point
`(alpha,beta)=(1,0)`.  For `beta>0`, the next valid calculation must start
from the full unbalanced bound with `u=lh`, rather than relabeling `h` as
the trilinear numerator.  Substitution into that bound shows that its
maximal-shift term is still saturated by exactly `q^beta`; see
`unbalanced-pascadi-maxshift-saturation.md`.  The Li--Liu slow spectral
hypothesis remains open.
