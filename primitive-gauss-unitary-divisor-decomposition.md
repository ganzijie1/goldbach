# Primitive Gauss Kernel as a Unitary-Divisor Sum

## 1. Exact formula

Let `q>=2`, let `x` be a unit modulo `q`, and define

`P_q(x)=sum_(chi mod q primitive)tau_q(bar chi)chi(x)`. `(PGU1)`

Then

`P_q(x)=sum_(k||q) mu(k)^2 phi(q/k)`

`        *e_(q/k)(x bar(k)_(q/k))`.                    `(PGU2)`

Here `k||q` means that `k` is a unitary divisor,
`gcd(k,q/k)=1`; the factor `mu(k)^2` restricts the sum to squarefree
unitary divisors.  For `q=p` this reads

`P_p(x)=(p-1)e_p(x)+1`,                               `(PGU3)`

while for a prime power `q=p^nu`, `nu>=2`, only `k=1` remains and

`P_q(x)=phi(q)e_q(x)`.                                `(PGU4)`

Formula `(PGU2)` is the correct composite-conductor replacement for the
prime identity.  It shows that primitive projection creates at most
`2^omega(q)=q^o(1)` additive conductor layers, not one phase modulo `q`.

## 2. Derivation

Primitive character orthogonality gives, for unit `u`,

`sum_(chi mod q primitive)chi(u)`

` =sum_(d|(q,u-1))phi(d)mu(q/d)`.                      `(PGU5)`

Opening the Gauss sum in `(PGU1)` and applying `(PGU5)` yields

`P_q(x)=sum_(d|q)phi(d)mu(q/d)`

` *sum_(a in U_q, a==x mod d)e_q(a)`.                 `(PGU6)`

Put `k=q/d`.  Inclusion--exclusion for the unit condition proves

`sum_(a in U_q, a==x mod d)e_q(a)`

` =mu(k)e_d(x bar(k)_d)`                               `(PGU7)`

when `k` is squarefree and `(k,d)=1`, and gives zero otherwise.  Indeed,
after writing `a=x+dt`, every inclusion--exclusion divisor `r|k` produces
a complete geometric sum modulo `k/r`; it vanishes unless `r=k`.  The
surviving congruence exists only when `(k,d)=1`.  Substitution in `(PGU6)`
turns `mu(k)mu(q/d)` into `mu(k)^2` and proves `(PGU2)`.

## 3. Normalization consequence

The one-swap character covariance contains

`q^(-1/2)P_q(x)`.                                     `(PGU8)`

The dominant `k=1` layer therefore has coefficient

`phi(q)/sqrt(q)=q^(1/2+o(1))`.                        `(PGU9)`

This factor must be restored after any estimate for the raw additive phase
`e_q(x)`.  Omitting `(PGU9)` incorrectly turns a raw `q^(3/4)` estimate into
a Ratios saving; the actual family scale is `q^(5/4)`.  The correction is
now incorporated in the Type-I and divisor-spectrum audits.

For `k>1`, `(PGU2)` changes the phase modulus to `d=q/k` and simultaneously
adds the unit restrictions at primes dividing `k`.  Those restrictions can
be expanded by inclusion--exclusion, but the resulting lower-conductor
terms still need the same coefficient-sensitive estimate at modulus `d`.
The divisor formula is an exact descent mechanism, not a cancellation
theorem.

## 4. Consequence for the frontier

Any complete proof of `(GPC-R)` must establish a bound for every layer in
`(PGU2)` with its coefficient `phi(d)/sqrt(q)`, its inherited coprimality
conditions, and the exact diagonal/swapped subtraction.  Since the dominant
layer is already open at prime modulus, composite descent is downstream of
the prime `q^(7/80+o(1))` critical deficit identified in the Type-I audit.

## 5. Verification

`verify_primitive_gauss_unitary_divisors.py` checks primitive
orthogonality, the progression sum `(PGU7)`, and `(PGU2)` for every unit and
every modulus up to 80.  It separately checks the prime and prime-power
specializations.
