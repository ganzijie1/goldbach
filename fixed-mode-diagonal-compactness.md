# Fixed-Scale, Fixed-Mode Double Compactness

## 1. The missing scale factor

The annular criterion is

`Gamma_N^2=sup_(k active)2^k Var_(M_k)G_N`.           `(FM1)`

Therefore a proof using only the unscaled tail
`sum_(m>L)|Z_(N,k)(m)|^2/m^2<<1/L` is incomplete: it
does not by itself control the factor `2^k`. The local Selberg bound in
`(GS8)--(GS9)` supplies the missing information,

`V_(N,k):=||zeta_(N,k)||_TV<<2^(-3k/2)`.              `(FM2)`

In particular,

`2^k Var_(M_k)G_N<=2^k V_(N,k)^2<<2^(-2k)`.          `(FM3)`

Thus all sufficiently deep endpoint scales are uniformly negligible before
any oscillatory cancellation is used.

## 2. Two equivalent scalar targets

For each integer `m>=1`, define

`A_N(m)=sup_(k active)|Z_(N,k)(m)|`.                  `(FM4)`

Consider

`A_N(m)->0 for every fixed m`.                         `(FM-G)`

Also define the pointwise fixed-scale, fixed-mode law

`Z_(N,k)(m)->0 for every fixed pair (k,m)`.            `(FSM-G)`

Plainly `(FM-G)=>(FSM-G)`. Conversely, fix `epsilon>0` and choose `K`
so that `C2^(-3K/2)<epsilon` in `(FM2)`. The modes on `k>K` are then at
most `epsilon`, while the maximum over the finitely many `k<=K` tends to
zero by `(FSM-G)`. Hence

`(FM-G) <=> (FSM-G)`.                                `(FM5)`

## 3. Annular variance implies every fixed pair

Every term in `(GS6)` is nonnegative, so

`2^(k/2)|Z_(N,k)(m)|
 <=pi m/sqrt(2) Gamma_N`.                            `(FM6)`

For every fixed `k,m`, `(AC-G)` therefore implies `(FSM-G)`.

## 4. Fixed pairs imply the complete scaled energy

Assume `(FSM-G)`. Choose `K` so large that the right side of `(FM3)` is
less than `epsilon` for every `k>K`. It remains to treat only the finite
set `0<=k<=K`.

For a fixed `L`, `(FSM-G)` gives

`max_(k<=K,m<=L)|Z_(N,k)(m)|->0`.                    `(FM7)`

For the remaining modes, `(FM2)` and the Green--sine expansion give

`sup_(k<=K)2^k sum_(m>L)|Z_(N,k)(m)|^2/m^2
 <=C_K/L`.                                           `(FM8)`

First let `N->infinity`, then `L->infinity`, and finally use `(FM3)` on
`k>K`. This proves

`(FSM-G) => (AC-G)`.                                 `(FM9)`

Together with Section 3 and `(FM5)`,

`(FSM-G) <=> (FM-G) <=> (AC-G)`.                     `(FM10)`

This is a double compactness argument. If desired, diagonalization produces
windows `K_N,L_N->infinity` after the pointwise limits are known; no theorem
with a prescribed growth rate is needed.

## 5. Final linear arithmetic frontier

The reverse norm theorem in
`campanato-commutator-norm-equivalence.md`, together with the two-anchor
closure, gives

`projected slow S <=> (FSM-G)`.                       `(FM11)`

Thus the final input is: for every fixed annulus index `k` and every fixed
sine index `m`, prove one local zero-boundary weighted Goldbach asymptotic.
The uniform active-scale statement is recovered from local variation decay,
rather than imposed on the arithmetic theorem.

No four-prime theorem, growing-frequency estimate, exterior energy, odd
trace or moving analytic weight remains in the sufficient input. The
fixed-pair formulation is suitable for the circle method and explicit
formula: each weight is one fixed compactly supported profile on a fixed
macroscopic interval. There is no moving support scale in the arithmetic
input.

This is still not a consequence of Dirichlet GRH. Even the pair `k=0,m=1`
is a positive fixed-even-target two-von-Mangoldt test after restoring its
model and already has Goldbach strength.

## 6. Verification

`verify_fixed_mode_diagonal_compactness.py` checks:

- the coefficient bound `(FM6)` on signed atomic measures;
- the scale-sensitive variation and energy tails `(FM2)--(FM3)`;
- finite-scale, finite-mode assembly and double diagonal windows;
- adversarial arrays showing why local variation decay is necessary before
  unscaled fixed-mode convergence can control the `2^k` energy.
