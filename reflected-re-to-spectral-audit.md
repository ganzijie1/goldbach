# Reflected Type-II Energy versus the Slow Spectral Hypothesis

## 1. The new reflected energy hypothesis

Wren Aquila's 2026 preprint defines, for a fixed even target `N`,

`S_Y(h)=sum_(a in A^N) eta(a/Y)
          sum_(N-mn=ah) alpha_m beta_n`                     `(1.1)`

and the normalized square

`Q_Y^sgn=(product_i V_i^N)^(-2) sum_(h!=0)|S_Y(h)|^2`.     `(1.2)`

Its Hypothesis `RE(B,theta)` has two parts. `RE1` compares (1.2), for
arbitrary bounded scalar coefficients, with a reflected major-arc model.
`RE2`, under `QRH(theta)`, bounds that model when one coefficient is the
specific rough Mobius phase

`alpha_m=mu(m)R_Z(m)1_((m,N)=1)1_I(m)m^(i nu)`.            `(1.3)`

Together they give, for every fixed `A>0`,

`Q_Y^sgn << X Y (log x)^(-A)`,                            `(1.4)`

where `X=M mathfrakN asymp x`, `x=2^(-j)N`, and `X` must remain within a
fixed factor (or a subpower factor in the wide version) of the target `N`.

This is a hypothesis, not a theorem. The paper explicitly states that no
proof is in print. Its `QRH` antecedent only activates `RE2`; it does not
prove either `RE1` or `RE2`.

Primary source:

https://hexagonmath.org/pdf/2611.00959v1

See Definitions 2.7--2.9, Hypothesis RE and Remark 2.12(v).

## 2. A rigorous conditional hand-off lemma

The exact useful consequence of (1.4) is the following scalar dual bound.
For every finitely supported sequence `v=(v_h)`,

`|sum_(h!=0) v_h S_Y(h)|
 <=(product_i V_i^N)(2C_0XY)^(1/2)
   (log x)^(-A/2)||v||_2`.                               `(2.1)`

Indeed, (1.2), `RE1+RE2`, and Cauchy--Schwarz give (2.1) immediately. No
prime-distribution assertion is inserted at this step.

If `v_h=1_(h prime)` and the support forces `h<N/Y`, Chebyshev's bound gives

`||v||_2 <<(N/(Y log(N/Y)))^(1/2)`.                      `(2.2)`

Hence, when `N asymp X`,

`|sum_(h prime)S_Y(h)|
 <<(product_i V_i^N)X
   (log x)^(-(A+1)/2)`                                  `(2.3)`

up to fixed constants. This is exactly the Type-II hand-off used in the
preprint. It is strong enough to give an arbitrary fixed logarithmic saving
for one scalar reflected box, conditional on RE.

Thus RE is genuine evidence for the missing parity-sensitive connector. It
is substantially closer to `(OSP)` than a scalar prime-pair asymptotic: the
square is taken before the cofactor is tested for primality, and the outer
coefficient `beta` is arbitrary and bounded.

## 3. Why scalar RE does not imply `(FFM)` or slow S

There are four exact mismatches.

1. **One target versus all period cells.** In the periodized Li--Liu block,
   the reflected targets are `(a+b+1)N` for all period indices in the finite
   window. Applying (2.3) target by target and summing absolute values loses
   the collective Toeplitz--Hankel cancellation in `(FFM)`.

2. **A near-target box versus the full finite window.** RE assumes
   `mn asymp x` and `x` within a fixed or subpower factor of its target. It
   does not directly control the cross-scale difference cells at
   `X=N^j`, `j>=2`, with modulus still equal to the original `N`.

3. **Nonseparable state dependence.** A clean classical Hardy/residue state
   can be amplified without dimension loss by the Fubini lemma below. The
   obstruction begins when a shared label makes `alpha_m` or `beta_n` depend
   nonseparably on the cofactor or on another unconditioned trace edge. It is
   then no longer a pointwise member of the scalar RE coefficient class.

