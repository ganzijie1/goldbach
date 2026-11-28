# Crofton--Schatten Euclidean Energy

## 1. Motivation

OpenAI's Euclidean tensor price has the correct geometry and direct-sum
spectral laws, but ordinary tensor restriction makes it invariant under every
nonzero scalar rescaling.  The contractive Schatten spectrum retains
amplitude, but `contractive-asymptotic-spectrum.md` previously had no
Euclidean placement theorem.

This note gives an exact bridge.  It is an energy rather than a Strassen
spectral point because direct sums obey a log-sum-exp law instead of exact
additivity.  Tensor products, local contractions, shared-label geometry, and
absolute scale are all retained.

## 2. Definition

Let a finite tensor `T` have legs placed at sites

`x=(x_1,...,x_r)`

in a finite-dimensional real Hilbert space.  For an oriented affine
hyperplane cut `(theta,t)`, put on the left the legs with
`<theta,x_i><t` and on the right the remaining legs.  Ignore cuts that put
all legs on one side.  Let

`Flat_(theta,t)(T)`

be the resulting matrix flattening.  For `p>=1`, define

`F_(p,theta,t)(T)=Tr(|Flat_(theta,t)(T)|^p)`.

Normalize the invariant Crofton measure `dnu(theta,t)` so that the measure of
the cuts separating a finite site set `S` is its normalized mean width
`W(S)`, with a segment having width equal to its length.  Define

`H_p(T;x)=int log F_(p,theta,t)(T) dnu(theta,t)`.         `(2.1)`

The integral is finite for every nonzero finite tensor because the placement
induces only finitely many bipartitions, each on a finite-measure set of
cuts.  Natural logarithms are used; division by `log 2` gives bit prices.

## 3. Exact laws

### Tensor products

If `T` and `U` have colocated legs, every cut flattening satisfies

`Flat(T tensor U)=Flat(T) tensor Flat(U)`.

Schatten multiplicativity gives

`H_p(T tensor U;x)=H_p(T;x)+H_p(U;x)`.                  `(3.1)`

### Local contractive monotonicity

Apply a contraction at every tensor leg.  Across each cut their tensor
products form left and right contractions.  The Schatten ideal inequality
therefore gives

`H_p((tensor_i A_i)T;x)<=H_p(T;x)`                      `(3.2)`

whenever every `||A_i||_op<=1`.

### Scalar sensitivity

Every flattening satisfies

`F_(p,theta,t)(cT)=|c|^p F_(p,theta,t)(T)`.

Since the total separating-cut measure is `W(S)`, where `S` is the set of
occupied sites,

`H_p(cT;x)=H_p(T;x)+pW(S)log|c|`.                       `(3.3)`

This is the exact property missing from ordinary Strassen/OpenAI prices.

### Shared labels

Let

`Delta_q=sum_(j=1)^q e_j tensor ... tensor e_j`

share one `q`-valued label among the occupied sites.  Every separating
flattening has `q` singular values equal to one.  Hence

`F_(p,theta,t)(Delta_q)=q`

for every `p>=1`, and

`H_p(Delta_q;x)=W(S)log q`.                             `(3.4)`

Thus the OpenAI normalized-mean-width formula survives exactly.

### Direct sums

For a direct sum at every leg, each flattening is block diagonal, so

`F_cut(T direct_sum U)=F_cut(T)+F_cut(U)`.               `(3.5)`

Consequently `H_p` obeys the exact integrated log-sum-exp law

`H_p(T direct_sum U)
 =int log(F_cut(T)+F_cut(U))dnu`.                        `(3.6)`

It is not generally equal to `H_p(T)+H_p(U)`.  Pointwise,

`max(log F_cut(T),log F_cut(U))
 <=log(F_cut(T)+F_cut(U))
 <=max(log F_cut(T),log F_cut(U))+log 2`.                `(3.7)`

This entropy penalty is precisely what appears when signed arithmetic
alternatives are replaced by a direct sum.

## 4. Recovery of operator norm

Place the two legs of a matrix `A` at sites distance `d`.  Every cut that
separates them produces the same matrix flattening and the separating cuts
have measure `d`.  Therefore

`H_p(A;x)=d log Tr(|A|^p)`.                              `(4.1)`

It follows that

`lim_(p->infinity) H_p(A;x)/p=d log ||A||_op`.           `(4.2)`

Thus, at unit separation, the high-`p` Crofton--Schatten energy recovers the
exact Li--Liu operator norm.  The construction is not merely analogous to
their spectral hypothesis; it measures the required norm.

For a general placement, the same limit is the Crofton integral of the log
operator norms of all cut flattenings.  Since only finitely many partitions
occur, the limit passes through the integral.

## 5. Network inequality

Suppose a tensor network is assembled from local tensors by tensor products
and contractive edge contractions, with no additive branching.  Repeated use
of (3.1)--(3.2) gives

`H_p(T_output)<=sum_v H_p(T_v)`.                         `(5.1)`

If the construction is a signed sum of `m` alternatives, replacing the sum
by a direct sum and then applying the summation map incurs the pointwise
log-sum-exp cost in (3.7), at most one `log m` entropy term times the relevant
cut measure when all alternatives have a common cutwise bound.

This supplies a rigorous norm-sensitive version of Euclidean network
bookkeeping.  It also shows why opening a sieve into exponentially many
signed alternatives is fatal unless the alternatives are first grouped into
connected, cancelling tensors.

## 6. Application to the Goldbach program

For the order-two Li--Liu residual placed at unit distance,

`inf_(m>=1) exp(H_(2m)(T_N)/(2m))=||T_N||`              `(6.1)`

where the Crofton--Schatten energy of the Hilbert--Schmidt operator is taken
along its trace-class even powers.  Slow Hypothesis S is therefore equivalent
to the existence of `epsilon_N->0` such that

`inf_m H_(2m)(T_N)/(2m)
 <=log S(N)+log epsilon_N`.                              `(6.2)`

This is an exact Euclidean-price formulation that retains absolute scale.

However, the positive CRT covariance network does not prove (6.2):
`crt-contractive-spectrum-audit.md` shows that its whitened local operator
norm grows at least like `log z`.  Applying (5.1) can only reproduce that
growth.

A viable tensor proof must instead construct the centered connected residual
network after subtracting `D_N+K_N`, and prove that its local node energies
plus its branching entropy are `-omega(m)` at high trace order.  OpenAI's
Euclidean geometry then controls the routing of repeated character, prime,
and zero labels, while the missing negative energy must come from an
arithmetic connected-correlation theorem.

## 7. Status

The Crofton--Schatten bridge is proved by finite-dimensional Schatten and
Crofton identities.  It closes the structural gap between Euclidean
placement and scale-sensitive operator norms.  It does not by itself prove
the required connected-correlation estimate, so it is a new proof tool and
not a completion of Hypothesis S.
