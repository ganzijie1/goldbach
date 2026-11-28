# Rectangular Mobius--Kloosterman Relative Trace Target

## 1. The block beyond the proved Pascadi strip

Put

`P=q^(1/2)`, `X=q^rho`, `H=X/P`, `rho>1/2`.

After the determinant lift, Poisson summation and exact smooth Mellin
separation, the long reciprocal block contains the model form

`K=sum_(v asymp X) beta_v sum_(u asymp X,(u,v)=1) alpha_u`

`  *sum_(j,k asymp H) omega_(j,k) e_v(q j k bar(u)).` `(MKR1)`

The actual coefficients satisfy

`alpha_u=mu(u)u^(-s)`, `beta_v=mu(v)v^(-t)`,

with `Re(s)=Re(t)=1/2+eta`.  The Poisson weight has total normalization
`omega_(j,k)asympH^(-1)` on a smooth rectangle.  The local theorem in
`pascadi-exact-mellin-unbalanced-ratios-strip.md` controls `(MKR1)` only up
to `rho<143/277` by treating the product `a=jk` as one arbitrary sequence.

## 2. Exact character diagonalization

On the unit part modulo `v`, finite Mellin inversion gives

`e_v(c x)=phi(v)^(-1) sum_(chi mod v) tau(bar chi)chi(c x).` `(MKR2)`

Consequently the four inner variables factor as

`U_chi=sum_u alpha_u bar(chi(u))`,

`J_chi=sum_j c_j chi(j)`, `K_chi=sum_k d_k chi(k)`,  `(MKR3)`

for separated components of `omega_(j,k)`.  Since `H^2<X` for every
`rho<1`, integer products do not wrap modulo a typical `v asymp X`.
Character orthogonality therefore gives the exact product energy

`sum_(chi mod v)|J_chi K_chi|^2`

` =phi(v) sum_a |sum_(jk=a)c_jd_k|^2`                `(MKR4)`

up to the explicitly separable nonunit divisor layers.  With
`c_jasympH^(-1)` and `d_kasymp1`, unique factorization gives

`sum_a |sum_(jk=a)c_jd_k|^2<<q^o(1).`                `(MKR5)`

This is the exact place where the rectangular product tensor helps: it
removes an otherwise trivial factor `H`.  It does not yet create a power
saving.

## 3. The flat large-sieve baseline

The variable-modulus character large sieve yields

`sum_(v asymp X)sum_(chi mod v)|U_chi|^2`

` <<(X^2+X)||alpha||_2^2<<X^(2-2eta+o(1)).`          `(MKR6)`

Equations `(MKR4)--(MKR5)` give a second-moment scale `X^(2+o(1))` for
`J_chi K_chi` over all `(v,chi)`.  Since

`|beta_v tau(chi)/phi(v)|<<X^(-1-eta+o(1))`,         `(MKR7)`

Cauchy--Schwarz proves only

`K<<X^(1-2eta+o(1)).`                                `(MKR8)`

This calculation already uses the exact product factorization and both
critical reciprocal norms.  It is flat: at `eta=0` there is no saving over
the natural `X` scale.

## 4. Exact missing budget

Restoring the two smooth numerator weights contributes `P^(-1)`, and
prime-character orthogonality contributes `q`.  Thus `(MKR8)` produces

`q P^(-1) X=qH`                                      `(MKR9)`

before the reciprocal displacement.  A fixed-conductor Ratios remainder
`O(q^(1-omega))` requires instead

`K<<P q^(-omega+2rho eta)`                           `(MKR10)`

before the later Mellin cost.  At `eta=0`, the improvement demanded over
`(MKR8)` is exactly

`X/P=H`                                              `(MKR11)`

plus the final fixed power `q^omega`.

The next sufficient arithmetic theorem, `(MKR-R)`, is therefore:

`K_centered<<q^(1/2-omega+2rho eta+epsilon)`         `(MKR12)`

uniformly for the required dyadic ranges, with the principal, Poisson-zero,
diagonal and swapped Ratios projections removed before absolute values.

## 5. Why ordinary tensor spectra do not pay `(MKR11)`

The tensor `1_(a=jk)` has polylogarithmic collision energy after the
Poisson normalization, which is exactly `(MKR5)`.  Multiplicative character
transform is an invertible local Fourier map, so ordinary Strassen spectral
points and cut singular spectra preserve the flat contraction represented
by `(MKR2)--(MKR4)`.  They can propagate a saving in `(MKR12)` but cannot
turn `(MKR8)` into `(MKR12)` without a phase-sensitive arithmetic input.

The required gain must use information discarded by arbitrary-coefficient
large sieves: the simultaneous Mobius weights in the modulus and inverse
variables, and the signed Ratios main-term subtraction.  A natural analytic
object is the two-variable series

`D_a(s,t)=sum_((u,v)=1)mu(u)mu(v)u^(-s)v^(-t)`

`          *e_v(a bar(u)),`                          `(MKR13)`

with `a=qjk`, together with a rectangular average over `j,k`.  Meromorphic
continuation and a conductor-uniform vertical bound for its centered part
would supply `(MKR12)`.  Current Kloosterman-fraction theorems allow
arbitrary coefficients and do not state this Mobius-centered relative
trace estimate.

No full Ratios asymptotic or projected Li--Liu hypothesis is claimed.

## 6. Verification

`verify_rectangular_mobius_kloosterman_trace.py` checks finite character
inversion, exact below-modulus product energy, the large-sieve exponent
bookkeeping and the missing `H` factor in `(MKR9)--(MKR11)`.
