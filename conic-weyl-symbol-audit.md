# Conic Weyl Symbol for the Phase-Split Kloosterman Blocks

## 1. A full-space extension of the nonzero-label block

Assume that `q` is an odd prime and `nu!=0`.  On the full label space put

`B_nu(h,k)=e_q(-(h+k)/nu)K_q(hk/nu^2)`.              `(CW1)`

Define the full-space extension

`Atilde_nu=q^(-1)(B_nu-11^T)`.                        `(CW2)`

It agrees with the exact phase-split matrix `A_nu=U^TD_nu U` whenever
`h,k!=0`.  On the complete label space the exact boundary correction is

`A_nu=Atilde_nu+q^(-1)(|0><1|+|1><0|)`.              `(CW2a)`

The interval `I=[H,2H)` contains no zero label, so
`P_IA_nu P_I=P_IAtilde_nu P_I`.  The Weyl calculation below is for the
convenient full-space extension `(CW2)` and is exact for the required
interval compression.

For a matrix `T`, use the finite Weyl symbol

`sigma_T(m,xi)=sum_d T(m+d/2,m-d/2)e_q(-xi d)`.       `(CW3)`

Write

`A=1+nu^2 xi^2`, `B=m^2/nu^2`,                       `(CW4)`

let `chi` be the quadratic character, and let

`g=sum_x e_q(x^2)`,
`Sal(A,B)=sum_(s!=0)chi(s)e_q(As+B/s)`.               `(CW5)`

Expanding the Kloosterman sum in `(CW1)` and evaluating the `d`-sum by
the quadratic Gauss formula gives the exact identity

`sigma_(Atilde_nu)(m,xi)`
` =q^(-1)g chi(-1)e_q(-2m/nu)Sal(A,B)-1_(xi=0)`.      `(CW6)`

This formula includes every zero and degenerate coordinate; it is not an
asymptotic stationary-phase statement.

## 2. Exact two-branch conic form

When `A!=0`, the classical Salie evaluation gives

`Sal(A,B)=chi(A)g sum_(y^2=4AB)e_q(y)`.               `(CW7)`

Since `g^2=chi(-1)q`, `(CW6)` becomes

`sigma_(Atilde_nu)(m,xi)`
` =e_q(-2m/nu)chi(A)sum_(y^2=4AB)e_q(y)-1_(xi=0)`.    `(CW8)`

For `m!=0`, the root equation in `(CW8)` is equivalent to

`r^2=1+nu^2xi^2`, `y=2mr/nu`.                        `(CW9)`

Thus the generic symbol is the sum of at most two unit phases, one on each
branch of the norm-one conic `(CW9)`.  If `A=0` and `B!=0`, direct inversion
in `(CW5)` gives instead

`sigma_(Atilde_nu)(m,xi)=e_q(-2m/nu)chi(B)`.          `(CW10)`

When `A=B=0` it is zero.  Equations `(CW8)--(CW10)` give the complete
degenerate ledger.  In particular the one-coordinate block is a two-branch
finite Fourier integral operator plus the explicit zero-frequency boundary.

## 3. Comparison with the 2026 spectral-incidence theorem

Yao Zhi's *Spectral Incidence Bounds for Bilinearly Coupled Polynomial
Families over Finite Fields* (arXiv:2610.03819) proves a useful but different
Weyl-symbol theorem.  Its Kloosterman block has

`M_c(x,z)=K_q(c H_x(z))`,
`H_x(z)=[F(x)-F(z)][G(x)-G(z)]`.                      `(CW11)`

For quadratic `F,G`, midpoint--difference coordinates give

`H_(m+d/2)(m-d/2)=d^2Q(m)`, `deg Q<=2`,              `(CW12)`

and the Weyl symbol is the single quadratic-character symbol

`q chi(-1)chi(4cQ(m)-xi^2)`                           `(CW13)`

up to finitely many rank-one midpoint corrections.  Finite Weil
quantization then gives the complete `q x q` block norm `O(q)`.

Our block does not have the difference-product geometry `(CW11)`.  Even
after removing the separable phase in `(CW1)`, its Kloosterman argument is

`hk/nu^2=(m^2-d^2/4)/nu^2`,                           `(CW14)`

not `d^2Q(m)`.  A decisive invariant is the diagonal: every block in
`(CW11)` has `H_h(h)=0` and hence constant diagonal `K_q(0)=-1`, whereas
`K_q(h^2/nu^2)` varies with `h`.  The resulting symbol is the oscillatory
Salie/conic expression `(CW8)`, not `(CW13)`.

There is a second quantifier mismatch.  The required tensor operator averages
three interval-compressed blocks with the shared constraint

`nu_1+nu_2+nu_3=lambda`.                              `(CW15)`

The cited incidence theorem bounds one complete Hermitian block and does not
state a correlated triple-convolution or a short Cartesian compression
theorem.  Even a hypothetical `O(1)` bound for each normalized `A_nu` is
already supplied by `(AF3)` and does not recover the `q^(-2)` cancellation in
`(TSF6)`.

## 4. New usable interface

The exact conic form nevertheless improves the proof interface.  It separates
the phase convolution into:

1. the zero-frequency boundary `xi=0`;
2. the exceptional conic points `1+nu^2xi^2=0`;
3. two generic branches `r^2=1+nu^2xi^2`.

The first two pieces can now be tested as explicit low-complexity channels.
The remaining prospective theorem is a coefficient-uniform fourth-moment
bound for the three correlated generic conic branches after interval
compression.  Unlike a generic Kloosterman-matrix proposal, this formulation
retains the precise canonical relation and the shared parameter `(CW15)`.

No such theorem is asserted here.  The calculation shows where finite Weyl
quantization could enter, and exactly what extension of the 2026 result would
be required.

## 5. Verification and status

`verify_conic_weyl_symbol.py` checks `(CW1)--(CW10)` over sampled prime
fields, including the rank-two zero-label correction `(CW2a)` and all
degenerate values of `m,xi`, verifies the Salie root formula, and checks the
nonconstant diagonal obstruction to `(CW11)`.

The verifier proves the symbol identities only.  It does not prove the
generic conic fourth moment, `(TSF6)`, `(TIF6)`, `(KJ-RLS)` or slow S.
