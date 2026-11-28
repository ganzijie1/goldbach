# Short Kloosterman `ell^2 -> ell^6` Restriction Route

## 1. The existing hypercontractive target in the new normal form

The coefficient-uniform principal-angle estimate `(DPA3)` tests arbitrary
entangled three-tensors.  The six-linear Goldbach block only tests separated
coefficient vectors.  This permits a strictly weaker route.

The package already called this target `(KSR6)` or `(WSK6)` in the
weighted-Stepanov and hypercontractive tropical-spectrum modules.  We write
`(K26)` here only to emphasize its operator type.

Let `G=F_q^*`, let

`U_q(t,h)=K_q(th)/q`,

and let `P_I:ell^2(I)->ell^2(G)` extend a short interval by zero.  Define the
short Kloosterman restriction hypothesis

`(K26)  ||U_qP_I||_(ell^2 -> ell^6)`
`                    <<_epsilon q^(-1/3+epsilon)`,
`        |I|<=q^(1/5+o(1))`,                         `(K26)`

uniformly over multiplicative dilations of `I`.

Thus `(K26)=(KSR6)=(WSK6)` as mathematical statements.  This note supplies
their missing interface to the Gauss diagonal-spreading normal form and to
the local-to-slow-S implication graph; it does not propose a fourth
independent hypothesis.

This exponent is the random/isotropic scale and is best possible up to
`q^epsilon`.

## 2. Direct implication to the six-linear target

For six vectors `a_1,...,a_6` supported on the permitted intervals, put
`y_i=U_qP_Ia_i`.  Holder gives, for every additive twist `lambda`,

`|sum_(t in G)e_q(lambda t)prod_(i=1)^6 y_i(t)|`
` <=prod_(i=1)^6 ||y_i||_6`
` <<q^(-2+6epsilon)prod_i||a_i||_2`.                 `(K26-1)`

After renaming `6epsilon`, this is precisely the separated common-parameter
estimate `(TIF6)` on `t!=0`.  If the chosen convention includes `t=0`, then
`K_q(0)=-1` and Cauchy gives the additional bound

`prod_i |U_qP_Ia_i(0)|<=q^(-6)H^3prod_i||a_i||_2`
`                         =q^(-27/5+o(1))prod_i||a_i||_2`, `(K26-1b)`

which is far below `q^(-2)`.  Therefore

`(K26)=>(TIF6)`,                                      `(K26-2)`

without proving `(DPA3)`, `(TSF6)`, or any operator bound on entangled
three-tensors.  If `(K26)` is established only for the coefficient classes
produced by the Mobius/Heath--Brown decomposition, the same argument proves
the corresponding coefficient-sensitive version of `(TIF6)`.

This is the correct logical weakening for the old spectral problem: the
actual arithmetic coefficients do not require a worst-case principal angle.
The separate global gates in the local-to-slow-S interface are still needed.

## 3. Exact cubic and design formulations

For `a in ell^2(I)`, the cubic row map satisfies

`V_3(U_q)(P_Ia)^(tensor 3)(t)=(U_qP_Ia(t))^3`.       `(K26-3)`

Consequently

`||U_qP_Ia||_6^6`
` =||(Delta U_q^(tensor 3))(P_Ia)^(tensor 3)||_2^2`
` =<(P_Ia)^(tensor 3),Q_q(P_Ia)^(tensor 3)>`,        `(K26-4)`

where `Q_q=V_3(U_q)^*V_3(U_q)`.  Thus `(K26)` asks only for the
Veronese/injective norm of the Gauss diagonal-spreading operator.  `(DPA3)`
instead controls its Hilbert operator norm on the entire distinct chaos.

Equivalently, the Kloosterman rows restricted to `I` must form an approximate
complex projective three-design when tested on rank-one vectors:

`sum_t |<U_q(t,I),a>|^6<<q^(-2+epsilon)||a||_2^6`.   `(K26-5)`

No assertion about arbitrary cubic coefficient arrays is present in
`(K26-5)`.

## 4. Sharpness and the exact missing exponent

The full nonzero Kloosterman matrix obeys

`U_q^*U_q=I-cJ`, `c=(q+1)/q^2`.                      `(K26-6)`

For a unit vector supported on `H=|I|` coordinates,

