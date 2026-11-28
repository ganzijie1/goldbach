# Contractive auxiliary recovery rigidity

## 1. The proposed loophole

After Hardy compression the discrete Goldbach channel is a finite sum of
rank-one atoms

`E=sum_(t in S) c_t A_t`,

`A_t=a_t tensor a_(N-t)`,

where

`a_t(X)=sqrt(2 pi t)/X 1_(t<=X<N)`.

A natural attempt to obtain a genuinely higher-order tensor is to attach an
auxiliary label vector `b_t` to every atom,

`T=sum_(t in S) c_t A_t tensor b_t`,                 `(AR1)`

and then recover `E` by contracting the last leg against one unit pointer
`z`.  The hope is that the geometry of the `b_t` can make a higher-order
spectral point small while the contraction still returns the original
operator.  This note proves that exact contractive, coefficientwise recovery
leaves no such geometry.

## 2. Independence of the Hardy atoms

Let `0<t_1<...<t_r<N`.  The vectors `a_(t_j)` are linearly independent.
Indeed, on the interval `[t_1,t_2)` only `a_(t_1)` is nonzero.  Its
coefficient must vanish.  Repeating on `[t_j,t_(j+1))`, and finally on
`[t_r,N)`, removes every coefficient.

Consequently the tensors

`A_(t_j)=a_(t_j) tensor a_(N-t_j)`

are linearly independent.  To see this, choose dual functionals `ell_j` on
the span of the first factors with

`ell_j(a_(t_k))=1_(j=k)`.

Applying `ell_j tensor id` to `sum_k d_k A_(t_k)=0` gives
`d_j a_(N-t_j)=0`, hence `d_j=0`.

This argument applies to every finite set of distinct real split points, not
only integer atoms.  It is an algebraic consequence of the Volterra support,
independent of GRH and of the Goldbach weights.

## 3. Exact recovery theorem

Let `S` be finite, let every `c_t` be nonzero, and suppose

`||z||=1`, `||b_t||<=1`.

Assume contraction of `(AR1)` recovers `E` exactly:

`(id tensor <z,.>)T=E`.                              `(AR2)`

By independence of the `A_t`, equation `(AR2)` implies separately

`<z,b_t>=1` for every `t in S`.                       `(AR3)`

Equality in Cauchy--Schwarz and `||b_t||<=1` then gives

`b_t=z` for every `t in S`.                           `(AR4)`

Therefore

`T=E tensor z`.                                      `(AR5)`

The auxiliary leg is a pure factor.  Every local-unitary invariant, cut
singular spectrum, projective/injective norm and connected replica
contraction reduces to the corresponding quantity of `E`, up to the fixed
normalization of `z`.  No new phase cycle or spectral saving has been
created.

The same conclusion holds if `(AR2)` is required for all coefficient choices
while some coefficients may vanish: test one nonzero coefficient at a time.

## 4. The noncontractive alternative and its price

Suppose instead that all labels have a common pointer overlap

`<z,b_t>=alpha`, `0<|alpha|<1`.

Then pointer contraction returns only `alpha E`.  Exact recovery requires the
map `alpha^(-1)<z,.>`, whose Hilbert operator norm is `|alpha|^(-1)>1`.
Writing

`b_t=alpha z+u_t`, `u_t perpendicular z`,

gives

`alpha^(-1)T=E tensor z
 +alpha^(-1) sum_t c_t A_t tensor u_t`.               `(AR6)`

The second term is unconstrained by recovery.  If the `u_t` are orthogonal,
its Hilbert norm carries the Euclidean square sum of the individual atoms;
if they are coherent, it reconstructs another copy of their signed sum.  In
neither case does `(AR2)` provide a smallness theorem.  Ordinary Strassen
spectral points cannot record the factor `|alpha|` at all because they are
invariant under nonzero scalar rescaling; scale-sensitive contractive points
record exactly the inverse recovery price.

Thus weakening the overlap does not turn auxiliary labels into arithmetic
cancellation.  It either loses contractivity or leaves an uncontrolled
orthogonal leakage term.

## 5. Ordinary Strassen restrictions are a different category

The norm-one hypothesis above must not be attributed to the ordinary
asymptotic spectrum.  In OpenAI's *Euclidean geometry in the asymptotic
spectrum of tensors*, a restriction is obtained by arbitrary linear maps on
the local tensor spaces.  The Hilbert geometry in that paper is geometry of
the **positions of tensor legs**; it does not impose Hilbert operator norm at
most one on the coefficient maps.

Accordingly, in the ordinary category one may take, for example,

`z=e_1`, `b_+=e_1+e_2`, `b_-=e_1-e_2`,

and the covector `<z,.>` recovers both coefficients although the labels are
not equal.  More generally, independence of the `A_t` only forces

`lambda(b_t)=1`

for the chosen recovery covector `lambda`; it does not force `b_t` to be a
pure common factor when `||lambda||` and `||b_t||` are unrestricted.

This freedom still cannot prove the required analytic estimate.  Every
nonzero scalar is restriction-equivalent to `1`, so every ordinary spectral
point satisfies

`F(cT)=F(T)` for `c!=0`.                               `(OS1)`

If `E` is recovered from `T`, monotonicity gives only `F(E)<=F(T)`.  It can
certify structural restriction complexity, but it cannot distinguish
`||E||=1` from `||E||=o(S(N))`.  Inverting a small pointer overlap is free in
`(OS1)` precisely because the amplitude information has been discarded.

The dichotomy is therefore exact:

- contractive, scale-sensitive recovery retains amplitude, and Section 3
  forces a trivial auxiliary pure factor;
- ordinary OpenAI/Strassen recovery permits nontrivial labels and arbitrary
  inverse scaling, but its prices cannot imply the missing norm decay.

OpenAI's placement, routing and ordinary-sum bounds remain useful after a
small arithmetic connector is known.  They do not convert label geometry
into that connector.

## 6. Scope boundary

The theorem is deliberately narrower than a classification of all
higher-order encodings.

It rules out:

1. attaching labels independently to the already formed Hardy atoms;
2. recovering the centered operator through one norm-one pointer; and
3. claiming a new spectral gain from those labels.

It does not rule out a construction that first couples several arithmetic
atoms, subtracts the product/model diagrams inside that coupled object, and
only then forms a higher-order tensor.  Such a construction is not
coefficientwise recoverable in the sense of `(AR2)`.  Its first honest tests
are precisely the projected fourth moment `(Z4_N)` and the connected replica
estimate `(RRP)` already isolated in this package.

Nor does the theorem say that a specially chosen label family cannot recover
one fixed numerical sum through accidental cancellation.  That weaker
condition is unstable under changing the coefficients and supplies no local
restriction identity.  The conclusion uses either the actual independence
of the nonzero atoms in `(AR2)` or universal coefficientwise recovery.

## 7. Consequence for the proof frontier

The remaining high-order route is now more rigid:

`prime endpoints -> product/reflection coupling -> exact model centering
 -> connected four-zero or higher replica tensor -> positive norm`.

The order cannot be reversed.  Introducing distinguishable auxiliary labels
before the product covariance is centered either produces the trivial pure
factor `(AR5)` or pays the noncontractive/leakage price `(AR6)`.

This is a genuine no-go theorem for a broad tensor-design class, not a proof
of slow S.  The terminal arithmetic input remains a fixed-modulus,
parity-twisted connected covariance estimate such as `(PTZR)`, `(LC4)` or
`(RRP)`.