4. **One Mobius side versus a jointly centered prime covariance.** RE2
   requires the special Mobius coefficient (1.3). The slow spectral target
   contains two von Mangoldt endpoints and the exact `D_N+K_N` subtraction.
   Vaughan expansion and RE control a clean Type-II leaf, but do not justify
   a second expansion through a shared-label cycle or allocate the model
   terms across that cycle.

The preprint's own Goldbach reduction confirms the distinction. Even RE
leaves the additional, unproved near-level distribution hypothesis
`(I'_a)` before obtaining the scalar Goldbach asymptotic. Its Theorem D is
therefore not a proof of Goldbach and a fortiori not a proof of the stronger
operator statement `(FFM)`.

## 4. A proved commutative amplification

Scalar RE automatically amplifies to classical state spaces. Let
`(Omega,mu)` be a probability space. Suppose that for almost every `omega`,
the coefficients `alpha_m(omega),beta_n(omega)` satisfy the same scalar RE
hypotheses, with the intervals and phase `nu` allowed to depend on `omega`.
The constants in RE are uniform in precisely these data. Put

`S_Y(h,omega)=sum_a eta(a/Y)
                 sum_(N-mn=ah)alpha_m(omega)beta_n(omega)`.

Fubini and scalar `RE1+RE2` give

`(product_iV_i^N)^(-2)
 sum_(h!=0)||S_Y(h,.)||_(L2(Omega))^2
 <<XY(log x)^(-A)`.                                    `(L2-RE)`

Consequently, for every `v in L2((Z\{0}) times Omega)`,

`|integral_Omega sum_h conjugate(v(h,omega))S_Y(h,omega)dmu|
 <<(product_iV_i^N)(XY)^(1/2)(log x)^(-A/2)||v||_2`.    `(4.1)`

This is dimension-free. It covers every amplification in which the adjacent
Hardy, residue and stopping labels can be fully conditioned so that they act
as bounded multiplication coefficients. Thus a new matrix-valued conjecture
is not needed for clean classical leaves.

The same argument also covers a *diagonal* weighted direct sum of targets.
For nonnegative `w_q` with `sum_q w_q=1`, apply RE at the even target `qN`
in every coordinate to obtain

`sum_q w_q(product_iV_i^(qN))^(-2)
 sum_(h!=0)|S_(q,Y_q)(h)|^2
 <<sum_q w_q X_qY_q(log x_q)^(-A)`.                     `(4.2)`

Thus the number of target multiples does not itself cause a dimension loss.
What is absent is control of the off-diagonal `q!=q'` inner products created
when the periodized covariance is squared.

There is also an exact Gram closure for those off-diagonal terms whenever a
common connector factorization has already been obtained. If `e_q` are the
weighted connector vectors and

`G_(q,q')=<e_q,e_(q')>`,

then

`||G||=||E^*E||<=||E||_(S_2)^2=sum_q||e_q||^2`.         `(4.3)`

Consequently (4.2) controls every off-diagonal target pair at no extra cost
for any piece of the Vaughan/Ramare expansion that remains a single Gram
family after centering. The unresolved issue is not an arbitrary covariance
between targets; it is constructing this common factorization while keeping
the large `D_N+K_N` terms canceled. Splitting the positive prime covariance
and the model into separate Gram families before cancellation gives only
main-sized traces and makes (4.3) useless.

It does not cover a shared-label cycle: conditioning the shared label may
also condition the cofactor being squared, and the coefficient no longer has
the pointwise product form allowed by RE. Nor does it make different targets
`qN` orthogonal inside the Toeplitz--Hankel fourth moment.

## 5. The remaining noncommutative/periodized energy

The natural spectral upgrade is a completely bounded reflected energy. Let
`H` be a finite Hilbert space and replace the scalar coefficient `beta_n` by
an operator `B_n` on `H`. Define

