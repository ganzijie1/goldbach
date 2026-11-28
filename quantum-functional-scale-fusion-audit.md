# Quantum-functional and amplitude-spectrum fusion audit

## 1. Why quantum functionals are the next high-order candidate

For tensors with at least three parties, the ordinary asymptotic spectrum is
richer than flattening ranks.  Over the complex field, the quantum
functionals of Christandl--Vrana--Zuiddam are nonnegative Strassen spectral
points built from marginal entropies. They can distinguish genuine
multipartite entanglement data that no single matrix flattening moment
captures.

They nevertheless obey ordinary restriction and hence

`Q(cT)=Q(T)` for every `c!=0`.                          `(QI)`

They contain no absolute coefficient scale.  The Hilbert amplitude

`A(T)=||T||_2^2`

has the complementary properties

`A(T direct_sum U)=A(T)+A(U)`,
`A(T tensor U)=A(T)A(U)`,                              `(QA)`

and is monotone under local Hilbert contractions. The tempting construction
is therefore to fuse `(Q,A)` into one scale- and phase-sensitive spectral
point.

## 2. Product-semiring scalarization theorem

Consider the componentwise semiring `R_+ x R_+`. Let

`phi:R_+ x R_+ -> R_+`

be normalized, additive, multiplicative and coordinatewise monotone. Then
`phi` is one of the two coordinate projections.

### Proof

Monotone additivity on each ray gives

`phi(a,b)=alpha a+beta b`,

where `alpha=phi(1,0)` and `beta=phi(0,1)`. Multiplicativity applied to the
two coordinate idempotents gives

`alpha^2=alpha`, `beta^2=beta`, `alpha beta=0`.

Normalization at `(1,1)` gives `alpha+beta=1`. Thus

`(alpha,beta)=(1,0)` or `(0,1)`.                       `(QSP)`

Consequently any universal positive semiring scalarization of the pair
`(Q(T),A(T))` must discard either the quantum information or the amplitude.
There is no exact Strassen point obtained by a nontrivial positive fusion of
the two coordinates.

This theorem concerns scalarization through the pair `(Q,A)`; it does not
classify all possible high-order contractive spectral points.

## 3. Common nonlinear fusions fail one of the axioms

The geometric interpolation

`G_lambda(T)=Q(T)^lambda A(T)^(1-lambda)`

is tensor multiplicative, but for `0<lambda<1` it is not direct-sum additive.
The logarithmic mixture

`log A(T)+lambda log Q(T)`

is likewise tensor additive but obeys a log-sum-type law rather than the
Strassen direct-sum law.

For `lambda>=0`, the quantum term is nonnegative on every nonzero tensor
because a normalized spectral point lies between `1` and tensor rank. Adding
it cannot improve an upper bound on amplitude. Taking `lambda<0` reverses
restriction monotonicity: if a local map lowers `Q`, the negative quantum
price increases.

Thus quantum entropy can charge complexity or routing, but cannot supply the
negative amplitude price needed for slow S.

## 4. Copied arithmetic labels are invisible to every ordinary spectral point

For

`D_r(a)=sum_(s in supp(a)) a_s e_s^(tensor r)`,

an invertible diagonal map on one party sends `D_r(a)` to the unweighted
diagonal `Delta_r(|supp(a)|)`. The inverse map recovers `D_r(a)`. Therefore

`Q(D_r(a))=|supp(a)|`                                  `(QD)`

for **every** ordinary Strassen spectral point, not only the known quantum
functionals. Coefficient magnitudes and phases are both absent.

Under contractive local maps the magnitudes re-enter through amplitude norms,
but diagonal unitaries still erase every coefficient phase. Formula `(QD)`
agrees with the all-order replica identity `(DL)`.

Hence putting the prime, character or Fourier coefficient into a copied
high-order label does not expose the Goldbach square phase to quantum
functionals. The phase appears only after contraction with the addition or
reflection tensor.

## 5. Consequence for OpenAI Euclidean prices

OpenAI's Euclidean construction assigns a real nonnegative spectral point on
each finite site set and then takes its logarithm. Replacing that spectral
point by a quantum functional changes the multipartite complexity charge,
but:

1. it remains scalar-invariant by `(QI)`;
2. the natural arithmetic label has the fixed value `(QD)`;
3. fusing it with Crofton--Schatten amplitude violates exact direct-sum
   additivity or reduces to one coordinate by `(QSP)`;
4. a positive quantum charge cannot create the negative connector energy in
   `(RRP)`.

Quantum functionals may still optimize the `exp(O(m log m))` diagram entropy
or distinguish competing high-order routings after a small arithmetic
connector is known. They do not prove that connector.

Two 2026 developments do not alter this conclusion. Sakabe--Dogan--Walter
prove that Strassen's upper support functionals coincide with quantum
functionals over the complex numbers. Alman--Li--Pratt construct further
edge and higher-mode spectral points, including existence results beyond the
previously explicit families. These are important enlargements of the
ordinary asymptotic spectrum, but they remain monotone under arbitrary local
linear restriction. The scalar equivalence `T <-> cT` therefore forces
`F(cT)=F(T)` for every one of them. Pairing any such point with amplitude and
then applying a positive semiring scalarization is still covered by `(QSP)`.

## 6. Verdict

The most natural positive high-order extension does not repair the spectral
proof:

- quantum spectral points can retain entanglement structure but lose absolute
  scale;
- amplitude spectral points retain scale but the natural copied labels lose
  phase;
- the two cannot be nontrivially scalarized while preserving the exact
  Strassen semiring laws.

Any still-unknown useful high-order contractive spectral point must therefore
be intrinsically scale-sensitive and phase-sensitive, rather than a fusion of
an ordinary quantum functional with a norm. It must also be small on the
centered Goldbach addition/reflection tensor itself. No such functional is
currently supplied by the OpenAI manuscript or the audited tensor-spectrum
literature.

## 7. Sources

- OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*,
  especially the sections on spectral points, prices and ordinary sums.
- M. Christandl, P. Vrana and J. Zuiddam, the quantum functionals in the
  asymptotic spectrum of tensors, cited in the OpenAI manuscript.
- K. Sakabe, M. L. Dogan and M. Walter, *Strassen's support functionals
  coincide with the quantum functionals*, arXiv:2601.21553.
- J. Alman, B. Li and K. Pratt, *The edge of the asymptotic spectrum of
  tensors*, arXiv:2604.01386.
