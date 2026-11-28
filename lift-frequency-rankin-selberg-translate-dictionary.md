# Lift--Frequency Rankin--Selberg Translate Dictionary

## 1. The two short variables are the two translate registers

In the unbalanced determinant block, write

`m z-n l=kq`,                                         `(LRTD1)`

and after removing the common divisor and applying Poisson summation in a
smooth numerator variable, write the nonzero frequency as `j`.  On the top
coprime block the phase is

`e_v(-q j k bar(u))`.                                 `(LRTD2)`

BHKM's post-Voronoi phase is

`e(+- bar(Q) b r n/(a m))`.                           `(LRTD3)`

The exact substitution

`Q=u`, `a=b=1`, `m=v`, `r=qj`, `n=k`                 `(LRTD4)`

gives `(LRTD2)`, up to the displayed Voronoi sign.  Their additive
reciprocity identity

`e_u(-N bar(v)) e(N/(uv))=e_v(N bar(u))`, `N=qjk`,   `(LRTD5)`

then gives the conjugate orientation used in the rectangular target.

The spherical `GL(3) x GL(2)` Rankin--Selberg translates attached to
`(LRTD4)` are

`t_3(v,qj)=diag(vqj,qj,1)`,

`t_2(k)=diag(k,1)`.                                   `(LRTD6)`

At every prime `p`, put

`V=nu_p(v)`, `J=nu_p(qj)`, `K=nu_p(k)`.              `(LRTD7)`

The local translates in `(LRTD6)` are literally

`diag(p^(V+J),p^J,1)`, `diag(p^K,1)`,                `(LRTD8)`

which are the variables used in
`rankin-selberg-translated-whittaker-energy.md`.  Thus the determinant lift
`k` and Poisson frequency `j` have already been included in that theorem;
they are not an additional determinant-register sum.

## 2. Exact finite-vector expansion

Let `Phi_0` and `f_0` be factorizable spherical vectors away from the
conductor, and define the finite translate sums

`Phi_(beta,c)=sum_(v,j) beta_v c_j pi_3(t_3(v,qj))Phi_0`, `(LRTD9)`

`f_d=sum_k d_k pi_2(t_2(k))f_0`.                       `(LRTD10)`

Linearity of the global Rankin--Selberg period gives exactly

`P(Phi_(beta,c),f_d)`

` =sum_(v,j,k) beta_v c_j d_k P(pi_3(t_3(v,qj))Phi_0,`

`                                  pi_2(t_2(k))f_0)`. `(LRTD11)`

For each pure translate the unfolded period is Eulerian.  Away from the
finite set of ramified/test places, its local factor is precisely
`Z_p(V,J,K)` from `(LRTD7)--(LRTD8)`.  Consequently the rational
compensation described in
`adelic-determinant-register-compensation.md` is already an exact
prime-by-prime translate identity on the generic open orbit.

At an unramified place, the finite standard/dual Hecke filters in
`gl3-casselman-shalika-interpolation.md` satisfy

`P_std(X)P_dual(Y) W=delta_(0,0)-delta_(1,1)`.        `(LRTD12)`

They therefore insert the linked numerator/inverse-Euler polynomials into
`(LRTD9)` exactly.  Diagonal inversion of `1-XY` has only divisor
multiplicity.  No unproved local fundamental lemma remains away from the
conductor.

## 3. Norm consequence

The exact local sample formula has `J` only in the unit phase
`omega_2^(-J)` and satisfies

`|Omega_p(V,J,K)|`

` <<(1+V+K)^4 p^(-(V+K)/2)`.                          `(LRTD13)`

After multiplication over primes and summation on
`v asymp X`, `j,k asymp H`, this gives

`sum_(v,j,k)|Omega(v,j,k)|^2 << H(XH)^epsilon`.       `(LRTD14)`

The complete good-prime/Archimedean generic restriction therefore costs
`H^(1/2+o(1))`.  The common external prime in `qj` is a fixed conductor
translation and does not enter the relative Gram at unramified places.

## 4. Conductor closure and remaining global equality

Equations `(LRTD4)--(LRTD14)` close the adelic compensation and Hecke
interpolation at every place away from `q`.  The formerly remaining
conductor identity was

`(CMEU_q)` the conductor component of the long-Weyl/Jacquet period of the
vector `(LRTD9)` equals, after the already identified character
permutations and Gram normalizations, the corrected incidence operator

`T_q=(q-1)^(-1)P B_1P`.                               `(LRTD15)`

This identity, including its boundary germs and exact Gram scalar, is now
proved by the split-torus/Kuznetsov transfer in
`sakellaridis-torus-kuznetsov-closure-audit.md`.

For the exact central test, the global non-generic Han Wu terms vanish.
The remaining step is nevertheless global: construct one correlated adelic
test whose geometric unfolding gives the centered determinant family and
whose regular spectral unfolding gives the translates above.  This is
`(GATI)` in `global-compensated-assembly-audit.md`.  The local dictionary
does not prove that synthesis identity.  No proof of `(ADRC11)`, the
projected Li--Liu hypothesis or Goldbach is claimed here.

## 5. Verification

`verify_lift_frequency_rankin_selberg_translate_dictionary.py` checks the
additive reciprocity identity, the BHKM phase substitution, every local
valuation in `(LRTD7)--(LRTD8)`, finite-vector linearity and the endpoint
exponent ledger.
