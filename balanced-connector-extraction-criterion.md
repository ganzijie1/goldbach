# Balanced-Connector Extraction Criterion for Slow S

## 1. The proved connector

For `n asymp X^2`, let `E_(n,X)` be the centered Popoviciu matrix from
`mobius-kloosterman-balanced-block.md`. Put

`C_(n,X)=X^(-1) E_(n,X)`.                               `(1.1)`

The arbitrary-coefficient DFI estimate proves, for every fixed
`epsilon>0`,

`||C_(n,X)||<=C_epsilon X^(-1/66+epsilon)`.             `(1.2)`

This is a genuine operator norm estimate. It can be placed between
contractions without opening its entries.

## 2. Extraction hypothesis

Normalize a finite-window block by the Goldbach singular series:

`hat(B)_jk=S(N)^(-1) Q_j T_N Q_k`.                       `(2.1)`

Suppose it has a decomposition

`hat(B)_jk
 =R_jk+sum_(pi in P_jk) c_pi L_pi C_(n_pi,X_pi) R_pi`,  `(2.2)`

where

1. `L_pi,R_pi` are Hilbert-space contractions;
2. `n_pi asymp X_pi^2`;
3. `X_pi>=X_min(N)`;
4. the pattern coefficient mass satisfies

   `sum_pi |c_pi|<=M(N)`;                               `(2.3)`

5. the unextracted remainder satisfies

   `||R_jk||<=(log N)^(-c_0)`                           `(2.4)`

uniformly in the `O(log log N)` block indices.

No positivity or orthogonality between the patterns is assumed.

## 3. Extraction theorem

Under `(2.2)`--`(2.4)`,

`||hat(B)_jk||
 <=(log N)^(-c_0)
   +C_epsilon M(N) X_min(N)^(-1/66+epsilon)`.            `(3.1)`

This follows immediately from the ideal property of the operator norm:

`||L_pi C_(n_pi,X_pi) R_pi||<=||C_(n_pi,X_pi)||`,       `(3.2)`

followed by `(1.2)` and the triangle inequality.

In particular, if

`M(N)<=(log N)^D`, `X_min(N)>=(log N)^K`,               `(3.3)`

choose `epsilon<1/132`. Then the connector contribution is

`O((log N)^(D-K/132))`.                                 `(3.4)`

Taking `K>132(D+c)` gives a fixed saving `(log N)^(-c)`.
The small-prime range below `(log N)^K` can be assigned to the exact
connected CRT tensor, provided its joint period remains below the relevant
interval length.

Combining `(3.1)` with the block Schur estimate proves slow S whenever the
right side is `o(1/log log N)`. Thus `(2.2)`--`(2.4)` with slightly enlarged
constants is a complete sufficient theorem.

### All-scale rectangular upgrade

The balanced hypothesis can now be removed. For `2<=A<=B`, put

`M_(n;A,B)=sqrt(AB)max(1,n/(AB))`.                      `(3.5)`

The combined DFI, multiplicative-large-sieve, and main-scale theorem gives

`||M_(n;A,B)^(-1)mathcal E_(n;A,B)||
 <<_epsilon A^(-1/96+epsilon)`                         `(3.6)`

at every coefficient product and aspect ratio; feasibility transitions and
rectangular cofactor cutoffs cost only polylogarithmic factors. Accordingly,
every occurrence of `X_min^(-1/66+epsilon)` in this criterion may be replaced
by `A_min^(-1/96+epsilon)` once the local edge is normalized by (3.5). This
weakens the exponent but removes the numerical scale classification entirely.

## 4. Forest entropy version

The same conclusion allows subpolynomial rather than polylogarithmic pattern
mass. If

`log M(N)=o(log X_min(N))`,                              `(4.1)`

and `X_min(N)=N^(eta+o(1))` for some fixed `eta>0`, then, using the original
balanced connector,

`M(N)X_min(N)^(-1/66+epsilon)=N^(-eta/132+o(1))`.       `(4.2)`

Therefore a forest code with `exp((log log N)^C)` total weighted patterns is
harmless at polynomial divisor scales whenever its logarithm is
`o(log N)`. This is the precise sense in which the DFI power saving can pay
for the combinatorial entropy of the OpenAI trace expansion.

For the all-scale connector, replace `1/66` by `1/96`; the conclusion is
unchanged.

## 5. Crofton--Schatten reading

At a two-site placement of unit width, `(1.2)` is the energy bound

`inf_p H_p(C_(n,X))/p
 <=-(1/66-epsilon)log X+O_epsilon(1)`.                  `(5.1)`

Contractive routing tensors cannot increase this energy. Pattern summation
costs `log M(N)` by log-sum-exp. Condition `(4.1)` says exactly that the
negative connector energy dominates the routing entropy.

This uses the OpenAI Euclidean geometry as an accounting mechanism while the
arithmetic cancellation itself comes from the Kloosterman-fraction theorem.

## 6. Remaining classification theorem

To apply the criterion, one must prove a decomposition `(2.2)` for every
connected residual block. The arithmetic scale classification is now:

1. below-period prime supplies are controlled by the connected CRT tensor;
2. every full Popoviciu connector is controlled by the all-scale estimate
   (3.6), with no coefficient-product or aspect-ratio restriction;
3. `A+B>n` has no positive solutions and leaves only explicit separable
   area/boundary terms;
4. trace patterns with cross-edge equality/stopping dependence require a
   separate assembly. All numerical coefficient-product scales are covered
   by `all-scale-popoviciu-connector.md`; rectangular cofactor and endpoint
   cutoffs are covered by `truncated-popoviciu-connector.md`.

The missing theorem must show, uniformly for trace order
`m<=(log log N)^C`, that every connected pattern exposes the connector in
class 2, is canceled by the exact model in class 3, or has sufficient
rank/CRT saving in class 4. This structural extraction statement, not any
scalar scale range, is the remaining gap.
