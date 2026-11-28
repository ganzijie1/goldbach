# Scalar Ratios to Projected Slow S

## 1. Input

Assume Dirichlet GRH and the Gou--Wang--Xu primitive-character ratios
hypothesis `RC_D(omega_D)` for some fixed `omega_D>0`. Their Theorem 1.1
proves for every even `N`

`sum_(m+n=N)Lambda(m)Lambda(n)
 =S(N)N+O_epsilon(N^(1-omega_D+epsilon))`.              `(1.1)`

More generally, their Section 3 proves a two-parameter Mellin-weighted
formula after the exact parity projection and the entire fixed-total filter.

Primary source:

`https://arxiv.org/abs/2611.18825`.

This note records a consequence for the **projected slow** Li--Liu target.
It does not assume an operator-valued Ratios Conjecture.

## 2. The source's compact product-weight theorem

One must not multiply the exact filter by an arbitrary smooth angular weight.
The source's parity inverse has exponential growth at opposite Mellin heights;
the beta quotient in its formula (3.21) is what cancels that growth. A generic
smooth angular Mellin transform has only rapid polynomial decay and does not
justify the same contour argument.

The needed central weights are already covered by Gou--Wang--Xu's earlier
product-weight argument. For fixed compactly supported continuous `f,g` on
`[0,infinity)`, define

`B_N(f,g)=sum_(N|(m+n)) Lambda(m)Lambda(n)f(m/N)g(n/N)`.
                                                               `(2.1)`

Their formulas (3.10)--(3.17) prove

`B_N(f,g)
 =N sum_(k>=1) S(kN)(f*g)(k)+o_(f,g)(N S(N))`,        `(2.2)`

where `(f*g)(k)=int_0^k f(u)g(k-u)du`. The proof first establishes a
power-saving formula for rational Mellin weights, obtains the positive
dominating bound `B_N(w_A,w_A)<<N S(N)`, and then uses uniform rational
approximation. It therefore does not require inserting a generic angular
weight into the parity inverse.

The quantitative precursor to (2.2) has error

`O_(f,g,epsilon_1)(N^(1-omega+2eta+epsilon_1))`.       `(2.3)`

Theorem 3.4 permits `omega>0` whenever `RC_D(omega_D)` holds; by choosing the
fixed displacement small, one may take `omega>omega_D/2`. Choose fixed
`eta,epsilon_1>0` with

`2eta+epsilon_1<omega`.                                `(2.4)`

This gives (2.2) with a genuine power-saving remainder.

Now fix `phi in C_c((0,1))`. Choose `f in C_c((0,1))` equal to one on the
support of `phi`, and put `g(v)=phi(1-v)`. Since both supports lie in `(0,1)`,
the divisibility condition in (2.1) can retain only `m+n=N`; all multiples
`k>=2` vanish. Also

`(f*g)(1)=int_0^1 phi(u)du`.                           `(2.5)`

Therefore

`sum_(m+n=N) Lambda(m)Lambda(n)phi(m/N)
 =S(N)N int_0^1 phi(u)du+o_phi(S(N)N)`.                `(2.6)`

The local coprimality convention and proper-prime-power corrections used in
the Goldbach--Hankel measure change (2.6) by `o(N)`: a noncoprime surviving
pair consists of powers of a prime dividing `N`, and a proper prime-power
endpoint contributes `O(N^(1/2)(log N)^2)`.

## 3. Vague convergence and a central cutoff

Let `mu_N` be the normalized Goldbach measure on `(0,1)`, as in
`weak-hardy-littlewood-compactness-bridge.md` before restriction to a central
interval. Equation (2.6) gives vague convergence

`int phi dmu_N->0`                                     `(3.1)`

for every `phi in C_c((0,1))`.

Fix `0<epsilon<1/2` and choose a continuous cutoff `chi_epsilon` which is one
on `[epsilon,1-epsilon]` and supported in
`[epsilon/2,1-epsilon/2]`. On this support the Selberg upper-bound sieve gives

`sup_N ||mu_N||_(TV)<<_epsilon 1`.                     `(3.2)`

## 4. Compactness upgrade

Apply the partition-of-unity proof of the weak Hardy--Littlewood compactness
bridge to `chi_epsilon(u)K_N(u)`. Its uniformly trace-norm precompact feature
family is

`K_N(u)=N a_(Nu) tensor a_(N(1-u))`                    `(4.1)`

and (3.1)--(3.2) upgrade to

`||H_(N,chi_epsilon)^G||_1=o(S(N))`.                   `(4.2)`

The local Selberg endpoint estimate bounds the trace norm of the difference
between the full operator and this cutoff by `O(epsilon S(N))`. First let
`N->infinity`, then `epsilon->0`, proving

`||H_N^G||_1=o(S(N))`,                                 `(PRC-S)`

and therefore `||H_N^G||=o(S(N))`.

Thus:

`Dirichlet GRH + RC_D(omega_D), omega_D>0
 => projected slow S`.                                 `(4.3)`

## 5. Scope

This improves the earlier bridge in three ways:

1. no square-root Ratios saving is needed; any fixed conductor power saving
   suffices in the source's rational-approximation argument;
2. no unsupported arbitrary angular insertion is needed: the compact
   product-weight theorem (3.17) already supplies every central scalar test;
3. no operator-valued Ratios hypothesis or uniformity over the Hardy unit
   ball is needed for the projected central block.

It does **not** prove full slow S for `T_N`. The finite-window blocks outside
the Goldbach compression include other congruence and cross-scale channels;
their feature families and centered models have not all been reduced to the
same scalar weak-convergence statement. It also does not remove the extra
Ratios hypothesis: `RC_D(omega_D)` is strictly stronger than GRH and remains
conjectural.

The positive power saving cannot presently be replaced by a merely
qualitative `o(q)` ratios remainder. Appendix A of Gou--Wang--Xu weakens the
ratios input for their continuous and angular detectors, but explicitly
retains a positive power saving in the primitive-character argument used for
Goldbach. Thus (4.3) is valid for every fixed `omega_D>0`, not for
`omega_D=0` under the published hypotheses.
