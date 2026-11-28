# Short Reciprocal Polynomial versus Tensor Regularization

## 1. The tempting GRH argument

On `Re s=1/2+eta`, Dirichlet GRH permits the standard smoothed reciprocal
approximation

`1/L(s,chi)=sum_(r<=R)mu(r)chi(r)r^(-s)
              +O(R^(-eta+epsilon)q^epsilon)`          `(SR1)`

in the fixed positive `eta` regime. Put `R=q^delta`. A numerator on the
critical line has approximate-functional-equation length `q^(1/2+epsilon)`.
If

`delta<1/2`,                                       `(SR2)`

then every main numerator-times-reciprocal index is below `q`. Character
orthogonality turns a congruence between two such indices into literal
equality, apparently leaving only the diagonal Ratios main term. The two
dual numerator pieces similarly generate the swapped main term; the
one-swap pieces become Kloosterman-fraction sums.

## 2. The exponent loss that invalidates the shortcut

The reciprocal error in `(SR1)` is only

`R^(-eta+epsilon)=q^(-delta eta+epsilon)`.             `(SR3)`

After summing the character family, this gives at best a Ratios remainder of
scale

`q^(1-delta eta+epsilon)`.                            `(SR4)`

The Goldbach detector differentiates and Mellin-inverts two shifted factors.
Moving the two lines from the critical boundary to `1/2+eta` costs
`q^(2eta)`. Hence the resulting prime-pair error has exponent

`1+(2-delta)eta+epsilon`.                             `(SR5)`

A power saving requires

`delta>2`.                                           `(SR6)`

The diagonal-only regime `(SR2)` and the necessary tail regime `(SR6)` are
disjoint by a factor four in the reciprocal-polynomial exponent. This is why
a fixed-`eta` GRH truncation does not prove the Gou--Wang--Xu Ratios input.
Their hypothesis requires a saving `omega` independent of `eta`, with
`omega>2eta` after interpolation; `(SR3)` supplies only
`omega<=delta eta`.

## 3. Allowing long reciprocals restores the original off-diagonal problem

Taking `delta>2` makes a numerator-times-reciprocal index as long as

`q^(1/2+delta)`.                                     `(SR7)`

Character orthogonality then leaves congruence shifts

`u-v=kq`, `|k|<=q^(delta-1/2+epsilon)`.               `(SR8)`

The one-swap terms also contain phases of the form

`e(m n r bar(l)/q)`,                                  `(SR9)`

after expanding the functional-equation Gauss sum. DFI-type bilinear
Kloosterman bounds can save on selected balanced blocks, but `(SR8)` with
`delta>2` requires a global signed allocation across polynomially many
shifts and all primitive conductor layers. The withdrawn uniform-Mobius
shortcut does not provide that allocation.

Thus long reciprocal polynomials do not reduce the Ratios theorem to a
diagonal calculation; they reproduce its full off-diagonal content.

## 4. Why tensor powers do not change the inequality

For `n` tensor copies, the tail and Mellin exponents add:

`q^(-n delta eta)` versus `q^(2n eta)`.               `(SR10)`

Taking the Strassen `n`th root returns exactly

`q^((2-delta)eta)`.                                  `(SR11)`

Consequently tensor regularization preserves the threshold `delta>2`.
OpenAI Euclidean routing can organize the shift/conductor blocks in `(SR8)`
with subexponential diagram overhead, but it cannot turn the positive
exponent in `(SR5)` into a negative one.

The flat primitive projector in
`primitive-character-projector-tensor-audit.md` gives the complementary
reason: its tensor spectral price records the number of available character
directions, not cancellation between the long off-diagonal coefficient
vectors.

## 5. Surviving proof route

A successful Ratios proof must therefore improve at least one genuinely
arithmetic component:

1. prove cancellation for the long shifted congruence family `(SR8)` with
   total saving exceeding `q^(2eta)`;
2. prove a reciprocal approximation whose family-averaged tail beats the
   individual `R^(-eta)` barrier;
3. establish the angular law `(PCA-R)` directly, bypassing reciprocal
   truncation.

Items 1 and 2 can use Euclidean/Strassen machinery for assembly only after a
local signed saving is proved. Item 3 is the shortest current interface.

## 6. Verification

`verify_short_reciprocal_tensor_tradeoff.py` checks the incompatibility of
`(SR2)` and `(SR6)`, the Mellin/tail exponent arithmetic and invariance of
the threshold under arbitrary tensor powers.
