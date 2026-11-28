# Fixed-Reflection Gowers Rigidity

## 1. Why the newest uniformity theorem matters

Matomaki--Pandey--Pliego--Teravainen--Wang prove in 2026 that, for every
fixed `s`, the von Mangoldt function minus its Cramer model has vanishing
`U^s` norm on every interval of length at least `X^(3/5+epsilon)`.  Their
local-to-global theorem for systems of affine-linear forms requires the
linear parts of every two forms to be linearly independent over `Q`.

The binary Goldbach system is

`psi_1(x)=x`, `psi_2(x)=N-x`.

Its linear parts are `1` and `-1`.  They are dependent, so the published
linear-equations theorem excludes exactly the fixed-reflection system in the
critical Goldbach--Hankel block.  The improved interval exponent therefore
helps branches in which a decomposition has created at least two genuinely
free variables, but it does not estimate the zero-label binary channel.

## 2. An explicit obstruction, not just a hypothesis mismatch

The failure cannot be repaired by invoking more fixed Gowers norms.  Let
`p=1 (mod 4)` be prime, let `chi` be the quadratic character on `F_p`, and
fix any target `N in F_p`.  Put

`f_N(x)=chi(x-N/2)`.

Since `chi(-1)=1`,

`f_N(N-x)=f_N(x)`.

Consequently the normalized fixed-reflection convolution is

`E_x f_N(x)f_N(N-x)=E_x |f_N(x)|^2=(p-1)/p`.       `(2.1)`

It tends to one.  On the other hand, the Gauss-sum formula gives

`hat f_N(0)=0`, `|hat f_N(xi)|=p^(-1/2)` for `xi!=0`,

and hence

`||f_N||_(U^2)^4=sum_xi |hat f_N(xi)|^4=(p-1)/p^2`. `(2.2)`

Thus `||f_N||_(U^2)->0` while the prescribed reflection coefficient tends
to its maximal value.

The same example defeats every fixed higher order.  For fixed `s`, expand
the `U^s` cube average.  Outside the `O_s(p^(s-1))` tuples of increments for
which two cube vertices collide, the product in the base variable is the
quadratic character of a nonsquare polynomial with `2^s` distinct roots.
Weil's character-sum bound gives

`||f_N||_(U^s)^(2^s)=O_s(p^(-1/2)+p^(-1))`,

so

`||f_N||_(U^s)=O_s(p^(-1/2^(s+1)))->0`.             `(2.3)`

This does not refute a theorem specialized to the primes.  It proves the
more precise methodological statement: no argument whose only arithmetic
input is smallness of finitely many ordinary Gowers norms can control a
single fixed self-reflection coefficient.

## 3. What the Gowers theorem still supplies

The 2026 theorem remains useful after a combinatorial identity produces a
finite-complexity system with pairwise independent linear parts.  In the
present package these are:

1. ternary-activation branches with a third free Mobius variable;
2. nondegenerate connector boxes after a determinant variable is exposed;
3. local-to-global estimates averaged over a genuinely free target.

Those branches already feed the connector/rank/forest side of `(AFEC)`.  The
unresolved failure state has only `Lambda(x)Lambda(N-x)` and therefore keeps
the reflection degeneracy.  Applying the short-interval theorem there would
require a new relative inverse theorem that classifies the reflection as
structured and then estimates its structured coefficient arithmetically.
That last estimate is the binary problem, not a consequence of Gowers
uniformity.

## 4. Relation to target averaging

For a function on a finite cyclic group, normalized Fourier inversion gives

`R_f(N)=E_x f(x)f(N-x)=sum_xi hat f(xi)^2 e(xi N)`,

`E_N |R_f(N)|^2=sum_xi |hat f(xi)|^4=||f||_(U^2)^4`. `(4.1)`

Equation `(4.1)` is valuable for average-target results.  The character
example shows that the passage from this `L^2_N` statement to one prescribed
target is genuinely false without extra arithmetic information.  It also
explains why Nguyen's summatory Goldbach theorem and Cesaro/Riesz averages
do not imply the P2H prefix-square energy: all may average away a sparse set
of coherent reflection targets.

The missing input can therefore be stated without tensor language:

`fixed N + reflected pair + model subtraction + low-frequency square sum`.

The tensor, transport and Schatten modules turn such an input into slow S;
they cannot manufacture it from target-averaged uniformity.

## 5. New Kloosterman bounds do not hit the zero-label channel

Dong--Robles--Zeindler (2026) improve bilinear Kloosterman-fraction bounds
for arbitrary coefficient sequences.  Blomer--Pascadi (2026) also improve
bilinear Kloosterman-sum bounds in the square-root-modulus range.  These are
strong inputs whenever Popoviciu reduction exposes a modular inverse phase.
They can strengthen the already proved all-aspect-ratio connector estimate.

The zero-label failure state has no exposed divisor coefficient and no
modular inverse phase.  It is the original fixed-total convolution.  Better
Kloosterman exponents therefore reduce losses in the successful connector
branches but do not alter the terminal binary theorem.

## 6. Consequence for the research program

The literature now separates cleanly into three levels:

1. **usable now:** short-interval Gowers uniformity and improved Kloosterman
   bounds for nondegenerate multi-variable branches;
2. **useful only after averaging:** Goldbach summatory, Cesaro/Riesz,
   variational BDH and ordinary `U^2` estimates;
3. **still absent:** an every-target reflected covariance or its equivalent
   fixed-modulus negative-Sobolev estimate `(BNS-BDH)/(P2H)`.

The next plausible synthesis is not another ordinary uniformity norm.  It is
to combine the 2026 short-interval decomposition with the exact reflected
second-primitive identity, retaining the target before Cauchy--Schwarz.  A
successful theorem would have to bound the low even reflection modes
jointly, rather than average their target phase.

## 7. Primary sources

- K. Matomaki, M. Pandey, J. Pliego, J. Teravainen, M. Wang, *Higher order
  uniformity of the primes and cancellation of the Mobius function in
  shorter intervals*, arXiv:2610.09567.
- T. Tao, J. Teravainen, *Quantitative bounds for Gowers uniformity of the
  Mobius and von Mangoldt functions*, arXiv:2107.02158.
- T. T. Nguyen, *Average orders of Goldbach Estimates in Arithmetic
  Progressions*, arXiv:2407.18266.
- A. Dong, N. Robles, D. Zeindler, *Bilinear forms with Kloosterman fractions
  and applications*, arXiv:2601.00292.
- V. Blomer, A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic
  characters*, arXiv:2607.24311.

## 8. Verification

`verify_fixed_reflection_gowers.py` checks the Legendre reflection identity,
the exact Gauss-spectrum magnitudes, the `U^2` formula, Parseval's
target-average identity, and the rank-one dependence of the Goldbach forms
for several primes and every target.
