# Fixed-Modulus Hybrid Fourth-Moment Audit

## 1. The nearby theorem has the correct family size

Bui and Heath-Brown prove, uniformly for `q,T>=2`, an asymptotic of the
shape

`sum_(chi mod q)^* int_0^T |L(1/2+it,chi)|^4 dt
 = C(q) phi^*(q) T (log(qT))^4 + O(qT(log(qT))^(7/2))`. `(H4-L)`

Thus a fixed-modulus character-height family can have fourth moment of its
natural cardinality `qT`, up to logarithms.  This is important evidence
against treating the factor `B^2=(qT)^2` in the Li--Liu low-amplitude
reconstruction as inevitable.  It is not, however, the estimate
`(LL-FLAT)`: `(H4-L)` concerns central values of complete `L`-functions,
not the exact model-centered prime exponential field.

Young's fixed-prime-modulus central-value theorem and the later general-
modulus fourth-moment results have the same favorable character-family
scale at `T=O(1)`.  The asymptotic large sieve instead averages conductors;
its modulus average cannot be specialized to the prescribed Li--Liu
modulus without a new de-averaging theorem.

## 2. Why the functional-equation length matters

Let

`D_L(t,chi)=sum_(n<=L) a_n chi(n)n^(-it)`.

Squaring before applying a hybrid second-moment inequality gives

`D_L(t,chi)^2=sum_(m<=L^2)b_m chi(m)m^(-it)`,
`b_m=sum_(uv=m)a_ua_v`.                              `(H4-SQ)`

The standard hybrid large-sieve scale for this squared polynomial is

`sum_chi int_(interval T)|D_L(t,chi)|^4dt
 <<(qT+L^2) sum_(m<=L^2)|b_m|^2 polylog(qTL)`.        `(H4-HLS)`

Consequently the family-size term `qT` dominates only in the
functional-equation range

`L^2<=qT`, equivalently `L<=sqrt(qT)`.                `(H4-FE)`

An approximate functional equation for `L(1/2+it,chi)` has precisely this
square-root conductor length, which is why `(H4-L)` can live at the flat
`qT` scale.  This mechanism does not apply to an arbitrary polynomial of
length much greater than `sqrt(qT)`.

## 3. Substitution of the Li--Liu parameters

On the prescribed denominator cell used by the Goldbach projector,

`q=N`, `T asymp X/N^2`, `B=qT asymp X/N`.             `(H4-P)`

The prime field entering the explicit formula has physical length
`L asymp X`.  Hence

`L/sqrt(qT) asymp sqrt(NX)`,
`L^2/(qT) asymp NX`.                                 `(H4-GAP)`

The generic fourth-moment route is therefore governed by its polynomial-
length term `X^2`, not by the family-size term `B=X/N`.  At `X=N^j` the
length-to-conductor ratio in `(H4-GAP)` is `N^(j+1)`.  The fixed-modulus
hybrid fourth moment of `L`-values does not remove this term because the
prime field has no matching length-`sqrt(qT)` approximate functional
equation.

This obstruction is independent of the separate `B^2` coherent
reconstruction loss in `li-liu-fixed-denominator-terminal-gap.md`.  A proof
must beat both generic steps simultaneously by exploiting the exact
centered von-Mangoldt/Goldbach structure.

## 4. The observable mismatch on the zero side

The desired `(ZCAR)` controls the low additive-frequency density of the
connected quadratic explicit-formula field.  Its atoms contain cross-
character zero combinations and weights coming from `-L'/L`, smoothing and
the exact `D_N+K_N` subtraction.  In contrast, `(H4-L)` is an unlocalized
positive fourth moment of `L` itself.  It supplies none of the following:

1. a logarithmic-derivative or prime-coefficient fourth moment;
2. the exact common/Wick subtraction defining the connected field;
3. localization of the resulting measure in quotient frequency;
4. cross-character phase cancellation after pair-label erasure;
5. the Hilbert-valued target/split lift needed by `(PFBDH)`.

The short-window unshared-zero theorem of Banks--Loftus is also differently
quantified: it is a twisted first discrete moment over zeros of one fixed
`L(s,chi_0)`.  It separates distinct characters but does not bound the
connected four-zero combinations or their moving low-frequency Carleson
mass.

## 5. Gao--Zhao's power saving and the ratios barrier

