# Reflected Dirichlet zero-pair route

## 1. Correction to the first zero-correlation audit

The distinction between a sum phase `gamma+eta` and a difference phase
`gamma-eta` is real at the level of the Goldbach explicit formula, but it is
not by itself an invariant obstruction.

Complex conjugation gives

`L(1/2+i eta,psi)=0  =>  L(1/2-i eta,conjugate(psi))=0`.

Therefore, for any coefficient arrays `a_chi(gamma)` and `b_psi(eta)`,

`sum_(gamma in Z_chi, eta in Z_psi)`

`a_chi(gamma)b_psi(eta)x^(i(gamma+eta))`

equals

`sum_(gamma in Z_chi, eta' in Z_conjugate(psi))`

`a_chi(gamma)b_psi(-eta')x^(i(gamma-eta'))`.

Thus a sum-oriented statistic is exactly a cross-character difference
statistic after reflecting the second zero family. The Goldbach diagonal
`gamma+eta=0` becomes the ordinary pair-correlation diagonal `gamma=eta'`.

The real issue is what happens to the weights. The reflected coefficient is
`b_psi(-eta')`, and the character label changes from `psi` to
`conjugate(psi)`. Only when the spectral weight depends on `gamma+eta` alone
does it become the standard translation-invariant difference weight without
additional data.

## 2. The closest existing theorem

Kandhil--Languasco--Moree, *Pair Correlation of zeros of Dirichlet
L-Functions: A path towards the Montgomery and Elliott-Halberstam
Conjectures* (arXiv:2411.19762), is directly relevant. Under GRH it studies
cross correlations between zeros of `L(s,chi_1)` and `L(s,chi_2)`, includes
both positive and negative ordinates, and sums over character pairs. This is
important because an individual complex Dirichlet `L`-function need not have
a zero set symmetric about the real axis; the symmetry closes only after
passing to the conjugate character.

The paper proves nontrivial estimates and asymptotics in specified parameter
ranges. Its stronger conjectural bound

`F_q(x,T) << phi(q) T x^epsilon`

would imply a corrected Montgomery conjecture for primes in arithmetic
progressions up to `q<=x^(1-epsilon)`, and hence Elliott--Halberstam. This
demonstrates that family pair correlation can transfer real information from
zeros to primes beyond GRH.

It does not state the fixed-target Goldbach covariance `(LC4)`.

## 3. Weight comparison with the Goldbach modes

After the exact low additive-mode lift, the relevant arithmetic coefficients
are not unweighted character averages. They contain:

1. the centered even-character weights `d_m=c_m-c_0` for `1<=m<=K`, plus
   the separate terminal parity anti-diagonal;
2. the generalized Gauss/conductor coefficients at the actual even modulus;
3. boundary-length logarithmic-derivative tests coming from `Lambda`;
4. Hardy/Beta weights and the exact continuous-model subtraction;
5. the fixed target phase and the rational-arc denominator sums.

After reflecting the second zero family, these become a weighted cross
correlation of `chi` with `conjugate(psi)`. The character-pair weight used in
the audited pair-correlation theorem is tailored to prime counts in a residue
class. It is not an arbitrary-coefficient large-sieve theorem for the full
matrix of weights above.

In particular, deriving Elliott--Halberstam does not by itself prove binary
Goldbach. Elliott--Halberstam is an average distribution theorem for one
prime variable in arithmetic progressions; the fixed-total two-prime
correlation retains the parity/fixed-coefficient obstruction.

## 4. Exact conditional bridge

Let `Z_chi` be the critical ordinates and let `A_(m,chi)(gamma;N)` denote the
coefficient produced by inserting the character explicit formula into the
`m`th shifted Goldbach mode after pole and continuous-model removal. Define
the reflected kernel

`K_m(chi,conjugate(psi);gamma,eta';N)`

`=A_(m,chi)(gamma;N) A_(0,psi)(-eta';N)`.

The quadratic zero contribution is a difference-phase sum

`Z_m(N)=sum_(chi,psi) sum_(gamma in Z_chi, eta' in Z_conjugate(psi))`

`K_m(...) exp(i(gamma-eta')log N)`.

The diagonal `gamma=eta'` is not discarded: it must be evaluated and matched
with the exact arithmetic/Beta model. Call the remaining centered expression
`Z_m^circ(N)`.

A sufficient zero theorem for the low-mode route is

`sum_(m=0)^K |Z_m^circ(N)+linear_zero_m(N)+arc_error_m(N)|^2`

`=o(delta_N^2)`                                                   `(RZPC)`

at the normalization fixed in `low-additive-mode-character-lift.md`, uniformly
for every admissible target `N` and some `K=log^A N` compatible with `(PLHF)`.

This is not presented as a proved estimate. It is an exact interface: the
explicit formula must identify the displayed coefficients and bound the
linear/arc errors before a pair-correlation theorem can be applied.

## 5. Why the existing pair-correlation conjecture is still insufficient

The known/conjectured `F_q` statistics provide a scalar character-weighted
average with a standard smooth difference kernel. `(RZPC)` requires a
finite matrix of target-dependent weights and a centered diagonal. To derive
it from an `F_q` theorem one would need at least:

- uniformity for the fixed modulus/denominator regime produced by the arcs;
- stability under the `K=polylog(N)` Gauss-weight vectors;
- a bilinear or operator-valued extension controlling arbitrary combinations
  of the surviving modes;
- exact diagonal evaluation after the odd projector and model subtraction;
- an error smaller than the spectral threshold, not merely enough for an
  average prime-distribution theorem.

The 2024 theorem/conjecture does not provide these five statements. Its
cross-character, two-sided setup is nevertheless the closest existing zero
statistic found so far, and it identifies a plausible analytic program:
prove a **weighted reflected pair-correlation large sieve** rather than invent
a new tensor norm.

## 6. Status

The reflection identity repairs the earlier claim that sum orientation alone
blocks pair correlation. It also sharpens the remaining gap: `(LC4)` would
follow from the weighted, centered, fixed-target extension `(RZPC)` plus the
already isolated explicit-formula error bounds. Neither GRH nor the currently
published/conjectured scalar family statistic proves that extension.

`verify_reflected_zero_pair_route.py` checks the reflection identity, diagonal
mapping and weighted cross-family version on finite synthetic zero sets.
