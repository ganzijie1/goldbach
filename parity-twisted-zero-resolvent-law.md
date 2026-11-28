# Parity-Twisted Zero-Resolvent Law

## 1. Exact character covariance

Let `N` be even and let `f,g` be compactly supported in `(0,1)`. Put

`A_chi(f;N)=sum_((n,N)=1)Lambda(n)chi(n)f(n/N)`.        `(1.1)`

Character orthogonality gives the exact identity

`1/phi(N) sum_(chi mod N)chi(-1)A_chi(f;N)A_(bar chi)(g;N)
 =sum_(m+n=N,(mn,N)=1)Lambda(m)Lambda(n)f(m/N)g(n/N)`. `(1.2)`

Indeed the character average is the indicator of `m=-n (mod N)`. The
support restriction `0<m,n<N` turns that congruence into the equality
`m+n=N`. Thus the fixed-total channel is a parity-twisted covariance over a
single, fixed conductor. This identity retains the square phase which is
lost by singular values and ordinary pair-correlation statistics.

## 2. GRH gives a zero representation, not cancellation

For a primitive nonprincipal character and a smooth compactly supported
weight, Mellin inversion and contour shifting give schematically

`A_chi(f;N)
 =-sum_(rho_chi)N^(rho_chi) f_tilde(rho_chi)+E_chi(f;N)`. `(2.1)`

Under Dirichlet GRH, `rho_chi=1/2+i gamma_chi`, so define the zero wave

`Z_chi,N(f)=sum_(gamma_chi)
 N^(i gamma_chi)f_tilde(1/2+i gamma_chi)`.              `(2.2)`

Then the leading nonprincipal part of (1.2) is `N` times a parity-twisted
covariance of `Z_chi,N(f)` and `Z_(bar chi),N(g)`. Principal, imprimitive,
Gamma and trivial-zero terms are explicit and must be retained in the local
model. GRH makes the phases in (2.2) unitary; it supplies no cancellation in
their fixed-conductor, parity-weighted covariance.

This separates two logically different inputs:

1. **location law:** GRH places every nontrivial zero on the critical line;
2. **anisotropic covariance law:** the phases and residues average with the
   singular-series main term after the parity twist.

Only the second input addresses the zero-label Goldbach channel.

## 3. Minimal scalar zero law

Let `C_N(f,g)` denote the left side of (1.2) after subtracting the exact
principal, imprimitive, Gamma and local-density terms. Define `(PTZR)` to be
the assertion that, for every fixed `f,g in C_c((0,1))`,

`C_N(f,g)=o(N S(N))`                                   `(PTZR)`

uniformly over sufficiently large even `N`.

Equivalently, after restoring the local term,

`sum_(m+n=N)Lambda(m)Lambda(n)f(m/N)g(n/N)
 =N S(N)int_0^1 f(u)g(1-u)du+o_(f,g)(N S(N))`.        `(3.1)`

The coprimality and proper-prime-power corrections are `o(N)` and do not
change the equivalence.

`(PTZR)` is strictly weaker in formulation than the full primitive-character
`2/2` Ratios Conjecture: it asks only for the twice-differentiated,
parity-projected covariance after integration against the Goldbach test
weights. It does not ask for a holomorphic four-shift formula on an open
polydisc.

## 4. Exact implication and remaining periodization

The compact product-weight theorem of Gou--Wang--Xu proves `(3.1)` from
Dirichlet GRH plus `RC_D(omega_D)` for any fixed `omega_D>0`. Conversely,
(1.2) and the explicit formula identify `(PTZR)` as the exact integrated
zero statistic used by that implication.

The weak Hardy--Littlewood compactness bridge now gives

`(PTZR) => ||H_N^G||_1=o(S(N))`,                       `(4.1)`

so `(PTZR)` proves the projected slow-S statement without an
operator-valued Ratios Conjecture. The proof uses uniform Selberg total
variation and trace-norm precompactness of the scaled central Hardy feature
family.

Full slow S requires more. On scales `X=N^j`, the Li--Liu residual contains
all target lines `m+n=kN` and difference lines `m-n=kN`, jointly centered
against `D_N+K_N`. Separate applications of `(PTZR)` cannot be summed in
absolute value. The needed extension is a **periodized parity-twisted
zero-resolvent local law** whose covariance matrix over all target cells has
the completely bounded energy `(PCB-RE)`. By the proved chain,

`periodized PTZR => (PCB-RE) => (RCTS) => slow S`.      `(4.2)`

This is the precise zero-spectral research target left after the marked
prime, forest, rank, collision, shared-label and boundary-Walsh branches are
removed.

## 5. Comparison with nearby zero statistics

- Ordinary pair correlation is mainly a scalar statistic of zero
  differences. It has neither the fixed-conductor parity twist nor the
  matrix-valued local-model subtraction in (4.2).
- A hybrid large sieve bounds the uncentered positive character Gram matrix.
  Subtracting the main-sized signed model from that upper bound is invalid.
- One-level density fixes weak spectral averages but permits an anisotropic
  covariance spike. It cannot imply an operator norm estimate.
- Lower bounds for negative moments show that inverse `L`-values are large
  enough on average; the required result is an asymptotic signed covariance,
  not a one-sided moment bound.

Primary sources:

- Gou--Wang--Xu, *Landau's problems through ratios of L-functions*:
  https://arxiv.org/abs/2611.18825
- Languasco--Zaccagnini, *The number of Goldbach representations of an
  integer*:
  https://arxiv.org/abs/1011.3198
- Gao, *Lower bounds for negative moments of Dirichlet L-functions to a
  fixed modulus*:
  https://arxiv.org/abs/2412.02080

## 6. Verification

`verify_parity_character_filter.py` checks the exact parity-twisted
orthogonality filter for every unit pair modulo the tested prime conductors
and verifies that support in `(0,N)` converts the congruence into `m+n=N` for
arbitrary deterministic endpoint weights.
