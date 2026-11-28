# Weighted Hardy Commutator Testing Interface

## 1. Normalized two-weight commutator

Retain the lower-half measures from `(VC1)` and put

`S_s(x)=int_0^x s(y)dy`,

`(H_s f)(x)=S_s(x)^(-1)int_0^x f(y)s(y)dy`.

Since multiplication by `S_s` commutes with multiplication by `g`, the
cross Volterra operator satisfies the exact identity

`T_rs=S_s[M_g,H_s]`.                                  `(HC1)`

Thus

`||B||=2pi||[M_g,H_s]||_(L2(s)->L2(r S_s^2))`.        `(HC2)`

This is the precise point at which weighted Hardy-commutator and central-BMO
theory applies. It is not merely an analogy: `(VC-G)` is a two-weight
normalized Hardy commutator estimate with explicit input weight `s` and
output weight `rS_s^2`.

## 2. Exact prefix testing obstruction

Fix `0<t<N/2`, write

`S_t=int_0^t s`, `g_(s,t)=S_t^(-1)int_0^t g s`,

and test `(VC1)` on `f_t=1_(0,t)/sqrt(S_t)`. Direct integration gives

`T_rs f_t(x)=S_s(x)[g(x)-g_(s,x)]/sqrt(S_t)`, `x<t`,

`T_rs f_t(x)=sqrt(S_t)[g(x)-g_(s,t)]`, `x>=t`.        `(HC3)`

Consequently

`A_t:=S_t^(-1)int_0^t r(x)S_s(x)^2
                    |g(x)-g_(s,x)|^2dx`

`    +S_t int_t^(N/2)r(x)|g(x)-g_(s,t)|^2dx`

`<=||B||^2/(2pi)^2`.                                  `(HC4)`

Every proof of `(VC-G)` must therefore make `sup_t A_t=o(S(N)^2)`. The
second term is a weighted central-Campanato oscillation across the cut `t`;
the first records all nested prefixes below it.

## 3. Exact adjoint tail testing obstruction

Put

`R_t=int_t^(N/2)r(x)dx`, `g_(r,t)=R_t^(-1)int_t^(N/2)g(x)r(x)dx`,

and test the adjoint on `h_t=1_(t,N/2)/sqrt(R_t)`. Then

`T_rs^*h_t(y)=sqrt(R_t)[g_(r,t)-g(y)]`, `y<t`,

`T_rs^*h_t(y)=R_y[g_(r,y)-g(y)]/sqrt(R_t)`, `y>=t`,  `(HC5)`

where `R_y=int_y^(N/2)r`. Hence

`A_t^*:=R_t int_0^t s(y)|g_(r,t)-g(y)|^2dy`

`       +R_t^(-1)int_t^(N/2)s(y)R_y^2
                      |g_(r,y)-g(y)|^2dy`

`<=||B||^2/(2pi)^2`.                                  `(HC6)`

The prefix and adjoint-tail tests are dimension-free and preserve the signed
arithmetic symbol. They are necessary conditions, not a claimed complete
Sawyer theorem for this sign-changing commutator.

## 4. Literature route audit

The relevant harmonic-analysis results support the reformulation but do not
prove the required arithmetic decay.

- Lu and Zhou,
  [*A characterization of mixed lambda-central BMO space via the
  commutators of Hardy type operators*](https://arxiv.org/abs/2308.16108),
  characterize central BMO-type spaces using Hardy and dual-Hardy
  commutators.
- Chuong and Hung,
  [*A generalized weighted Hardy--Cesaro operator, and its commutator on
  weighted Lp and BMO spaces*](https://arxiv.org/abs/1208.5242), give
  weighted boundedness conditions for generalized Hardy--Cesaro
  commutators.
- Holmes, Lacey and Wick,
  [*Commutators in the Two-Weight Setting*](https://arxiv.org/abs/1506.05747),
  identify two-weight Riesz commutators with a weight-adapted BMO norm.
- Zhang and Lin,
  [*Commutators of weighted Hardy operator on weighted lambda-central Morrey
  space*](https://arxiv.org/abs/2010.15060), treat weighted Hardy
  commutators under doubling assumptions and connect them to weighted
  central Campanato spaces.

These theorems say that `(VC-G)` should be viewed as decay of an
`N`-dependent weighted central-oscillation norm of the Goldbach path. They do
not estimate that norm for the arithmetic symbol `g_N`, do not remove the
fixed even target, and do not imply `(TW-G)`.

## 5. Resulting arithmetic target

The operator half of the spectral hypothesis can now be attacked through
either of two equivalent forms:

1. prove the commutator norm `(VC-G)` directly;
2. establish a uniform two-weight commutator theorem whose testing package
   includes `(HC4)+(HC6)`, then prove its tests are `o(S(N)^2)` for the
   Goldbach discrepancy path.

The second route is a legitimate harmonic-analysis research program, but its
last step is still a fixed-target binary-prime oscillation theorem. Existing
GRH and exceptional-set results do not provide it.

## 6. Verification

`verify_weighted_hardy_commutator_testing.py` checks:

- the normalized commutator factorization `(HC1)`;
- exact prefix formulas `(HC3)--(HC4)`;
- exact adjoint-tail formulas `(HC5)--(HC6)`;
- both testing inequalities against the full singular norm for random,
  constant, alternating, ramp and concentrated symbols.
