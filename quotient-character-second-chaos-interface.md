# Quotient-Character Second-Chaos Interface

## 1. Period fibers and target multiples

Fix a modulus `N` and first restrict an endpoint sequence `f(n)` to
`(n,N)=1`. Write uniquely

`n=jN+r`, `j>=0`, `r in U_N=(Z/NZ)^x`,

and define its quotient generating polynomials

`F_r(z)=sum_(j>=0)f(jN+r)z^j`.                         `(QC1)`

Let

`g_q=sum_(u+v=qN)f(u)f(v)`                             `(1.1)`

be the ordered fixed-total convolution. Since the representatives `r` and
`N-r` add to `N`, direct reindexing gives

`G(z):=sum_(q>=1)g_qz^q
      =z sum_(r in U_N)F_r(z)F_(-r)(z)`.               `(QC2)`

This is an exact quotient-frequency form of the Hankel target-multiple
sequence. Nonunit endpoints are finite explicit correction fibers and must be
restored in the Li--Liu application.

## 2. Multiplicative-character diagonalization

For every Dirichlet character modulo `N`, put

`P_chi(z)=sum_(r in U_N)chi(r)F_r(z)`.                 `(QC3)`

Fourier inversion on `U_N` gives

`sum_r F_r(z)F_(-r)(z)
 =1/phi(N)sum_chi chi(-1)P_chi(z)P_(bar chi)(z)`.      `(QC4)`

Therefore

`G(z)=z/phi(N)sum_chi chi(-1)P_chi(z)P_(bar chi)(z)`. `(QC5)`

This is the unshifted quotient-circle counterpart of `(RU-CHI)`. It retains
the same parity sign but integrates over all quotient frequencies rather
than evaluating only the narrow shifted arcs.

Let `M(z)` be the exact target coefficient model. If it is decomposed in the
same character basis as

`M(z)=z/phi(N)sum_chi chi(-1)B_chi(z)`,                `(2.1)`

define the centered second-chaos fields

`Z_chi(z)=P_chi(z)P_(bar chi)(z)-B_chi(z)`.            `(QC6)`

Then the selected residual polynomial is exactly

`E(z)=G(z)-M(z)
    =z/phi(N)sum_chi chi(-1)Z_chi(z)`.                 `(QC7)`

Principal, imprimitive, Gamma and nonunit corrections are part of the
definition of `B_chi`; omitting them changes the centered field.

## 3. The exact second-chaos energy

Parseval in the quotient variable gives

`sum_q|g_q-m_q|^2=||E||_2^2`

` =1/phi(N)^2 sum_(chi,psi)
    chi(-1)conjugate(psi(-1))<Z_chi,Z_psi>`.           `(QC8)`

The character-diagonal contribution is

`D_2=1/phi(N)^2 sum_chi||Z_chi||_2^2`.                `(QC-D)`

At the natural centered fourth-moment scale

`sum_chi||Z_chi||_2^2<<phi(N)X^2L^A`,                 `(3.1)`

this diagonal has exactly the desired size

`D_2<<X^2L^A/phi(N)`.                                  `(3.2)`

The off-diagonal theorem needed to preserve that size is

`|sum_(chi!=psi)chi(-1)conjugate(psi(-1))
  <Z_chi,Z_psi>|<<phi(N)X^2L^A`.                       `(CC2-ORTH)`

Together, `(3.1)+(CC2-ORTH)` imply the unit-supported scalar form of
`(OPT-L2)` with `phi(N)` in place of `N`; the harmless `N/phi(N)` local factor
is absorbed into the allowed logarithms. The exact split-vector and two-sheet
versions are obtained by taking every coefficient of `Z_chi` in the retained
Hilbert cell space.

## 4. Why ordinary large sieve misses one conductor factor

Cauchy--Schwarz applied before the cross-character sum gives

`||1/phi(N)sum_chi chi(-1)Z_chi||_2^2
 <=1/phi(N)sum_chi||Z_chi||_2^2`.                     `(QC-CS)`

Under `(3.1)`, `(QC-CS)` is only `O(X^2L^A)`, larger than `(3.2)` by
`phi(N)`. This loss is sharp for arbitrary fields: taking

`Z_chi=chi(-1)Z`

makes every signed summand in `(QC7)` identical. Thus no first-chaos large
sieve, frame bound, positivity argument or abstract character orthogonality
can prove `(CC2-ORTH)`.

The desired `1/phi(N)` is precisely a centered second-chaos effect: after the
model has removed the common Wick contractions, different character fields
must be almost orthogonal in aggregate. An independent CUE model predicts
this, but the character family at one fixed modulus is deterministic, so the
prediction is not a proof.

There is an exact equivalent formulation. If
`W_u=sum_sF_(us)F_s-M_u` is the centered multiplicative-ratio fiber, then
`Z_chi=sum_u chi(u)W_u` and the selected residual is exactly `W_(-1)`.
Consequently `(CC2-ORTH)` is equivalent to

`|phi(N)||W_(-1)||_2^2-sum_u||W_u||_2^2|<<X^2L^A`.

Thus reindexing the pair by `eta=chi bar(psi)` does not create another
orthogonality gain; it returns the one-fiber energy-allocation problem. See
`ratio-character-energy-allocation-equivalence.md`.

## 5. Relation to the Cauchy hybrid

The interfaces now line up as follows.

`(QC8)` integrated over the full quotient circle is `(OPT-L2)`.
Restricting quotient frequency to the first
`K/R=polylog(N)/N` fraction and inserting the Cauchy multiplier gives the
remaining low-band statistic `(HLSA)/(RU-PT)`. Thus the high/low split is also
a split in the required character theorem:

1. full-band cross-character orthogonality `(CC2-ORTH)` at diagonal scale;
2. a stronger moving-frequency parity covariance only near frequency zero;
3. a separate scalar zero mode for each anchored block.

On long blocks the third item is absorbed by raw `(LMV)` through `(SV-M)`;
the finite short-block family remains separate.

This formulation explains why a fixed-modulus fourth moment of individual
`L`-functions is not enough. It can estimate the diagonal in `(QC8)` but not
the signed double-character off-diagonal.

## 6. Literature boundary

Classical fourth moments of Dirichlet `L`-functions average a one-character
quantity and identify its diagonal/off-diagonal in the approximate functional
equation. Quadratic and fixed-order large sieves average conductors or a
special character family. The present statistic instead needs the covariance
of two independently indexed character second-chaos fields at one arbitrary
fixed composite modulus, with the parity projector and exact Goldbach model.
No audited theorem supplies `(CC2-ORTH)`.

The closest structural analogues remain the asymptotic large sieve and
connected random-matrix `4/4` laws, but both require a new fixed-modulus,
moving-frequency transfer before they apply here.

## 7. Verification

`verify_quotient_character_second_chaos.py` checks `(QC2)--(QC8)` for random
complex endpoint sequences at prime moduli, using direct ordered convolution,
finite-field character transforms and quotient-circle Parseval. It also
checks the coherent family that saturates `(QC-CS)` and exhibits the exact
missing factor `phi(N)`.
