# Automorphic Inverse-L Relative Trace Route

## 1. Why the Mobius legs are not arbitrary on the spectral side

Let `f` be an unramified GL(2) Hecke eigenform with trivial central
character and normalized eigenvalues `lambda_f(n)`.  For `Re(w)>1`,

`D_f(w)=sum_(n>=1) mu(n)lambda_f(n)n^(-w)`            `(AIL1)`

has local factor

`D_(f,p)(w)=1-lambda_f(p)p^(-w).`                    `(AIL2)`

On the other hand,

`L_p(w,f)^(-1)=1-lambda_f(p)p^(-w)+p^(-2w).`         `(AIL3)`

Therefore the exact factorization is

`D_f(w)=L(w,f)^(-1) C_f(w)`,                         `(AIL4)`

with

`C_(f,p)(w)=[1-lambda_f(p)p^(-w)]`

`             /[1-lambda_f(p)p^(-w)+p^(-2w)]`

`          =1-p^(-2w)L_p(w,f).`                     `(AIL5)`

The finitely many ramified primes produce an explicit finite Euler factor.
If `|alpha_f(p)|,|beta_f(p)|<=p^theta` with `theta<1/2`, then `(AIL5)` and
the Satake expansion show

`C_(f,p)(w)=1+O(p^(-2 Re(w)))`                       `(AIL6)`

uniformly on closed substrips `Re(w)>1/2`.  Hence `C_f(w)` is absolutely
convergent there.  This is a genuine structural gain over an arbitrary
coefficient vector: a Mobius-Hecke transform is an inverse automorphic
L-value times a harmless Euler product.

## 2. Dyadic spectral transform

For a smooth compactly supported `W`, the long Mobius leg occurring after
a Kuznetsov or determinant expansion is

`A_f(X;s)=sum_n mu(n)lambda_f(n)n^(-s)W(n/X).`       `(AIL7)`

Mellin inversion gives, initially on an absolute line,

`A_f(X;s)=1/(2pi i) int_(z)`

`  [C_f(s+z)/L(s+z,f)] X^z W_hat(z) dz.`             `(AIL8)`

Thus a coefficient-sensitive spectral expansion *could* turn a long
Mobius leg into an inverse GL(2) L-value.  Schematically, the desired rebuilt
relative trace would have the form

`RT=sum_f h(f)/L(1,Ad f)`

`   *A_f(X;s) conjugate(A_f(X;t)) *B_f(q,H),`         `(AIL9)`

where `B_f(q,H)` contains the determinant-lift/Poisson-frequency transform.
The diagonal, Eisenstein residues and the exact dual AFE diagonal must be
removed before estimating `(AIL9)`.

This schematic form is not produced by Pascadi's Theorem 5.3 as stated.
There, Poisson summation absorbs both smooth determinant variables into
`K_(d,h)` and Corollary 4.9 sees only the two arbitrary coefficient legs.
The proof then uses amplification and Cauchy--Schwarz rather than retaining
a common form `f` with the product in `(AIL9)`.  See
`pascadi-spectral-variable-incidence-audit.md`.

## 3. The required new spectral input

The ordinary spectral large sieve bounds `(AIL9)` after replacing
`A_f(X;s)` by an arbitrary Hecke polynomial of the same `l2` norm.  That is
the flat estimate already recorded in
`rectangular-mobius-kloosterman-relative-trace.md`; it cannot recover the
missing factor `H=X/q^(1/2)`.

To use `(AIL4)`, one must first derive a centered negative-moment relative
trace before the coefficient-sensitive information is lost.  Conditional
on that missing derivation, a sufficient target has the following form:

`(AIL-RT)  RT_centered << q^(-omega+epsilon)`

after the natural Kuznetsov normalization, uniformly for

`Re(s)=Re(t)=1/2+eta`, `X=q^rho`,                    `(AIL10)`

with a saving `omega>0` independent of sufficiently small fixed `eta`, and
with the two rectangular frequency variables retained rather than merged
by absolute values.

Equivalently, after inserting `(AIL8)`, one needs a conductor-uniform
negative second moment of `L(1/2+eta+it,f)` coupled to the signed Bessel
kernel `B_f(q,H)`.  An uncoupled upper bound for

`sum_f |L(1/2+eta+it,f)|^(-2)`                       `(AIL11)`

is not by itself enough: the entire `H` gain must come from correlation
with the centered determinant transform.

Dirichlet GRH does not imply the needed zero-free statement for these
automorphic GL(2) L-functions.  Assuming automorphic GRH would justify
moving `(AIL8)` to the line `Re(s+z)=1/2+eta`, but would still leave the
quantitative centered trace `(AIL-RT)` to prove.

## 4. Relation to the 2026 Pascadi and Blomer--Pascadi results

Pascadi's Theorem 4.7 is a proved arbitrary-coefficient Kloosterman-fraction
bound using a Kuznetsov formula and a level-averaged exceptional-spectrum
large sieve.  Blomer--Pascadi obtain new fixed-modulus Kloosterman-sum
bounds through nonabelian and quadratic characters.  Neither theorem
states `(AIL-RT)` or exploits the inverse-L factorization `(AIL4)`.

Pascadi's Theorem 5.1 reaches the exponent `207/389` for a continuous
`t`-aspect zeta moment twisted by an arbitrary Dirichlet polynomial.  It is
not a theorem for the fixed-conductor primitive Dirichlet-character family:
the latter additionally requires primitive projector layers, composite
conductors, four independent shifts, and the character-family dual AFE.
The local Theorem 4.7 can be reused, but the `207/389` conclusion cannot be
copied into the primitive `2/2` Ratios problem without a new reduction.

This identifies a non-elementary research target that genuinely uses the
special Mobius data.  It is not a proof of `(AIL-RT)` or of the projected
Li--Liu hypothesis.

## 5. Primary sources and verification

- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917v1, Theorems 4.1, 4.7 and 5.1,
  `https://arxiv.org/abs/2611.34917`.
- V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via
  quadratic characters*, arXiv:2607.24311v1, Theorems 1.1 and 1.6,
  `https://arxiv.org/abs/2607.24311`.

`verify_automorphic_inverse_l_factorization.py` checks the local identity,
the Hecke recurrence expansion, finite Euler products, and the predicted
absolute convergence of the correction product on sample vertical lines.
