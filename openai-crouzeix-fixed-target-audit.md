# Complete Crouzeix and the Fixed-Target Phase

## 1. Candidate tool

OpenAI family 325 proves the complete Crouzeix inequality.  For a bounded
operator `A` on a complex Hilbert space and a finite matrix-valued
polynomial `P`,

`||P[A]||<=2 sup_(z in W(A))||P(z)||`.                 `(CROU)`

The constant is independent of the Hilbert-space and coefficient-matrix
dimensions.  Unlike a Schatten price, the numerical range `W(A)` retains
complex phase.  This makes `(CROU)` a legitimate candidate for the
zero-label fixed-target channel.

The source and formalization scope are the local OpenAI catalogue entry 325
and `lean/docs/325.md`.  The audit below uses `(CROU)` exactly as stated.

## 2. Cyclic convolution model

Let `G=Z/qZ`, use the unitary Fourier transform, and let

`(C_f h)(x)=sum_(y in G)f(x-y)h(y)`.                  `(2.1)`

Then `C_f` is normal, with eigenvalues

`sqrt(q) hat(f)(xi)`,                                 `(2.2)`

and

`R_f(N)=sum_x f(x)f(N-x)=<delta_N,C_f^2 delta_0>`.    `(2.3)`

Therefore

`|R_f(N)|<=||C_f^2||
            =q max_xi|hat(f)(xi)|^2`.                 `(2.4)`

Applying `(CROU)` to `P(z)=z^2` gives at best twice (2.4), because

`W(C_f)=conv{sqrt(q)hat(f)(xi)}`

and the maximum modulus on this convex hull is the maximum modulus of its
vertices.  Hence complete Crouzeix does not exploit cancellation in

`sum_xi hat(f)(xi)^2 e(xi N/q)`.                      `(2.5)`

It replaces the required signed square-phase sum by the worst Fourier
frequency.  For the centered prime residual, a bound strong enough in
(2.4) would already be a new uniform additive exponential-sum theorem; it
is not supplied by Dirichlet GRH or the Crouzeix inequality.

## 3. Nilpotent-shift model

Let `S_d e_j=e_(j+1)` on `C^d`, with `S_d e_(d-1)=0`, and put

`P_f(z)=sum_(n=0)^(d-1) f_n z^n`.                     `(3.1)`

For every `0<=N<d`, exact coefficient extraction gives

`<e_N,P_f(S_d)^2e_0>=sum_(a+b=N)f_af_b=R_f(N)`.       `(3.2)`

The numerical range of `S_d` is the disk of radius

`r_d=cos(pi/(d+1))`.                                  `(3.3)`

Apply `(CROU)` to `rho S_d`.  Since the left side of (3.2) is multiplied
by `rho^N`,

`|R_f(N)|
 <=2 rho^(-N) sup_(|z|<=rho r_d)|P_f(z)|^2`.          `(3.4)`

Writing `r=rho r_d`, this is

`|R_f(N)|
 <=2 r_d^N r^(-N) sup_(|z|<=r)|P_f(z)|^2`.            `(3.5)`

The ordinary Cauchy coefficient bound is the same expression without the
factor `2r_d^N`.  A representation of the `N`th coefficient requires
`d>=N+1`; at the smallest dimension,

`r_d^N=cos(pi/(N+2))^N=1-O(1/N)`.                    `(3.6)`

Thus (3.5) is asymptotically the ordinary Cauchy bound up to a factor
`2+o(1)`.  Choosing a smaller radial disk incurs the compensating
`rho^(-N)` coefficient-extraction cost.  No logarithmic saving appears.

## 4. Centering does not repair the estimate

Vanishing moments alone do not make the numerical-range bound small.  Let

`F_k(z)=2^(-k)(1-z)^k`.                               `(4.1)`

Its coefficient sequence has zero moments through order `k-1`, while

`[z^k]F_k(z)^2=(-1)^k 4^(-k) binom(2k,k)`.            `(4.2)`

For every fixed `k`, this is a nonzero constant independent of the ambient
dimension.  Multiplication by `z^a` translates the sequence and moves this
coefficient to target `N=2a+k` without changing its value or its vanishing
moments through order `k-1`.  In particular `k=1` gives zero-mass real
sequences at arbitrarily large targets whose normalized fixed-target
self-convolution has magnitude `1/2`.  Positive numerical-range control
plus any fixed amount of local centering therefore cannot create the
required `o(1)` arithmetic connector.

## 5. Tensor regularization collapses to the norm

One might try to turn the numerical radius

`w(A)=sup_(||x||=1)|<Ax,x>|`                          `(5.1)`

into a phase-sensitive Strassen-type asymptotic price.  This produces no
new invariant.  The universal inequalities

`(1/2)||B||<=w(B)<=||B||`                              `(5.2)`

applied to `B=A^(tensor n)`, together with multiplicativity of the operator
norm, give

`2^(-1/n)||A||
 <=w(A^(tensor n))^(1/n)
 <=||A||`.                                            `(5.3)`

Hence

`lim_(n->infinity) w(A^(tensor n))^(1/n)=||A||`.       `(ANR)`

Thus the tensor-asymptotic numerical radius is exactly the operator norm.
It retains neither more arithmetic cancellation nor more phase information
than the contractive `p=infinity` boundary already classified in the
order-two spectrum.

The collapse is visible on the `2x2` nilpotent shift `J`.  Every tensor
power is a rank-one map between orthogonal unit vectors, so
`||J^(tensor n)||=1` and `w(J^(tensor n))=1/2`, while the regularized value
`2^(-1/n)` tends to one.

## 6. Valid transfer use

The complete theorem still has a precise role.  Suppose an arithmetic
argument proves a matrix-valued analytic estimate

`sup_(z in Omega_N)||P_N(z)||<=epsilon_N`,             `(6.1)`

where `W(A_N) subset Omega_N` and `epsilon_N=o(S(N))` after the correct
normalization.  Then `(CROU)` gives

`||P_N[A_N]||<=2epsilon_N`                            `(6.2)`

with no loss in the number of Hardy, residue, or target states.  This is a
dimension-free amplification theorem after a phase-sensitive arithmetic
bound is known.

It does not prove (6.1).  In the cyclic model (6.1) is a worst-frequency
additive prime estimate; in the shift model it is an `H^infinity` bound for
the centered prime generating polynomial.  Either input is at least as
arithmetically substantive as the unresolved `(PSC)/(FFM)` interface.

## 7. Verdict

Family 325 is the strongest audited OpenAI tool that genuinely retains
complex phase.  It supplies a useful dimension-free transfer, but no new
fixed-target cancellation:

- on cyclic convolution it is weaker than the exact normal spectral norm;
- on the nilpotent shift it is asymptotically the Cauchy coefficient bound;
- its tensor-regularized numerical radius is exactly the operator norm;
- centering and finitely many vanishing moments do not change that fact.

Consequently complete Crouzeix does not prove the Li--Liu spectral
hypothesis.  A new phase-sensitive arithmetic estimate must precede it.

## 8. Verification

`verify_crouzeix_fixed_target.py` checks the shift coefficient identity,
the vanishing-moment example, its exact central coefficient, and the
finite-dimensional radius and numerical-radius regularization asymptotics.
