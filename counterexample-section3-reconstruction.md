# Reconstruction of Section 3 of the Claimed R Counterexample

## 1. Purpose

This note reconstructs the arithmetic part of Liu, Hexagon
`2611.00788v1`, independently of its compressed four-page exposition.  The
question is whether the paper really produces many moduli with

`B_N(b)=sum Lambda(m)b(m)[Lambda(N-m)-Lambda(N+m)] >> H`.

Together with the already checked Hardy matrix-entry lemma, this would give

`sqrt(N)||T_N|| >> H^(3/2)/M`

and refute full Hypothesis R under global Dirichlet GRH.

## 2. Prime progressions for the primorial modulus

Write `L=log X`, `z=L^d`, `P=prod_(p<=z)p`, where `d=epsilon/3<1/3`.
Apply Ford--Green--Konyagin--Maynard--Tao Corollary 6 with the parameter

`Q_0=exp(c_1 sqrt(L))`.

It supplies `ell=1` or a prime exceptional factor, and equation (7.2) states
for every

`1<r<exp(2c sqrt(L))`, `(r,ell)=1`, `y<=X log^4 X`,

that

`(1/phi(r)) sum_(chi mod r)^* |psi(y,chi)|
 << X exp(-3c sqrt(L))`.                                `(2.1)`

This is a bound for each `r`, not an average over `r`.  Put

`Q=P/(P,ell)`.

Since `log Q=O(z)=o(sqrt(L))`, every `r|Q` lies in the range of (2.1).
Every character modulo squarefree `Q` is induced by a unique primitive
character of conductor `r|Q`.  Therefore the total nonprincipal contribution
to one residue-class sum is at most

`[1/phi(Q)] sum_(r|Q) phi(r) X exp(-3c sqrt(L))
 = [Q/phi(Q)] X exp(-3c sqrt(L))`,

using `sum_(r|Q)phi(r)=Q`.  Since `Q/phi(Q)=O(log z)`, this is absorbed into
`X exp(-c sqrt(L))` after reducing `c`.

Passing between an induced character and its primitive character changes
only prime powers over primes dividing `Q`; after division by `phi(Q)` their
total is `O(log Q log X)`.  The principal character and the ordinary prime
number theorem then give, uniformly for `X/2<=y<=3X` and `(r,Q)=1`,

`sum_(n<=y,n=r mod Q) Lambda(n)
 =y/phi(Q)+O(X exp(-c sqrt(L)))`.                        `(AP)`

The quantifiers and modulus range used in the counterexample are therefore
valid.

## 3. Rough-number asymptotic after deleting the exceptional prime

Fan equation (1.3), equivalently the classical fixed-`v` Buchstab
asymptotic, gives

`Phi(Y,z)=omega(v)Y/log z + O_v(Y/log^2 z)`

when `Y` is comparable to `z^v`, for fixed `v>1`.  Partial summation gives,
for fixed smooth compactly supported `W`,

`sum_((n,P)=1) W(n/(c_0 z^v))
 =(c_0 z^v/log z)[omega(v) int W+o(1)]`.                `(3.1)`

If `ell` is not a factor of `P`, then `Q=P`.  Otherwise integers newly
admitted by `(n,Q)=1` have a unique form `ell^j m`, `j>=1`, `(m,P)=1`.
For `Y` comparable to `z^v`, `v>4`, split at `ell^j=sqrt(Y)`.  In the first
range `Y/ell^j>=sqrt(Y)>z^2`, so the uniform rough-number upper bound gives

`sum_(ell^j<=sqrt(Y)) Phi(Y/ell^j,z)
 <<Y/(ell log z)`.

The geometric tail is `O(sqrt(Y))`.  FGKMT gives `ell->infinity`, so both
terms are `o(Y/log z)`.  Thus (3.1) remains true with `P` replaced by `Q`.

## 4. The two Buchstab main terms

Choose fixed `u>4`, set

`H=z^u`, `M=zH=z^(u+1)`,

and choose nonnegative `w,v` supported in `(1,2)`, both of integral one.
For

`b_a(m)=w(m/M)v((m-a)/H)`,

define

`S_a=sum_(m odd) Lambda(m)b_a(m)
 [1_((a-m,Q)=1)-1_((a+m,Q)=1)]`.

For the first term put `h=m-a`.  The sums separate:

`sum_m Lambda(m)w(m/M)=M+o(M)`,

`sum_((h,Q)=1)v(h/H)
 =(H/log z)[omega(u)+o(1)]`.

Hence its main term is

`(MH/log z)[omega(u)+o(1)]`.                            `(4.1)`

For the second term put `t=a+m`, so `2m-t=m-a`.  Uniformly on its support,

`sum_(m odd) Lambda(m)w(m/M)v((2m-t)/H)
 =(H/2)w(t/(2M))+o(H)`.                                `(4.2)`

