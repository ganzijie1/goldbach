# Mobius Reciprocal Fourier-Support Audit

## 1. Exact one-swap coefficient

Work first where every Dirichlet series is absolutely convergent. In the
primitive ratio

`L(a,chi)L(b,bar(chi))/[L(s,chi)L(t,bar(chi))]`,          `(MFS1)`

swap the second numerator by its functional equation and expand the four
Dirichlet series. Up to the archimedean and conductor factors, one obtains

`sum_(m,n,r,l>=1) mu(r)mu(l)`

` *m^(-a)n^(b-1)r^(-s)l^(-t)`

` *chi(mnr)bar(chi)(l) tau(bar(chi))`.                   `(MFS2)`

The Gauss identity and the primitive conductor decomposition produce the
one-swap phase

`e(mnr bar(l)/q)`.                                      `(MFS3)`

In particular, the inverse variable is not a smooth numerator variable. Its
dyadic coefficient is

`beta_l=mu(l) l^(-t) W(l/L) 1_((l,q)=1)`,              `(MFS4)`

where `W` may be smooth but `mu(l)` is not.

This distinction is present before analytic continuation. Continuing the
ratio or smoothing the dyadic cutoff does not remove the Mobius factor.

## 2. What finite Fourier completion actually gives

For any coefficient sequence, finite completion is exact:

`sum_l beta_l e(c m bar(l)/q)`

` =q^(-1) sum_(h mod q) betahat(h) S(cm,h;q)`,           `(MFS5)`

`betahat(h)=sum_l beta_l e(-hl/q)`,                      `(MFS6)`

and Parseval gives

`sum_h |betahat(h)|^2=q sum_l |beta_l|^2`.              `(MFS7)`

There is no general truncation of `(MFS6)` to `|h|<<q/L`. Smoothness of the
envelope `W` gives such decay only when the full coefficient being
transformed is a smooth sampled function. It does not survive multiplication
by an arbitrary sequence, and in particular does not follow for `(MFS4)`.

An exact counterexample already exists inside a smooth envelope. Let

`beta_l=W(l/L)e(h_0 l/q)`.                              `(MFS8)`

Then

`betahat(h)=What(h-h_0)`.                               `(MFS9)`

The Fourier packet can be centered at any residue `h_0`; no statement based
only on the smoothness of `W` can localize it near zero.

For the actual Mobius coefficient, direct finite diagnostics make the issue
visible rather than repairing it. With a smooth dyadic bump, exponent
`Re(t)=0.55`, and `L` near `2 sqrt(q)`, the fraction of Parseval energy outside
the nominal window `|h|<=ceil(q/L)` is approximately

- `0.9602` for `q=251`;
- `0.9810` for `q=509`;
- `0.9742` for `q=1021`.

These values are diagnostics only. The rigorous obstruction is the exact
translation identity `(MFS9)` and the absence of a theorem localizing
`(MFS4)`.

## 3. The full-frequency operator is flat

Let `q` be prime and

`C_q(u,h)=S(u,h;q)`, `u in F_q^*`, `h in F_q`.           `(MFS10)`

Orthogonality in `h` gives

`sum_h C_q(u,h) conjugate(C_q(v,h))`

` =q(q-1)` if `u=v`, and `-q` otherwise.                `(MFS11)`

Thus

`C_q C_q^*=q(q I-J)`.                                   `(MFS12)`

On the mean-zero `u`-space every singular value is exactly `q`; after the
completion factor `q^(-1)`, the full-frequency transform is exactly unitary.
The only smaller singular value is `sqrt(q)` in the constant direction.

Consequently one cannot restore a global saving by applying local
Kloosterman estimates to all frequency blocks and then invoking Parseval.
Without an additional coefficient-sensitive orthogonality between the
blocks, the full operator returns to the flat reciprocal-Fourier obstruction.

## 4. Correction to the completion polytope

Equations `(NC3)--(NC5)` in `nonabelian-completion-polytope.md` are exact.
The former statement `(NC6)`, and hence `(NC7)--(NC14)`, requires an extra
Fourier-localization hypothesis

`sum_(dist(h,0)>q^(1-lambda+o(1))) |betahat(h)|^2`

` <=q^(-A) sum_h |betahat(h)|^2`                         `(FL-beta)`

for sufficiently large fixed `A`. Hypothesis `(FL-beta)` is false for
arbitrary coefficients and is not known for the actual Mobius coefficient
`(MFS4)`; the diagnostics above point in the opposite direction.

The coefficient-sensitive Type-II estimates remain valid as estimates for
an individual frequency interval. They no longer constitute a proved global
region for the complete one-swap term until every frequency interval is
assembled without losing the local saving.

The corrected implication chain is therefore

`frequency-local block estimates + global signed block assembly`

` -> (CSMA-R) -> (NAA-R) -> (PCA-R)`.                   `(MFS13)`

The new global signed block assembly is part of `(PACM-R)`. It must retain
both the product convolution in `u=mnr` and the Mobius Fourier vector in
`h`; replacing either by an arbitrary vector returns the flat operator
`(MFS12)`.

## 5. Consequence for the current research frontier

The first unresolved step is earlier than the p-adic `Delta^*` count:

1. derive a coefficient-sensitive decomposition of the full Fourier vector
   `(MFS6)` into the Kloosterman ranges used by the local theorems;
2. preserve cancellation between those ranges and the exact
   diagonal/swapped subtraction;
3. only then apply an `ab`-shift and count deep polynomial-alignment strata.

Mellin smoothness controls variation in dyadic scale and complex shifts. It
does not imply additive Fourier localization of the Mobius sequence.
Strassen roots likewise preserve the flat singular value in `(MFS12)`.

## 6. Reference-integrity matrix

| Requirement | Source or identity | Evidence | Status |
|---|---|---|---|
| Identify the inverse-variable coefficient in the one-swap term | Dirichlet expansion plus one numerator functional equation | `(MFS1)--(MFS4)` | verified |
| Preserve exact finite completion and Parseval | finite Fourier inversion | `(MFS5)--(MFS7)` and verifier | verified |
| Justify short dual support for the actual coefficient | no theorem identified | counterexample `(MFS8)--(MFS9)` and Mobius diagnostics | contradicted |
| Determine the global completed operator scale | additive orthogonality | `(MFS10)--(MFS12)` and verifier | verified |
| Assemble all frequency blocks with actual Ratios weights | required new signed theorem | `(MFS13)` | not started |
| Count deep `Delta^*` strata after valid assembly | `(PACM-R)` | downstream target | not started |

## 7. Verification

`verify_mobius_reciprocal_fourier_support.py` checks Parseval, the exact
modulation/translation law, the three Mobius energy diagnostics, and the
full-frequency Gram identity and singular spectrum.
