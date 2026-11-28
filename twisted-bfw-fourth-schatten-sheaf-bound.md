# Twisted BFW Fourth-Schatten Sheaf Bound

## 1. Statement

Let `B_1` be the `delta=1` multiplicative-line incidence matrix from the
corrected, output-dependent BFW shell and let `P` remove constants on
`ell^2(F_q^x)`.  There is an absolute constant `C` such that, for odd
primes `q`,

`||P B_1 P||_(S^4)^4 <= C q^3`,                       `(TBFSS1)`

and consequently

`||P B_1 P||_(2->2) <= C^(1/4) q^(3/4)`.              `(TBFSS2)`

The finitely many bad characteristics are absorbed by enlarging `C`.
This is weaker than square-root scale, but it is a genuine power saving
and does not conflict with the exact `q=113` counterexample to the false
`2sqrt(q)` endpoint.

## 2. Reduction to a centered quartic trace kernel

Let

`F_(s,t)(r)=r^4+(s+1)r^3-t(s-1)r+t`

and let `N(t,s)` count its distinct `F_q`-roots.  The quartic-cover module
proves

`P B_1P=P N P`.                                       `(TBFSS3)`

Put `A=N-J`, where `J` is the all-ones matrix.  Since `PJP=0` and
Schatten norms are operator ideals,

`||P B_1P||_(S^4)<=||A||_(S^4)`.                       `(TBFSS4)`

Moreover,

`||A||_(S^4)^4=sum_(s,u in F_q^x)|C(s,u)|^2`,

`C(s,u)=sum_(t in F_q^x)(N(t,s)-1)(N(t,u)-1)`.         `(TBFSS5)`

## 3. Geometric monodromy of the one-parameter fibres

For fixed `s`, the rational map behind the cover is

`phi_s(r)=r^3(r+s+1)/(r(s-1)-1)`.

Its derivative is

`phi_s'(r)=r^2 Q_s(r)/(r(s-1)-1)^2`,

`Q_s(r)=3(s-1)r^2+(2s^2-6)r-3(s+1)`.                 `(TBFSS6)`

The discriminant of `Q_s` is

`4s^2(s^2+3)`.                                        `(TBFSS7)`

Outside the bounded set

`Z={0,+/-1,+/-3} union {s:s^2=-3}`,                  `(TBFSS8)`

the separable degree-four function-field extension is connected.  The map
has a ramification point of index three at `r=0` (and at infinity), and has
two simple critical points.  Its geometric monodromy is therefore a
transitive subgroup of `S_4` containing a three-cycle and a transposition.
Among the transitive subgroups of `S_4`, only `S_4` has both cycle types,
so the geometric monodromy is `S_4`.

On the etale locus, `N(t,s)-1` is the Frobenius trace of the irreducible
three-dimensional standard representation sheaf `mathcal F_s` of this
`S_4` cover.  Ramified fibres contribute only `O(1)` bounded terms to
each correlation in `(TBFSS5)`.

## 4. Exceptional branch-support pairs

The two moving finite branch values are the roots of

`D_s(t)=A_s t^2+B_s t+C_s`,                            `(TBFSS9)`

where

`A_s=27(s-1)^4`,

`B_s=-2(2s^6-9s^4+108s^2+27)`,

`C_s=27(s+1)^4`.                                      `(TBFSS10)`

Its discriminant is

`16s^2(s-3)^2(s+3)^2(s^2+3)^3`,                       `(TBFSS11)`

which explains the exceptional set `(TBFSS8)`.  For `s,u` outside that
set, equality of the two branch supports forces the quadratics `D_s` and
`D_u` to be proportional.  In particular,

`((s+1)/(s-1))^4=((u+1)/(u-1))^4`.                    `(TBFSS12)`

The Mobius map `s -> (s+1)/(s-1)` is injective, and fourth powering has
fibres of size at most four.  Hence there are only `O(q)` pairs `(s,u)`
with equal moving branch support.

## 5. Correlation estimate and Schatten bound

If the moving branch supports are distinct, `mathcal F_s` and
`mathcal F_u` cannot be geometrically isomorphic: one is ramified at a
point where the other is lisse.  Schur's lemma removes the geometrically
trivial constituent from
`mathcal F_s tensor mathcal F_u^vee`.  Deligne's Riemann hypothesis, with
uniformly bounded conductor, gives

`C(s,u)=O(sqrt(q))`.                                   `(TBFSS13)`

There are `O(q^2)` such pairs, contributing `O(q^3)` to `(TBFSS5)`.
For the `O(q)` exceptional pairs, the elementary bound
`|N(t,s)-1|<=3` gives `C(s,u)=O(q)`, again contributing `O(q^3)`.
Equations `(TBFSS4)--(TBFSS5)` prove `(TBFSS1)--(TBFSS2)`.

This argument uses no elementary Goldbach manipulation.  It is a
finite-monodromy trace-sheaf proof of a local Schatten spectral point.

## 6. Global exponent budget

After the flat Mellin normalization, `(TBFSS2)` gives local canonical
correlation

`q^(-1/4+o(1))`.                                      `(TBFSS14)`

At `H=q^(9/554)`, a wrapper loss `H^c` leaves exponent

`omega_c=1/4-(c+1)9/554`

`       =[277-18(c+1)]/1108`.                         `(TBFSS15)`

Thus `omega_14=7/1108>0`, while `omega_15=-11/1108<0`.
The corrected local theorem is sufficient for the projected global route
provided the exact Motohashi/Jacquet assembly has wrapper exponent at most
`14`.  The earlier constant-two optimization is irrelevant.

## 7. Sources and verification

- P. Deligne, *La conjecture de Weil II*, Publ. Math. IHES 52 (1980),
  the weight bound used in `(TBFSS13)`.
- Y. Zhi, *Spectral Incidence Bounds for Bilinearly Coupled Polynomial
  Families over Finite Fields*, arXiv:2610.03819, especially its
  two-pullback correlation and exceptional-support method.

`verify_twisted_bfw_fourth_schatten_sheaf_bound.py` checks the derivative
and branch factorizations, the four-to-one exceptional-support map, the
Schatten identity and projection contraction over sampled prime fields,
and every exponent in `(TBFSS15)`.
