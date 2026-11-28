# Volterra Commutator Two-Channel Equivalence

## 1. Put the cross block in its natural weighted spaces

On `I=(0,N/2)` define

`r(x)dx=dmu_N(x)/x^2`,

`s(x)dx=dcheck_mu_N(x)/(N-x)^2=r(N-x)dx`.

Multiplication by `x` and `N-x` gives unitary changes of variables in the
output and input spaces of `(MC3)`. Under these unitaries the cross block is

`B equivalent 2pi T_rs`,

`(T_rs f)(x)=int_(0,x)[g(x)-g(y)]f(y)s(y)dy`,          `(VC1)`

as an operator from `L2(s)` to `L2(r)`. Since

`r(x)=x^(-3-2alpha_N)+x^(-3-2beta)`

is decreasing and `x<N-x` on `I`,

`r(x)>=r(N-x)=s(x)`.                                  `(VC2)`

Therefore the same Volterra commutator `T_ss`, viewed from `L2(s)` to
`L2(s)`, satisfies

`||T_ss||<=||T_rs||=||B||/(2pi)`.                     `(VC3)`

## 2. Skew symmetrization recovers the whole variance

Let `V_s f(x)=int_(0,x)f(y)s(y)dy`. Then

`T_ss=M_gV_s-V_sM_g`.

Its skew symmetrization has no triangular mask:

`T_ss-T_ss^*=g tensor 1-1 tensor g`.                  `(VC4)`

Indeed, both sides have kernel `g(x)-g(y)` off the diagonal. The right side
has rank at most two. If

`m_j=int_I s(x)g(x)^j dx`, `j=0,1,2`,

then its two nonzero singular values both equal

`sqrt(m_0m_2-m_1^2)`.                                 `(VC5)`

Reflection gives `g(N-x)=-g(x)` and carries the upper density `rho_N` to
`s`. Hence the determinant in `(VC5)` is exactly the upper-half determinant

`D=M_0M_2-M_1^2`.

Combining `(VC3)--(VC5)` proves

`pi sqrt(D)<=||B||`.                                  `(VC6)`

Thus the variance channel `(MC-V)` is not independent: every large upper
variance forces a large cross-block commutator.

## 3. Exact two-channel frontier

Insert `(VC6)` into the exact formula

`||C||=2pi[|M_1|+sqrt(M_1^2+D)]`.

The projected Goldbach operator obeys

`max{||B||,4pi|M_1|}<=||H||`

`<=3||B||+4pi|M_1|`.                                 `(VC7)`

Consequently

`||H_N^G||=o(S(N))`

is equivalent to exactly two arithmetic statements:

`M_1(N/2)=o(S(N))`,                                   `(TW-G)`

`||B_N||=o(S(N))`.                                    `(VC-G)`

The first is the fixed positive weighted binary-Goldbach asymptotic already
identified in `terminal-trace-fixed-weight-interface.md`. The second is the
two-weight Volterra commutator, or equivalently the bilinear signed
Carleson embedding `(MC6)`.

These channels are irreducible at the deterministic level. Adding a constant
on the lower half and the opposite constant on the upper half preserves
reflection oddness, leaves `B=[M_g,V_s]` unchanged and changes `M_1`; hence
no commutator estimate alone can recover `(TW-G)`. Conversely, a scalar trace
gives no control of oscillation and cannot imply `(VC-G)`.

## 4. Consequences for candidate methods

The following parts of the earlier frontier are now redundant:

- the cubic trace `(AT3)`;
- the independent upper variance condition `(MC-V)`;
- the full Hilbert--Schmidt exterior law `(VE-SCALAR)`;
- the operator exterior law `(VE-OP)` as a primitive assumption.

They remain valid sufficient formulations, but `(TW-G)+(VC-G)` is strictly
more explicit. The only plausible contribution of two-weight Hardy theory,
commutator theory, paraproducts, operator spaces or OpenAI Euclidean tensor
routing is now to prove `(VC-G)`. None of those deterministic theories proves
the fixed-target arithmetic cancellation in the signed measure by itself.

## 5. Verification

`verify_volterra_commutator_two_channel.py` checks:

- weighted orthonormal-coordinate forms of `T_ss` and `T_rs`;
- the exact skew identity `(VC4)` and rank-two variance identity `(VC5)`;
- density domination and `(VC6)` on random rational weighted paths;
- the final two-sided estimate `(VC7)`, including constant, rank-one,
  oscillatory and concentrated paths.
