# Double-Voronoi Ramanujan Resonance

## 1. Fixed-modulus Kloosterman correlation

For units `A,B mod q`, define

`S(a,m;q)=sum_(x mod q)^* e_q(a x+m bar(x))`.

Opening both Kloosterman sums and summing the complete additive frequency
`h mod q` gives the exact identities

`sum_h S(hA,m;q)S(-hB,n;q)=q c_q(Am+Bn)`,           `(DVR+)`

`sum_h S(hA,m;q)S( hB,n;q)=q c_q(Am-Bn)`,           `(DVR-)`

where `c_q(t)=sum_x^*e_q(tx)` is the Ramanujan sum.  Multiplication of the
argument by a unit does not change `c_q`, which removes the apparent
factors `A^(-1),B^(-1)` in the direct expansion.

If the zero additive frequency is removed, subtract

`S(0,m;q)S(0,n;q)=c_q(m)c_q(n)`.                    `(DVR0)`

Thus the full frequency average is not a generic bilinear Kloosterman form.
It collapses to an explicit arithmetic resonance selector.

## 2. Application to the Vaughan checkerboard

The checkerboard equation is

`A u congruent plus_or_minus B v mod q`,             `(DVR1)`

with restricted two-divisor coefficients in `u,v`.  On the unit layers,
two `GL(2)` Voronoi transformations have dual lengths

`M^* asymp q^2/(q^2/A)=A`,
`N^* asymp q^2/(q^2/B)=B`.                           `(DVR2)`

More generally the lengths are

`A/(A,q)^2`, `B/(B,q)^2`                             `(DVR3)`

after reducing the additive conductor.  In the prime-unit model, summing
the original additive frequency and using `(DVR+/-)` leaves only the dual
conditions

`A m plus_or_minus B n congruent 0 mod q`,
`m asymp A`, `n asymp B`.                            `(DVR4)`

The zero frequencies and Voronoi integral transforms supply the explicit
local-density model and must be subtracted before this step.

## 3. A rigorously empty resonance region

Assume positive dyadic supports

`m<=C A`, `n<=C B`

for a fixed transform-support constant `C`.  If

`C(A^2+B^2)<q`,                                      `(DVR5)`

then the positive-sign resonance `Am+Bn=0 mod q` is impossible.  For the
negative sign, `Am-Bn=0 mod q` reduces to the exact equality `Am=Bn`; this
is the dual proportional-vector diagonal and can be isolated explicitly.

For prime `q`, every nonzero Ramanujan value is `-1`, while the zero value
is `q-1`.  Hence away from `(DVR4)` the complete correlation has size `q`,
not the pointwise size `q^2`.  This gives one full power of `q` before the
remaining coefficient norms are inserted.

At the exponent level, `(DVR5)` covers every block with

`max(log A/log q,log B/log q)<1/2`                   `(DVR6)`

after a fixed endpoint margin.  In the Vaughan checkerboard `B` is already
at most `q^(2/15-o(1))`; therefore only blocks with `A>=q^(1/2-o(1))` can
carry a new positive-sign dual resonance.

## 4. Composite and nonunit layers

For general `q`,

`c_q(t)=mu(q/(q,t))*phi(q)/phi(q/(q,t))`,             `(DVR7)`

so nonresonant values need not equal `-1`.  The right organization is by
`r=(q,Am plus_or_minus Bn)`.  The factor in `(DVR7)` is at most `r`, and
the congruence has modulus `q/r`.  A divisor sum can therefore trade a large
Ramanujan value for a sparser resonance condition.  Carrying this out must
be combined with the conductor reductions in `(DVR3)` and the imprimitive
character layers of `(VTK-E)`.

This divisor decomposition is finite and exact, but a uniform power-saving
sum over all large-`A` resonances is not proved here.

## 5. The reduced frontier

After the Type-I progression bound and the double-Voronoi collapse, the
first unresolved checkerboard region is

`A>=q^(1/2-o(1))`, `B<=q^(2/15-o(1))`,
`A m plus_or_minus B n=tq`, `m asymp A`, `n asymp B`. `(DVR-R)`

This is much smaller than the original four-von-Mangoldt determinant sum.
It is a dual resonance cone with one long dilation and one very short
dilation.  Possible next inputs are:

1. a Type-I trace-function estimate exploiting the actual Mobius--Lambda
   convolution coefficient on `A`;
2. a second reciprocity/Voronoi descent on `(DVR-R)`;
3. a level-uniform oldform large sieve retaining `A` as an orthogonal label.

Ordinary tensor spectral invariants do not bound `(DVR-R)`, but an
equivariant tensor model can preserve the `(A,B,r)` layers through any of
these arithmetic estimates.

## 6. Status

The Kloosterman--Ramanujan identities `(DVR+)--(DVR0)` and the empty
positive-resonance criterion `(DVR5)` are exact.  Their insertion into the
restricted-divisor Voronoi formula still requires complete transform and
main-term bookkeeping.  The large-`A` dual resonance `(DVR-R)` is unproved,
so `(VTK-E)` and the Li--Liu slow spectral hypothesis remain open.

