# Composite Additive-Conductor Descent

## 1. Reduced additive conductor

Let `q` be arbitrary and restrict first to unit variables `A,B mod q`.
In the additive projector, write

`r=(h,q)`, `h=r h_0`, `Q=q/r`, `(h_0,Q)=1`.          `(CAC1)`

The two restricted-divisor Voronoi transforms then have modulus `Q`.  If
their original lengths are `q^(2-alpha)` and `q^(2-beta)`, their dual
lengths and transform scales are

`M_r^* asymp A/r^2`, `N_r^* asymp B/r^2`,            `(CAC2)`

`q^(1-alpha)r`, `q^(1-beta)r`,                       `(CAC3)`

respectively.  Including the original additive projector `q^(-1)`, the
common scale is

`q^(1-alpha-beta)r^2`.                               `(CAC4)`

When `r^2` exceeds the shorter dual length, the nonzero transform is empty
up to rapid decay.  Thus only `r<<q^(beta/2+o(1))` matters.

## 2. Complete correlation at conductor `Q`

Completing the reduced frequencies `h_0 mod Q` gives, for units `A,B mod Q`,

`sum_(h_0 mod Q) S(h_0 A,m;Q)S(-h_0 B,n;Q)`
` =Q c_Q(Am+Bn)`,                                    `(CAC5)`

and the analogous minus identity.  This is the same Ramanujan collapse as
at prime conductor, now on every additive-conductor layer.

The number of outer/dual quadruples on this layer is

`q^(2alpha+2beta+o(1))r^(-4)`.                       `(CAC6)`

## 3. Absolute Ramanujan average

Use the exact divisor expansion

`c_Q(t)=sum_(d|(Q,t)) d mu(Q/d)`.                    `(CAC7)`

For each `d|Q`, count solutions of

`Am plus_or_minus Bn=kd`.

Fixing `B,n,k` leaves at most a divisor number of choices for `(A,m)`.  The
number of `k` is `O(1+q^(2alpha)/(r^2d))`, so

`#(Am plus_or_minus Bn=0 mod d)`
` <<q^(2beta)r^(-2)`
`   *(1+q^(2alpha)/(r^2d))*q^o(1).`                 `(CAC8)`

After multiplying by `d` and summing `d|Q`, the term with
`q^(2alpha)/(r^2d)` dominates in the extreme setup
`alpha>=1/2`, `r<=q^(beta/2)`, and gives

`sum_(A,m,B,n)|c_Q(Am plus_or_minus Bn)|`
` <<q^(2alpha+2beta+o(1))r^(-4).`                   `(CAC9)`

Thus the Ramanujan weight costs no power beyond the number of dual
quadruples.

## 4. Conductor-layer exponent

Multiplying `(CAC4)`, the factor `Q=q/r` from `(CAC5)`, and `(CAC9)` gives

`E_r<<q^(2+alpha+beta+o(1))r^(-3).`                 `(CAC10)`

The divisor-layer sum is absolutely convergent:

`sum_(r|q)r^(-3)<=zeta(3)`.                          `(CAC11)`

Therefore the unit-variable composite-modulus checkerboard obeys the same
bound as the prime model,

`E_checker<<q^(2+alpha+beta+o(1))`,                  `(CAC12)`

and is power-saving throughout `alpha+beta<1`.

## 5. What remains outside this descent

There is a shorter primitive-first alternative to `(CAC1)--(CAC12)`.  If
the complete primitive-character projector is assembled before additive
Fourier expansion, primitive Gauss sums force `(h,q)=1`; the zero and every
reduced-conductor frequency vanish exactly.  Thus the `r>1` layers above
are needed only for the all-character/additive-first ordering.  See
`primitive-projector-additive-zero-annihilation.md` and
`primitive-gauss-fourier-support.md`.

The original even-modulus problem still has induction from primitive
conductor `q|N`, omitted Euler factors at primes dividing `N/q`, and nonunit
variables relative to `N`.  Those are not removed by primitive Gauss
support.

Dirichlet characters vanish on nonunits, so the character-energy reduction
already separates them.  On the original von Mangoldt support, a nonunit
is a prime power `p^k` with `p|q`; these sparse terms must be evaluated
directly together with the imprimitive/principal model.  They are not part
of `(CAC12)`.

The zero Voronoi transforms also remain to be matched, with their exact
gcd weights, against the principal, imprimitive and singular-series
contractions in `D_chi^circ`.  The conductor descent proves the nonzero-
frequency error bound; it does not by itself identify that model.

## 6. Status

Equations `(CAC1)--(CAC12)` close the additive-conductor ledger for unit
variables at arbitrary modulus and extend the dual-resonance bound beyond
the prime case.  The primitive-first ordering bypasses its reduced-conductor
layers entirely.  Induced-modulus Euler factors, nonunit prime-power terms,
and the extreme region `alpha+beta>=1` remain.  The Li--Liu slow spectral
hypothesis is not yet proved.
