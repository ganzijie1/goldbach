# Jacobi Kernel as an Additive-Energy Problem

## 1. The reciprocal-difference identity

The rational phase produced by the valid Gauss-derivative amplification has
an elementary but decisive normal form:

`R(n,m)=mn/(m-n)=(1/n-1/m)^(-1)`.                      `(JAE1)`

Hence, after the inverse permutations `x=1/n`, `y=1/m`,

`psi(R(n,m))=bar(psi)(x-y)`.                            `(JAE2)`

The Jacobi kernel is therefore a compression of a character-weighted
additive-difference convolution.  On the full additive group `F_q`, the
matrix

`C_psi(x,y)=bar(psi)(x-y)`                              `(JAE3)`

is diagonal in additive Fourier modes.  Its zero mode vanishes and every
nonzero mode has eigenvalue of modulus `sqrt(q)`.  Compressing away the zero
coordinate gives the two size-one exceptional singular directions and the
otherwise `sqrt(q)` spectrum found in the Jacobi bridge.

This identifies the relevant outside subject: additive combinatorics and
finite-field incidence/energy estimates, not another positive tensor
spectrum.

## 2. Exact fiber size and the coefficient-free obstruction

For every `r in F_q^*`, the equation `R(n,m)=r` has exactly `q-2`
solutions in nonzero `n,m` with `n!=m`:

`m=rn/(r-n)`, `n in F_q^*\{r}`.                        `(JAE4)`

Thus `R` is perfectly balanced but highly many-to-one.  Flat fibers and the
flat additive Fourier spectrum explain why arbitrary coefficients can attain
the natural norm.  Any energy gain must use the actual Ratios coefficient
inside each fiber, not merely count the fibers.

## 3. Character moments are multiplicative energies

Put

`T_psi(z)=sum_(n!=m) z_n bar(z_m)psi(R(n,m))`.          `(JAE5)`

For every positive integer `k`, character orthogonality gives

`sum_(psi in Ghat)|T_psi(z)|^(2k)`

` =d sum z_(n_1)...z_(n_k) bar(z_(m_1)...z_(m_k))`

`      *bar(z_(n'_1)...z_(n'_k)) z_(m'_1)...z_(m'_k)`

over tuples satisfying

`prod_i R(n_i,m_i)=prod_i R(n'_i,m'_i)`.               `(JAE6)`

After `(JAE1)`, the constraint is equality of two products of additive
differences in reciprocal coordinates.  This is a weighted multiplicative
energy of the reciprocal-difference image.  It is the exact incidence object
that a high-moment proof of `(JACM-R)` must estimate.

## 4. Why the 2026 general trace-function theorem does not apply

Fouvry--Kowalski--Michel--Sawin, *Bilinear forms with trace functions*,
arXiv:2511.09459v4, proves its general Type II result for irreducible
trace-function sheaves with non-solvable geometric monodromy.  The simplified
range is `M,N>=q^delta`, `MN>=q^(3/4+delta)`.

For fixed `psi`, the function

`x -> psi(x/(1-x))`

is a rank-one Kummer trace function.  Its geometric monodromy is finite
cyclic, hence abelian and solvable.  It fails the theorem's central
hypothesis.  Pulling it back by fractional-linear maps or multiplying a fixed
number of such character phases remains rank one with solvable monodromy.
The general non-solvable stratification theorem therefore does not prove
`(JACM-R)`, regardless of the nominal length range.

Ping Xi's Jacobi-sum equidistribution theorem, arXiv:1809.04286, confirms
cancellation when Jacobi sums are sampled over sufficiently large character
sets.  It does not include the linked, shift-dependent Ratios weights
`Z(chi psi)bar(Z(chi))`; inserting those weights is exactly the covariance
problem under study.

## 5. Correct next target

The next proof module should estimate the weighted energy `(JAE6)` after
expanding the actual two numerator and two reciprocal polynomials.  A useful
bound must do all of the following:

1. exploit cancellation of the Mobius/product coefficient inside each
   `q-2`-point fiber `(JAE4)`;
2. count generic reciprocal-difference product incidences;
3. retain every deep prime-power `Delta^*` alignment stratum after conductor
   descent;
4. subtract the exact diagonal and one-swap configurations;
5. beat the amplifier threshold `theta>4eta` and all Mellin costs.

Call this weighted incidence statement `(RDE-R)`.  It is open.  Ordinary
sum-product expansion of the unweighted full field cannot suffice because
the map in `(JAE4)` is already perfectly balanced and the operator is flat.

## 6. Verification

`verify_jacobi_kernel_additive_energy.py` checks `(JAE1)--(JAE4)`, the full
additive Fourier spectrum, the compressed Jacobi spectrum, and the exact
second and fourth moment energy identities from `(JAE6)` for prime fields.
