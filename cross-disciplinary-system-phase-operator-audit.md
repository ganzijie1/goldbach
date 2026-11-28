# System Theory, Bispectrum, and Operator-Space Audit

## 1. Common scalar target

Let

`F_N(z)=sum_(n>=0) f_N(n) z^n`

be a stable scalar generating function.  Its cascade coefficient is

`C_N(f)=[z^N]F_N(z)^2=sum_(a=0)^N f_N(a)f_N(N-a)`.       `(1.1)`

After the exact local model is subtracted, (1.1) is the scalar shadow of the
fixed-total Goldbach channel `(PSC)`.  Thus a cross-disciplinary method is
relevant only if it controls one prescribed coefficient of a square, with
its complex phase retained.  Small rank, average target control, or
translation-invariant phase data are not enough by themselves.

## 2. AAK and balanced realization: a conditional route

Suppose `R_N` is a rational stable approximant and

`||F_N-R_N||_(H infinity)<=epsilon_N`, `||F_N||_(H infinity)<=M_N`.

Cauchy's coefficient estimate applied to

`F_N^2-R_N^2=(F_N-R_N)(F_N+R_N)`

gives the exact deterministic bound

`|C_N(f)-[z^N]R_N^2|
 <=epsilon_N(2M_N+epsilon_N)`.                         `(2.1)`

If, more specifically,

`R_N(z)=sum_(j=1)^r b_(j,N)/(1-lambda_(j,N)z)`,

`B_N=sum_j|b_(j,N)|`, and `max_j|lambda_(j,N)|<=rho_N<1`, then

`|[z^N]R_N^2|<=(N+1)B_N^2 rho_N^N`.                  `(2.2)`

Consequently

`epsilon_N(2M_N+epsilon_N)+(N+1)B_N^2rho_N^N=o(A_N)` `(SRAC)`

is a sufficient system-realization certificate for
`C_N(f)=o(A_N)`.  This is a usable new interface: AAK can identify best
finite-rank Hankel approximation errors, while balanced realization can
construct and truncate the corresponding state model.  But neither theorem
supplies the stability margin, residue bound, or arithmetic size in
`(SRAC)`.

The distinction is forced by the following exact rank-two family.  Put

`r_N=1-1/N`, `s_N=1-2/N`,

`c_N=(sum_(n=0)^N r_N^n)/(sum_(n=0)^N s_N^n)`,

`f_N(n)=r_N^n-c_N s_N^n`.                              `(2.3)`

Both poles are stable and every Hankel matrix `(f_N(i+j))_(i,j>=0)` has
rank at most two.  All Hankel singular values after the second therefore
vanish, and `sum_(n=0)^N f_N(n)=0` exactly.  Nevertheless,

`C_N(f)=(N+1)r_N^N+c_N^2(N+1)s_N^N
         -2c_N sum_(a=0)^N r_N^a s_N^(N-a)`,           `(2.4)`

and

`C_N(f)/N -> e^(-1)+c_infinity^2e^(-2)
              -2c_infinity(e^(-1)-e^(-2))
            =-0.0228...`,

where `c_infinity=2(1-e^(-1))/(1-e^(-2))`.  Thus exact rank two, exact
centering, and zero AAK tail error coexist with a main-sized fixed-target
coefficient.  The missing datum is the uniform pole gap: here
`1-r_N=1/N`.

This also explains the control-theory limitation.  Balanced truncation
controls input-output approximation through neglected Hankel singular
values, but a low-order system can itself have a large delayed cascade
output.  Model reduction reduces complexity; it is not a cancellation
theorem.

## 3. Bispectrum and phase synchronization

On `G=Z/qZ`, use

`hat f(k)=sum_x f(x)e(-kx/q)`

and define the bispectrum

`B_f(k,l)=hat f(k)hat f(l) conjugate(hat f(k+l))`.      `(3.1)`

Generic bispectral phase recovery determines a signal only up to
translation.  That standard ambiguity is fatal for a prescribed Goldbach
target.  If

`(T_a f)(x)=f(x-a)`,

