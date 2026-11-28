# Singular Determinant-Cone Self-Duality at the Conductor Prime

## 1. Exact Fourier transform of the singular cone

Let `p` be prime, let `e_p(x)=exp(2 pi i x/p)`, and put

`C_p={X in Mat_2(F_p):det X=0}`.                         `(SDC1)`

For the entrywise pairing define

`H_p(Y)=sum_(X in C_p)e_p(<Y,X>)`.                      `(SDC2)`

Inserting a determinant Lagrange multiplier and evaluating the two
bilinear Gaussian sums gives the exact formula

`H_p(Y)=p^3 1_(Y=0)+p^2 1_(det Y=0)-p`.                `(SDC3)`

Equivalently,

`H_p(0)=p^3+p^2-p`,

`H_p(Y)=p^2-p` if `rank Y=1`,

`H_p(Y)=-p` if `rank Y=2`.                             `(SDC4)`

Thus the singular determinant cone is Fourier self-dual, up to the mass
mode and the constant mode.  This is the conductor-prime counterpart of
the nonzero-fiber and valuation-one calculations in the preceding local
modules.

## 2. Four-leg functional equation

Let `a,b,c,d:F_p->C` vanish at zero and use the unnormalized transform

`hat a(r)=sum_x a(x)e_p(-rx)`,                         `(SDC5)`

and similarly for the other three sequences.  Define

`S_p(a,b,c,d)=sum_(mz-nl=0) a(m)b(n)c(l)d(z)`.         `(SDC6)`

Fourier inversion and `(SDC3)` give

`S_p(a,b,c,d)=p^(-1) A B C D+p^(-2) S_p(hat a,hat b,hat c,hat d)`, `(SDC7)`

where `A=sum a`, ..., `D=sum d`.  The constant `-p` branch disappears
because

`sum_r hat a(r)=p a(0)=0`,                            `(SDC8)`

and likewise on the other legs.  Hence the apparent factor `p^(-2)` in
the dual term is not a bound but an exact functional equation.  Applying
it in reverse yields

`S_p(hat a,hat b,hat c,hat d)=p^2 S_p(a,b,c,d)-p A B C D`. `(SDC9)`

The dual cone can therefore have precisely the `p^2` mass needed to
cancel the displayed local multiplier.

## 3. Equivalence with the character moment

Because all four variables in `(SDC6)` are nonzero, multiplicative
character orthogonality gives

`S_p(a,b,c,d)=1/(p-1) sum_(chi mod p)`

`  A(chi) D(chi) B(chi^(-1)) C(chi^(-1))`,            `(SDC10)`

with `A(chi)=sum_m a(m)chi(m)`.  Thus `(SDC7)` does not
replace the original Dirichlet-character family by a smaller spectrum.  It
is an additive Fourier realization of the same rank-one incidence.

In the Ratios geometry, the smooth AFE legs have length `P=sqrt(p)` and
the two reciprocal legs have length `X=sqrt(p)H`.  Formula `(SDC7)` leaves
the latter as full additive Fourier vectors; it performs no exact
`X -> H` compression.  Treating the full-rank eigenvalue `-p` in `(SDC4)`
as an independent `p^(-2)` saving is invalid, because the all-frequency
identity `(SDC8)` converts that branch back into the dual singular cone.

## 4. What can break the self-duality

The calculation rules out only the flat, single-prime Fourier shortcut.
A successful conductor-level argument must add structure not present in
`(SDC7)`, for example:

1. a non-flat Archimedean/adelic test whose two unipotent constant terms
   are removed before local Fourier inversion;
2. a relative trace formula coupling the determinant lift and the two
   Mobius legs before absolute values;
3. coefficient-compatible level--twist reciprocity that sends the large
   prime Hecke index to the level while preserving the two-leg `l2` norm;
4. a bilinear estimate for the dual cone using the actual Mobius sequence,
   stronger than Dirichlet GRH applied one character at a time.

This identifies why Han Wu's double-centered matrix-space distribution is
still relevant: the necessary gain, if true, must be global and centered,
not the norm of the flat local determinant projector.

No Ratios asymptotic, `(THCC)`, or projected Li--Liu hypothesis is claimed.

## 5. Sources and verification

- T. Taniguchi and F. Thorne, *Levels of distribution for sieve problems
  in prehomogeneous vector spaces*, arXiv:1707.01850, for the general use
  of finite-field Fourier transforms of prehomogeneous-vector-space
  discriminants, `https://arxiv.org/abs/1707.01850`.
- H. Wu, *On Motohashi's formula*, and the matrix-space formulation
  audited in `matrix-space-motohashi-wraparound-route.md`.

Formula `(SDC3)` is derived directly above rather than attributed to either
source.  `verify_singular_determinant_cone_self_duality.py` checks the full
Fourier transform in exact cyclotomic arithmetic for every dual matrix over
`F_2,F_3,F_5,F_7`, and checks `(SDC7)--(SDC9)` for thousands of nontrivial
four-leg integer tests.
