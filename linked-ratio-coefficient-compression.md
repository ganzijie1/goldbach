# Linked Ratio-Coefficient Compression

## 1. Combine a numerator and denominator before estimating

For complex shifts `alpha,gamma` with

`Re(alpha)=1/2`, `Re(gamma)=1/2+eta`, `eta>0`,

write on the half-plane of absolute convergence

`L(alpha,chi)/L(gamma,chi)=sum_(n>=1)c_(alpha,gamma)(n)chi(n)`.

Dirichlet convolution gives the exact coefficient

`c_(alpha,gamma)(n)`

` =sum_(d|n)mu(d)d^(-gamma)(n/d)^(-alpha)`

` =n^(-alpha)prod_(p|n)(1-p^(alpha-gamma)).`          `(LRC1)`

In particular, for every `k>=1`,

`c_(alpha,gamma)(p^k)`

` =p^(-k alpha)(1-p^(alpha-gamma)).`                  `(LRC2)`

This is the coefficient naturally attached to one side of the ordinary
`2/2` ratio after the single-functional-equation Gauss absorption.  Keeping
the numerator polynomial and the Mobius reciprocal polynomial separate
forgets the exact local zero in `(LRC1)`.

## 2. The linked coefficient has only polylogarithmic square energy

Since `|p^(alpha-gamma)|=p^(-eta)<=1`,

`|1-p^(alpha-gamma)|<=2`.

For any `X>=2`, positivity and the Euler product give

`sum_(n<=X)|c_(alpha,gamma)(n)|^2`

` <=prod_(p<=X)[1+|1-p^(alpha-gamma)|^2/(p-1)]`

` <=prod_(p<=X)(1+4/(p-1))`

` <<(log(2X))^4`.                                     `(LRC3)`

The exponent four is only a robust envelope.  The exact logarithmic power
depends on the shifts.  The important point is that `(LRC3)` has no power
of the reciprocal truncation length.  This is the cancellation lost when
the numerator and Mobius factors are bounded independently.

## 3. Exact character orthogonality below the modulus

Let `q` be prime, and form finite linked polynomials

`A_chi(U)=sum_(u<=U,(u,q)=1)c(u)chi(u)`,

`B_bar_chi(V)=sum_(v<=V,(v,q)=1)d(v)bar(chi(v))`.      `(LRC4)`

Every nonprincipal character modulo a prime is primitive, and

`sum_(chi mod q, chi!=chi_0)chi(u)bar(chi(v))`

` =(q-1)1_(u==v mod q)-1`.                            `(LRC5)`

Therefore

`sum_(chi mod q)^* A_chi(U)B_bar_chi(V)`

` =(q-1)sum_(u<=U,v<=V,u==v mod q)c(u)d(v)`

`   -(sum_(u<=U)c(u))(sum_(v<=V)d(v)).`               `(LRC6)`

If `U,V<q`, the congruence in `(LRC6)` is equality and the first term is
the exact diagonal

`(q-1)sum_(n<=min(U,V))c(n)d(n)`.                     `(LRC7)`

Thus no genuinely off-diagonal residue class occurs before a linked
coefficient length reaches the conductor.  The first arithmetic frontier
is the wraparound equation

`u-v=hq`, `h!=0`.                                     `(LRC8)`

For composite conductors, primitive orthogonality creates the usual finite
divisor layers; `(LRC1)--(LRC3)` remain unchanged away from bad Euler
factors.

## 4. The corrected local target

The full fixed-conductor Ratios remainder can be organized as a centered
dispersion problem for the two linked coefficient sequences, rather than as
four unrelated long polynomials.  A useful theorem would estimate the
signed contribution of `(LRC8)` after:

1. both approximate-functional-equation pieces are included;
2. the diagonal and swapped Euler products are subtracted exactly;
3. the linked factors `prod_(p|n)(1-p^(alpha-gamma))` are retained;
4. the estimate is uniform on the required shift and height box;
5. primitive conductor layers are summed without absolute-value loss.

The polylogarithmic energy `(LRC3)` makes this a sharper target than the
separate-Mobius six-polynomial formulation.  It does **not** prove a power
saving.  Once `U` or `V` exceeds `q`, many values occupy each residue class;
low global `l2` energy alone does not force their centered residue sums to
cancel.  Proving that cancellation is still the fixed-modulus `2/2`
Ratios problem and, by the Gou--Wang--Xu implication, has Goldbach strength.

## 5. Relation to the two active routes

The global route should now target the linked wraparound dispersion in
`(LRC8)`.  The local Heath--Brown route remains valid as an independent
attempt to resolve selected dyadic pieces by Kloosterman sheaves, but its
current `q^(-7/80)` deficit has only been calculated after the factors are
separated.  It is not yet known whether retaining `(LRC1)` improves that
exponent.  A future hybrid should test insertion of the Heath--Brown
identity only after the numerator/reciprocal convolution has been grouped
into `c_(alpha,gamma)`.

## 6. Verification

`verify_linked_ratio_coefficient_compression.py` checks the divisor/product
coefficient identity, prime-power local factors, the exact square-energy
Euler envelope, primitive prime-character orthogonality, the sub-conductor
diagonal collapse and the first wraparound congruences.
