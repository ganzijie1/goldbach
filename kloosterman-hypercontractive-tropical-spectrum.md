# Kloosterman Hypercontractive Tropical Spectrum

## 1. Purpose and status

The weighted Stepanov reduction isolates the interval-supported estimate

`||U_q P_I a||_6 << q^(-1/3+epsilon)||a||_2`,          `(KSR6)`

where

`U_q(t,h)=K_q(th)/q`, `t,h in F_q^*`.                  `(1.1)`

This note puts `(KSR6)` into an exact tensor language.  It proves three
structural facts.

1. The `2->6` norm is a scale-sensitive tropical spectral point for a
   typed Banach restriction order.
2. It tensorizes exactly, so tensor-power regularization cannot remove the
   one-copy `q^(1/10)` deficit.
3. The sixth moment has a linear Gram relaxation whose kernel is a Schur
   cube.  Its large pairing-contraction block must be removed before the
   operator norm is taken.

The last object suggests a new Hasse--Gram/frame theorem.  That theorem is
not proved here.  No Li--Liu or Goldbach spectral hypothesis is claimed.

## 2. A mixed-norm tropical spectral point

For a finite matrix `A`, define

`H_(p,q)(A)=||A||_(ell^p -> ell^q)`, `1<=p<=q<=infinity`.
                                                               `(2.1)`

Use the typed restriction order

`B <=_(p,q) A` if `B=LAR`,

`||R||_(p->p)<=1`, `||L||_(q->q)<=1`.                  `(2.2)`

Then `H_(p,q)` is monotone under `(2.2)`, normalized on the scalar unit,
and obeys

`H_(p,q)(A direct_sum B)=max(H_(p,q)(A),H_(p,q)(B))`,  `(2.3)`

`H_(p,q)(A tensor B)=H_(p,q)(A)H_(p,q)(B)`.            `(2.4)`

Thus it is a homomorphism to the tropical semiring whose addition is `max`
and multiplication is ordinary multiplication.

For completeness, `(2.4)` has an elementary mixed-norm proof.  Regard a
vector for `A tensor B` as an array `x_(j,k)`.  Apply `B` in the `k`
coordinate and call the result `y_(j,l)`.  The mixed-norm Minkowski
inequality for `p<=q` gives

`||y||_(ell_l^q(ell_j^p)) <= ||y||_(ell_j^p(ell_l^q))`

` <= ||B||_(p->q)||x||_p`.                             `(2.5)`

Applying `A` in the `j` coordinate now gives the upper bound in `(2.4)`.
A product maximizing sequence gives the reverse inequality.  Formula
`(2.3)` follows similarly from `||(u,v)||_q<=||(u,v)||_p`.

This is not an ordinary OpenAI/Strassen spectral point.  Ordinary tensor
restriction permits arbitrary local scaling, while `(2.2)` records two
different Banach norms.  It is also not one of the order-two contractive
Schatten points: a Hilbert contraction on the output need not be an
`ell^6` contraction.

At the required exponents put

`H_6(A)=H_(2,6)(A)`.                                    `(2.6)`

Equations `(2.3)--(2.4)` are an exact hypercontractive tropical spectrum.

## 3. Tensor powers cannot repair the deficit

Equation `(2.4)` implies

`H_6(A^(tensor n))^(1/n)=H_6(A)`                       `(3.1)`

for every `n`.  Consequently no argument consisting only of taking tensor
powers, applying the same mixed norm, and taking an asymptotic root can
improve `(KSR6)`.

The same obstruction holds for a fixed arithmetic coefficient vector.
For pointed pairs `(A,a)`, define

`h_6(A,a)=||Aa||_6/||a||_2`.                           `(3.2)`

Then

`h_6(A tensor B,a tensor b)=h_6(A,a)h_6(B,b)`.         `(3.3)`

Thus passing from the uniform interval theorem to the actual Mobius or
Heath--Brown coefficient class does not make pure multicopy
regularization useful.  Arithmetic cancellation must already occur in a
single copy.  A typical-set or pruning argument can still reorganize a
proof, but if it is used to bound the original operator its reconstruction
map and norm must be included; `(3.1)` prevents a free exponent gain.

## 4. Exact six-party moment tensor

Let `A=(A_(t,h))` be any complex matrix.  Define the six-party tensor

`Gamma_A(h_1,h_2,h_3;k_1,k_2,k_3)`

` =sum_t prod_(i=1)^3 A_(t,h_i)
              prod_(j=1)^3 conjugate(A_(t,k_j))`.      `(4.1)`

For six input vectors its multilinear form is

`Gamma_A(a_1,a_2,a_3;b_1,b_2,b_3)`

` =sum_t prod_i(Aa_i)(t) prod_j conjugate((Ab_j)(t))`. `(4.2)`

Holder gives

`|Gamma_A(...)|<=H_6(A)^6 prod_i||a_i||_2 prod_j||b_j||_2`.
                                                               `(4.3)`

