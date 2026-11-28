# Priority--Shifted-Selberg Euclidean Closure

## 1. Scope

The priority--Mobius collapse leaves, on every successful stopped leaf,
only a zero state, one resolved supply-prime state, or a cemetery state.
This note proves that the small resolved-prime states can be aggregated in
one Euclidean direct sum at a square-function price.  It combines three
already exact ingredients:

1. the priority probabilities from `priority-mobius-collapse.md`;
2. the shifted-Selberg Hilbert distance from
   `shifted-selberg-euclidean-presieve-route.md`;
3. the stopped-path isometry from `stopped-path-hilbert-isometry.md`.

The result closes a real synthesis loss in the successful branch.  It does
not remove the failure state `a=1`, which is the original centered Goldbach
channel.

## 2. Priority probabilities

Fix a successful extracted product `a`.  Let

`r=omega(a)>=1`,

let `R_a` be the set of the `s` remaining supply-prime divisors, and put

`h=h_D(a)=#{p|a:a/p<D<=a}`, `0<=h<=r`.                `(PSE1)`

The priority calculation gives

`p_0=h/(r+s)`,                                         `(PSE2)`

`p_q=h/[(r+s)(r+s-1)]`, `q in R_a`,                   `(PSE3)`

with `(PSE3)` used only when `s>=1`.  These are disjoint state
probabilities and

`p_0+sum_q p_q<=1`.                                    `(PSE4)`

Adjoining a cemetery state makes their square roots an isometric
one-dimensional placement vector.

## 3. Euclidean direct sum of cutoff increments

Let `U_t` denote the shifted quadratic-Selberg vector of `(SE1)` and put

`delta_q=U_0-U_(t_q)`, `t_q=log q/log R`.              `(PSE5)`

For a subset `Q subset R_a`, form the orthogonal direct sum

`Z_Q=direct_sum_(q in Q) sqrt(p_q) delta_q`.           `(PSE6)`

By the Pythagorean identity and the Xiao--Li correlation theorem,

`||Z_Q||_2^2=sum_(q in Q)p_q||delta_q||_2^2`

` <<_g Y/log Y [sum_(q in Q)p_q t_q
                 +(sum_(q in Q)p_q)/log Y]`.          `(PSE7)`

No triangle inequality over the prime labels occurs.

If

`Q_small={q in R_a:t_q<=epsilon}`,                    `(PSE8)`

then, writing `j=|Q_small|<=s` and using `h<=r`,

`sum_(q in Q_small)p_q t_q
 <=epsilon jh/[(r+s)(r+s-1)]`

` <=epsilon rs/[(r+s)(r+s-1)]<=epsilon/2`.            `(PSE9)`

The last constant is sharp at `r=s=h=j=1`.  Also
`sum_(q in Q_small)p_q<=1`.  Therefore

`||Z_(Q_small)||_2/sqrt(Y/log Y)
 <<_g sqrt(epsilon+1/log Y)`.                          `(PSE10)`

This estimate is uniform in the number of remaining prime labels.

## 4. Contractive synthesis back to the stopped network

The priority state placement has coordinates

`v=(sqrt(p_0),(sqrt(p_q))_(q in R_a),sqrt(p_cemetery))`

and `||v||_2=1`.  Its adjoint is a norm-one coisometry.  Independently, the
stopped-path map

`f(n)->(sqrt(W_N(n,d))f(n))_(n,d)`

is an isometry.  Tensoring these maps and inserting diagonal path signs,
copy maps, equality maps, and Hilbert contractions preserves operator norm
at most one.

Consequently, whenever the arithmetic occurrence of a small priority label
is represented by its actual cutoff increment `delta_q`, the direct sum
`(PSE6)` can be synthesized back into the successful stopped network without
changing `(PSE10)`.  This is the exact contraction criterion that a bare
list of shifted-weight estimates lacked.

In contractive spectral language, `F_2(Z)=||Z||_2^2` is additive on this
direct sum and multiplicative under tensor products.  Hence

