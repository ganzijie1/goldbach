# Fixed-Progression Error-Energy Interface

## 1. The exact projector

Let `H` be a complex Hilbert space, let `c_n in H` have finite support, and
write

`C(alpha)=sum_n c_n e(n alpha)`, `e(x)=exp(2pi i x)`.    `(1.1)`

For an integer modulus `N>=2`, define the roots-of-unity projector

`P_N C(alpha)=1/N sum_(a=0)^(N-1) C(alpha+a/N)`.        `(1.2)`

Character orthogonality gives the coefficient identity

`P_N C(alpha)=sum_(N|n)c_n e(n alpha)`.                 `(FP1)`

Consequently Hilbert-valued Parseval gives

`||P_N C||_(L2(T;H))^2=sum_(N|n)||c_n||_H^2`.          `(FP2)`

This is the exact positive quantity in the scalar shadow of `(OPT-L2)`. The
map `P_N` is an orthogonal projection and has norm one. Target sparsity by
itself therefore creates no `1/N` saving.

## 2. Shifted-correlation form

Put

`Gamma_C(h)=int_T <C(alpha+h),C(alpha)>_H d alpha`.      `(2.1)`

With the inner product linear in its first argument,

`Gamma_C(h)=sum_n ||c_n||_H^2 e(nh)`.                   `(2.2)`

Averaging over the rational shifts gives

`sum_(N|n)||c_n||_H^2
 =1/N sum_(a=0)^(N-1)Gamma_C(a/N)`.                     `(FP3)`

The `a=0` term is `||C||_2^2/N`. Thus a global diagonal-scale theorem

`||C||_2^2<<X^2L^A`, `L=log(2X)`,                      `(2.3)`

already supplies the correct part of `(OPT-L2)` coming from `a=0`. The
remaining theorem is the coherent off-zero estimate

`|sum_(a=1)^(N-1)Gamma_C(a/N)|<<X^2L^A`.               `(FP-PC)`

Equations `(FP2)--(FP3)` show why an ordinary positive fourth moment is not
enough: it gives only `Gamma_C(0)`. Fixed-progression allocation requires a
signed rational-shift correlation before absolute values are taken.

## 3. Residue-energy allocation

For `r mod N` define

`E_r(C)=sum_(n equiv r mod N)||c_n||_H^2`.              `(3.1)`

Then

`sum_r E_r(C)=||C||_2^2`, `E_0(C)=||P_NC||_2^2`.       `(FP4)`

The natural fixed-modulus statement is therefore not a large-sieve
contraction but an energy allocation law:

`E_0(C)<<1/N sum_r E_r(C) *L^A`.                       `(FEA)`

For the model-centered Goldbach coefficient at scale `X`, `(FEA)` is exactly
the strongest `delta_N=0` form of `(SRE)` and gives

`sum_q ||E_X(qN)||_H^2<<X^2L^A/N`.                    `(OPT-L2-H)`

Concentration on the class `0 mod N` makes `(FEA)` false for a general
sequence, even when the total energy has the conjectural size. Any proof must
use the arithmetic structure of the von Mangoldt convolution.

## 4. Four-prime expansion

Let

`A(alpha)=sum_m a_m e(m alpha)`,

and let `M(alpha)=sum_t m_t e(t alpha)` be the exact coefficient model. Put

`C(alpha)=A(alpha)^2-M(alpha)`,

`c_t=sum_(u+v=t)a_u a_v-m_t`.                           `(4.1)`

Then `(FP2)` becomes

`||P_NC||_2^2
 =sum_(N|t)|sum_(u+v=t)a_u a_v-m_t|^2`.                `(FP5)`

Before centering, the same quantity is exactly

`sum_(u+v=u'+v', N|(u+v))
 a_u a_v conjugate(a_(u')a_(v'))`.                     `(FP6)`

Equivalently,

`1/N sum_(a mod N) int_T
 A(alpha+a/N)^2 conjugate(A(alpha)^2)d alpha`.          `(FP7)`

Thus `(OPT-L2)` is a fixed-modulus four-von-Mangoldt equal-total theorem.
The centering in `(FP5)` adds the two exact cross terms with `M` and the
square of `M`; replacing it by a minor-arc coefficient or by a different
major term is not legitimate.

## 5. Endpoint-cutoff lift

The periodized transport bridge needs more than the terminal coefficient.
For each target `t`, let

`c_t(y)=sum_(u+v=t,u<=y)a_u a_v-m_t(y)`                `(5.1)`

be the exact split-prefix residual, viewed in the Hilbert space of retained
split cells. Apply `(FP1)--(FP7)` with `c_t` Hilbert-valued. This gives the
precise vector theorem `(OPT-L2-H)` required by the Cauchy high-frequency
argument.

The scalar full convolution is only one linear functional of `c_t(.)`.
Even the exact identity `c_t(infinity)=0` permits a nonzero vector such as
`(1,-1)` across two split cells. Therefore a scalar fixed-progression theorem
does not imply the endpoint-cutoff theorem without a maximal or variational
bilinear estimate.

The same warning applies to the two sheets. Toeplitz and reflected Hankel
cells must remain in one Hilbert vector until the joint `D_N+K_N` model has
been subtracted.

## 6. First moments do not imply energy

Suppose a block has `R` selected targets and

`c_(qN)=(-1)^q B`, `1<=q<=R`.                           `(6.1)`

Every consecutive cumulative first moment is bounded by `|B|`, while

`sum_(q<=R)|c_(qN)|^2=R|B|^2`.                         `(6.2)`

Hence a theorem for a signed average over multiples of `N` can help only the
matching scalar zero mode. It cannot prove `(OPT-L2)`, `(FEA)`, or the
split-vector lift.

## 7. Exact remaining theorem

The phase-blind high-frequency part of the Cauchy hybrid is reduced to the
following arithmetic statement.

For every factor-two finite-window block, with the actual endpoint weight,
coprimality corrections, Toeplitz--Hankel sheet vector, and exact
`D_N+K_N` coefficient model,

`E_0(C_X)=sum_q||E_X(qN)||_H^2<<X^2(log X)^A/N`        `(OPT-L2*)`

uniformly for `N<=X<=N^(A_0 log log N)`. By `(FP3)`, it is enough to prove
the global diagonal bound plus `(FP-PC)` in the same vector-valued model.

This formulation separates the new input cleanly:

1. `a=0`: an optimal global fourth moment after exact model matching;
2. `a!=0`: coherent fixed-modulus shifted fourth correlations;
3. split lift: a maximal/variational vector version;
4. low Cauchy modes and block masses: still handled by `(HLSA)`.

The OpenAI/Strassen construction can route `(OPT-L2*)` after it is proved,
but its scalar-invariant spectral points do not imply `(FEA)`.

## 8. Verification

`verify_fixed_progression_error_energy.py` checks `(FP1)--(FP7)` for random
complex scalar and Hilbert-valued coefficient systems, checks the raw
four-prime expansion by direct enumeration, and verifies the first-moment
counterexample.
