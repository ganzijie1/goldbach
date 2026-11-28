# Projected Zero Fourth Moment

## 1. Exact covariance identity

Let `Q_N` denote the Fourier--Laplace projection to physical support
`0<X<N`.  Put

`z_chi(s)=g_chi(s)/(1+s)`,
`w_chi=Q_N z_chi`,

and let

`A_N=(2/phi(N)) sum_(chi odd mod N) w_chi tensor w_chi`,
`B_N=Q_N(D_N+K_N)Q_N`.

The exact compression identity `Q_N T_N Q_N=-H_N^G` and
`T_N=P_N-D_N-K_N` give

`H_N^G=B_N-A_N`.                                        `(1.1)`

Thus the surviving spectral problem is an approximation theorem for the
empirical covariance of the projected odd-character logarithmic derivatives.

## 2. Exact Hilbert--Schmidt expansion

Both sides of (1.1) are self-adjoint Hilbert--Schmidt operators, and `A_N` is
finite rank.  The rank-one trace rule gives

`Tr(A_N^2)
 =(4/phi(N)^2) sum_(chi,psi odd)|<w_chi,w_psi>|^2`,      `(2.1)`

and

`Tr(A_N B_N)
 =(2/phi(N)) sum_(chi odd)<B_N w_chi,w_chi>`.            `(2.2)`

Consequently

`||H_N^G||_HS^2
 =(4/phi(N)^2) sum_(chi,psi odd)|<w_chi,w_psi>|^2
  -(4/phi(N)) sum_(chi odd)<B_N w_chi,w_chi>
  +Tr(B_N^2)`.                                          `(Z4_N)`

This is exact.  In particular, the sufficient condition

`(Z4_N)<=delta_N^2`                                     `(2.3)`

proves projected Hypothesis `R_G` because operator norm is at most
Hilbert--Schmidt norm.

## 3. Zero expansion under GRH

Under Dirichlet GRH,

`g_chi(s)=sum_gamma [1/(s-i gamma)-1/(3/2-i gamma)]
          +a_chi(s)`,

with the explicit Gamma and imprimitive Euler correction `a_chi`.  Applying
`Q_N/(1+s)` produces `w_chi`.  Therefore the first term of `(Z4_N)` is a
cross-character fourth moment of projected zero Cauchy transforms, including
all zero pairs `(gamma_chi,gamma'_psi)` after the squared inner product is
opened.  The second and third terms are the exact diagonal and Beta-model
renormalization; discarding either destroys the target scale.

This identifies the needed zero theorem precisely:

> The centered cross-character fourth moment `(Z4_N)` is at most
> `S(N)(log N)^3/N` for every sufficiently large even `N`.

It is stronger than a scalar pair-correlation theorem and different from a
fourth moment at one point on the critical line.

## 4. Equivalence with the prime-side four-variable energy

Opening `w_chi` by its prime Dirichlet coefficients and using odd-character
orthogonality converts `(Z4_N)` exactly into the `m=1` cyclic integral in
`projected-rg-high-trace-target.md`:

`int int <a_u,a_(N-t)><a_t,a_(N-u)>
 d sigma_N(t)d sigma_N(u)`.

Hence the zero fourth moment and the four-prime centered energy are not two
independent assumptions.  They are two expansions of the same
Hilbert--Schmidt norm.  One may choose whichever side admits a usable trace
formula, but combining estimates from both sides cannot count the same
cancellation twice.

The order of the character averages is important. `(Z4_N)` contains a double
sum over `chi,psi`. Opening `|<w_chi,w_psi>|^2` and averaging gives a product of
two order-two odd projectors, one on each coefficient pair. It is **not** the
single-character fourth-design kernel `1_(ab=cd)-1_(ab=-cd)`. Consequently the
sum-product target `(SP4)` and its square-root-orbit collapse `(ROOT4)` control
an auxiliary diagonal fourth moment, not the exact cross-character
Hilbert--Schmidt energy here. See `character-fourier-design-vs-cue.md` for the
explicit distinction.

Equivalently, if `V_N` synthesizes residue-class prime/Hardy features and
`P_-` is the reflection-odd Fourier projection, then the prime part of the
empirical covariance is exactly `2V_NP_-V_N^*`. Its nonzero spectrum is the
compressed Gram spectrum of `2P_-V_N^*V_NP_-`. This deterministic projection
law, proved in `odd-character-covariance-projection-law.md`, is the correct
linear-algebraic interpretation of `(Z4_N)`.

## 5. What existing zero results do not supply

GRH gives the location and local counting of each zero set.  It does not
bound `(Z4_N)`.  The asymptotic large sieve and known Dirichlet pair
correlation results normally average primitive characters over a range of
conductors and test one or a fixed finite collection of zero statistics.
Here the modulus is fixed, may be composite, the family is parity-projected,
and the test is the full `N`-dependent projection `Q_N`.

A proof via zeros therefore needs a fixed-modulus, parity-sensitive,
cross-character fourth-moment theorem with a square-root conductor saving and
total logarithmic loss at most three after squaring.  No audited source in
the current literature map states that theorem.
