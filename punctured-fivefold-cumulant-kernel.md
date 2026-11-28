# Punctured Fivefold Cumulant Kernel

## 1. Exact row-Gram reformulation

Let `A(t,z)=U_q(t,z)=K_q(tz)/q` for `t in F_q^*`, `z in I`, and put

`w_z(t,s)=A(t,z)conjugate(A(s,z))`,
`p_m(t,s)=sum_(z in I)w_z(t,s)^m`.                    `(PCK1)`

The classical prime-field Kloosterman values used here are real; conjugates
are retained in the formulas to display the Gram structure.

For a fixed pair `(t,s)`, the punctured five-axis kernel is

`D_5(t,s)=sum_(z_1,...,z_5 pairwise distinct)prod_j w_(z_j)(t,s).` `(PCK2)`

If `B_I(h,z)=Gamma_h(z)` is restricted to pairwise-distinct five-tuples,
then direct expansion gives

`B_I B_I^*=A^*D_5A`.                                 `(PCK3)`

Consequently `(PRF5)` is equivalent, after squaring, to

`||A^*D_5A||op << H^5q^(-5+epsilon)`.                `(PCE5)`

This is the exact positive row-correlation theorem still needed.

## 2. Partition Mobius/Newton identity

The ordered distinct sum `(PCK2)` is `5!` times the fifth elementary
symmetric polynomial in the `w_z`.  Newton's identities give

`D_5 = p_1^5-10p_1^3p_2+15p_1p_2^2+20p_1^2p_3`
`      -20p_2p_3-30p_1p_4+24p_5`.                   `(PCK4)`

Equivalently, `(PCK4)` is Mobius inversion on the set-partition lattice,
with coefficient

`mu(pi)=prod_(C in pi)(-1)^(|C|-1)(|C|-1)!`.         `(PCK5)`

The kernel is positive semidefinite despite the alternating expansion.  If

`Phi_5(v_t)=(prod_(z in S)A(t,z))_(S subset I, |S|=5)`,

then

`D_5(t,s)=5! <Phi_5(v_t),Phi_5(v_s)>`.               `(PCK6)`

Thus the puncture is the square-free degree-five Veronese feature map.  It
is not a small error added to the unpunctured fifth Hadamard power.

## 3. Why termwise trace-function bounds cannot prove the target

Applying absolute values separately to the seven terms in `(PCK4)` destroys
the collision cancellation.  For the initial label set of length `H=5`,
the following table reports

`q^5 H^(-5)||A^*D A||op`

for the full polynomial and the sum of the seven individual operator norms:

| `q` | full `D_5` | sum of channel norms | full / channel sum |
|---:|---:|---:|---:|
| 101 | 0.331168 | 398.714745 | `8.31e-4` |
| 251 | 0.065993 | 739.709815 | `8.92e-5` |
| 1009 | 1.098861 | 2794.178937 | `3.93e-4` |

For `q=1009`, the seven normalized norms, in the order displayed in
`(PCK4)`, are

`174.046, 658.778, 471.610, 542.455, 293.008, 444.976, 209.307`.

Each channel is far above target while their exact combination is at target
scale.  These finite calculations are not an asymptotic proof of `(PCE5)`,
but they rigorously invalidate a proof strategy that estimates the seven
channels independently and then uses the triangle inequality.

## 4. Revised analytic target

A usable theorem must preserve at least one of the equivalent structures:

1. the ordered pairwise-distinct sum `(PCK2)`;
2. the full partition-Mobius combination `(PCK4)`;
3. the positive square-free Veronese Gram kernel `(PCK6)`.

This points to a connected/cumulant large sieve rather than a list of scalar
incomplete trace-sum bounds.  Average row correlation or a Schatten estimate
may still suffice, but it must be applied after the collision Mobius
combination, not before it.

`verify_punctured_fivefold_cumulant_kernel.py` checks `(PCK2)--(PCK6)`, the
Gram identity and the channel-cancellation diagnostics.  `(PCE5)=(PRF5)`,
`(OCF6)`, K26 and slow Hypothesis S remain unproved.
