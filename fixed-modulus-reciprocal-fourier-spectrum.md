# Fixed-Modulus Reciprocal Fourier Spectrum

## 1. The kernel in the one-swap phase

For a prime modulus `q`, let `U_q=F_q^*` and define

`K_q(a,l)=e(a bar(l)/q)`, `a,l in U_q`.                `(RF1)`

This is the finite kernel exposed by the one-swap phase after the product
`mnr` is grouped into one residue `a mod q`.  It is the additive Fourier
matrix with its zero row and column removed, followed by the permutation
`l -> bar(l)`.

The purpose of this note is to determine its complete singular spectrum and
test whether non-abelian amplification or Strassen regularization can create
a saving after this grouping step.

## 2. Exact singular spectrum

For `a,b in U_q`,

`(K_q K_q^*)(a,b)
 =sum_(l in U_q)e((a-b)bar(l)/q)`

` =q-1` if `a=b`, and `-1` otherwise.                 `(RF2)`

Therefore

`K_q K_q^*=q I-J`,                                    `(RF3)`

where `J` is the all-ones matrix of size `q-1`.  The singular values are

`sqrt(q)` with multiplicity `q-2`, and `1` once.       `(RF4)`

The exceptional singular vector is the constant vector, since
`K_q 1=-1`.  On the mean-zero subspace,

`q^(-1/2)K_q` is exactly unitary.                      `(RF5)`

Thus the fixed-modulus reciprocal Fourier kernel has no spectral gap on the
space where the diagonal/main term has already been removed.

## 3. Parity and primitive projection do not help

Let `R f(l)=f(-l)`.  Replacing `K_q` by `K_q R`, `R K_q`, or inserting the
parity sign on either residue leg does not change any singular value because
`R` is unitary.  Likewise, restricting to the mean-zero sector removes only
the small singular direction and leaves every remaining singular value
equal to `sqrt(q)`.

For every mean-zero vector `x`, put

`y=q^(-1/2)K_q^*x`.                                   `(RF6)`

Then `||y||=||x||` and

`<x,K_q y>=sqrt(q)||x||^2`.                           `(RF7)`

Hence the Cauchy--Schwarz bound is attained by admissible centered boundary
vectors.  No positive spectral invariant of the kernel can imply the
arithmetic angular saving `(PCA-R)`.

## 4. Tensor powers preserve the obstruction

On the fully centered sector `(1^perp)^(tensor r)`,

`||[q^(-1/2)K_q]^(tensor r)||=1`.                     `(RF8)`

All nonzero singular values there remain one.  Ordinary Strassen rank,
contractive Schatten points and OpenAI Euclidean placement can route copies
of this kernel, but tensor regularization cannot turn `(RF8)` into a number
less than one.

This is stronger than the generic shallow-word observation: even the exact
one-swap matrix is spectrally flat on the centered sector.

## 5. Consequence for non-abelian amplification

The recent Kloosterman theorems obtain savings before the variables are
collapsed to arbitrary full-residue coefficient vectors.  They use interval
support, factorization, completion, amplification or additional averages.
If the Ratios variables `m,n,r` are first grouped into

`alpha_q(a)=sum_(mnr equiv a mod q)c_(m,n,r)`,         `(RF9)`

then the remaining bilinear form is

`sum_(a,l in U_q)alpha_q(a)K_q(a,l)beta_q(l)`.        `(RF10)`

For arbitrary grouped vectors, `(RF4)--(RF7)` are sharp.  Any proof of
`(NAA-R)` must therefore retain at least one of the following before the
grouping in `(RF9)`:

1. interval localization shorter than a complete residue system;
2. a multiplicative factorization with an independently averaged variable;
3. a coefficient theorem using the actual Mobius/von-Mangoldt structure;
4. a centered high-moment estimate whose off-diagonal expansion exposes
   additional complete Kloosterman sums.

An arbitrary-coefficient estimate applied only after full residue grouping
cannot give a conductor power saving.

## 6. Revised non-abelian target

The assembly target `(NAA-R)` must be interpreted as a **pre-grouping**
theorem.  Each local saving has to be extracted while the product variables
are still separate, and the sum of those local bounds must satisfy

`sum_blocks local_bound <=q^(1-omega+epsilon)`,

with `omega>2eta`.  Only after this estimate is proved may the result be
compressed to the primitive-character angular law.

The exact obstruction chain is

`full residue grouping -> reciprocal Fourier flatness -> no saving`,

whereas the viable chain is

`factor/localize -> non-abelian amplification -> sum block savings`

`-> (PCA-R) -> parity inversion -> projected slow S`. `(RF11)`

## 7. Verification

`verify_fixed_modulus_reciprocal_fourier.py` checks `(RF2)--(RF8)` for
prime moduli, including the complete singular spectrum, parity invariance,
mean-zero isometry, sharp aligned boundary vectors and tensor powers.