then

`B_(T_a f)=B_f`, but

`R_(T_a f)(N)=R_f(N-2a)`,                              `(3.2)`

where `R_f(N)=sum_x f(x)f(N-x)`.  Therefore the complete bispectrum does not
determine `R_f(N)` at a named target unless an external origin/linear-phase
anchor is supplied.

For the arithmetic sequence the integer origin is known, so (3.2) is not a
logical impossibility theorem for primes.  It shows exactly what the method
must add.  Once the gauge is anchored, estimating the bispectrum requires a
third-order prime correlation; reconstruction then recovers the already
hard square phase `hat f(k)^2`.  It does not make that phase cancel.  A
target-anchored bispectral estimate would be a reformulation or strengthening
of `(PSC)`, not a consequence of ordinary phase synchronization.

## 4. Completely bounded anti-diagonal extraction

Let `J_d` be the reversal permutation matrix and let `Delta_d` be the
conditional expectation onto diagonal matrices.  The Schur multiplier
selecting the fixed-total anti-diagonal is

`S_d(A)=Delta_d(AJ_d)J_d`.                             `(4.1)`

Right multiplication by `J_d` is a complete isometry and `Delta_d` is
unital completely positive.  Hence

`||S_d||_(cb)=1`.                                      `(4.2)`

The constant is sharp on every matrix unit supported on the anti-diagonal.
Moreover the anti-diagonal sum is

`Phi_d(A)=Tr(AJ_d)`,

and, as a functional on operator norm,

`||Phi_d||=||J_d||_(S_1)=d`.                           `(4.3)`

Indeed `A=J_d` attains equality.  Thus operator-space amplification preserves
fixed-total extraction without dimension loss, but it supplies no density
or cancellation gain.  This is the completely bounded version of the
root-of-unity projection barrier.  It also separates two uses of
"completely bounded" in the package: `(PCB-RE)` is valuable only because it
postulates a new arithmetic reflected-energy saving before (4.1), not
because anti-diagonal selection is small.

## 5. Outcome for the Li--Liu problem

The audit produces one conditional route and two exact boundaries.

1. **AAK/control route.** Prove `(SRAC)` for the jointly centered prime
   transfer function, or an operator-valued analogue uniform over the Hardy
   state.  Existing AAK and balanced-truncation theorems provide the
   approximation machinery, not the required uniform pole gap or error.
2. **Bispectral route.** Supply a target origin anchor and a uniform
   third-order arithmetic phase estimate.  Translation-invariant bispectral
   data alone cannot determine the named target.
3. **Operator-space route.** A matrix-valued arithmetic estimate can pass
   through the target selector with cb norm one.  No saving can originate
   from the selector itself.

None proves `(PSC)`, `(FFM)`, `(PCB-RE)`, or slow S.  The first route is a
genuine sufficient condition, but it is substantially stronger than merely
having rapidly decaying Hankel singular values.  The other two results rule
out phase-orbit recovery and target sparsity as stand-alone substitutes for
the missing every-target binary-prime cancellation.

## 6. Primary references and verification

- Adamyan--Arov--Krein theorem and finite-rank Hankel approximation:
  https://www.mathnet.ru/links/9aa1933411d304fb2517f97284987b36/rm3464_eng.pdf
- Glover--Curtain--Partington, balanced realization and approximation with
  error bounds: https://doi.org/10.1137/0326049
- Guiver--Opmeer, balanced truncation for nuclear Hankel operators:
  https://doi.org/10.1137/110846981
- Bartelt--Lohmann--Wirnitzer, phase and amplitude recovery from bispectra:
  https://doi.org/10.1364/AO.23.003121
- Bendory et al., generic orbit recovery from the third moment/bispectrum:
  https://arxiv.org/abs/2306.00155

`verify_system_phase_operator_routes.py` checks in exact rational arithmetic
the centered rank-two family, its vanishing `3x3` Hankel minors, and its
main-sized target coefficient.  It also checks the bispectral translation
gauge and the amplified anti-diagonal projection identity and contraction.
