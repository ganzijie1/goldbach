# Twisted Schur Principal-Angle Spectrum

## 1. The six-linear tensor has a natural `3+3` flattening

Let `F^-` be the unitary negative additive Fourier transform on `F_q`,
let `P_I` embed `ell^2(I)` into `ell^2(F_q)`, and let

`U(t,h)=K_q(th)/q`.

For `z in ell^2(I)^(tensor 3)`, define the cubic row map

`(V_I z)(t)=sum_(h_1,h_2,h_3 in I)`
` z(h_1,h_2,h_3)prod_(j=1)^3 U(t,h_j)`.               `(TP1)`

The nonzero-twist six-linear tensor has the complex-symmetric flattening

`M_(lambda,I)=V_I^T D_lambda V_I`,
`D_lambda(t,t)=e_q(lambda t)`, `lambda!=0`.            `(TP2)`

For a coefficient vector `a`, its diagonal polynomial is exactly

`P_lambda(a)=(a^(tensor 3))^T M_(lambda,I)a^(tensor 3)`. `(TP3)`

Consequently

`||M_(lambda,I)||_op << q^(-2+epsilon)`                `(TSF6)`

implies `(TIF6)` and, by complex polarization, the original six-weight
common-parameter estimate.  This is stronger than necessary because it
tests arbitrary symmetric three-tensors, not only Veronese vectors
`a^(tensor 3)`.

## 2. Exact reciprocal-fiber principal-angle normal form

Let `R` be inversion on nonzero coordinates, extended by zero at `0`, and
let `B:ell^2(F_q^3)->ell^2(F_q)` be the fiber-sum map

`(Bx)(s)=sum_(v_1+v_2+v_3=s)x(v_1,v_2,v_3)`.          `(TP4)`

Put

`L_I=B R^(tensor 3)(F^-)^(tensor 3)P_I^(tensor 3)`.   `(TP5)`

Equivalently, `L_I` sums the interval Fourier tensor over the reciprocal
fibers

`v_1^(-1)+v_2^(-1)+v_3^(-1)=s`.

The diagonal restriction of three Fourier transforms gives the exact
factorization

`V_I=q^(-1)F^-L_I`.                                   `(TP6)`

Moreover

`(F^-)^T D_lambda F^-=J_lambda`,
`(J_lambda f)(s)=f(lambda-s)`.                         `(TP7)`

Combining `(TP2)`, `(TP6)` and `(TP7)` gives

`M_(lambda,I)=q^(-2)L_I^T J_lambda L_I`.              `(TP8)`

Thus `(TSF6)` is exactly

`||L_I^T J_lambda L_I||_op << q^epsilon`.             `(TPA)`

This is a twisted principal-angle theorem.  The untwisted positive energy
uses `L_I^*L_I`; `(TPA)` instead pairs the reciprocal-fiber image with its
bilinear reflection `J_lambda`.  It can be small even when the positive
energy has large pairing modes.

## 3. A fourth contractive spectral point suffices

Since `M_(lambda,I)` is complex symmetric, the Schatten-fourth estimate

`Tr((M M^*)^2)<<q^(-8+epsilon)`                       `(NTS4)`

implies `(TSF6)`.  No Temperley--Lieb subtraction is required.  For a
nonzero additive twist, every constant invariant contribution is multiplied
by `sum_(t!=0)e_q(lambda t)=-1` rather than `q-1`; its scale is already
below the target on `H<=q^(1/5)`.

There is also an exact four-cycle formula.  If `A=UP_I`,

`C=AA^*`, `G=C^(circle 3)=V_IV_I^*`,                  `(TP9)`

then

`Tr((M M^*)^2)`
` =Tr(D_lambda G D_lambda^* conjugate(G)`
`       D_lambda G D_lambda^* conjugate(G))`.         `(TP10)`

Formula `(TP10)` is the nonzero-twist four-cycle that arithmetic geometry
must estimate.  It retains cancellation discarded by the Hilbert--Schmidt
norm.

## 4. OpenAI/Strassen interpretation

Ordinary Strassen spectral points cannot see `(TSF6)`: multiplication by
`q^(-2)` is an invertible local scaling and therefore has zero ordinary
price.  The Euclidean placement theorem in the OpenAI manuscript controls
where tensor legs and shared labels are routed; it does not bound an
injective norm or manufacture the small principal angle in `(TPA)`.

The scale-sensitive contractive spectrum does see the statement.
`Tr((M M^*)^2)` is its `p=4` spectral point, and `(TP10)` is a positive
container for the signed four-cycle diagrams.  Tensor products multiply
this price exactly, but taking a Strassen root returns the one-copy price.
Therefore tensor powers amplify a proved local angle; they do not prove
the angle without arithmetic cancellation.

This division is useful rather than cosmetic:

1. arithmetic geometry classifies and bounds the twisted four-cycle;
2. the contractive spectral point converts it into `(TSF6)`;
3. OpenAI Euclidean routing assembles conductor, interval and common-label
   blocks without losing the proved local saving.

## 5. Dilation orbit and uniformity in the twist

Changing variables `t'=lambda t` gives the exact covariance

`M_(lambda,I)=M_(1,lambda^(-1)I)`                     `(TP11)`

after the natural relabeling of the six column coordinates.  Uniformity in
all nonzero twists is therefore equivalent to controlling every
multiplicative dilation of the interval, not just the original interval.
This prevents a proof based only on additive smoothness of one placement.

## 6. Finite diagnostics

For `I=[H,2H)`, `H=round(q^(1/5))`, and `lambda=1`, direct singular-value
computations give:

| `q` | `H` | `q^2||M||op` | `q^2||M||S4` | `q^4||M||HS^2` |
|---:|---:|---:|---:|---:|
| 1009 | 4 | 3.113366 | 3.820868 | 32.664411 |
| 5003 | 5 | 2.476416 | 2.969670 | 24.041729 |
| 10007 | 6 | 1.687505 | 2.388850 | 22.512729 |
| 20011 | 7 | 1.642585 | 2.246480 | 23.236198 |
| 50021 | 9 | 1.663906 | 2.480297 | 37.650034 |

An exhaustive scan of all `1008` nonzero twists at `q=1009` has maximum
`q^2||M||op=4.572847802`, attained at `lambda=968`; the median is
`3.285388338` and the 99th percentile is `4.355279038`.

These data support `(TSF6)` and `(NTS4)`.  They are finite diagnostics,
not a proof.

## 7. Relation to the 2026 arithmetic-geometry inputs

The entries of `M` are normalized linearly constrained sixfold Kloosterman
sums.  Ebadi determines the complete cohomology, lower-weight terms and
large monodromy of this family.  Those results justify the pointwise
square-root scale and identify the invariant strata.  They do not estimate
the interval-compressed four-cycle `(TP10)`.

FKMS proves coefficient-uniform bilinear estimates for one-dimensional
monomial kernels once `MN>=q^(3/4+delta)`.  The six-variable constrained
kernel does not descend to the product of two grouped triple labels; the
exact non-descent witness is in the FKMS compression audit.  Applying that
theorem to `(TP10)` would therefore require a genuinely multivariable
extension, not a regrouping of existing variables.

The remaining theorem is `(NTS4)`, or the weaker Veronese-only `(TIF6)`.

## 8. Verification

`verify_twisted_schur_principal_angle.py` checks `(TP3)`, `(TP6)--(TP8)`,
`(TP10)` and `(TP11)` over sampled prime fields.  The diagnostic script
computes representative spectra and can exhaust all twists for moderate
primes.  Neither program proves `(NTS4)` or `(TSF6)`.
