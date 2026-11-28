# Archimedean Minimal-Godement Multiplier Target

## 1. Exact local operator to compute

At the real place, let `Psi_f` be the matrix test from
`archimedean-dual-weight-realization.md`, with multiplicative Mellin
transform `F(lambda)`.  Insert `E(Psi_f)` into the outer `2 x 3` Godement
layer of Yang's minimal Eisenstein section and take the inner `1 x 2`
Schwartz function to be the fixed spherical basic vector.

Yang's Type-I local dual integral is

`J_R(s,lambda;phi)`

`=int_(R^x)int_(R^x) W_(phi^iota)(diag(z,1,1)n_21(y)w)`

` *|z|^(2s-lambda-1/2)|y|^(lambda+1/2)d^x z d^x y`. `(AMGM1)`

After dividing the two standard local `L`-factors printed in Yang Lemma
7.3, define the normalized nested operator `A_infinity` by

`A_infinity F(lambda,epsilon)`

` =J_R^norm(0,lambda;phi_(Psi_f),epsilon)`.           `(AMGM2)`

The exact target is the diagonal multiplier identity

`A_infinity F(lambda,epsilon)`

` =m_epsilon(lambda)F(lambda,epsilon)`,               `(AMGM)`

for the two real parities `epsilon=0,1`.

Yang's statement `J_v proportional L_v L_v` at a general place does not
prove `(AMGM)`: the omitted proportionality factor is precisely the
vector-dependent function `m_epsilon(lambda)` required here.

## 2. Sufficient analytic properties

It is enough to prove the following for some fixed `delta>0`.

1. `m_epsilon` is holomorphic and nonzero on
   `|Re(lambda)|<=1/2+delta`, after the standard `L`-factors have been
   removed.
2. On vertical lines in that strip, `m_epsilon` and its inverse, together
   with every derivative needed by the Schwartz topology, grow at most like

   `(1+|t|)^A exp(C|t|)`.                             `(AMGM3)`

3. The formula uses the same Haar measures and inverse-transpose convention
   as the conductor transfer, so its endpoint values are not hidden scalar
   choices.

These conditions turn the Archimedean interface into an exact right-inverse
problem.  Put

`F_pre(lambda,epsilon)=F_0(lambda,epsilon)/m_epsilon(lambda)`. `(AMGM4)`

Since

`F_0(it,epsilon)=exp(-t^2)Q(-t^2)`                  `(AMGM5)`

and `(AMGM3)` loses at most `exp(C|t|)` times a polynomial, every derivative
of `(AMGM4)` still has faster-than-polynomial decay.  The inverse Mellin
construction therefore gives a multiplicative Schwartz function
`f_pre`, and `(AMGM)` sends its matrix test exactly to `F_0`.

## 3. Endpoint residues and determinant rescaling

If `m_epsilon(+/-1/2)` is finite and nonzero, division by it preserves the
fifth-order zeros of `F_0`.  Rational determinant compensation multiplies
the Mellin transform by an entire nonvanishing monomial `|h|^lambda`, which
also preserves those zeros.  Hence, after `(AMGM)` is proved, the same
Archimedean test simultaneously:

1. realizes Yang's minimal Type-I dual weight;
2. annihilates the two Han--Wu endpoint residues; and
3. remains stable over the full determinant register.

This would close `(GATI-infinity)`.  It would not by itself prove the global
distribution comparison `(YHCI)`.

## 4. Source-level frontier

The calculation must substitute Yang's nested minimal Godement section
`(e5.3)` into the generic Whittaker integral and then into `(f7.4)`.  The
order of operations matters:

1. apply the full maximal-unipotent Jacquet integral;
2. retain the first-column cutoff from the `2 x 3` Schwartz function;
3. carry out both outer Tate integrals;
4. divide only the two standard factors from Lemma 7.3;
5. identify the remaining parity Mellin multiplier.

Appealing only to the local functional equation or to Plancherel gives
neither the vector-dependent multiplier nor its endpoint jets.  The source
does not print `(AMGM)` for the present test.

## 5. Status and verification

`(AMGM)` is open.  The elementary functional-analytic implication
`(AMGM3) => F_0/m_epsilon is Mellin--Schwartz` is proved by Gaussian
domination and checked in
`verify_archimedean_minimal_godement_multiplier_target.py`.  That verifier
also checks preservation of the fifth-order endpoint zeros by a nonzero
multiplier and determinant monomial.  It does not compute
`m_epsilon(lambda)`.
