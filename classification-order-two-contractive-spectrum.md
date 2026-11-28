# Classification of the Order-Two Contractive Asymptotic Spectrum

## 1. Setting

Let `M` be the class of finite complex matrices, modulo left and right
unitary equivalence.  Use block direct sum, Kronecker tensor product, and the
contraction preorder

`B <=_c A` if `B=LAR`, `||L||_op,||R||_op<=1`.         `(1.1)`

Call `F:M->[0,infinity)` a normalized contractive spectral point if

1. `F(0)=0` and `F([1])=1`;
2. `F(A direct_sum B)=F(A)+F(B)`;
3. `F(A tensor B)=F(A)F(B)`;
4. `B<=_c A` implies `F(B)<=F(A)`.

These are the OpenAI/Strassen semiring laws with arbitrary local maps
replaced by contractions so that coefficient scale is retained.

## 2. Classification theorem

**Theorem.** Every normalized contractive spectral point on finite matrices
has the form

`F_p(A)=sum_j sigma_j(A)^p`                             `(2.1)`

for a unique `p in [0,infinity)`, where `F_0(A)=rank(A)`.  Conversely every
`F_p`, `p>=0`, satisfies the four axioms.

### Proof

Unitary maps and their inverses are contractions.  Monotonicity in both
directions therefore makes `F` left-right unitarily invariant.  By singular
value decomposition and direct-sum additivity,

`F(A)=sum_j f(sigma_j(A))`, `f(t)=F([t])`.              `(2.2)`

For `s,t>0`, scalar tensor multiplicativity gives

`f(st)=f(s)f(t)`, `f(1)=1`.                            `(2.3)`

Also `f(t)>0`, since `1=f(t)f(1/t)`.  If `0<s<=t`, then

`[s]=[s/t][t]`

is a contractive restriction, so `f(s)<=f(t)`.  Put

`h(x)=log f(exp x)`.

Equation (2.3) makes `h` additive on the real line, and monotonicity of `f`
makes `h` monotone.  A monotone solution of the additive Cauchy equation is
linear, hence

`h(x)=px`

for some `p>=0`.  Therefore `f(t)=t^p`, and (2.2) proves (2.1).  The exponent
is unique (evaluate at any fixed scalar other than `0` or `1`); `p=0` is
exactly the rank functional.

Conversely, block and Kronecker singular values prove additivity and
multiplicativity.  For `p>0`,

`sigma_j(LAR)<=||L||_op||R||_op sigma_j(A)`             `(2.4)`

for every `j`, so summing the `p`th powers proves contraction monotonicity.
For `p=0`, matrix rank is monotone under multiplication.  This completes the
classification.  No continuity or differentiability assumption was used.

## 3. Ordinary restriction collapses to rank

Under the original OpenAI/Strassen preorder, arbitrary local linear maps are
allowed.  Every nonzero scalar `[t]` is restriction-equivalent to `[1]`, so

`f(t)=1`, `t>0`.

The classification proof then gives `p=0`.  Thus on order-two tensors the
ordinary asymptotic spectrum contains only matrix rank.  The richer spectral
points in the OpenAI manuscript concern tensors with at least three parties;
they do not create singular-value information for a matrix flattening.

This strengthens the scalar-orbit obstruction: for the Li--Liu order-two
operator, ordinary tensor spectral data is exactly rank data.

## 4. Operator norm as the tropical boundary

For `p>0` and a rank-`r` matrix,

`||A||_op
 <=F_p(A)^(1/p)
 <=r^(1/p)||A||_op`.                                  `(4.1)`

Both constants are sharp.  The upper equality holds when all nonzero
singular values are equal.  Hence

`||A||_op=inf_(p>0) F_p(A)^(1/p)`.                     `(4.2)`

The endpoint `p=infinity` obeys

`||A direct_sum B||_op=max(||A||_op,||B||_op)`,

not ordinary additivity.  It is a spectral point only after replacing the
target semiring addition by `max`, i.e. in the tropical boundary of the
classified family.

## 5. Effective-rank entropy cannot be tensor-powered away

Suppose a proof gives only

`F_p(A)<=r a^p`.                                       `(5.1)`

Then (4.1) yields

`||A||_op<=r^(1/p)a`.                                  `(5.2)`

To make the rank factor at most `1+epsilon`, one needs

`p>=log r/log(1+epsilon)`.                              `(5.3)`

This requirement is sharp for a flat singular spectrum.  Tensor powers do
not reduce it:

`F_p(A^(tensor n))^(1/(pn))=F_p(A)^(1/p)`,

while `rank(A^(tensor n))^(1/(pn))=r^(1/p)`.            `(5.4)`

Thus Strassen regularization over tensor powers and high-`p` extraction of
the top singular value are distinct operations.  The former cannot replace
the latter.

For an infinite compact Li--Liu operator, the same statement holds with
effective rank replaced by the tail of the singular-value counting
function.  A fixed finite `p` controls an averaged spectral moment, not the
top eigenvalue.  Either `p` must grow or an independent arithmetic theorem
must prove rapid spectral decay.

## 6. Consequence for OpenAI Euclidean geometry

OpenAI's Euclidean placement theorem can organize labels and routing for a
tensor network.  At every two-party cut, however, any scale-sensitive
spectral point satisfying the semiring axioms is now classified: it is a
Schatten `p`th power.  Integrating its logarithm over Crofton cuts gives
exactly the already constructed Crofton--Schatten energy.

There is therefore no missing order-two Strassen functional that can see
the Li--Liu norm while avoiding Schatten moments.  A successful proof of
slow S must provide one of:

1. centered arithmetic bounds for growing even moments;
2. an independent decay theorem for the singular-value counting function;
3. a phase-sensitive pointed/vector-state theorem weaker than the full norm.

The Euler-jet and transport reductions narrow the arithmetic data in the
projected block, but the `r=0` terminal Goldbach mass remains outside the
reach of the classified spectral calculus alone.

## 7. Status

The order-two contractive spectrum is complete.  This is a structural
completion of the OpenAI/Strassen part of the program, not a proof of the
remaining slow spectral hypothesis.  The unproved component is now solely
an arithmetic moment/covariance estimate, not the possible existence of an
unfound matrix spectral point.
