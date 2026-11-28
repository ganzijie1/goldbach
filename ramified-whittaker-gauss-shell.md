# Ramified Whittaker Gauss Shell

## 1. One-shell localization

Let `F` be non-Archimedean with residue cardinality `q`.  Normalize `psi`
to be trivial on `O` and nontrivial on `varpi^(-1)O`, and normalize
`d^x u` by `vol(O^x)=1`.  Let `chi` have conductor exponent one.  For a
spherical Whittaker function write

`W_n=W(diag(varpi^n,1))`,

with `W_n=0` outside its dominant chamber.  Consider

`J_chi(c)=int_(F^x) W(diag(b,1))bar(chi)(b)psi(cb)d^x b`. `(RWGS1)`

Decompose `b=varpi^n u`.  The unit integral is

`I_n(c)=int_(O^x)bar(chi)(u)psi(c varpi^n u)d^x u`.    `(RWGS2)`

Character orthogonality gives

`I_n(c)=0` unless `v(c)+n=-1`.                         `(RWGS3)`

Indeed, if `v(c)+n>=0`, the additive character is trivial while `chi` is
not.  If `v(c)+n<=-2`, summing first over lifts of a fixed nonzero residue
class gives zero.  On the unique Gauss shell, write

`c varpi^n=varpi^(-1)c_0`, `c_0 in O^x`.  Then

`I_n(c)=chi(c_0)tau(bar(chi))/(q-1)`,                  `(RWGS4)`

for the finite Gauss sum associated with the residue additive character.
Consequently `(RWGS1)` contains at most one spherical coefficient:

`J_chi(c)=bar(chi)(varpi)^n W_n`

`         chi(c_0)tau(bar(chi))/(q-1)`,                `(RWGS5)`

where `n=-v(c)-1` must lie in the chosen dominant chamber.

## 2. The representation-independent shell

If the concrete local unfolding forces `v(c)=-1` and the convention is
the chamber `n>=0`, then `(RWGS5)` uses only

`W_0=W(I_2)=1`.                                        `(RWGS6)`

The fixed unramified `GL_2` representation then contributes only a Gauss
phase and no Satake parameter.  This is exactly the mechanism required
for the regular BHKM primitive-character block, whose conductor-prime
local factor is independent of `lambda_f(p)`.

If the unfolding lands on `n>0`, however, `(RWGS5)` contains the
Casselman--Shalika coefficient `W_n` and can create an additional regular
operator.  Hence the shell index is structural and cannot be inferred
from absolute values or removed by whitening when it varies across the
regular orbit.

## 3. Remaining convention check

For the BFW translated test

`Psi(C)=phi_0(n(-t) C n(t))`, `t=varpi^(-1)`,

the raw matrix entries and the Whittaker phase depend on whether Yang's
quotient is represented as `G/N` or, after inversion, `N\G`, and on the
upper/lower Whittaker convention.  The next local calculation must derive
the phase coefficient `c` directly from Yang equations (6.3) and (7.4),
then prove that every regular BFW residue fiber has the same first-shell
index.  A guessed inversion of `x_4/x_2` is not sufficient.

No first-shell identification for Yang's integral, `(GJH_p)`,
`(MEU_p^diag)`, `(THCC)`, projected Li--Liu hypothesis, or Goldbach
theorem is claimed.

## 4. Verification

`verify_ramified_whittaker_gauss_shell.py` exhaustively checks the unit
orthogonality in `(RWGS3)--(RWGS4)` modulo `p^m` for every nonprincipal
residue character over the sampled prime fields.