Here `H=M^(u/(u+1))>M^(4/5)`.  Huxley's prime-number theorem in short
intervals is available already above `M^(7/12+delta)`, so (4.2) is safely
inside its range.  Intervals shorter than `M^(2/3)` contribute `o(H)` by the
trivial bound, which makes the statement uniform at the weight edges.

Apply the rough-number formula at scale `2M=2z^(u+1)`:

`sum_((t,Q)=1)w(t/(2M))
 =(2M/log z)[omega(u+1)+o(1)]`.

Multiplication by `H/2` gives the second main term

`(MH/log z)[omega(u+1)+o(1)]`.                          `(4.3)`

Equations (4.1)--(4.3) prove

`sum_a S_a=(MH/log z)
 [omega(u)-omega(u+1)+o(1)]`.                           `(4.4)`

Only `O(M)` values of `a` occur.  Odd `a` give zero because `m` is odd and
`2|Q`.  If `omega(u)>omega(u+1)`, (4.4) supplies an even `a` with

`S_a >> H/log z`.                                      `(4.5)`

The delay equation for Buchstab's function proves that such `u` occur
arbitrarily far out.  Otherwise `omega(t)<=omega(t+1)` eventually would imply
`omega'(t+1)<=0`; together the two facts force a constant tail, contradicting
the backward delay equation and `omega(t)=1/t` on `(1,2)`.

## 5. Averaging over the target moduli

Fix the even `a` from (4.5) and let

`A={N in [X,2X]:N=a mod Q}`, `K=#A=X/Q+O(1)`.

For fixed `m=p^j` in the support of `b_a`, differencing `(AP)` at the two
endpoints gives

`sum_(N in A,(m,N)=1) Lambda(N+-m)
 =[X/phi(Q)]1_((a+-m,Q)=1)+O(X exp(-c sqrt(L)))`.       `(5.1)`

If the residue class is nonunit, a nonzero von Mangoldt term must be a power
of one prime dividing the residue gcd, and its total weight is `O(log X)`.
The same `O(log X)` bound handles the terms removed by `p|N`: then a nonzero
`Lambda(N+-p^j)` forces `N+-p^j` to be a power of `p`.

Since `sum_m Lambda(m)b_a(m)=O(H)`, summing (5.1), dividing by `K`, and using
`Q exp(-c sqrt(L))=o(1)` yields

`(1/K)sum_(N in A)B_N(b_a)
 =[X/(K phi(Q))]S_a+o(H)`.                              `(5.2)`

Now `X/K=Q+o(Q)` and `Q/phi(Q)` is comparable to `log z`; combining with
(4.5) proves that (5.2) is `>>H`.

Pointwise,

`|B_N(b_a)|<=log(3X) sum_m Lambda(m)b_a(m)<<H log X`.   `(5.3)`

If fewer than `cK/log X` values had `B_N(b_a)>=c_0H/2`, equations (5.2) and
(5.3) would contradict each other.  Hence at least

`>>X/(Q log X)`

individual moduli satisfy `B_N(b_a)>>H` with positive sign.

## 6. Deletions and final exponent

There are `O(sqrt(X)log X)` proper prime powers in `[X/2,3X]`.  Removing all
selected `N` within `2M` of one costs `O(M sqrt(X)log X)`, negligible against
`X/(Q log X)` because `M` is polylogarithmic and `log Q=O(L^d)=o(L)`.

For every remaining selected `N`, `N-m` cannot be a proper prime power.  Since

`sum Lambda(m)b_a(m)Lambda(N-m)>=B_N(b_a)>>H`,

and the contribution of proper prime powers `m` is

`O(sqrt(M)log^2(M)log X)=o(H)`,

there are many genuine prime pairs.  More importantly for R, the Hardy
matrix-entry lemma gives

`sqrt(N)||T_N|| >> H^(3/2)/M
 =z^(u/2-1)
 =(log X)^(d(u/2-1))`.                                 `(6.1)`

The fixed `u` can be chosen with `d(u/2-1)>D+2`, so (6.1) exceeds
`(log N)^D`.  The selected count `X/(Q log X)` exceeds
`X exp(-L^epsilon)` because `log Q=O(L^(epsilon/3))`.

## 7. Verdict of this reconstruction

No quantifier, normalization, sign, or exponent gap was found in Section 3.
The following potentially dangerous points all check out:

1. FGKMT (7.2) is per modulus, so summing over conductors dividing `Q` is
   legitimate.
2. Deleting the exceptional prime changes the rough-number main term by
   `o(Y/log z)`.
3. The factors `H/2` and `2M` in the second Buchstab term cancel correctly.
4. The factor `Q/phi(Q)` converts `S_a>>H/log z` into average `B_N>>H`.
5. Signed averaging plus the pointwise upper bound really gives many positive
   individual values.
6. All discarded prime-power sets are negligible in the asserted range.

Subject to the standard cited prime-number theorem in short intervals, the
counterexample is mathematically coherent and full Hypothesis R cannot be
proved under the assumed global Dirichlet GRH.  A future rebuttal would need
to identify a more subtle defect than any of the range and bookkeeping issues
audited here.

