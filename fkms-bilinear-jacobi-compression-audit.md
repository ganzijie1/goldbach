# FKMS Bilinear Trace Bounds versus Jacobi Compression

## 1. Why this theorem is the closest published input

Fouvry--Kowalski--Michel--Sawin prove in the October 2026 revision of
*Bilinear forms with trace functions* that, for a bounded-complexity
middle-extension sheaf with irreducible nonsolvable geometric monodromy,
arbitrary `ell^2` coefficients satisfy a power-saving estimate for

`sum_(m in M) sum_(n~N) alpha_m beta_n K(m n^c)`.       `(FKJ1)`

For fixed `delta>0`, their simplified range is

`M,N>=q^delta`, `MN>=q^(3/4+delta)`.                   `(FKJ2)`

This is genuinely stronger than unweighted equidistribution and is exactly
the kind of coefficient-sensitive trace-function theorem sought in the
arithmetic-geometry catalog audit.  The issue is whether the connected
sixfold Kloosterman/Jacobi kernel has the one-dimensional monomial form in
`(FKJ1)`.

## 2. Exponent audit at the balanced length

Put `H=q^alpha`, `alpha=1/5`.

- Applying `(FKJ1)` to two original interval axes gives
  `MN=H^2=q^(2/5)`, below `q^(3/4)`.
- The FKMS trilinear theorem for `K(j^a m^b n^c)` is nontrivial when
  the product of two axes exceeds `q^(1/2+delta)`; two balanced axes
  again give only `q^(2/5)`.
- Pairing two original axes into each bilinear variable gives formal
  sizes `M=N=H^2` and `MN=H^4=q^(4/5)`, which passes the numerical
  threshold `(FKJ2)`.

The last line is tempting but invalid unless the sixfold correlation
descends to a trace function of one monomial in the two grouped products.

## 3. Exact non-descent of the sixfold kernel

For fixed `h_3,k_3`, write the unnormalized complete correlation

`C_q(h_1,h_2;k_1,k_2)`
` =sum_(t!=0) prod_(i=1)^3 K_q(t h_i) prod_(j=1)^3 K_q(t k_j)`. `(FKJ3)`

If the paired-axis shortcut were legitimate with grouped coordinates
`u=h_1h_2` and `v=k_1k_2`, then `(FKJ3)` would be constant on every fiber
of

`(h_1,h_2,k_1,k_2) -> (h_1h_2,k_1k_2)`.              `(FKJ4)`

It is not.  `verify_fkms_jacobi_compression_audit.py` expands each
Kloosterman sum in the cyclotomic basis over `F_7`, performs exact cyclic
convolutions, and finds two points in one fiber of `(FKJ4)` with distinct
correlations.  Equality is tested exactly: two integer coefficient vectors
give the same value at a primitive seventh root precisely when their
difference is a constant vector, by the cyclotomic polynomial
`1+X+...+X^6`.

The geometric reason is dimension.  Common scaling removes only one
coordinate from the six dilation labels, leaving five independent ratios.
A one-variable monomial trace function forgets four genuine moduli.  The
Tannakian invariant subtraction does not collapse those connected moduli.

## 4. Other FKMS statements

The paper's soft stratification theorem is highly relevant to classifying
exceptional tuples.  Its displayed multicorrelation proposition controls
a two-parameter complete sum outside varieties of dimensions at most
`3l/2` and `l`, and yields average square-root cancellation for shift boxes
of side `V>=q^(1/l)`.  This recovers the philosophy behind the five
Tannakian invariant contractions.

It still does not imply `(AGJ9)`.  The proposition averages unweighted
shift tuples and its analytic applications use a special one-dimensional
monomial or difference kernel.  `(AGJ9)` is the operator norm of a
five-modulus connected correspondence after compression by a dense Mellin
image of an interval.  Passing from the former to the latter requires a
multivariable, coefficient-sensitive version of the FKMS bilinear theorem.

The cubic toroidal moment application in the same paper also does not
resolve the issue.  It concerns averages of three Dirichlet `L`-values and
a bounded-complexity trace function

`K_(a,b,c)(u)=q^(-1)sum_(x^a y^b z^c=u)e_q(x+y+z)`,    `(FKJ5)`

whereas `(JCR3-mu)` contains a squared three-variable Jacobi phase,
arbitrary output energy and a short-support Mellin subspace.

## 5. A theorem that would transfer

A usable extension would be a **five-modulus connected bilinear theorem**.
After quotienting common dilation and removing the five-dimensional
`SL_2` invariant projector, it should bound a kernel `K_conn` on the
remaining ratio variety against separated `ell^2` coefficient tensors,
with a power saving once two grouped sides have total sizes exceeding
`q^(3/4+delta)`.  The coefficient tensors must be the actual pair-product
pushforwards of the interval/Mobius weights; replacing them by their
`ell^1` norms loses the original `q^(1/10)`.

This proposed theorem is stronger than the published FKMS result because
the kernel is genuinely multivariable.  The published theorem therefore
supplies the right analytic mechanism and monodromy hypotheses, but it
cannot be cited as a proof of `(AGJ9)`.

Primary source:

- Etienne Fouvry, Emmanuel Kowalski, Philippe Michel and Will Sawin,
  *Bilinear forms with trace functions*, arXiv:2511.09459v4, 16 October
  2026, especially Theorem 1.1, the Type I/II theorem, the trilinear
  theorem and the multicorrelation proposition.

