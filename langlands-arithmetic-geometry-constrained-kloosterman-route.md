# Langlands / Arithmetic-Geometry Constrained-Kloosterman Route

## 1. A geometric family that matches a shifted common spectrum

Let `q` be a prime, `e_q(x)=exp(2 pi i x/q)`, and

`K_q(a)=sum_(x in F_q^*) e_q(x^(-1)+a x)`.             `(LCG1)`

For `lambda!=0` and `h=(h_1,...,h_n)`, define the linearly constrained
inverse sum

`Sigma_n(h)=sum_(u_i in F_q^*, sum_i h_i u_i=-lambda)`
`                 e_q(sum_i u_i^(-1))`.                `(LCG2)`

Additive orthogonality gives the exact Lagrange-multiplier identity

`Sigma_n(h)=q^(-1) sum_(t in F_q) e_q(lambda t)`
`                         prod_(i=1)^n K_q(h_i t)`.      `(LCG3)`

Thus a product of Kloosterman traces with one common spectral parameter is
not merely analogous to an algebraic-geometric family: it is exactly the
Frobenius trace family `(LCG2)`.  For `n=2`, the reduction is explicit:

`Sigma_2(h_1,h_2)`
` =e_q(-(h_1+h_2)/lambda)K_q(h_1h_2/lambda^2)-1`.      `(LCG4)`

The common parameter `t` is the extra datum missing from the naive partial
completion in `partial-completion-incidence-collapse.md`.  A legitimate
shift or amplification that produces `(LCG3)` is therefore a concrete
candidate for `(SHIFT-HBK)`.

## 2. What arithmetic algebraic geometry proves

Ebadi constructs a top-weight lisse sheaf `W_n` over the `h`-parameter
torus whose Frobenius trace is `q Sigma_n(h)` minus explicit lower-weight
polynomials.  In the self-contained headline range `n>=4` and
`p>max(2,n)`, the connected geometric monodromy is

`G_geom^0(W_n)=SL_(r(n))`,
`r(n)=2^n-binomial(n,floor(n/2))`.                     `(LCG5)`

For odd characteristic, the fourth moment has the natural main scale

`sum_(h in F_q^n)|Sigma_n(h)|^4`
` =2 q^(3n-2)+O_n(q^(3n-2-delta(n)))`                 `(LCG6)`

in the stated moment range.  The proof uses the rank-two Kloosterman sheaf,
Deligne weights, local Fourier transform, middle convolution, a Cayley-
cubic stratification and Larsen's alternative.  This is a genuine
arithmetic-algebraic-geometric input, not an elementary exponential-sum
rewrite.

The large monodromy result has two useful consequences for the present
program:

1. generic parameter correlations have only the invariant tensors forced
   by the `SL` representation;
2. diagonal, pairing and lower-weight strata are geometrically identifiable
   and can in principle be matched to the Ratios direct/swapped model.

It does not state the incomplete, coefficient-weighted estimate required
by the Goldbach/Ratios block.

## 3. Why the fourth moment alone gives no coefficient saving

Let `a_h` be supported on `B` parameter points.  Holder and `(LCG6)` give

`|sum_h a_h Sigma_n(h)|`
` <=B^(1/4)||a||_2 q^((3n-2)/4+o(1)).`                `(LCG7)`

The pointwise Deligne bound gives instead

`|sum_h a_h Sigma_n(h)|`
` <=B^(1/2)||a||_2 q^((n-1)/2+o(1)).`                 `(LCG8)`

For the full parameter torus `B=q^n`, both exponents are exactly
`n-1/2`.  If `B=q^b` with `b<n`, the fourth-moment exponent exceeds the
pointwise exponent by `(n-b)/4`.  Therefore the published moment theorem
does not improve an arbitrary weighted short box.  Large monodromy and a
natural-scale positive moment cannot replace coefficient-sensitive
cancellation.

There is also a sharp logical obstruction to a uniform estimate for all
coefficient arrays: choosing `a_h=conjugate(Sigma_n(h))` aligns with the
trace family itself.  Any useful theorem must retain the independent,
separated arithmetic structure of the actual Mobius/interval weights.

