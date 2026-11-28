# Centered arithmetic/model branch lifts: an exact no-go theorem

## 1. The tempting auxiliary-leg construction

Write the centered operator or tensor as

`E=P-M`,

where `P` is the arithmetic covariance and `M` is the diagonal/continuous
model. A natural attempt to create a genuine higher-order tensor is

`L_(u,v)(P,M)=P tensor u-M tensor v`,                  `(BL1)`

with unit auxiliary states `u,v`. A pointer `w` satisfying

`<u,w>=<v,w>=alpha`

contracts the last leg to `alpha(P-M)`. One may then apply the multicopy
injective hierarchy to `alpha^(-1)L_(u,v)`.

## 2. Exact-centering theorem

The lift `(BL1)` vanishes whenever the arithmetic object equals its model,

`L_(u,v)(X,X)=0 for every X`,                           `(BL2)`

if and only if `u=v`.

Indeed, for any nonzero `X`, `(BL2)` says

`X tensor (u-v)=0`,

so `u=v`. The converse is immediate. In that case

`L_(u,u)(P,M)=(P-M) tensor u`.                         `(BL3)`

For unit `u`, both injective and projective norms in `(BL3)` equal the
corresponding norm of `P-M`. Every multicopy symmetric projection also
factorizes through the pure state `u^(tensor k)`. The auxiliary leg is
therefore completely trivial.

This proves that no linear two-branch lift can simultaneously have exact
model cancellation and create new multipartite geometry.

## 3. Quantitative leakage when the branches are distinguishable

Assume after a harmless phase choice that `<u,v>=rho` is real with
`-1<rho<1`. The best symmetric pointer is

`w=(u+v)/||u+v||`,

and

`alpha=sqrt((1+rho)/2)`.                               `(BL4)`

At perfect model equality `P=M=X`, the recovered residual is zero, but the
scaled lift has injective norm

`||alpha^(-1)L_(u,v)(X,X)||_sigma
 =2 sqrt((1-rho)/(1+rho)) ||X||_sigma`.                `(BL5)`

For orthogonal branch labels (`rho=0`), the leakage is exactly
`2||X||_sigma`. Thus a hierarchy applied to the lifted tensor must control a
main-sized object even when the desired centered residual vanishes.

Making `rho` close to one suppresses `(BL5)`, but it also makes the two branch
states indistinguishable. In the limit `rho=1`, the lift is exactly the
trivial factorization `(BL3)`. There is no intermediate choice that gives
both exact cancellation and a nontrivial auxiliary geometry.

## 4. Consequence for replica and Euclidean prices

With orthogonal labels, different arithmetic/model branch counts occupy
orthogonal sectors after symmetrization. Their squared Euclidean norms add;
the desired negative cross term is absent until one contracts the label leg.
Bounding the lifted injective norm therefore prices the two large pieces
before cancellation.

With identical labels, the negative cross term is present from the start,
but the lift is just the original centered tensor with a pure extra factor.
Its replica contractions, quantum functionals, projective norm, injective
norm and multicopy hierarchy contain no information beyond `E` itself.

This is the auxiliary-leg version of the product-semiring fusion obstruction:
which-branch information and coherent model subtraction cannot both be free.

## 5. What a nontrivial `(HIN)` encoding must do

A viable high-order encoding cannot be a linear direct labeling of the two
summands `P` and `M`. It must instead center at the **local coefficient or
diagram level**, so every tensor entry already represents an arithmetic-minus-
model fluctuation before auxiliary indices are introduced. The higher-order
legs may then record shared divisibility labels, scale blocks or permutation
connectivity without revealing which large global branch a term came from.

For the Goldbach problem this is precisely the zero-label connected state
isolated by the stopped expansion. Its multicopy estimate is still `(HIN)` or
the stronger termwise `(RRP)`. The branch-lift theorem rules out an algebraic
shortcut; it does not rule out a new centered arithmetic correlation theorem.

