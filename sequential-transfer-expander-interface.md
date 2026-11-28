# Sequential Transfer versus Parallel Tensor Powers

## 1. Why this distinction matters

The long reciprocal expansion in the primitive `2/2` Ratios problem
produces modular inverses and Kloosterman-fraction phases.  These phases can
be represented by fractional-linear transformations, so it is natural to
ask whether expansion in `SL_2(Z/qZ)` can provide the angular saving
`(PCA-R)`.

There are two different powers in this question:

1. a Strassen power `T^(tensor m)`, which makes `m` parallel copies;
2. a transfer power `T_m ... T_1`, which makes a word of length `m`.

Only the second accumulates a spectral gap on one arithmetic state.  This
note gives the exact operator statement and isolates the additional
number-theoretic decomposition that an expander proof would require.

## 2. The abelian parity trace is already the target

Let `G` be a finite abelian group, let `h` have order two, and let

`(T_mu f)(x)=sum_(a in G) mu(a)f(x-a)`,

`(J_h f)(x)=f(x-h)`.                                  `(ST1)`

Then `J_h` commutes with `T_mu`, and direct expansion gives

`Tr(J_h T_mu T_mu^*)
 =|G| sum_(a in G)mu(a)conjugate(mu(a-h))`

` =sum_(chi in Ghat)chi(h)|muhat(chi)|^2`.            `(ST2)`

For the residue profile of primes, `(ST2)` is the reflected binary
correlation.  A bound for the largest nontrivial Fourier coefficient gives
only

`|Tr(J_h T_mu T_mu^*)-principal|
 <=(|G|-1)rho(mu)^2`,                                 `(ST3)`

where `rho(mu)=max_(chi nontrivial)|muhat(chi)|`.  The factor `|G|` is real,
not an artifact of Cauchy--Schwarz.  Thus a one-step expander estimate does
not by itself prove the signed parity trace at the required scale.

This also explains why GRH bounds for each individual prime twist do not
close the fixed-conductor character average: the dimension of the character
family remains after squaring and summing.

## 3. Sequential powers do accumulate a gap

Let `H_0` be the orthogonal complement of constants.  If probability
transfers `T_1,...,T_L` preserve constants and satisfy

`||T_j|_(H_0)||<=rho<1`,                              `(ST4)`

then

`||T_L...T_1|_(H_0)||<=rho^L`.                       `(ST5)`

Consequently, for mean-zero boundary vectors and any unitary reflection
`J` preserving `H_0`,

`|<T_L...T_1 x,J T_L...T_1 y>|
 <=rho^(2L)||x||||y||`.                               `(ST6)`

Taking `L>=c log q` gives a power saving `q^(-2c|log rho|)`.

If the arithmetic expansion has at most weighted alternative mass `A^L`,
the same argument gives

`error<=C(A rho^2)^L||x||||y||`.                     `(ST7)`

Hence a logarithmic-depth proof survives the sum over alternative networks
provided

`A rho^2<1`.                                         `(ST8)`

This is the precise place where OpenAI Euclidean routing can help: it can
control the alternative-network price `A`.  It cannot replace the
sequential contraction `rho^L`.

## 4. Parallel tensor powers do not substitute for transfer length

For one contraction `T` with `T1=1` and
`||T|_(H_0)||=rho`, the tensor product `T^(tensor m)` has two relevant
subspaces.

On the fully centered sector `H_0^(tensor m)`, its norm is `rho^m`.  But on
the full mean-zero sector of `H^(tensor m)`, its norm is exactly `rho`: one
coordinate may be excited while all other coordinates remain constant.
Thus

`||T^(tensor m)|_((1^(tensor m))^perp)||=rho`.        `(ST9)`

Even when full centering is imposed, taking the Strassen `m`-th root returns
the one-copy price `rho`.  Parallel copies propagate a saving already
present in one copy; they do not create the `L asymp log q` arithmetic word
needed in `(ST6)`.

## 5. Why an abelian Cayley graph is not enough

The primitive-character projector lives on the abelian unit group `U_q`.
A fixed bounded set of multiplicative generators cannot have a uniform
spectral gap on a growing family of abelian quotients.  The elementary model