`||U_qP_Ia||_2^2=1-c|sum_h a_h|^2>=1-cH`.           `(K26-7)`

Since `||z||_6>=N^(-1/3)||z||_2` on `N=q-1` points,

`||U_qP_I||_(2->6)>=N^(-1/3)(1-cH)^(1/2)`.          `(K26-8)`

Hence the exponent `-1/3` in `(K26)` cannot be improved uniformly.

The Weil/coherence bound gives only

`||U_qP_Ia||_6^6<=16 H^2q^(-2)||a||_2^6`,           `(K26-9)`

losing `H^2`.  Expanding the sixth moment and using the fixed-tuple Deligne
bound gives a much closer estimate: the invariant pairing contribution is
`O(q^(-2)||a||_2^6)`, while absolute summation of the connected part is

`O(H^3q^(-5/2)||a||_2^6)`.                           `(K26-10)`

At `H=q^(1/5)`, `(K26-10)` is `q^(-19/10)`, missing the target `q^-2` by
exactly `q^(1/10)`.  Thus the same numerical gap reappears, but now in a
six-label rank-one form rather than the eighteen-label third radial moment.
The required new input can be stated as the coefficient-weighted connected
correlation estimate

`C_q(h_1,...,h_6)=sum_(t in G)prod_(i<=3)U_q(t,h_i)`
`          prod_(i>3)conjugate(U_q(t,h_i))`
`          -[all invariant pairing contractions]`.

`(CRS6)  |sum_(h_1,...,h_6 in I) prod_(i<=3)a_i(h_i)`
`                    prod_(i>3)conjugate(a_i(h_i))`
`                    C_q(h_1,...,h_6)|`
`          <<q^(-2+epsilon)prod_i||a_i||_2`,         `(CRS6)`

after the invariant contractions are removed.  `(CRS6)` implies `(K26)`
and is the six-linear/injective formulation of the previously named pointed
connected target `(CSCF3-mu)`; for actual Mobius weights one may restrict
the six coefficient classes.

## 5. Why standard reciprocal energy does not yet prove it

Fourier--inversion factorization writes `U_q` as a Fourier transform, a
reciprocal permutation, and a second Fourier transform.  The interval
projector is therefore a dense Dirichlet kernel by the time inversion is
applied.  Bourgain--Garaev reciprocal-energy theorems control reciprocal
variables that themselves range over an interval.  They do not directly
bound the dense weighted energy in `(K26-5)`.

Likewise, Hausdorff--Young removes the Gauss phases and returns the flat
bound, while interpolation between `ell^2` and the Weil `ell^infinity`
bound yields only `H^(1/3)q^(-1/3)`.  A proof needs a weighted reciprocal-
energy transference theorem, a Gauss-phase hypercontractive estimate, or a
coefficient-sensitive trace-function estimate for `(CRS6)`.

The currently available bilinear Kloosterman theorems become nontrivial in
longer grouped ranges but do not, as stated, control this six-label
rank-one form at `H=q^(1/5)`.

The earlier `stepanov-mobius-fourier-weight-extension.md` and
`kloosterman-hypercontractive-tropical-spectrum.md` already audit the
Stepanov, mixed-norm tensorization and connected Schur-cube aspects.  The
new content here is the exact chain from their `(KSR6)` through `(TIF6)` and
the physical Gauss collision identity, not a new proof of `(KSR6)`.

## 6. Logical position

The useful hierarchy is

`(DPA3) => positive cubic-frame bound => (K26) => (TIF6)`, `(K26-11)`

and none of the reverse arrows has been proved.  `(RSB3)` belongs to the
different fixed-Schatten-moment route; neither `(K26)` nor `(RSB3)` is known
to imply the other.  Both are sufficient local routes only after their
respective interfaces are completed.

## 7. Verification boundary

`verify_kloosterman_l2_l6_route.py` checks `(K26-1)`, `(K26-3)--(K26-9)`,
the exact Mellin/Kloosterman matrices, and sampled nonlinear `2->6`
diagnostics.  It verifies that the normalized optimum is numerically of
constant size for the tested fields.  It does not prove `(K26)`, `(CRS6)`,
`(TIF6)` uniformly, any global assembly gate, or slow Hypothesis S.
