# Li--Liu Fixed-Denominator Terminal Gap

## 1. Matching the low quotient band to their rational cell

Let `C_X(alpha)` be the exact model-centered Goldbach coefficient polynomial
on an endpoint block of scale `X`. The roots-of-unity projector is evaluated
at

`alpha=(a+theta)/N`, `a mod N`.                       `(LLG1)`

If the quotient-circle mode cutoff is `K` and `R asymp X/N`, then

`|theta|<=K/R`, `|xi|=|alpha-a/N|<=K/X`.              `(LLG2)`

Li--Liu's Mellin/rational-cell height is therefore

`T=X|xi|<=K`.                                         `(LLG3)`

At the frequency-hybrid cutoff

`K asymp X polylog(X)/N^2`,

their conductor-height parameter becomes

`q=N`, `B=qT asymp X polylog(X)/N`.                   `(LLG4)`

Ignoring the already allowed logarithms, the union of the `N` rational cells
has measure

`qT/X=B/X=1/N`.                                       `(LLG5)`

Thus a square-root-sized centered prime field should contribute

`(B/X)(sqrt(X))^4=BX=X^2/N`,                          `(LLG6)`

exactly the scalar `(PF-CAR)/(OPT-L2*)` scale.

## 2. What Li--Liu's low-amplitude reconstruction proves

Lemma 11.3 of Li--Liu bounds the low-amplitude part on a fixed physical shell
by the algebraic scale

`I_lo(q,T,Y)<<q^3T^3Y^4/X=B^3Y^4/X`.                 `(LLG7)`

After summing all Farey cells with `qT<=sqrt(X)`, this becomes their displayed

`int|S_lo(alpha)|^4dalpha<<sqrt(X)Y^4 log X`.          `(LLG8)`

Under GRH the natural complete-value cutoff is

`Y=sqrt(X)polylog(X)`.

For the fixed denominator parameters `(LLG4)`, `(LLG7)` therefore gives

`I_lo<<B^3X polylog(X)`,                               `(LLG9)`

whereas `(LLG6)` requires `BX polylog(X)`. The exact gap is

`B^2 asymp (X/N)^2 polylog(X)`.                       `(LL-GAP)`

At the critical block `X=N^2`, one has `B=sqrt(X)=N`; `(LLG9)` is the
published `X^(5/2)` terminal scale, while the fixed-progression target is
`X^(3/2)`. For remote `X=N^j`, the same fixed-denominator algebra has gap
`N^(2j-2)` before logarithms.

## 3. Origin of the two missing powers

In the proof of Lemma 11.3, two square bounds contribute `q^2T^2Y^4`; the
physical cell width and modulus shell then yield the third power of `qT`.
Equivalently, the reconstruction treats the `B` character-height labels
coherently twice. The optimal fixed-denominator estimate would be

`I_lo^(centered)(q,T,Y)<<qT Y^4/X polylog(X)`.         `(LL-FLAT)`

This removes `B^2` and is exactly the fourth-power version of a bounded
centered label-erasure map. In the terminology of
`equivariant-carleson-tensor-price.md`, `(LL-FLAT)` is `(ECTC)` for the
character-height pair label.

The difference-energy Lemma 5.2 and its Corollary 5.7 are powerful for
selected high values and short Dirichlet-polynomial factors. They do not
replace `(LL-FLAT)` in the low-amplitude population: Lemma 11.3 intentionally
uses only the cutoff `|G_q(t,chi)|<=Y`, character orthogonality and Mellin
`L1` reconstruction. Under GRH the whole nonprincipal population may sit
below `Y`, so a high-value saving alone does not address `(LL-GAP)`.

## 4. Range qualification

Li--Liu's stated circle decomposition assigns rational cells with
`qT<=sqrt(X)`; this contains the critical `X=N^2` endpoint. For `X=N^j`,
`j>2`, the fixed-`N` low band reaches `B=X/N>sqrt(X)`. Those points are
reassigned to better Dirichlet approximants in the published global proof,
so Lemma 11.3 cannot simply be quoted there with `q=N`.

The fixed-denominator reconstruction identity itself still identifies the
desired new theorem: one needs `(LL-FLAT)` uniformly for the prescribed
denominator `N`, including `B>sqrt(X)`, after exact `D_N+K_N` subtraction and
with target/split Hilbert coefficients. This is stronger and differently
quantified than Theorem 1 of Li--Liu.

## 5. Consequence for the proof program

The latest fourth-moment paper supplies the right character-height energy
machinery but not the needed flat reconstruction. The shortest possible
upgrade is no longer an unspecified "better fourth moment": it is the
factor-`B^2` improvement `(LL-FLAT)` on one prescribed denominator.

If `(LL-FLAT)` is proved for the exact centered target/split field, then its
cell measure gives `(PF-CAR)` at the hybrid scales. The deterministic
Fejer--Carleson and Cauchy--Beckmann interfaces then close every long block;
the finite short-block laws remain separate.

## 6. Source and verification

Primary source: H. Li and Z. Liu,
[Fourth moments of prime exponential sums and exceptional sets for sums and
differences of primes](https://arxiv.org/abs/2610.26756), especially Lemma
11.3 and equation (73).

`verify_li_liu_fixed_denominator_terminal_gap.py` checks the parameter map
`T=K`, `B=NT=X/N`, the rational-cell measure, the critical `X^(5/2)` versus
`X^(3/2)` scales, and the exact `B^2` gap on `X=N^j`.