`mu=(delta_0+delta_1)/2` on Z/nZ`

has

`rho(mu)=cos(pi/n)=1-O(n^(-2))`.                      `(ST10)`

Therefore repeated multiplicative convolution of a fixed short factor does
not provide `(ST4)` uniformly.  The noncommutative lift is essential.
Modular inversion and translation generate fractional-linear matrices, and
fixed Zariski-dense subsets of `SL_2(Z)` do have expanding reductions modulo
arbitrary `q` by Bourgain--Varju.

The lift is useful only if the actual Ratios remainder is represented by a
long word in those transformations.  The existence of an expander for an
ambient Cayley graph does not imply that a two-step Kloosterman sum has
logarithmic transfer depth.

## 6. A sufficient expander interface for the Ratios remainder

After subtracting the diagonal and swapped Euler-product main terms, seek a
decomposition

`Rem_q=sum_(alpha in A_q)c_alpha
 <u_alpha,Pi_q(nu_(alpha,L)...nu_(alpha,1))v_alpha>`, `(ST11)`

with all of the following properties:

1. `L>=c log q` for every surviving word;
2. each centered transfer has norm at most `rho<1` on the relevant
   nontrivial `SL_2(Z/qZ)` representations;
3. `sum_alpha |c_alpha| ||u_alpha||||v_alpha||<=C A^L`;
4. `A rho<1`, or `A rho^2<1` when the remainder is a reflected quadratic
   coefficient;
5. the decomposition is uniform on the logarithmic-height shift box and
   for every composite conductor layer.

Then `(ST5)--(ST8)` give `Rem_q=O(q^(-omega))` for an explicit
`omega>0`.  Inserted into the parity inversion, this supplies `(PCA-R)`,
then the fixed-cosine law and projected slow S.

Call `(ST11)` with properties 1--5 the **sequential expander Ratios
interface** `(SERI)`.

## 7. Audit of the actual long-reciprocal phase

The one-swap phase exposed by the long reciprocal calculation is

`e(m n r bar(l)/q)`.                                  `(ST12)`

This has bounded transformation depth.  The map `l -> bar(l)` is one
fractional-linear inversion on the projective line, and `mnr` is the
parameter of one additive modulation.  Making `m,n,r` range farther does
not turn `(ST12)` into a product of independently averaged transfers.  It
only changes the parameter of the same bounded-depth operator.

Likewise, the shifted congruence `u-v=kq` is one incidence condition for
each `k`; polynomially many possible `k` give a large direct sum of shallow
pieces, not a deep Markov word.  Euclidean routing can price that direct
sum, but no sequential factor `rho^L` is present.

One may write any element of `SL_2(Z/qZ)` as a word in a fixed expanding
generating set, but this formal word factorization is not enough.  A single
word is a product of unitary permutation operators and still has norm one.
Expansion comes from averaging over alternatives at every step.  Therefore
property 1 of `(SERI)` requires an arithmetic **iterated averaging** identity,
not merely a group-theoretic factorization of inversion.

The currently expanded Ratios remainder fails this depth test: it has long
coefficient ranges but only `O(1)` transfer depth.  A successful derivation
of `(SERI)` must introduce genuine repeated averaging, for example through
an exact multistage decomposition whose conditional measures stay
Zariski-dense and whose signed coefficient variation satisfies `(ST8)`.

## 8. What is proved and what remains open

The operator implication

`(SERI) -> (PCA-R) -> parity-inverted Ratios error`

is rigorous.  No present theorem supplies `(SERI)` for the Dirichlet `2/2`
Ratios remainder.  The current Kloosterman-fraction bounds estimate one
bilinear layer directly; they do not produce a logarithmic sequence of
uniformly gapped transfers.  Bourgain--Varju supplies the group expansion
once a fixed Zariski-dense word measure is present, but not the arithmetic
word decomposition `(ST11)`.

This is nevertheless a narrower research target than an unspecified new
tensor invariant.  It says exactly how a noncommutative spectral theory
could create the missing power saving and exactly why ordinary Strassen
regularization cannot do so.

## 9. Primary sources

- J. Bourgain and P. P. Varju, *Expansion in SL_d(Z/qZ), q arbitrary*,
  arXiv:1006.3365.
- J. Bourgain and A. Kontorovich, *Beyond Expansion IV: Traces of Thin
  Semigroups*, arXiv:1310.7190, for congruence transfer operators and the
  distinction between expansion and stronger distribution estimates.
- A. Dong, N. Robles and D. Zeindler, *Bilinear forms with Kloosterman
  fractions and applications*, arXiv:2601.00292, for the current direct
  bilinear Kloosterman-fraction technology.

## 10. Verification

`verify_sequential_transfer_expander.py` checks `(ST2)` on complex cyclic
convolutions, the exact eigenvalue in `(ST10)`, sequential gap
accumulation, the global-mean-zero versus fully-centered tensor norms, and
the logarithmic-depth exponent in `(ST7)`.
