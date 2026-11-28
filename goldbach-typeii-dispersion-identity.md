# Exact expansion of the Goldbach Type-II form

## 1. Start before any triangle inequality

For fixed even `N`, write `x=N-2` and suppress smooth weights.  For a dyadic
interval `M<n<=2M`, the inner sums in the parity-sensitive form are

\[
 T_m=\sum_{\substack{M<n\le2M\\mn\le x}}
       \gamma_C(n)\mu(mn)\Lambda(N-mn).                 \tag{1.1}
\]

The use of the full von Mangoldt function instead of the prime-only function
adds only the explicitly separable prime-power terms.  Because every `T_m` is
real,

\[
 \sum_m|T_m|=
 \sup_{|\varepsilon_m|\le1}\sum_m\varepsilon_mT_m.      \tag{1.2}
\]

At the supremum one may take `epsilon_m=sign(T_m)`.  Thus the outer absolute
value becomes arbitrary bounded coefficients.  A valid estimate must be
uniform in these coefficients.

## 2. Moebius--logarithm expansion

First, the parity coefficient itself has an exact useful separation.  Since
`gamma_C(n)=sum_{d|n,d<=C} mu(d)`, one has for every `m,n`

\[
 \mu(mn)\gamma_C(n)=
 \mu(m)\!\sum_{\substack{dr=n,\ d\le C\\
                    (d,r)=1,\ (m,dr)=1}}
       \mu(r)\mu^2(d).                                  \tag{2.1}
\]

For squarefree pairwise-coprime variables this follows term by term from
`mu(n)mu(d)=mu(r)`; all other cases vanish on both sides.  Thus `d` is a small
variable, while the uncancelled parity sign is concentrated on `r`.

Use the exact convolution identity

\[
 \Lambda(t)=\sum_{ab=t}\mu(a)\log b.                    \tag{2.2}
\]

Substitution in (1.2) gives

\[
 \mathcal S_N(\varepsilon;M,C)
 =\sum_{\substack{m,n,a,b\ge1\\mn+ab=N\\M<n\le2M}}
   \varepsilon_m\gamma_C(n)\mu(mn)\mu(a)\log b,        \tag{2.3}
\]

with the original smooth weights restored as functions of `mn/x`.  Equation
(2.3) is exact.  It exposes the additive four-variable surface

\[
                       mn+ab=N.                         \tag{2.4}
\]

This is the first representation in the route that both retains parity and
contains a natural reciprocal phase.

Using (2.1) also gives the exact five-variable form

\[
 \sum_{\substack{m,d,r,a,b\ge1\\dmr+ab=N\\
                  d\le C,\ M<dr\le2M}}
 \varepsilon_m\mu(m)\mu^2(d)\mu(r)\mu(a)\log b,        \tag{2.5}
\]

with `(d,r)=(m,dr)=1`.  This is a more useful starting point for dyadic
analysis because `d` is bounded by the short truncation parameter.

For fixed `m,a` with `(a,m)=1`, equation (2.4) implies

\[
 n\equiv N\overline m\pmod a,
 \qquad
 b\equiv N\overline a\pmod m.                           \tag{2.6}
\]

The congruences in (2.6) identify a candidate reciprocal phase.  If the
remaining arithmetic coefficient can first be separated from a long variable,
Poisson summation in that variable would produce nonzero frequencies of the
schematic form

\[
 e\!\left(\frac{hN\overline a}{m}\right)
 \quad\hbox{or}\quad
 e\!\left(\frac{hN\overline m}{a}\right),              \tag{2.7}
\]

which are incomplete Kloosterman fractions.  This is only a candidate entry
point, not yet a completed transformation: eliminating `b` leaves
`n=(N-ab)/m`, so the coefficient `mu(n) gamma_C(n)` still depends arithmetically
on the variable one would like to Poisson-sum.  A further identity or a
dispersion step must separate that dependence without taking absolute values.

## 3. Coprimality split

The inverses in (2.6) require a gcd split.  Put `g=(a,m)`, `a=ga'`, and
`m=gm'`.  Equation (2.4) implies `g|N`.  Hence

\[
 \mathcal S_N=\sum_{g\mid N}\mathcal S_{N,g},           \tag{3.1}
\]

where `(a',m')=1` inside each piece and

\[
 g(m'n+a'b)=N.                                          \tag{3.2}
\]

This is favorable compared with an unrestricted gcd: only divisors of the
fixed target occur.  Nevertheless, the number and sizes of these divisors must
be handled uniformly; replacing the divisor sum by `tau(N)` is acceptable only
if the final logarithmic budget can absorb it.

The original factor `mu(mn)` also forces `(m,n)=1` and both variables
squarefree.  These restrictions should be retained until after the reciprocal
phase is formed.  Dropping them by absolute values would erase the new parity
input.

## 4. Why the naive Cauchy step is circular

If Cauchy--Schwarz is applied to (1.1) before (2.1), its expansion contains

\[
 \sum_m \Lambda(N-mn_1)\Lambda(N-mn_2).                 \tag{4.1}
\]

For `n_1!=n_2` this is a prime-pair correlation with a varying shift; for
`n_1=n_2` it is a diagonal second moment.  No available consequence of
Dirichlet GRH supplies the required uniform bound for the off-diagonal part.
Estimating (4.1) directly therefore reintroduces the binary-prime problem.

The required order of operations is instead:

1. dualize the outer absolute value as in (1.2);
2. expose the `mu` signs and use (2.1);
3. split gcds exactly;
4. apply dispersion or Poisson while the reciprocal phases are still present;
5. use Cauchy only at the level where a spectral large sieve can average the
   resulting Kloosterman family.

## 5. Remaining analytic lemma

After a successful separation of the residual `mu(n) gamma_C(n)` dependence, a
useful lemma would have to control sums resembling

\[
 \sum_{m\asymp R}\alpha_m
 \sum_{a\asymp A}\beta_a
 e\!\left(\frac{hN\overline a}{m}\right),              \tag{5.1}
\]

where `alpha_m` includes the arbitrary dual coefficient and squarefree/Moebius
weights, `beta_a` includes `mu(a)`, and the ranges are constrained by
`mn+ab=N`.  A generic Weil bound term by term is not enough: it loses the outer
modulus average.  The needed saving must come from a bilinear or spectral norm
that is uniform in `N` and in the bounded coefficients `alpha_m`.

Equation (5.1) is schematic.  Neither the separation leading to it nor the
endpoint errors have yet been proved.  The immediate next task is to test
Vaughan/Heath--Brown decompositions and dispersion duality to determine whether
that separation can be achieved in admissible ranges.  Only then can explicit
parameter inequalities be compared with a spectral large sieve.

## 6. Verification

`verify_typeii_dispersion_identity.py` checks (2.1), (2.2), the duality identity
(1.2), and the gcd implication `g|N` by exact integer coefficient vectors of
formal prime logarithms.  It does not estimate (5.1).