Taking all six vectors equal to a maximizing sequence shows that the
Hilbert injective norm is exactly

`||Gamma_A||_epsilon=H_6(A)^6`.                        `(4.4)`

Therefore `(KSR6)` is not merely analogous to a six-party tensor bound: it
is exactly the bound

`||Gamma_(U_qP_I)||_epsilon << q^(-2+epsilon)`.         `(4.5)`

For this positive moment-tensor subclass, `(2.4)` also proves exact
multiplicativity of the regrouped injective norm.  General high-order
injective tensors need not have this property; the positivity and common
matrix representation in `(4.1)` are essential.

## 5. Khatri--Rao linearization and Schur cube

Define the rowwise third tensor power

`V_3(A)_(t,(h_1,h_2,h_3))
 =A_(t,h_1)A_(t,h_2)A_(t,h_3)`.                        `(5.1)`

Then, for every `a`,

`||Aa||_6^6=||V_3(A)(a tensor a tensor a)||_2^2`.      `(5.2)`

If `G=AA^*`, direct multiplication gives

`V_3(A)V_3(A)^*=G^(circle 3)`,                         `(5.3)`

where `circle` denotes the entrywise Schur product.  Hence

`H_6(A)^6<=||G^(circle 3)||_op`.                        `(5.4)`

The inequality can be strict because the operator norm on the right allows
an arbitrary, possibly entangled, vector in the triple input space, whereas
`(5.2)` uses only symmetric cubes `a^(tensor 3)`.

The full operator bound suggested by `(5.4)` is unnecessarily strong.
The triple input space contains entangled contraction vectors that do not
have the form `a^(tensor 3)`.  The pairing part can have a much larger
operator norm on those vectors while remaining bounded on every symmetric
rank-one cube.  The correct connected subtraction is made in Section 6.

## 6. Pairing subtraction and the connected Schur-cube target

Put

`Q_A=V_3(A)^*V_3(A)`.                                  `(6.1)`

Its rows and columns are indexed by triples.  For two triples `h,k`, call
the six-tuple `(h_1,h_2,h_3,k_1,k_2,k_3)` a pairing tuple when every label
occurs with even multiplicity.  Let

`D_A(h,k)=1_(pairing tuple) Q_A(h,k)`,

`C_A=Q_A-D_A`.                                         `(6.2)`

For the Kloosterman dilation family, `(6.2)` separates the geometric
invariant locus from the non-pairing complete correlations.

The Weil bound gives `|Q_A(h,k)|<=64q^(-2)` for
`A=U_qP_I`.  Every even-multiplicity six-tuple is covered by one of the 15
pair partitions.  Therefore, for every coefficient vector `a`,

`|<a^(tensor 3),D_A a^(tensor 3)>|
 <=960q^(-2)||a||_2^6`.                                `(6.3)`

This estimate uses the rank-one input and remains dimension-free even
though `||D_A||_op` can grow with `H`.

The sufficient new uniform theorem is

`||C_(U_qP_I)||_op <<q^(-2+epsilon)`,

`|I|<=q^(1/3-epsilon)`.                                `(CSCF3)`

Indeed, `(5.2)` and `(6.2)--(6.3)` give `(KSR6)`.  Call
`(CSCF3)` the **connected Schur-cube frame theorem**.  It is a precise
Gram-family version of the Hasse--Gram Stepanov proposal.

The subtraction is essential, not cosmetic.  Finite diagnostics in
Section 8 show that the full norm is almost entirely a pairing-contraction
eigenvalue, while the connected norm stays at the target scale.

### Canonical rank-two invariant projector

The even-multiplicity mask is sufficient but not minimal.  The rank-two
Kloosterman sheaf has geometric monodromy `SL_2`, and

`dim (Std^(tensor 6))^(SL_2)=5`.

Although six positions have 15 pair partitions, their epsilon-contraction
tensors satisfy Plucker relations and span only a five-dimensional space;
the five noncrossing pairings form a basis.  Thus the categorical
constant-summand block can be removed by the canonical orthogonal projector
onto this invariant space.  The exact computation is given in
`arithmetic-geometry-catalog-jacobi-audit.md`.  This removes the pairing
overcount and makes the connected block functorial, but it changes only a
constant and does not provide the missing power of `q`.

## 7. Why generic matrix inequalities stop at the old bound

The Kloosterman Weil bound gives

`max_t (U_qP_IU_q^*)_(t,t) << H/q`.                   `(7.1)`

For a positive semidefinite matrix `G`, the Schur multiplier norm of
`X -> G circle X` equals `max_t G_(t,t)`.  Applying this twice yields

`||G^(circle 3)||_op
 <=(max_t G_(t,t))^2||G||_op <<H^2/q^2`.              `(7.2)`

After taking a sixth root, `(7.2)` is exactly the generic interpolation
loss `H^(1/3)q^(-1/3)`.  Positivity and incoherence alone therefore do not
prove `(KSR6)`.

