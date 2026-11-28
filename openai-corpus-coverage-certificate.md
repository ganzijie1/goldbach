# OpenAI Mathematics Corpus Coverage Certificate

## 1. Authoritative snapshot

The local OpenAI mathematics repository is fixed at commit

`3344da59991ed94f9ba711217b29c1d760badfa6`

dated 24 November 2026.  Its `README.md` and `CONTENTS.md` state that the
snapshot contains 730 manuscripts in 375 result families.  Direct parsing
finds exactly 730 manuscript links and 375 numbered family headings.

This certificate distinguishes two levels of review:

1. all 730 catalogue titles and abstracts were screened for a possible
   bridge to the Li--Liu fixed-target operator;
2. high-relevance families were audited at theorem/scope level using the
   available manuscript, Lean scope note, or detailed catalogue statement.

It does not claim that every unrelated manuscript was read line by line.

## 2. Relevance test

A corpus result can contribute only if it supplies at least one of:

1. cancellation for a two-prime or multiplicative fixed-total correlation;
2. a phase-sensitive bound for a Fourier/Hankel coefficient at every target;
3. a dimension-free operator amplification that preserves the exact
   `D_N+K_N` centering;
4. a scale-sensitive tensor spectral point capable of bounding an absolute
   operator norm.

Results sharing only the words `spectrum`, `tensor`, `prime`, or `Hilbert`
without one of these interfaces are not mathematical inputs to the target.

## 3. Number-theoretic candidates

### Family 007: ordinary two-point correlations

This is the only corpus theorem giving direct integer parity cancellation.
The source fixes the affine data.  Reoptimizing its quantitative proof gives
the genuine growing window

`h<=(log X)^(1/(7A))`,

but fixed-total reflection requires `h asymp X`.  The exact audit is in
`openai-growing-shift-window.md` and `openai-reflected-trace-audit.md`.

### Family 013: inverse Goldbach

Additive indecomposability of the prime set says that the primes are not a
nontrivial global sumset after finite modification.  It neither forces every
even integer into `P+P` nor estimates a weighted fixed-total coefficient.

### Families 023 and 182

Family 023 treats fixed angular Fourier modes of cubic Gauss sums over
Eisenstein primes.  Family 182 treats sets avoiding fixed intersective
polynomial differences, including prime arguments.  Neither has the growing
reflected intercept, two von Mangoldt endpoints, or every-target uniformity
needed by `(PSC)/(FFM)`.

### Families 011, 012, 021, 026, 028, and 029

These concern prime-factor statistics, smooth shifted integers, coprime
gaps, large prime gaps, Gaussian-prime graph components, or primitive roots.
Their conclusions do not estimate the signed binary prime covariance.

## 4. Harmonic-analysis and phase candidates

### Families 075, 079, 082, 083, and 086

These prove Fourier convergence, restriction/local smoothing, and bilinear
or trilinear Hilbert-transform boundedness.  They are coefficient-uniform
boundedness theorems.  Such a theorem can route an already small arithmetic
connector, but the centered rank-one projection obstruction shows that
boundedness, positivity, centering, and high traces alone create no decay.
Family 082's strongest applicable mixed-trace mechanism is audited in
`openai-mixed-trace-zero-label-obstruction.md`.

### Families 130, 179, and 266

These concern fast exact Fourier computation, circulant Hadamard/Barker
classification, and finite dimension-six Fourier certificates.  They give
algebraic or algorithmic information, not a uniform estimate for the prime
Fourier square phase.

### Family 325: complete Crouzeix

This is the strongest corpus theorem that genuinely retains complex phase.
The cyclic model reduces it to the worst Fourier frequency; the nilpotent
shift model reduces it to the Cauchy coefficient bound.  Moreover

`lim_n w(A^(tensor n))^(1/n)=||A||`.

The detailed proof is in `openai-crouzeix-fixed-target-audit.md`.

## 5. Tensor, probability, and Euclidean candidates

### Family 238: Thorp shuffle

Signed tensor-density and diagram budgets exploit independent random switch
structure.  They can pay routing entropy after a small connector is exposed,
but the deterministic prime channel has no corresponding switch law.  The
exact transfer and centered-projection obstruction are in
`openai-mixed-trace-zero-label-obstruction.md`.

### Family 379: Euclidean tensor geometry

The Euclidean prices correctly account for shared labels and tensor-network
routing.  Ordinary Strassen restriction is invariant under multiplication
by a nonzero scalar, so it cannot recover the absolute Li--Liu norm.  The
contractive replacement is scale-sensitive, but the complete order-two
classification consists only of Schatten powers, rank, and the operator
norm boundary.  It introduces no arithmetic cancellation.

Other corpus occurrences of tensor categories, quantum tensor networks,
spectral gaps, heat traces, or geometric spectra concern different objects
and lack an exact map to `T_N` or `H_N^G`.

## 6. Coverage conclusion

The corpus contributes three genuine components:

1. family 007 supplies fixed-affine parity breaking and a very small growing
   shift window;
2. families 082 and 238 supply dimension-free closure/entropy mechanisms
   after an arithmetic connector exists;
3. families 325 and 379 supply phase-aware or Euclidean operator routing,
   but their tensor-regularized scalar prices reduce to known norms.

None supplies the every-even-`N`, phase-sensitive two-prime covariance
required by the exact critical compression.  This is a coverage statement,
not a claim that the missing arithmetic theorem is impossible.

## 7. Verification

`verify_openai_corpus_coverage.py` checks the authoritative commit recorded
in the package, the 730 manuscript links, the 375 family headings, and the
presence of every candidate family listed above.