Gao and Zhao prove a particularly relevant 2025 refinement for
`q=q_0^(n_0)`, where `q_0` is an odd prime and `n_0>=50`.  For primitive even
characters they evaluate

`sum_chi^+ L(1/2+alpha,chi)L(1/2+beta,chi)
            L(1/2+gamma,bar chi)L(1/2+delta,bar chi)
            chi(a)bar(chi(b))`                       `(H4-GZ)`

with six explicit main terms and error

`q^epsilon (ab)^7 product_u(1+|u|)^4
 [q^(1-1/576)+q^(1-1/n_0)]`.                         `(H4-GZE)`

The odd-character case is analogous.  This is genuinely at the right family
precision: for bounded shifts and twists, `(H4-GZE)=o(q)`.  Their proof also
separates the `m=n mod q` and `m=-n mod q` progressions and uses Voronoi,
Kuznetsov and a Kloosterman large sieve, so it is direct evidence that a
fixed-modulus parity-sensitive power saving is analytically possible.

It still does not imply the Goldbach covariance.  Differentiating `(H4-GZ)`
in its shifts produces moments of `L^(r)(s,chi)`, not moments of the
logarithmic derivative `L'/L`.  The latter supplies the von Mangoldt
coefficients in the explicit formula.  Passing from `L'` to `L'/L` requires
reciprocal `L`-factors and uniform control near zeros, exactly the negative-
moment/ratios input absent from a positive fourth moment.  In addition,
`(H4-GZ)` covers high powers of one odd prime, whereas the Goldbach conductor
is an arbitrary even target and includes imprimitive layers.

There is also a severe twist-length barrier inside the printed theorem.
For bounded shifts its hypothesis `(ab)^7<<q^(1/576-epsilon)` permits at
most

`ab<<q^(1/4032-epsilon)`.                             `(H4-GZL)`

If a fourth-moment mollifier expansion places two length-`L` factors on the
two twist sides, the safe consequence is only `L<<q^(1/8064-epsilon)`.
This is far below the square-root-conductor reciprocal polynomial needed to
combine with `L'` and recover a length-`q` von Mangoldt field.  Thus the
power-saving error cannot be reused with a long enough mollifier under the
current uniformity range.

Thus the exponent in `(H4-GZE)` clears the numerical family threshold, but
the operation needed to change observables is not shift differentiation; it
is a differentiated ratios theorem.  Gou--Wang--Xu obtain Goldbach only
after assuming precisely such a uniform ratios formula.

Primary sources:

- P. Gao and L. Zhao,
  [Twisted fourth moment of Dirichlet L-functions to a fixed modulus](https://arxiv.org/abs/2507.18186).
- H. Gou, V. Y. Wang and M. W. Xu,
  [Landau's problems through ratios of L-functions](https://arxiv.org/abs/2611.18825).

## 6. Exact new theorem isolated by the comparison

The fixed-modulus literature proves that flat character-height fourth
moments are possible for functional-equation-length objects.  To transfer
that phenomenon to Goldbach one needs a prime-field analogue with the long
polynomial-length term removed after exact centering:

`I_lo^centered(q,T,Y)
 <<qT Y^4/X polylog(X)`,                              `(LL-FLAT)`

uniformly at the prescribed `q=N`, together with the target/split vector
lift.  Equivalently, one needs the principal-angle estimate `(LE-ANG)` for
the arithmetic pair-label subspace, or the connected zero Carleson law
`(ZCAR)`.  None of the audited fixed-modulus fourth-moment theorems states
this implication.

Thus the literature search narrows the frontier but does not close it:
the right scale is known for the wrong observable and the wrong effective
length.

## 7. Primary sources and verification

- H. M. Bui and D. R. Heath-Brown,
  [A note on the fourth moment of Dirichlet L-functions](https://arxiv.org/abs/0903.4008).
- M. P. Young,
  [The fourth moment of Dirichlet L-functions](https://arxiv.org/abs/math/0610335).
- B. Conrey, H. Iwaniec and K. Soundararajan,
  [Asymptotic Large Sieve](https://arxiv.org/abs/1105.1176).
- W. Banks and K. Loftus,
  [Unshared zeros of Dirichlet L-functions](https://arxiv.org/abs/2607.22930).

`verify_fixed_modulus_hybrid_fourth_moment_audit.py` checks the squaring
length, the square-root-conductor threshold, the Li--Liu parameter ratios
and the Gao--Zhao twist/mollifier exponents.