The fixed-tuple algebraic estimate gives a different relaxation.  Pairing
six-tuples have total contribution `O(q^(-2)||a||_2^6)` after the
normalization `(1.1)`.  A non-pairing coefficient is
`O(q^(-5/2))` by square-root cancellation in the complete `t` sum.  Absolute
summation gives

`O(q^(-5/2)||a||_1^6)
 <=O(q^(-5/2)H^3||a||_2^6)`.                           `(7.3)`

At `H=q^(1/5)`, `(6.3)` is `q^(-19/10)||a||_2^6`, which
is exactly `q^(1/10)` above the target `q^(-2)||a||_2^6`.

Thus `(CSCF3)` must use cancellation among off-diagonal Gram entries.  It
cannot follow from entrywise Deligne bounds, the Schur product theorem, or
ordinary tensor-power regularization alone.

## 8. Arithmetic structure available to a proof

The full Kloosterman matrix is almost unitary.  With `J` the all-ones
matrix on `F_q^*`, one has

`U_q^*U_q=I-(1-q^(-2))J/(q-1)`.                        `(8.1)`

Thus all mean-zero multiplicative modes have singular value one and the
constant mode has singular value `q^(-1)`.  The interval projection is the
only source of sparsity.

There are three equivalent useful views of `(CSCF3)`.

1. **Connected frame theory:** after deleting the invariant contractions,
   the triple-column Gram must have norm `q^(-2+epsilon)`.
2. **Spectral graph/association scheme:** bound the top eigenvalue of the
   connected signed kernel `C_A`, not the full positive Schur cube.
3. **Arithmetic geometry:** control the off-diagonal Gram family before
   absolute values, using the monodromy exceptional locus and the short
   interval geometry simultaneously.

For actual Mobius/Heath--Brown weights, a weaker pointed form suffices:

`<a^(tensor 3),V_3(A)^*V_3(A)a^(tensor 3)>
 <<q^(-2+epsilon)||a||_2^6`.                           `(CSCF3-mu)`

This is exactly `(WSK6)`.  Possible inputs include a coefficient-sensitive
large sieve for the sixfold trace family, a matrix-valued Stepanov
auxiliary construction with Hasse derivatives, or a decoupling/incidence
bound for the triple-column frame.  Merely inserting a Mobius interpolating
polynomial is excluded by its degree `q-1` barrier.

## 9. Finite diagnostic

For `H=round(q^(1/5))`, direct singular-value computation gives:

| `q` | `H` | `q^2||Q_A||` | `q^2||D_A||` | `q^2||C_A||` |
|---:|---:|---:|---:|---:|
| 1009 | 4 | 16.16 | 15.32 | 1.70 |
| 5003 | 5 | 19.81 | 18.64 | 2.21 |
| 20011 | 7 | 25.25 | 24.70 | 1.45 |

The full norm is dominated by the pairing block; using it as the target
would discard the rank-one structure and pay an artificial dimension
loss.  The connected values are compatible with `(CSCF3)`, but they are
not a proof.  The feasible intervals are short and no bounded computation
establishes uniformity.

## 10. Consequence for the OpenAI/Strassen route

The division of labor is now exact.

- OpenAI Euclidean geometry can route the six coefficient legs and price
  shared labels.
- The tropical point `H_6` retains the amplitude that ordinary Strassen
  points discard.
- Tensor multiplicativity assembles an already proved local `(KSR6)` bound.
- Neither Euclidean placement nor asymptotic tensor powers can create the
  missing negative `q`-power, by `(3.1)`.
- The new arithmetic frontier is `(CSCF3)` uniformly, or `(CSCF3-mu)` for
  the actual coefficient classes.

This is a genuine extension of the tensor toolkit, but it converts rather
than solves the remaining arithmetic estimate.

## 11. Related primary sources

- Barak, Brandao, Harrow, Kelner, Steurer and Zhou,
  *Hypercontractivity, sum-of-squares proofs, and their applications*,
  arXiv:1205.4484, for the relation between `2->q` norms and injective
  tensor optimization.
- Aubrun and Muller-Hermes, *Limit formulas for norms of tensor power
  operators*, arXiv:2410.23063, for the warning that tensor-power norms in
  other Banach tensor structures can regularize to a different operator
  ideal.  The present coordinate `ell^p->ell^q` law is instead the exact
  mixed-Minkowski identity `(2.4)`.
- Cochrane and Pinner, *Using Stepanov's method for exponential sums
  involving rational functions*, JNT 116 (2006), for the fixed-tuple
  square-root input.

## 12. Verification

`verify_kloosterman_hypercontractive_spectrum.py` checks the mixed-norm
Minkowski direction, tropical direct-sum inequalities, exact Kloosterman
near-unitarity `(7.1)`, the moment lift `(5.2)`, the Schur-cube identity
`(5.3)`, the WSK/KSR normalization, and the exponent `q^(1/10)` in `(6.3)`.
It also recomputes the first two full, pairing and connected diagnostic
frame values.  These checks certify the algebra and normalization, not
`(CSCF3)`.
