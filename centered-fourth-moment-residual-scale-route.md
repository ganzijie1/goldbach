# Centered Fourth-Moment Reciprocity at the Residual Scale

## 1. Exact centered identity in Yang's formula

Specialize Liyang Yang's type-II Fourier reciprocity to `F=Q`, prime level
`q`, bounded Archimedean weight and the Eisenstein `GL(3)` datum producing a
twisted fourth moment of `GL(2)` L-functions.  For an integer `n` coprime to
`q`, the spectral side has a single Hecke twist `lambda_sigma(n)`.

The exact formula has four pieces:

`I(q,n)=I_gen(q,n)+I_dual(q,n)`

`                 +I_degen(q,n)+I_res(q,n).`         `(CFR1)`

The generic, degenerate and residual terms are given explicitly in the
paper.  Define the centered twist

`C_q(n):=I(q,n)-I_gen(q,n)-I_degen(q,n)-I_res(q,n).` `(CFR2)`

Then `(CFR1)` gives the exact identity

`C_q(n)=I_dual(q,n).`                                `(CFR3)`

This centering is performed before an absolute-value estimate.  It is
therefore structurally compatible with the direct/swapped subtraction
required by the Ratios problem, subject to a separate term-by-term matching
of the explicit residues.

## 2. Published quantitative bound

Yang's local dual-weight calculation and fourth-moment bound give, with
`theta=7/64`,

`C_q(n)<<q^(1/2+theta+epsilon)n^(1/2+epsilon).`       `(CFR4)`

Before centering, the full twisted moment also contains

`q^(1+epsilon)n^(-1/2+epsilon)`,                     `(CFR5)`

which comes from the generic/degenerate scale.  Equation `(CFR2)` is
essential: bounding the full moment and only then subtracting would retain
`(CFR5)` and lose the saving.

Now let

`A_sigma=sum_(m~M)a_m lambda_sigma(m)`,

`|a_m|<<M^(-1/2+epsilon).`                           `(CFR6)`

The Hecke identity

`lambda_sigma(m)lambda_sigma(n)`

` =sum_(d|(m,n))lambda_sigma(mn/d^2)`                `(CFR7)`

turns `|A_sigma|^2` into twists of size at most `M^2`.  Applying `(CFR4)`
term by term, while retaining divisor powers, gives

`centered moment<<q^(1/2+theta+epsilon)M^(2+epsilon).` `(CFR8)`

The factor `M^2` is the real cost of the collapsed two-leg polynomial: the
coefficients have critical size `M^(-1/2)`, there are `M^2` pairs, and the
weight `sqrt(mn/d^2)` cancels the coefficient normalization.

## 3. Residual-scale exponent

At the first unresolved endpoint,

`M=H=q^(9/554)`.                                    `(CFR9)`

Equation `(CFR8)` has exponent

`1/2+7/64+18/554`

` =1/2+7/64+9/277=11379/17728.`                     `(CFR10)`

Relative to the family scale `q`, the saving is

`1-11379/17728=6349/17728=0.358134... .`             `(CFR11)`

This is stronger than the `259/1108=0.233754...` saving obtained from the
BHKM residual-scale estimate.  The range condition for any saving from
`(CFR8)` is

`M<q^(1/4-theta/2)=q^(25/128).`                      `(CFR12)`

The residual exponent `9/554` lies far inside `(CFR12)`, whereas the
original reciprocal exponent `143/277` lies far outside it.  Yang's formula
therefore improves the **post-compression** spectral theorem but does not
perform the compression.

## 4. Exact remaining interface

To use `(CFR8)` in the projected Li--Liu problem, one still needs a transfer
that:

1. converts the two length-`X=q^(143/277)` reciprocal legs to a controlled
   assembly of length-`H` Hecke polynomials;
2. identifies Yang's `I_gen+I_degen+I_res` exactly with the direct and
   swapped Ratios projections and the conductor-shell deep channel;
3. preserves the signed determinant register while forming `(CFR7)` only
   after the transfer.

Call this compatibility statement `(YRC)`.  If `(YRC)` is proved with only
conductor-epsilon loss, the published bound `(CFR4)` supplies more than
enough power saving on the resulting regular spectrum.  Without `(YRC)`,
using `(CFR8)` at `M=X` gives exponent
`1/2+7/64+286/277>1` and is useless.

Thus the quantitative bottleneck is narrowed again: it is the exact
two-leg `X -> H` transfer and residue matching, not the size of the centered
dual fourth moment after that transfer.

No `(YRC)`, projected Li--Liu hypothesis, or Goldbach theorem is claimed.

## 5. Primary source and verification

- L. Yang, *Spectral Reciprocity: A Fourier--Analytic Approach*,
  arXiv:2512.03305, Theorem 1.4, Sections 12.4, 14.8 and equations
  (15.10)--(15.15), `https://arxiv.org/abs/2512.03305`.

`verify_centered_fourth_moment_residual_scale.py` checks the Hecke
prime-power product identity, the collapsed support, all rational exponent
equalities, the saving range and the comparison with the BHKM residual
estimate.
