# Single-Functional-Equation Absorption of the Gauss Phase

## 1. The exact phase convention

Let `q` be prime and let `chi` be a nonprincipal character modulo `q`.
Write `e=e(chi) in {0,1}` for its parity, so that

`chi(-1)=(-1)^e`.

With

`Lambda(z,chi)=(q/pi)^((z+e)/2) Gamma((z+e)/2)L(z,chi)`,

the standard functional equation is

`Lambda(z,chi)=epsilon(chi)Lambda(1-z,bar chi)`,

where

`epsilon(chi)=tau(chi)/(i^e sqrt(q))`.                 `(SFE1)`

The one-swap diagonalization contains the normalized Gauss phase

`g(chi)=tau(bar chi)/sqrt(q)`,

not the standard root number itself.  Since

`tau(bar chi)=chi(-1) overline(tau(chi))`,

the exact relation is

`g(chi)=i^e overline(epsilon(chi))`.                   `(SFE2)`

The factor `i^e` is essential on the odd family.

## 2. Absorb the phase with one functional equation

Put

`X_(q,e)(z)=(q/pi)^(1/2-z)`

` *Gamma((1-z+e)/2)/Gamma((z+e)/2)`.                  `(SFE3)`

Equations `(SFE1)--(SFE2)` give the pointwise identity

`g(chi)L(a,chi)=i^e X_(q,e)(a)L(1-a,bar chi)`.        `(SFE4)`

Consequently the full Gauss-weighted ratio

`T_q(a,b;s,t)=sum_(chi mod q)^* g(chi)`

` *L(a,chi)L(b,chi)/[L(s,chi)L(t,bar chi)]`           `(SFE5)`

is not intrinsically a new root-number moment.  If

`E= sum_(chi)^*_(e=0) L(b,chi)L(1-a,bar chi)`

`       /[L(s,chi)L(t,bar chi)]`,

`O= sum_(chi)^*_(e=1) L(b,chi)L(1-a,bar chi)`

`       /[L(s,chi)L(t,bar chi)]`,                    `(SFE6)`

then exactly

`T_q=X_0(a)E+i X_1(a)O`.                              `(SFE7)`

Thus the Gauss phase has been absorbed into one numerator functional
equation.  What remains is parity-separated ordinary `2/2` Ratios data.

## 3. Remove the parity separation with two ordinary ratios

Let

`R=R_q(b,1-a;s,t)=E+O`,                               `(SFE8)`

and apply both numerator functional equations as in the two-ratios parity
inversion.  With

`x_e=X_(q,e)(a)`, `y_e=X_(q,e)(1-b)`, `h_e=x_e y_e`,

one obtains the second unweighted ratio

`R^vee=R_q(a,1-b;s,t)=h_0 E+h_1 O`.                  `(SFE9)`

Whenever `D=h_0-h_1` is nonzero, elimination of `E,O` gives

`T_q=[(x_0-i x_1)R^vee`

`     +(i x_1 h_0-x_0 h_1)R]/D`.                     `(SFE10)`

This is an exact reduction of the full Gauss-weighted `2/2` ratio to two
ordinary, unweighted `2/2` ratios.  The determinant is

`D=-4 q^(b-a)(2pi)^(a-b-1) Gamma(b)Gamma(1-a)`

`   *sin(pi(b-a)/2)`.                                 `(SFE11)`

At `a=b` the chosen two equations coalesce.  On displaced contours the
loss is the reciprocal of the sine in `(SFE11)`; for a displacement of
order `1/log q` this is logarithmic, not a fixed power of `q`.  Oppositely
directed large imaginary shifts still require the vertical gamma-factor
control already recorded in the parity-inversion audit.

## 4. What this changes, and what it does not

The minimal global input for the one-swap term can be stated without a new
root-number-weighted six-polynomial theorem: it is a fixed-conductor,
parity-resolving `2/2` Ratios asymptotic for the two parameter placements in
`(SFE8)--(SFE9)`, with the exact diagonal and swapped main terms and a power
saving surviving Mellin inversion.

This does **not** prove that input.  No audited theorem supplies the needed
fixed-modulus `2/2` remainder for every conductor.  It also does not act
term by term on the dyadically truncated Dirichlet polynomials in
`(GPC-R)`: replacing a truncated numerator by its functional-equation dual
requires restoring the full `L`-function or an approximate functional
equation with both pieces and its remainder.  Therefore:

1. the global Ratios route is simplified to two ordinary `2/2` averages;
2. the local Heath--Brown/trace-function route still needs its coefficient-
   sensitive saving if it is pursued independently;
3. the present module is an exact equivalence and scope correction, not a
   proof of the projected Li--Liu hypothesis.

## 5. Verification

`verify_single_functional_equation_gauss_absorption.py` checks `(SFE2)`,
the pointwise functional-equation identity `(SFE4)`, the elimination formula
`(SFE10)`, and the gamma determinant `(SFE11)` for actual primitive
characters modulo small primes and for independent complex algebraic test
data.

