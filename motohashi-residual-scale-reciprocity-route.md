# Motohashi Reciprocity at the Residual Scale

## 1. The published theorem at the correct short length

Let `q` be prime and let

`A(chi)=sum_(m<=M) a(m)chi(m)`                       `(MRS1)`

be supported on squarefree integers.  Blomer--Humphries--Khan--Milinovich
prove, for `M<=q^(1/4)`, the sharp positive bound

`sum_(chi mod q)|A(chi)|^2|L(1/2,chi)|^4`

` <<_(epsilon) ||a||_infinity (Mq)^(1+epsilon)`,     `(MRS2)`

with the coefficient norm understood in the homogeneous convention of their
statement and proof.  More importantly for the present problem, `(MRS2)` is
obtained from an exact non-Archimedean Motohashi reciprocity formula before
the dual spectral side is bounded.

For a dyadic critical Mobius polynomial

`a(m)=mu(m)m^(-1/2)W(m/M)`,                          `(MRS3)`

rescaling the proof from coefficients of size one contributes `M^(-1)`.
Thus the full positive moment has family scale `q^(1+epsilon)`, independently
of `M` up to the allowed range.  This is an energy estimate, not yet a
centered covariance estimate.

## 2. The exact dual geometry

After opening `|A(chi)|^2`, write

`m_1=d a`, `m_2=d b`, `(a,b)=1`.                     `(MRS4)`

Squarefree support makes `a,b` squarefree.  On a common dyadic block they are
comparable, and the Motohashi formula sends the character-family twist
`chi(a)bar(chi(b))` to Maaß, holomorphic and Eisenstein spectra whose levels
divide `ab`.  Hence

`level <=ab<=M^2`.                                   `(MRS5)`

The large prime `q` reappears on the dual side through a Hecke eigenvalue at
`q`, while the explicit polar/diagonal term is separated as `P_(a,b,q)`.
This is precisely the kind of phase-preserving level exchange that an
ordinary positive large sieve does not see.

In the proof of their twisted-fourth-moment theorem, absolute summation of
the dual spectra, followed by Cauchy--Schwarz, their level-averaged sixth
moment and a Kuznetsov estimate for the `q`-th Hecke eigenvalue, gives

`(q^(1/2)M^2)^(1+epsilon)(M+q^(1/4))`                `(MRS6)`

for the unnormalized spectral contribution.  Inserting `(MRS3)` gives the
centered spectral scale

`q^(1/2+epsilon) M(M+q^(1/4))`.                      `(MRS7)`

This estimate is obtained after the explicit Motohashi main term has been
separated.  It is therefore stronger information than the positive bound
`(MRS2)` whenever `M` is short.

## 3. Comparison with the first unresolved Ratios block

At the Pascadi endpoint in this package,

`X=q^(143/277)`, `H=X/sqrt(q)=q^(9/554)`.             `(MRS8)`

The residual length satisfies

`9/554<1/22<1/4`,                                    `(MRS9)`

so both the Gao--Wu--Zhao asymptotic range and the longer BHKM upper-bound
range contain `H`.  More decisively, `(MRS7)` at `M=H` is

`q^(1/2+18/554+epsilon)+q^(3/4+9/554+epsilon)`.      `(MRS10)`

The second term dominates, and relative to the family scale `q` it saves

`omega_M=1/4-9/554=259/1108`.                        `(MRS11)`

The dual levels are at most

`H^2=q^(9/277)`,                                     `(MRS12)`

so this saving is genuinely produced by a level exchange from the large
prime conductor to a very short dual family.  No unproved Ramanujan bound is
being inserted into `(MRS10)`; the cited proof uses its sixth-moment theorem
and Kuznetsov.

## 4. The missing exact bridge

Equation `(MRS10)` does **not** prove the projected Li--Liu hypothesis.  The
unresolved Ratios block still has two Mobius legs of length

