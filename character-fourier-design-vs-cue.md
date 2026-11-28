# Odd-character Fourier design versus CUE sampling

## 1. Exact odd-character projector

Let `G=(Z/NZ)^x`, let `h=-1 in G`, and assume `h` has order two. Write

`X_-={chi in G^: chi(h)=-1}`.

Character orthogonality gives

`(2/|G|)sum_(chi in X_-)chi(a)overline(chi(b))
 =1_(a=b)-1_(a=hb)`.                                `(O2)`

Thus the odd characters are an exact Fourier basis for the reflection-odd
subspace. They are not `|G|/2` independent random observations. The empirical
covariance analogy is useful for scale diagnostics, but independence cannot be
inserted into the arithmetic proof.

## 2. Exact fourth design and multiplicative collisions

Applying the same identity to `ab/(cd)` gives

`(2/|G|)sum_(chi in X_-)
 chi(a)chi(b)overline(chi(c)chi(d))
 =1_(ab=cd)-1_(ab=hcd)`.                              `(O4)`

For coefficients `f:G->C`, put `F(chi)=sum_a f(a)chi(a)`. Then

`(2/|G|)sum_(chi in X_-)|F(chi)|^4
 =sum_(ab=cd)f(a)f(b)overline(f(c)f(d))
  -sum_(ab=hcd)f(a)f(b)overline(f(c)f(d))`.            `(ME-)`

The left side is nonnegative, but the right side is a signed difference of two
large multiplicative energies. For a cyclic group written additively, if
`C_s=sum_(a+b=s)f(a)f(b)`, this is exactly

`sum_s |C_s|^2-sum_s C_s overline(C_(s-h))`.           `(CC)`

This identity is the deterministic character-family replacement for a random
fourth moment.

## 3. Why the CUE quadratic ramp is only a candidate model

For independent CUE trace modes, the stable fourth moment is exhausted by
Wick pairings and the centered square has variance `k^2`. In `(O4)`, the Wick
solutions `{a,b}={c,d}` are accompanied by every nontrivial multiplicative
collision `ab=cd` and every parity-twisted collision `ab=hcd`.

This shows why a single-character fourth moment is not a random CUE moment. A
convenient name for controlling its off-Wick part is

`(SP4)  ||non-Wick signed collision form||_(Green,cb)=o(S(N)^2)`.

`(SP4)` is an exact formulation for that **diagonal single-character** fourth
statistic. It is not yet the cross-character interface `(Z4_N)`.

## 4. The cross-character order-of-averaging obstruction

The projected covariance is

`A_N=(2/|G|)sum_(chi odd) w_chi tensor w_chi`.

Its Hilbert--Schmidt square contains

`(4/|G|^2)sum_(chi,psi odd)|<w_chi,w_psi>|^2`.         `(X4)`

If `w_chi=sum_a chi(a)v_a`, opening `(X4)` gives two independent character
averages. The exact coefficient kernel is

`[1_(a=c)-1_(a=-c)] [1_(b=d)-1_(b=-d)]`,             `(X2x2)`

up to the convention for conjugating the coefficient indices. It is a product
of two copies of `(O2)`, not one copy of `(O4)`. This is also immediate from
the prime-side formula for `(Z4_N)`, which is a two-variable centered energy
after the fixed-total character projection has already been taken.

Therefore neither `(SP4)` nor the square-root-orbit simplification below is
equivalent to `(Z4_N)`. They may audit a diagonal restriction or an alternative
fourth statistic, but proving them alone cannot prove projected slow S.

## 5. Sum-product and inverse-theorem route

Finite-field sum-product theorems imply that a set of intermediate density
cannot have simultaneously small additive and multiplicative expansion unless
it has algebraic structure. Via Cauchy--Schwarz and Balog--Szemeredi--Gowers
type inverse principles, unusually large multiplicative energy forces
concentration on approximate multiplicative subgroups.

This suggests an auxiliary branch for the diagonal character statistic:

1. classify subgroup/CRT-concentrated residue packets and absorb their local
   contribution into `D_N+K_N` or the already proved shared-label modules;
2. apply a weighted energy/incidence saving to the expanding packets;
3. retain the additive reflection `m+n=kN`, the Hardy weights and the target
   Green norm throughout the decomposition.

The classical Bourgain--Katz--Tao theorem does not itself prove this. It is for
subsets of a prime field in an intermediate-size range and gives set growth,
not the weighted signed, composite-modulus, every-target operator estimate
`(SP4)`. Dense prime-residue packets and subgroups of composite unit groups
fall outside a direct application.

Primary reference: J. Bourgain, N. Katz and T. Tao, *A sum-product estimate in
finite fields, and applications*, https://arxiv.org/abs/math/0301343.

## 6. Consequence

The `1/phi(N)` gain predicted by an independent sample covariance is not free:
the odd characters form a complete deterministic design. But the exact missing
quantity is also not simply `(SP4)`; it is the double-projector cross-character
energy `(Z4_N)` after the `B_N` subtraction. The design computation is useful
mainly as a guardrail: it rejects both the independence heuristic and the
tempting replacement of the double character average by a one-character
fourth moment.

For the central fixed-total block, it is no longer necessary to attack the
whole dense energy: substituting `(a,b)=(x,-x)` collapses `(O4)` to the root
orbits `(y/x)^2=+1` and `(y/x)^2=-1`. See
`fixed-total-square-root-orbit-collapse.md`. General `(SP4)` remains relevant
as a separate diagonal statistic, while the exact projected block retains the
double-projector kernel `(X2x2)`.
