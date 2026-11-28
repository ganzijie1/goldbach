# Hecke Linked-Ratio Coefficient Compression

## 1. Exact local quotient

Let `f` be a normalized GL(2) Hecke eigenform, unramified at `p`, with

`L_p(w,f)^(-1)=1-lambda_p p^(-w)+p^(-2w).`           `(HLR1)`

Put `x=p^(-a)` and `r=p^(a-s)`, so `p^(-s)=rx`.  The local quotient is

`L_p(a,f)/L_p(s,f)`

` =[1-lambda_p r x+r^2x^2]`

`   *sum_(k>=0)lambda_f(p^k)x^k.`                    `(HLR2)`

Write its coefficient of `x^k` as `c_p(k)`.  The Hecke recurrence

`lambda_f(p^k)=lambda_p lambda_f(p^(k-1))`

`                 -lambda_f(p^(k-2))`               `(HLR3)`

gives

`c_p(0)=1`,

`c_p(1)=(1-r)lambda_p`,                              `(HLR4)`

and, for `k>=2`,

`c_p(k)=(1-r)[lambda_f(p^k)-r lambda_f(p^(k-2))].`  `(HLR5)`

Thus every nonconstant local coefficient contains the exact linked factor
`1-p^(a-s)`.  This is the GL(2) counterpart of the linked Dirichlet-ratio
coefficient in `linked-ratio-coefficient-compression.md`.

## 2. Critical-line square norm

Assume

`Re(a)=1/2`, `Re(s)=1/2+eta`, `eta>0`.                `(HLR6)`

Then `|x|=p^(-1/2)`, `|r|=p^(-eta)<=1`, and
`|1-r|<=2`.  Kim--Sarnak gives

`|lambda_f(p^k)|<=(k+1)p^(k theta)`, `theta=7/64`.   `(HLR7)`

Equations `(HLR4)--(HLR7)` imply

`sum_(k>=0)|c_p(k)x^k|^2`

` <=1+C|lambda_p|^2/p+O(p^(-2+4theta)).`             `(HLR8)`

The remainder is summable because

`2-4theta=25/16>1.`                                  `(HLR9)`

The only nonsummable-looking term is the Rankin--Selberg prime term.
Standard Rankin--Selberg comparison at `1+1/log X` gives, uniformly up to
the usual conductor epsilon loss,

`sum_(p<=X)|lambda_p|^2/p<<log log X+epsilon log C(f).` `(HLR10)`

Consequently the multiplicative quotient coefficients defined by

`L(a,f)/L(s,f)=sum_n c_f(n;a,s)`                     `(HLR11)`

in an initial absolute half-plane, and then coefficientwise by `(HLR2)`,
satisfy the truncated estimate

`sum_(n<=X)|c_f(n;a,s)|^2`

` <<_(epsilon,eta)(C(f)X(1+T))^epsilon`              `(HLR12)`

on logarithmic-height boxes.  Ramified primes contribute only the standard
finite conductor factor.  The estimate is uniform in the imaginary
difference of `a,s`; no false approximation `1-p^(a-s)approx eta log p`
is used.

## 3. Conditional consequence for a rebuilt relative trace

The previous inverse-L module treated the long Mobius-Hecke polynomial as

`C_f(s)/L(s,f)`                                      `(HLR13)`

before accounting for the smooth numerator leg.  If a new Kuznetsov/Bessel
transform were arranged so that a Hecke numerator polynomial remained on
the same spectral form, the numerator and reciprocal legs should be linked
before Cauchy--Schwarz:

`L(a,f) C_f(s)/L(s,f).`                              `(HLR14)`

Equation `(HLR12)` shows that this candidate linked coefficient vector has only
conductor-epsilon square mass.  With both sides linked, the prospective
spectral object is an automorphic `2/2` ratios relative trace, not a bare
negative second moment.

This compatibility does **not** occur automatically in Pascadi's proof of
the determinant theorem.  In Theorem 5.3, Poisson summation eliminates the
two smooth determinant variables into the kernel `K_(d,h)` before Corollary
4.9 is applied; only the two arbitrary coefficient variables `u,v` remain
in the Kloosterman fraction.  The original Dirichlet-character AFE is not
an automorphic AFE for the later Kuznetsov form `f`.  Thus `(HLR14)` is a
design target for a rebuilt pre-Cauchy relative trace, not a consequence of
the existing determinant formula.  See
`pascadi-spectral-variable-incidence-audit.md`.

This does not yet prove the needed relative trace.  Three points remain:

1. a new pre-Cauchy spectral formula must first leave a Hecke numerator
   polynomial on the same form as the Mobius-Hecke polynomial; Pascadi's
   current variable incidence does not do this;
2. the Kuznetsov diagonal, Eisenstein residues and dual AFE diagonal must
   be subtracted before taking absolute values;
3. a power saving in the centered automorphic-ratios trace is still needed.

Ordinary Strassen spectral points can propagate the epsilon-norm linked
vectors after this assembly, but they do not prove the centered trace
estimate.  No primitive Dirichlet `2/2` Ratios asymptotic or projected
Li--Liu hypothesis is claimed.

## 4. Sources and verification

The local algebra uses only the standard GL(2) Euler factor and Hecke
recurrence.  The uniform exponent `theta=7/64` is the Kim--Sarnak bound;
the square-norm step uses the standard Rankin--Selberg Euler product for
`L(w,f x bar(f))=zeta(w)L(w,Ad f)`.

`verify_hecke_linked_ratio_compression.py` checks `(HLR2)--(HLR5)` on
symbolic coefficient grids, the exact linked factor, the convergence
exponent `(HLR9)`, and finite Euler-product square norms for tempered and
Kim--Sarnak-sized sample data.
