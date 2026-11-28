# Finite-Order Stopped Reduction to the Zero-Label Diagrams

## 1. Purpose

The cubic and exterior targets

`|Tr((H_N^G)^3)|=o(S(N)^3)`                           `(AT3)`

and

`||wedge^2 H_N^G||_HS^2=o(S(N)^4)`                    `(AE4)`

have only three and four residual copies.  This finite order removes the
growing forest entropy that occurs in a `2m`-th trace with
`m asymp log log N`.  It does not remove the terminal arithmetic problem.
The point of this note is to separate those two facts exactly.

## 2. Exact stopped state split

Apply `(SMT-Phi)` to every arithmetic residual copy and then apply the
priority--Mobius collapse before taking absolute values.  Pair reflected
states so that self-adjointness is retained.  The resulting finite sum has
the exact form

`H_N^G=H_N^(0)+sum_(lambda in L_N) H_N^(lambda)`,       `(ZS1)`

where:

- `0` means that no resolved supply-prime coordinate survives;
- every `lambda in L_N` contains at least one successful resolved label;
- the continuous local model is assigned to `H_N^(0)`;
- failure, mixed and successful zero states remain together until their
  lifted copies are recombined.

This is a state decomposition, not an orthogonal decomposition.  In
particular, no estimate such as
`||H_N^G||<=||H_N^(0)||+sum_lambda||H_N^(lambda)||` is used.

The zero state is also not a harmless constant term.  Formula `(3.5)` of
`stopped-mobius-log-transfer.md` gives

`A_1(M)=-Lambda(M_0)`.                                 `(ZS2)`

After the failure/mixed/success zero states are recombined, their lifted
copies restore the original fixed-total `Lambda` channel.  Thus `(ZS1)`
preserves, rather than estimates, the binary-prime obstruction.

## 3. Cubic word identity

Put

`Z=H_N^(0)`, `R=sum_(lambda in L_N)H_N^(lambda)`.

Cyclicity of trace gives the exact noncommutative identity

`Tr((Z+R)^3)
 =Tr(Z^3)+3Tr(Z^2R)+3Tr(ZR^2)+Tr(R^3)`.               `(ZS3)`

Equivalently, before the label sum is collapsed, `(ZS3)` is the sum over
all stopped words in `({0} union L_N)^3`.  There is one all-zero word.  Every
other word has a unique first nonzero state in the priority ordering.

For a fixed word of length three, the proved certificate chain applies as
follows.

1. A fresh label on a genuinely free interval leaf is paid by the
   boundary--Walsh estimate.
2. A repeated or affine-degenerate label is sent to collision or weighted
   polynomial rank.
3. A shared compatible cycle is sent to the resolved heavy--light
   contraction; incompatible cycles vanish and the remaining odd or
   unbalanced cycles have nonzero rank.
4. Priority placement, path, copy and merge maps have norm one, while the
   actual Mobius--log multiplier is paid by the small/large dichotomy.
5. Exact local-model words cancel before an absolute value is taken.

There are only finitely many edge words, determinant choices and model
choices.  Hence their coding cost is `O(1)`, and the power or power-log
saving in any exposed certificate is not consumed by entropy.  The existing
endpoint-tail and block-Schur estimates handle the noncentral boxes.

Consequently the already proved marked-certificate estimates give

`M_3(N):=Tr((H_N^G)^3)-Tr((H_N^(0))^3)=o(S(N)^3)`.    `(ZS4)`

This is a moment statement.  It does not assert
`||R||=o(S(N))`.

It follows that `(AT3)` is equivalent, at the present frontier, to

`|Tr((H_N^(0))^3)|=o(S(N)^3)`.                         `(ZAT3)`

## 4. Exterior four-word identity

For self-adjoint Hilbert--Schmidt operators define the four-linear form

`Q_4(A,B,C,D)
 =1/2[Tr(AB)Tr(CD)-Tr(ABCD)]`.                         `(ZS5)`

Then

`Q_4(H,H,H,H)
 =1/2[(Tr(H^2))^2-Tr(H^4)]
 =||wedge^2 H||_HS^2`.                                 `(ZS6)`

Multilinearity gives the exact sixteen-word expansion

`||wedge^2(Z+R)||_HS^2
 =sum_(epsilon in {0,1}^4)
   Q_4(X_(epsilon_1),X_(epsilon_2),
       X_(epsilon_3),X_(epsilon_4))`,                  `(ZS7)`

where `X_0=Z` and `X_1=R`.  Expanding `R` further produces the stopped
words in `({0} union L_N)^4`.  The all-zero word is
`||wedge^2 Z||_HS^2`; every other word has a unique first resolved label.

The two determinant terms in `(E4D)` only add a fixed number of local
permutation choices.  Therefore the same five-way certificate routing in
Section 3 applies, with constant rather than growing diagram entropy.  It
gives

`M_4(N):=||wedge^2H_N^G||_HS^2
          -||wedge^2H_N^(0)||_HS^2=o(S(N)^4)`.         `(ZS8)`

No positivity is claimed for `M_4`; the equality and estimate concern the
joint signed sum of its fifteen marked word types.  The full left side and
the all-zero exterior energy are nonnegative.

Thus `(AE4)` is equivalent, at the present frontier, to

`||wedge^2H_N^(0)||_HS^2=o(S(N)^4)`.                   `(ZAE4)`

## 5. Exact remaining arithmetic content

The pair `(ZAT3)/(ZAE4)` is the finite-order version of the earlier
zero-label frontier.  It has three important features.

1. It contains no unresolved divisor-set entropy and no unresolved
   successful prime label.
2. Its normalization is exactly `S(N)^3` and `S(N)^4`; no rank, number of
   states or effective-dimension factor is hidden in those scales.
3. Recombination restores the original centered fixed-total
   `Lambda(n)Lambda(N-n)` channel with the continuous singular-series model
   in the same word.  Therefore Dirichlet GRH for individual `L`-functions
   does not imply either estimate.

This is a genuine shortening of `(AT3)/(AE4)`, but not their proof.  The
remaining task is a signed cubic and an exterior fourth energy for the pure
unmarked fixed-total channel.

## 6. Centering does not kill the cubic terminal mode

The rank-one projection

`P=1/2 [[1,-1],[-1,1]]`                                `(ZS9)`

has zero row sums and zero column sums, but

`P^2=P`, `Tr(P^3)=1`, `||wedge^2P||_HS^2=0`.          `(ZS10)`

Every tensor power of `P` has the same qualitative properties.  Hence
joint centering, reflection symmetry, tensorization and exterior positivity
cannot prove `(ZAT3)`.  A successful next step must supply a signed
arithmetic estimate for the unmarked cubic word, or an equivalent terminal
amplitude law.

## 7. Verification

`verify_finite_order_zero_label_reduction.py` checks with exact rational
arithmetic:

- the noncommutative cubic identity `(ZS3)`;
- the exterior polarization `(ZS5)--(ZS7)`;
- the unique-first-label partition for orders three and four;
- exact expansion over several stopped state components;
- the centered projection obstruction `(ZS9)--(ZS10)`.

