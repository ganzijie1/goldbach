# Pair-correlation polarization gap

## 1. Scalar residue tests versus the Gauss-mode vector

The two-sided Dirichlet pair-correlation statistic audited in
`reflected-dirichlet-zero-pair-route.md` sums a cross-character matrix
`G=(G_(chi,psi))` with weights of the form

`conjugate(chi(a)) psi(a)`

for one reduced residue `a`. Let `d=phi(q)` and let

`U_(chi,a)=conjugate(chi(a))/sqrt(d)`

be the unitary character table. The scalar statistic at `a` is, up to the
normalization `d`, the `a`th diagonal entry of

`H=U^* G U`.

Thus uniform scalar estimates for every `a` reveal `diag(H)`. They do not
reveal the off-diagonal entries of `H`.

The additive-mode coefficient is

`c_m(chi)=sum_(a in U_q)e(ma/q)conjugate(chi(a))`

`=sqrt(d) (U v_m)_chi`,

where `v_m(a)=e(ma/q)`. Consequently its pair-correlation energy is

`c_m^* G c_m=d v_m^* H v_m`.

The vector `v_m` is dense in residue space. Controlling `diag(H)` is not
enough to control this quadratic form.

## 2. Sharp positive-semidefinite counterexample

This failure persists even if one grants positivity. Compare the two
positive-semidefinite residue-space matrices

`H_0=I_d`, `H_m=v_m v_m^*`.

Because every entry of `v_m` has modulus one,

`diag(H_0)=diag(H_m)=(1,...,1)`

and both matrices have trace `d`. Hence every scalar residue test and their
sum agree exactly.

However

`v_m^*H_0v_m=d`, `v_m^*H_mv_m=d^2`.

The same data permit a factor-`d=phi(q)` change in the required low-mode
energy. Conjugating back by `U` produces two positive-semidefinite
cross-character matrices with identical values on all tested character-table
columns and the same trace.

For a generic covariance this factor is fatal: the rank of the *mode family* is only `polylog(q)`, but
each mode vector is dense across `phi(q)` residues. Low mode count does not
turn diagonal tomography into an operator bound.

## 3. Generic polarization and the structured Gauss exception

For a generic dense residue vector, a pair-correlation theorem must provide one of the
following equivalent upgrades:

1. a two-residue kernel `F_q(a,b;x,T)` with sufficient uniformity in both
   `a` and `b`;
2. a bilinear estimate for arbitrary residue coefficient vectors;
3. an operator-norm estimate for the centered matrix `H-H_model`;
4. direct quadratic estimates on the finite Gauss vectors
   `v_0,...,v_K` together with their cross terms.

The fourth is a sufficient low-rank repair. By the polarization identity,
control of `v_m+zeta v_l` for `zeta in {1,-1,i,-i}` recovers every entry of
the compressed `(K+1)`-dimensional Gram matrix.

It is not necessary for `(LC4)`. That target is a sum of the individual
energies `|E_m|^2`. After the cumulative path coefficient is integrated by
parts, the raw-measure weight is `cos(2pi m u)-1`, so the relevant vector is
`d_m=c_m-c_0` on even characters. For even nonprincipal prime characters,
`c_m(chi)=sqrt(q)chi(m)epsilon(conjugate(chi))`. Hence one structured
root-number-twisted scalar estimate per mode suffices after the terminal
component is separated. This corrected route is developed in
`gauss-root-number-pair-correlation.md`.

The counterexample still explains why an untwisted scalar `F_q(a,T)` theorem
does not imply `(LC4)` by diagonal tomography alone. A proof may bypass full
polarization only by exploiting the special Gauss/root-number structure.

## 4. Relation to existing barriers

The example is the character-Fourier analogue of the compression barrier in
`openai-euclidean-probe-covariance-audit.md`. There, diagonal operator blocks
miss an off-diagonal norm. Here, all diagonal entries in a complete
orthonormal residue basis miss the coherent energy of a dense additive-mode
vector.

Unlike the generic barrier, a sufficient repair is small: only the
`K=polylog(q)` Gauss-mode compression is needed. One sufficient target is a
**polylogarithmic Gauss-polarized reflected pair-correlation theorem**. The
narrower structured alternative is the even root-number-twisted scalar target
`(ERPC)`.

## 5. Status

The polarization gap and its factor `phi(q)` are exact linear algebra. They do
not show that the desired number-theoretic estimate is false, nor that full
polarization is necessary. They show that a derivation from scalar pair
correlation must use additional structure; `(GRC3)` supplies exactly such a
structure for even nonprincipal primitive prime-modulus characters.

`verify_pair_correlation_polarization_gap.py` checks character-table
unitarity, the Gauss-vector transform, identical scalar tomography, equal
trace and the factor-`phi(q)` energy gap for prime and composite moduli.
