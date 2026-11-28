# The Dickman Stopping Mode

## 1. Exact two-state formula

Let

`J_P(n)=1_(n_P=1)`, `a_P=exp(gamma)/c_P`,               `(1.1)`

where `n_P` is the full stopped-supply part and
`c_P=product_(p in P)(1-1/p)^(-1)`.  Define the supply-prime-power term

`Pi_P(n)=sum_(p in P,k>=1) (log p)1_(n=p^k)`.           `(1.2)`

For every integer `n`, the ordinary von Mangoldt weight has the exact
partition

`Lambda(n)=Lambda_P(n)J_P(n)+Pi_P(n)`.                 `(1.3)`

Indeed, if the `P`-free part is a prime power and `n_P=1`, the first term is
`Lambda(n)`; if `n` is a power of a supply prime, the second term is
`Lambda(n)`; in every other case all three weights vanish.

With `R_P=a_P Lambda_P` and `D_P=Lambda-R_P`, (1.3) gives

`D_P(n)=Lambda_P(n)(J_P(n)-a_P)+Pi_P(n)`.              `(1.4)`

Thus the stopped correction is one global centered avoidance bit plus a
sparse prime-power endpoint term.

## 2. Finite-scale Bernoulli law

Use the positive measure

`d nu_N(n)=Lambda_P(n)/Psi_P(N)`, `1<=n<=N`.            `(2.1)`

The mass of `J_P=1` is

`sum_(n<=N)Lambda_P(n)J_P(n)=psi_(P^c)(N)=N+o(N)`,     `(2.2)`

while the Dickman theorem gives

`Psi_P(N)=exp(-gamma)c_P N(1+o(1))`.                   `(2.3)`

Consequently

`E_(nu_N)J_P=a_P+o(a_P)`.                              `(2.4)`

Since `J_P` is binary,

`E_(nu_N)(J_P-a_P)^2
 =a_P(1-a_P)+o(a_P)`.                                  `(2.5)`

Mertens' theorem gives

`a_P=(exp(gamma)+o(1))log Y/log Z
 asymp log log N/log N`.                               `(2.6)`

Thus multiplication by the **unscaled** centered stopping mode has
`L2(nu_N)` size

`sqrt(a_P(1-a_P))
 =(log N)^(-1/2+o(1))`.                                `(2.7)`

The same calculation is uniform for prefix cutoffs `theta N` with theta in
a fixed compact subset of `(0,1]`.

## 3. Prime-power correction is spectrally negligible

The critical feature norms satisfy

`||a_t||<<t^(-1/2-alpha_N)+t^(-1/2-beta)`.              `(3.1)`

For first powers, `p<=Z`, so their reflected partner is comparable to `N`.
Summing the rank-one trace norms with the trivial bound
`Lambda_P<=log N` gives

`<<log N/sqrt(N) sum_(p<=Z)(log p)/sqrt(p)
 <<N^(-1/4)log^C N=o(1)`.                              `(3.2)`

For squares, `p^2<=Z^2=N/D^2`, and the same argument gives

`<<log N/sqrt(N) sum_(p<=Z)(log p)/p=o(1)`.             `(3.3)`

For powers `p^k>N/D^2`, one has `k>=3` and `p<=N^(1/3)`.
Using `1/sqrt(t(N-t))`, splitting at `t=N/2`, and bounding the number of
such prime powers trivially gives

`O(N^(-1/6)log^C N)=o(1)`.                              `(3.4)`

The same estimates hold after swapping the endpoints. Therefore every
critical atomic operator containing a `Pi_P` leg has trace norm `o(1)`,
hence `o(S(N))`.

This estimate uses only the bounded von Mangoldt size on the opposite leg;
it is uniform in the even target `N`.

## 4. Normalization obstruction

Remove the negligible `Pi_P` term. Since the mean-one rough leg is

`R_P=a_P Lambda_P`,                                    `(4.1)`

the correction leg is actually

`D_P=R_P (J_P-a_P)/a_P`.                               `(4.2)`

Consequently its multiplier relative to the genuinely normalized rough leg
has squared norm

`E_(nu_N)[((J_P-a_P)/a_P)^2]
 =(1-a_P)/a_P+o(1/a_P)`.                               `(4.3)`

Its logarithmic norm is therefore

`-(1/2)log a_P
 =+(1/2+o(1))log log N`.                               `(4.4)`

Thus the finite-scale mean normalization reverses the apparent gain: the
stopping mode is **expansive** by `a_P^(-1/2)` relative to `R_P`. The negative
energy of the unscaled Bernoulli mode is more than spent when the inflated
rough mean is normalized. There is no free local contraction.

## 5. Required rough-incidence contraction

To insert the expansive stopping mode into the fixed-total operator trace,
the adjacent centered incidence map must supply a compensating arithmetic
contraction.

Write `U_N^(P)` for the reflected incidence/feature map carrying a rough
endpoint `n` to its partner `N-n`, including the exact local-density
normalization and Hardy feature. The missing estimate is

`||U_N^(P)||
 <=a_P^(1/2)(log N)^(-c)`                               `(DRC)`

uniformly on the finite Hardy blocks after the `D_N+K_N` model subtraction.

for some fixed `c>0`. If `(DRC)` holds, the ideal property and (4.3) give

`||K_N^(mix)||
 <<S(N)(log N)^(-c)(log log N)^C=o(S(N))`,             `(5.1)`

and prove `(RSD)` from
`rough-success-centered-decomposition.md`.

## 6. What remains

The stopping mode quantifies the exact normalization price; it does not
prove `(DRC)`. A naive Schur bound for `U_N^(P)` gives only order one and
therefore loses the factor `a_P^(-1/2)`. Recovering that factor plus a fixed
logarithmic saving is an arithmetic part of the reflected trace theorem.

The remaining program is therefore sharply divided:

1. prove `(DRC)` for every mixed trace, using the determinant-free rank,
   forest, leaf-witness, and balanced-connector modules;
2. prove `(RRG)` for the pure rough--rough block.

The first target now has a verified local **cost**
`a_P^(-1/2)=(log N)^(1/2+o(1))`; the rank/forest/connector machinery must
overcome it. The second remains the irreducible fixed-total parity problem.