`S_Y^H(h)=sum_(a in A^N)eta(a/Y)
           sum_(N-mn=ah)alpha_m B_n`.                   `(5.1)`

Define `Q_Y^(H,sgn)` from (1.2) by replacing `|S_Y(h)|^2` with
`||S_Y^H(h)||_(S_2)^2`. Define `Q_Y^(H,maj)` from the paper's exact
four-variable major-arc form by replacing
`beta_n conjugate(beta_s)` with `Tr(B_n B_s^*)`. The local matrix-valued
extension is the pair

`|Q_Y^(H,sgn)-Q_Y^(H,maj)|
 +|Q_Y^(H,maj)|
 <<XY(log x)^(-A) mathcal E(B)`,                        `(CB-RE)`

with a coefficient energy `mathcal E(B)` stable under contractions and with
a constant independent of `dim H`. This formulation does not assume that the
major-arc quadratic form factors into a pointwise model vector; no such
factorization is supplied by scalar RE.

For the Li--Liu problem one further needs a centered periodized factorization:
the target coordinate `q` in `qN` is included in `H`, the Hardy synthesis is
included in `B_n`, and the Toeplitz and Hankel coordinates are centered
jointly before the connector Gram bound (4.3) is applied. Call this statement
`(PCB-RE)`. Its new content is the nonseparable shared-cycle factorization and
joint model allocation, not a separate estimate for every `q,q'` pair.

After the exact two-sided Vaughan/Ramare decomposition, `(PCB-RE)` with one
fixed logarithmic saving on every one of the `O(log log N)` multiplicative
blocks gives `(RCTS)`: the completely bounded estimate may be inserted as a
contractive edge in every closed trace, and the existing forest, collision,
rank, CRT and Hardy-frame estimates pay all remaining pattern entropy.
Consequently

`(PCB-RE) => (RCTS) => ||T_N||=o(S(N))`.                 `(5.2)`

This implication is a sufficient-theorem interface, not a claim that scalar
RE proves `(PCB-RE)`. The missing dimension-free amplification and the
periodized target sum are precisely the new arithmetic content.

## 6. What has actually advanced

The remaining slow-S obstruction can now be stated without the vague phrase
"some binary Goldbach estimate". The latest reflected Type-II technology
conditionally supplies the scalar clean-edge estimate (2.1), and the Fubini
argument proves its dimension-free commutative Hardy-state amplification.
What remains is the nonseparable shared-cycle and jointly centered
periodized factorization.

The stopped shared-cycle part has since been reduced further.
`priority-mobius-collapse.md` performs the successful-leaf divisor sum
pointwise in the random-priority variables. It leaves only a zero-label
`log a` state, one resolved `-log q` state, or zero. The one-label state is
closed by `resolved-heavy-light-closure.md`. Thus the remaining `(PCB-RE)`
content is not a generic successful shared-label cycle; it is the zero-label
failure/mixed rough channel and its joint continuous-model allocation.

This matches the architecture of Aquila's Theorem D. RE supplies the marked
Type-II parity estimate, while the separate hypothesis `(I'_a)` controls the
unmarked near-level progression discrepancy. The scalar pair `RE+(I'_a)` is
still weaker than the periodized operator statement, but it locates the same
zero-label boundary.

This also explains the role of Strassen/Crofton geometry. Ordinary scalar
spectral points cannot see the amplification norm. The Crofton--Schatten
price does: `(CB-RE)` is exactly a negative `c log log N` energy contribution
that survives tensor contraction and high-trace closure.

An alternative sufficient interface is now available in
`periodized-discrete-hminusone-bridge.md`. It keeps the Toeplitz and Hankel
sheets jointly centered, factors their scalar cell source as a graph
divergence, and pairs it with the dimension-free Dirichlet energy of the
normalized Hardy feature. Its condition `(P2H)` implies slow S directly.
It is not a consequence of scalar RE: independent square-root target errors
would leave cumulative energy of order `X/N^2` on scale `X`, so a genuine
periodized low-frequency correlation is still required.
