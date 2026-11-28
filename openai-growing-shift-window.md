# A Growing-Shift Window in the OpenAI Ordinary Chowla Proof

## 1. Statement extracted from the published proof

Let `A` be the absolute constant chosen in the quantitative part of
OpenAI's *Ordinary two-point correlations of multiplicative functions*, and
put

`L=(log X)^(1/A)`.                                      `(1.1)`

For every fixed progression modulus `l` and uniformly in its residue class,
the same proof gives a power-logarithmic ordinary correlation bound uniformly
for

`1<=h<=L^(1/7)=(log X)^(1/(7A))`.                      `(GSW)`

More precisely, there is an absolute `c>0` such that

`sup_(h<=L^(1/7), b mod l)
 |X^(-1) sum_(n<=X,n=b mod l) lambda(n)lambda(n+h)|
 <<_l (log X)^(-c)`.                                  `(1.2)`

The exponent `1/7` is a convenient strict value. The Fourier optimization
below permits every fixed exponent `beta<1/6`, with constants depending on
the distance from `1/6`.

This is a proof audit and corollary of the manuscript's quantitative
argument, not a claim made in its stated theorem. It uses the manuscript's
analytic inputs as given.

## 2. The only direct loss in the rough-shift lemma

In the proof of the rough-shift estimate, let

`B(theta)=sum_(z in Z) e(hz theta)/z`.                 `(2.1)`

The manuscript proves

`||B||_infinity<<L^(-0.99)`,

`int |B|^4 <<D^(-1)L^(-3.96)`,                        `(2.2)`

with absolute constants; the factor `h` does not change the fourth-moment
diagonal equation. It also has

`sum_v |F_v(theta)|<<YD L^(-0.8)`.                    `(2.3)`

Split at `|B|<=T`, where `T=L^(-a)`. The small-value part is bounded by

`T sqrt(h)=L^(-a)h^(1/2)`.                            `(2.4)`

Chebyshev and (2.2) give exceptional measure

`<<D^(-1)L^(-3.96)T^(-4)`.                            `(2.5)`

Using `|G_v|<=(2h+1)D`, (2.2), and (2.3), the exceptional contribution is

`<<h L^(-5.75)T^(-4)
 =h L^(-5.75+4a)`.                                    `(2.6)`

Take

`a=9/8`, `h<=L^(1/7)`.                                `(2.7)`

Then the exponents saved in (2.4) and (2.6) are respectively

`9/8-1/14=59/56>21/20`,

`23/4-9/2-1/7=31/28>21/20`.                           `(2.8)`

Thus the published target `O(L^(-21/20))` remains uniform throughout
`(GSW)`. In general, with `h<=L^beta`, an admissible split exists exactly
when

`a>=21/20+beta/2`,

`4a<=23/4-beta-21/20`.                                `(2.9)`

These inequalities are simultaneously strict for every `beta<1/6`.

## 3. Audit of every other shift occurrence

The quantitative source contains no further uncontrolled dependence on
`h` in this window.

1. **Centered-prime supplies.** Every selected `P` prime is at least
   `H_0=exp(L^0.995)`, while `h<=L^(1/7)`. Hence no `P` prime divides `h`.
   Removing the fixed prime divisors of `l` is unchanged.
2. **Padding-prime characteristic function.** Deleting the `Q` primes that
   divide `h` changes its logarithm by at most
   `O(sum_(p|h)1/p)=O(log log L)`. This gives at most a fixed power of
   `log L`, absorbed by the power of `K=L^(Omega(1))` in the padding
   deletion bound. All Euler-product moment upper bounds only decrease when
   primes are removed.
3. **Finite residue comparison.** Its error is explicitly uniform in every
   translated offset. The modulus `l` remains fixed.
4. **Rank witnesses.** The largest relevant integer is bounded in the source
   by `h exp(103L+O(1))`; under `(GSW)` its logarithmic height remains
   `O(L)`, exactly the hypothesis used in the random-prime rank estimate.
5. **Forest code.** Its combinatorial universe is coefficient-independent.
   The condition `p not|h` is automatic for every centered prime by item 1.
6. **Overlapping blocks.** The maximum displacement is
   `R_L=h exp(100L+1)`, whereas `M=exp(103L)`. Under `(GSW)`,
   `R_L/M<=L^(1/7)exp(-3L+O(1))`, so the prefix error is still
   exponentially small.

The final choice of `A,W,J,K` is therefore unchanged. The extra
polylogarithmic factors in `L` are dominated by the same fixed powers of
`L` already available in the deletion estimates.

## 4. Why this does not reach reflection

Even the optimized range is only

`h<=(log X)^(1/(7A))`, with `A>=1000`.                 `(4.1)`

The fixed-total Goldbach form becomes the ordinary shift
`lambda(n)lambda(n-N)` at a cutoff of order `X=N`; it requires `h` of order
`X`, not a power of `log X`. The direct source proof therefore remains
quantitatively incapable of treating the reflected target.

The audit does sharpen the redesign requirement. The final block transfer
would allow shifts as large as `exp((3-o(1))L)`. The first actual loss occurs
much earlier in the rough-shift convolution through the factor `sqrt(h)` in
(2.4) and `h` in (2.6). A reflected proof must replace that one-sided
translation convolution, rather than merely enlarging the overlapping
blocks.

## 5. Verification

`verify_openai_growing_shift_window.py` checks the exponent optimization in
exact rational arithmetic and scans the source-derived size inequalities on
a representative range of `L`.