## 4. The precise geometric estimate that would help

Normalize

`S_n(h)=q^(-(n-1)/2)Sigma_n(h)`.                      `(LCG9)`

After a valid shift/amplification, the desired input is a separated-weight
short-box theorem of the form

`sum_(h_i in I_i) prod_i a_i(h_i) S_n(h)`
` <<q^(-omega)(prod_i |I_i|)^(1/2) prod_i||a_i||_2`, `(LCG-A)`

for the specific dyadic Mobius, divisor and Poisson coefficient classes,
with some fixed `omega>0` on the balanced critical core.  The statement
must be made after subtracting the invariant/lower-weight strata that
correspond to the exact direct and swapped Ratios terms.

To turn `(LCG5)` into `(LCG-A)` one still needs:

1. a legitimate A-process, shift or relative-trace amplification that
   creates the common parameter `t` in `(LCG3)` while preserving at least
   two original interval axes;
2. bounded-conductor control of the sheaf after every dilation and Mellin
   parameter, and a classification of all exceptional pullback
   isomorphisms;
3. an incomplete-box theorem with separated arithmetic coefficients, not
   only a complete unweighted moment;
4. prime-power and composite-conductor analogues, or a lossless CRT and
   conductor descent using the existing primitive projector;
5. exact identification of the lower-weight polynomial in the Frobenius
   trace with the amplified AFE/Ratios main terms.

The first and third items are the current load-bearing gaps.  The primitive
Gauss--Fourier support theorem already removes zero and reduced-conductor
additive frequencies, so `(LCG-A)` only needs to be connected to the
full-conductor unit spectrum.

## 5. What the Langlands program contributes

Over finite fields, the Kloosterman sheaf and its monodromy are already the
relevant geometric-Langlands language: a local system packages the complete
exponential sums, and Frobenius equidistribution supplies cancellation once
the coefficient family is geometrically independent.  Function-field
Langlands can attach automorphic data to suitable irreducible local
systems, but it does not transfer `(LCG-A)` to the integers.

On the number-field side the corresponding route is an actual relative
trace formula.  After Kuznetsov, a Mobius-Hecke leg factors as

`sum_n mu(n)lambda_f(n)n^(-w)=L(w,f)^(-1)C_f(w)`,    `(LCG10)`

with `C_f` absolutely convergent to the right of the critical line.  A
Langlands-compatible proof would retain these inverse automorphic
`L`-factors inside the centered relative trace instead of replacing them
by arbitrary coefficient norms.  The needed statement is the negative-
moment, signed-kernel estimate `(AIL-RT)` in
`automorphic-inverse-l-relative-trace-route.md`.

Functoriality or automorphic GRH alone does not imply that estimate.  They
organize the representations and may justify contour motion, but the
missing power is a fixed-conductor correlation between inverse `L`-values
and the determinant/Kloosterman transform.

## 6. Verdict

Langlands and arithmetic algebraic geometry are usable and structurally
well matched to the remaining problem.  They have now supplied a concrete
non-solvable family `(LCG2)--(LCG5)` that can serve as the geometric side of
`(SHIFT-HBK)`.  They do not yet prove the spectral hypothesis: the
published full-family fourth moment has no gain for the required weighted
short boxes, and the number-field relative trace still lacks `(AIL-RT)`.

The next defensible target is therefore not another monodromy computation.
It is to derive `(LCG3)` from the actual determinant block by a lossless
shift/amplification and then prove `(LCG-A)` for the resulting separated
Mobius/divisor weights.

Primary sources:

- Hamed Ebadi, *Moments and Large Geometric Monodromy for Linearly
  Constrained Kloosterman Families*, arXiv:2610.04099,
  https://arxiv.org/abs/2610.04099
- E. Fouvry, E. Kowalski, P. Michel and W. Sawin, *Bilinear forms with
  trace functions*, arXiv:2511.09459v4,
  https://arxiv.org/abs/2511.09459
- N. Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*, Annals of
  Mathematics Studies 116 (1988).