`F_2(Z^(tensor k))^(1/(2k))=||Z||_2`.                 `(PSE11)`

Strassen regularization neither improves nor worsens the square-function
price.  OpenAI Euclidean placement supplies the correct orthogonal geometry;
the amplitude sensitivity comes from the contractive Schatten point, not
from the ordinary scalar-invariant spectrum.

## 5. Large-label complement

Every label outside `(PSE8)` satisfies

`q>R^epsilon`.                                        `(PSE12)`

Choose, for example,

`epsilon=(log R)^(-1/3)`.                              `(PSE13)`

Then `(PSE10)` is `o(1)`, while every complementary label has size at least

`exp((log R)^(2/3))`.                                  `(PSE14)`

If such a label is isolated, it can be routed through the clean
prime-weighted connector.  If it is shared, it remains a resolved Hilbert
coordinate and the copy/heavy--light closure applies.  Any fixed-power
saving in `q` is

`exp(-c(log R)^(2/3))`,                                `(PSE15)`

which absorbs `exp(O((log R)^(1/3)))` priority/factor choices and fixed
polylogarithmic trace entropy.

Thus a quadratic-profile version of the successful one-label branch has a
complete small/large parameter dichotomy, subject to identifying its
arithmetic coefficient with the shifted cutoff increment before the model
is separated.

## 6. Direct closure for the actual Mobius--log multiplier

For the stopped decomposition already used in the package, no cutoff
transmutation is needed to control the local priority synthesis.  Its exact
state multiplier is

`D_C(0)=log a`, `D_C(q)=-log q`, `D_C(cemetery)=0`.    `(PSE16)`

Let `P_small` project onto states `q<=R^epsilon`.  Then

`||D_C P_small||=max_(q<=R^epsilon)log q
 <=epsilon log R`.                                    `(PSE17)`

Because the priority placement and its adjoint have norm one,

`|<v,D_C P_small v>|
 <=||D_C P_small||<=epsilon log R`.                   `(PSE18)`

The same estimate remains true after all norm-one path, copy, merge and
auxiliary Hilbert contractions.  It is stronger and simpler than deriving
this particular coefficient from `(PSE10)`.  Every state in the complement
is an explicit resolved label `q>R^epsilon`, so `(PSE12)--(PSE15)` apply.

The zero state in `(PSE16)` is handled by the identical scalar dichotomy:
if `a<=R^epsilon`, its log multiplier is at most `epsilon log R`; if
`a>R^epsilon`, the already extracted successful coefficient itself is an
active large label.  The coefficient `B_a`, whose state multiplier is one,
still has the extracted factor `a>=D`; the logarithmic-scale connector
criterion applies when `a` is below the subpower threshold, and the
large-label alternatives apply above it.

Therefore the actual successful Mobius--log coefficient has no remaining
prime-count or local Hilbert-synthesis loss.  The optional compatibility

`quadratic shifted cutoff <-> stopped Mobius--log state`                `(PST)`

is needed only if the stronger Xiao--Li arithmetic correlation theorem is
to be imported into the stopped network; it is not needed for the local
small/large decomposition of the coefficient already present.

## 7. Consequence for the proof program

The successful stopped synthesis now has two compatible routes:

`actual Mobius--log state -> (PSE17) or resolved large label`,           `(PSE19)`

and, if `(PST)` is later proved,

`shifted cutoff state -> Euclidean square function (PSE10)`.            `(PSE20)`

What remains in the successful network is the global forest-to-connector
extraction, not a local divisor or prime-label synthesis.  More importantly,
the failure state `a=1` has exact coefficient `-Lambda(M_0)`.  It has no
successful priority label and is untouched by `(PSE10)` and `(PSE17)`.
After mixed-channel recombination it is precisely `U=Lambda`, so its jointly
centered reflection remains `(LC4)/(PTZR)`.

The successful assembly and terminal arithmetic tasks are now separated at
the level of exact Hilbert contractions rather than only by informal case
classification.  No claim is made that the terminal binary-prime theorem is
proved.
