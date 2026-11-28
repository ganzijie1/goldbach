# Two-Ratios Parity Inversion

## 1. Why direct root-number cancellation is not compulsory

The fixed-cosine bridge exposes an even-character Gauss/root-number weight,
while the fixed-pair supertrace exposes the parity factor `chi(-1)`.  A
direct root-number moment is one possible input, but the functional equation
gives a cleaner algebraic alternative.

For primitive characters modulo `q`, put

`R_q(a,b;s,t)=sum_(chi mod q)^* L(a,chi)L(b,bar chi)
 /[L(s,chi)L(t,bar chi)]`.                            `(TR1)`

Write `E` and `O` for the even and odd parts of `(TR1)`, so `R=E+O`.  Let

`X_(q,e)(z)=(q/pi)^(1/2-z)
 Gamma((1-z+e)/2)/Gamma((z+e)/2)`, `e in {0,1}`,     `(TR2)`

and

`h_e=X_(q,e)(1-b)X_(q,e)(1-a)`.                     `(TR3)`

Applying the two numerator functional equations to the conjugate pair
cancels the two root numbers and gives a second untwisted ratio

`R^vee=R_q(1-b,1-a;s,t)=h_0 E+h_1 O`.               `(TR4)`

Solving the two equations yields the exact parity inversion

`E-O=[2R^vee-(h_0+h_1)R]/(h_0-h_1)`.                `(TR5)`

Thus the parity supertrace can be recovered without assuming random or
independent root-number phases.

## 2. The determinant is explicit

With `z=a+b-1`, duplication and reflection for `Gamma` give

`h_0-h_1=-4q^z(2pi)^(-z-1)Gamma(a)Gamma(b)sin(pi z/2)`. `(TR6)`

On the displaced Mellin contours used for the Goldbach detector, the right
side is nonzero.  The difficulty is quantitative: its reciprocal can grow
exponentially when the imaginary parts of `a,b` point in opposite
directions.  Plain polynomial Mellin decay does not automatically absorb
that loss.

## 3. Serious sufficient input

Gou--Wang--Xu assume a `2/2` Ratios asymptotic for primitive Dirichlet
characters, uniformly for every conductor, including composite conductors,
and for logarithmic-height shifts.  A power-saving error survives `(TR5)`,
Mellin inversion, summation over primitive conductors dividing the even
target, and exact singular-series coefficient extraction.  Under Dirichlet
GRH this proves

`sum_(m+n=N)Lambda(m)Lambda(n)=N S(N)+O(N^(1-omega+epsilon))`. `(TR7)`

Consequently it proves `(FC-G)`, `(FSM-G)` and projected slow S.  For the
present project, full Ratios is stronger than necessary: only the two
parity-inverted, differentiated and test-integrated functionals associated
with each fixed cosine/profile are needed.  But no current theorem gives
even those functionals with `o(N)` error at every even target.

## 4. Why current moment and reciprocity theorems do not close it

Fixed-modulus moment bounds control nonnegative quantities such as
`sum_chi |L(1/2,chi)|^(2k)`.  They do not provide the two main terms and the
signed `o(q)` remainder in `(TR1)` and its dual numerator placement.
The closest proved Ratios theorem via multiple Dirichlet series treats a
`1/1` ratio in the family of real Dirichlet characters over varying
discriminants.  It has the wrong symmetry family, one fewer numerator and
denominator, and no fixed-composite-conductor uniformity, so it cannot be
inserted into `(TR5)`.
GL(2) spectral reciprocity interchanges parameters in a different automorphic
family; it does not supply the primitive GL(1) `2/2` ratios error required by
`(TR5)`.  GRH controls denominator zeros and interpolation, but it does not
prove the off-diagonal ratios main term.

Exact ratios of unitary characteristic polynomials explain the universal
two-term shape and the parity matrix, but do not contain the prime-by-prime
Euler product whose coefficient is `S(N)`.  Random-matrix integration can
therefore predict the archimedean/swapped block; it cannot by itself prove
the arithmetic main term or an error for the actual Dirichlet family.

The function-field theorem in the same paper obtains the analogous binary
prime asymptotic by Frobenius trace and cohomological cancellation.  That is
evidence that a geometric parity mechanism exists in a family with a finite
field parameter; it is not an integer theorem because there is no available
Frobenius family whose trace specializes to every prescribed integer target.

## 5. Concrete multiple-Dirichlet-series program

The proved real-character `1/1` theorem is obtained from a triple Dirichlet
series and its functional equations. A formal `2/2` extension introduces at
least the conductor variable, two numerator variables and two reciprocal
denominator variables. To supply `(TR1)` at the strength used here, such a
five-variable series would need all four properties below:

1. meromorphic continuation past the conductor line far enough for a power
   saving;
2. residues equal to both the diagonal and swapped Euler products;
3. polynomial vertical bounds on the logarithmic-height shift box;
4. coefficient extraction with a power saving for each individual,
   possibly composite, conductor.

The fourth item is not a routine consequence of a smoothed conductor
average. The Ratios error is signed, so positivity cannot de-average it to
every `q`; an additional conductor-localization theorem is required. This
is the precise place where the known multiple-Dirichlet-series result stops
short even before the parity inversion is applied.

## 6. Route assessment

This is presently the strongest serious route among the audited alternatives:

1. it removes direct root-number randomness from the hypothesis;
2. it keeps the exact parity sign and singular-series model;
3. it is already known to imply the required every-target Goldbach law;
4. its missing input is a precise Ratios error theorem, not GRH and not an
   elementary rearrangement.

Primary sources:

- Gou, Wang and Xu, *Landau's problems through ratios of L-functions*,
  arXiv:2611.18825, Sections 1.1 and 3.1.
- Dasgupta, Khan and Tang, *Reciprocity for GL(2) L-functions twisted by
  Dirichlet characters*, arXiv:2508.12401, for comparison with the distinct
  GL(2) reciprocity setting.
- Cech, *The Ratios conjecture for real Dirichlet characters and multiple
  Dirichlet series*, arXiv:2110.04409, for the proved but insufficient
  real-character `1/1` case.

## 7. Verification

`verify_two_ratios_parity_inversion.py` checks the two-by-two inversion
`(TR4)--(TR5)` and the gamma-factor determinant `(TR6)` for complex shifts
away from its zeros.
