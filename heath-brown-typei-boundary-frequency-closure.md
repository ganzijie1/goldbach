# Boundary-Frequency Closure for the Heath--Brown Type-I Bridge

## 1. Exact classification

Keep the notation of `heath-brown-typei-kloosterman-bridge.md` and put

`S(h)=q-1` if `h=0`, and `S(h)=-1` otherwise.             `(HBF1)`

For fixed `d`, let `Q_d(h_m,h_n,h_a,h_b,h_l)` be the five-variable complete
sum in `(HTI5)`.  The numerator variables are symmetric.  Choose `m,n` as
the first two elimination variables.  Exact orthogonality gives the
following exhaustive formulas.

If `h_m=0`, then

`Q_d=-S(h_n)S(h_a)S(h_b)S(h_l)`.                       `(HBF2)`

If `h_m!=0` and `h_l=0`, then

`Q_d=S(h_n)S(h_a)S(h_b)`.                              `(HBF3)`

If `h_m h_l!=0` and `h_n=0`, then

`Q_d=-S(h_a)S(h_b)`.                                   `(HBF4)`

Finally suppose `h_m h_n h_l!=0` and put

`H=h_m h_n/(c d h_l)`.                                 `(HBF5)`

Then

`Q_d=q^2 sum_(xy=H)e_q(h_a x+h_b y)`

`    -(q+1)S(h_a)S(h_b)`.                              `(HBF6)`

The dense case `h_a h_b!=0` is the Kloosterman term handled by the Type-I
bridge.  On its three boundary cases, `(HBF6)` becomes

`Q_d=-1` if exactly one of `h_a,h_b` is zero,

`Q_d=q-1` if both are zero.                             `(HBF7)`

Therefore **every one of the 31 non-dense support patterns is independent
of `d` and of the actual nonzero frequency values**.  The only `d`-varying
stratum is the fully dense one already covered by `(HTI14)`.

## 2. Why all boundary frequency sums factor

Let `f` be any coefficient vector supported on `F_q^*`, extended by zero at
the field element `0`, and use

`fhat(h)=sum_x f(x)e_q(-hx)`.                           `(HBF8)`

Additive inversion at `x=0` gives the exact identity

`sum_(h!=0)fhat(h)=-fhat(0)`.                          `(HBF9)`

Since `(HBF2)--(HBF7)` depend only on which frequencies vanish, the sum over
each boundary support pattern factors into a signed constant times

`Mhat(0) Nhat(0) Ahat(0) Bhat(0) Lhat(0)`.             `(HBF10)`

There is no full-support Fourier norm and no hidden `ell^1` loss.

## 3. GRH bound and Ratios scale

At the critical numerator lengths `M,N<=q^(1/2+o(1))`,

`|Mhat(0)Nhat(0)|<=q^(1/2+o(1))`.                      `(HBF11)`

The uniform GRH Mobius estimate `(HTI11)` gives

`|Ahat(0)Bhat(0)Lhat(0)|`

` <=(A B L)^(-eta)q^epsilon`.                          `(HBF12)`

The remaining unweighted divisor block satisfies

`sum_(d asymp D)d^(-1/2-eta)<<D^(1/2-eta)`.            `(HBF13)`

Among `(HBF2)--(HBF7)`, the largest complete-sum coefficient is
`(q-1)^4`, attained when all five frequencies vanish.  Including the five
Fourier inversion factors, the sum of all 31 boundary patterns is therefore

`<<q^(-5)q^4 q^(1/2+epsilon)`

`  *(A B L)^(-eta)D^(1/2-eta)`

`=q^(-1/2+epsilon)(A B L)^(-eta)D^(1/2-eta)`.          `(HBF14)`

Gauss reconstruction adds `q^(1/2+o(1))`.  Thus the corresponding character-
family boundary exponent, after the two Mellin displacements, is

`E_boundary=gamma/2+eta(2-rho-lambda)+epsilon`.        `(HBF15)`

This is below `1` throughout the critical window `D<=q^(1+o(1))` for small
fixed `eta`.  It is not automatically below `1` for arbitrarily long `D`;
there the frequency-independent term must be matched with the exact
diagonal/swapped main-term subtraction rather than estimated as an error.

The estimate remains a unit-stratum statement.  Integers divisible by the
prime conductor and conductor-descended components must still be matched
with the primitive projector separately.

## 4. Updated prime-conductor frontier

Combining this lemma with the dense bridge controls every additive boundary
in the prime unit stratum for

`10q^(1/ell)<=D<=q^(1/2+1/(2ell))`                    `(HBF16)`

but the dense Type-I exponent is still too large after Gauss reconstruction.
The unresolved prime problem is therefore the dense critical saving as well
as long boundary/main-term identification.  Composite conductor descent
remains separate.

## 5. Verification

`verify_heath_brown_typei_boundary_frequencies.py` exhaustively checks all
32 support patterns and all frequency tuples at small primes, verifies
`(HBF2)--(HBF7)`, verifies independence from `d` on the 31 boundary
patterns, and checks the factorization identity `(HBF9)--(HBF10)` with
deterministic coefficient vectors.
