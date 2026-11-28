# GRH Progression Closure of Ultra-Long Reciprocal Blocks

## 1. Uniform progression input

Assume Dirichlet GRH.  Ye, *Bounding sums of the Mobius function over
arithmetic progressions*, arXiv:1406.7326, Theorem 1.1, proves uniformly in
the modulus `q` and residue `b` that

`M(x;q,b)=sum_(n<=x,n==b mod q)mu(n)`

` <<sqrt(x/d) exp((log(x/d))^(1/2)(loglog(x/d))^(3+epsilon))`, `(UP1)`

where `d=(b,q)`.  On the unit residues relevant to a Dirichlet character
polynomial, `d=1`.  There is no size restriction on `q`.

Primary source: https://arxiv.org/abs/1406.7326, Theorem 1.1.

## 2. Weighted residue coefficients

Let `Re(t)=1/2+eta`, `eta>0`, and let `W` be a fixed smooth function
supported in `[1,2]`.  For a unit residue `b mod q`, define

`c_b(L,t)=sum_(l==b mod q)mu(l)l^(-t)W(l/L)`.          `(UP2)`

Partial summation in `(UP1)` gives, uniformly for polylogarithmic
`|Im(t)|`,

`|c_b(L,t)|<<L^(-eta) exp((log L)^(1/2)`

`                         *(loglog L)^(3+epsilon))`.   `(UP3)`

For `L=q^lambda` with fixed `lambda`, the exponential is `q^o(1)`, so

`max_b |c_b(L,t)|<=q^(-lambda eta+o(1))`.              `(UP4)`

This is a square-root-in-`L` statement, unlike the relative
`q^(-1/24)` trace saving.  It is obtained at the price of summing residue
classes separately.

## 3. Inverse additive phase

For every unit `a mod q`, including composite `q`, grouping by residue gives

`S_a(L,t)=sum_l mu(l)l^(-t)W(l/L)e(a bar(l)/q)`

`          =sum_(b in U_q)c_b(L,t)e(a bar(b)/q)`.      `(UP5)`

Therefore the pointwise bound is

`|S_a(L,t)|<=q^(1-lambda eta+o(1))`.                  `(UP6)`

No individual-character Mertens estimate is inferred from this progression
argument.  The factor `q` is retained explicitly, avoiding an invalid
inverse-Fourier step.  A separate smooth individual twist follows from the
Gao--Zhao inverse-`L` bound, but it is not used in `(UP5)--(UP8)`.  More
importantly, `(UP4)` gives

`||c(L,t)||_2<=q^(1/2-lambda eta+o(1))`.               `(UP7)`

The exact inverse-phase matrix has operator norm `sqrt(q)` on the centered
unit-residue sector (and a smaller principal singular value). Hence

`||S(L,t)||_2<=q^(1-lambda eta+o(1))`.                 `(UP8)`

## 4. Ratios normalization and the closed tail region

Let `A(a)` be the already assembled outer residue vector.  If the second
reciprocal polynomial is kept intact and its GRH approximation is used
before dyadic absolute values, the multiplicative large sieve for the two
numerator blocks gives

`||A||_2=||X||_2/sqrt(phi(q))<=q^o(1)`.                `(UP9)`

This ordering is essential.  Expanding the other reciprocal block in
absolute value would reintroduce the `q^(delta/2)` loss from the
Mobius--trace range audit.

The exact Gauss reconstruction multiplies the additive bilinear form by
`phi(q)/sqrt(q)=q^(1/2+o(1))`.  Cauchy in residue space and
`(UP8)--(UP9)` then give the normalized dyadic contribution

`q^(3/2-lambda eta+o(1))`.                            `(UP10)`

After the two Mellin lines cost `q^(2eta)`, this is `q^(1-omega)` whenever

`omega=lambda eta-1/2-2eta>0`,

equivalently

`lambda>2+1/(2eta)`.                                  `(UP11)`

Thus every inverse dyadic block beyond `(2+1/(2eta))log_q` is closed uniformly
through composite conductors, subject only to the standard prior assembly
in `(UP9)`.

## 5. Why increasing the truncation does not prove `(GPC-R)`

Taking the global reciprocal cutoff `R=q^delta` with enormous `delta` adds
blocks satisfying `(UP11)`, but it does not remove the blocks with

`0<=lambda<=2+1/(2eta)`.                              `(UP12)`

In particular, the critical completed-frequency face near reciprocal
exponents `1/2` and `3/5` is untouched.  The ultra-long theorem is a tail
closure, not a proof of the whole reciprocal polynomial.  It cannot be
summed backwards to infer cancellation in the shorter blocks.

The useful reduction is that `(DMTC-R)` only needs genuinely new
double-Mobius/composite analysis on the bounded exponent window `(UP12)`;
all larger dyadic exponents are controlled by the assumed GRH and Ye's
published progression theorem.

## 6. Reference-integrity matrix

| Requirement | Evidence | Status |
|---|---|---|
| Uniform Mobius progression bound for all `q,b` | Ye Theorem 1.1 under GRH | covered |
| Weighted unit-residue coefficient `(UP3)` | partial summation | proved |
| Composite inverse phase `(UP6)--(UP8)` | exact residue grouping and flat inverse-phase norm | proved |
| Other reciprocal block retained at natural `l2` scale | GRH reciprocal approximation plus multiplicative large sieve | required ordering |
| Ultra-long region `lambda>2+1/(2eta)` | `(UP10)--(UP11)` | closed |
| Bounded window `lambda<=2+1/(2eta)` | no cited theorem | open |
| Full `(GPC-R)` | bounded window remains | open |

## 7. Verification

`verify_grh_progression_ultralong_tail.py` checks the exponent identities,
the exact threshold in `(UP11)`, and the fact that extending the terminal
cutoff leaves every shorter dyadic block present.