`X=sqrt(q)H`,                                        `(MRS13)`

whereas the BHKM theorem accepts one square of a polynomial of length `M`.
The current Pascadi incidence map sends the smooth numerator variables into
the Poisson kernel and leaves the length-`X` reciprocal variables exposed.
Neither the Dirichlet functional equation nor Hecke multiplication replaces
those two variables by a single length-`H` polynomial: the latter instead
creates support `X^2=qH^2`.

The two available orders of applying the published theorems both fail as
black-box compositions:

1. **Motohashi before determinant/Poisson.**  A polynomial carrying either
   reciprocal Mobius leg has length `M=X=q^(143/277)>q^(1/4)`, outside the
   range of `(MRS2)` and `(MRS6)`.
2. **Motohashi after determinant/Poisson.**  Pascadi's exact incidence map
   leaves `u,v` of length `X` as the arithmetic coefficient legs.  The short
   variables `j,r` have length `H`, and their grouped product has length
   `H^2`, but they live inside the Kloosterman/Poisson kernel.  They are not
   a Dirichlet polynomial multiplying the original character-family
   `L`-values.  The BHKM character family has already disappeared.

Thus `(MRS10)` is a valid post-compression estimate, but the compression is
not obtained by merely interchanging two existing theorem calls.

Accordingly, the remaining bridge can be stated exactly.

`(SRC)  Centered_Ratios(X,q)`

`       =sum_r c_r Centered_Motohashi(H_r,q)+E`,      `(MRS14)`

where every `H_r<=q^(1/4-epsilon)`, the coefficients satisfy a bounded
`l1` or square-summable assembly estimate, the Motohashi polar terms match
the direct and swapped Ratios projections, and

`E<<q^(1-omega+epsilon)`                             `(MRS15)`

for some fixed `omega>0`.  If `(SRC)` is proved with `H_r` at the residual
scale, `(MRS7)--(MRS11)` already provide the necessary power saving for the
Motohashi pieces.  The main new theorem would then be an exact reciprocity
compression and main-term matching result, not a fresh fourth-moment bound.

There is a second, equivalent spectral formulation: retain the Mobius signs
when summing the exact dual spectra of levels `N<=H^2`, rather than applying
absolute values separately to every `(a,b)`.  This asks for a signed
`q`-Hecke cubic-moment covariance after the polar, Eisenstein and swapped
projections are removed.  It is a plausible engine for `(SRC)`, but it is
not stated in the cited paper.

## 5. Consequence for the research frontier

The residual exponent overlap is not merely a numerical coincidence:

1. Gao--Wu--Zhao show that an asymptotic short-polynomial theorem has enough
   nominal length for `H`, but its positive one-mollifier interface is wrong.
2. BHKM supply an exact spectral reciprocity whose centered dual remainder
   already has a fixed power saving at `H`.
3. The sole high-value obstruction is now the exact `X -> H` compression
   with direct/swapped main-term compatibility and without absolute-value
   loss over the resulting Motohashi blocks.

This is a conditional reduction and a theorem-design target.  No such
compression, fixed-conductor `2/2` Ratios asymptotic, or Goldbach conclusion
is claimed.

## 6. Primary source and verification

- V. Blomer, P. Humphries, R. Khan and M. B. Milinovich, *Motohashi's
  fourth moment identity for non-archimedean test functions and
  applications*, arXiv:1902.07042, Theorems 1, 2 and 4 and the proof of
  Theorem 4, `https://arxiv.org/abs/1902.07042`.
- P. Gao, X. Wu and L. Zhao, *The mollified fourth moment of Dirichlet
  L-functions*, arXiv:2509.24690, Theorems 1.1 and 1.2,
  `https://arxiv.org/abs/2509.24690`.

`verify_motohashi_residual_scale.py` checks the exact endpoint exponents,
the normalized spectral saving, the dual-level range and the squarefree
gcd decomposition on exhaustive finite grids.
