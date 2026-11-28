# YDRT Boundary by Subtraction

## 1. Work in complete meromorphic germs

Let `CT` denote Yang's nested Cauchy coefficient extraction in
`(nu_1,nu_2,nu_3,s)`.  Before applying `CT`, group the complete Type-I
identity as

`Y_tot = Y_open + Y_bd`,                                  `(YBS1)`

where `Y_open` is the regular dual/open-orbit distribution and

`Y_bd=J_sing-J_degen+J_degen^dagger`

`     +(R_dual^+-R_dual^-)-(R_I^+-R_I^-)`.               `(YBS2)`

All symbols in `(YBS1)--(YBS2)` are complete meromorphic distribution
germs, including Haar constants, scattering matrices, principal-character
directions and collision derivatives.

For the exact two-piece AFE of the filtered Ratios moment, write

`R_tot = R_ctr + R_bd`,                                   `(YBS3)`

where `R_ctr` is the centered nonzero-determinant contribution and `R_bd`
is the sum of the direct, Poisson-zero and swapped projections.  The direct
and swapped diagonal Euler products and their exact parity/Gamma factors
are computed in `exact-afe-two-diagonal-ratios-main.md`; any separately
named zero-frequency term is included in `R_bd`, not discarded.

## 2. The subtraction lemma

Suppose one constructs maps between the two test spaces for which the
following identities hold as meromorphic germs before absolute values:

`(YTOT)  Y_tot = R_tot`,                                  `(YBS4)`

`(YOPEN) Y_open = R_ctr`.                                 `(YBS5)`

Subtracting `(YBS5)` from `(YBS4)` in the vector space of meromorphic
distributions gives

`Y_bd = R_bd`.                                            `(YBS6)`

Since `CT` is linear,

`CT(Y_bd)=CT(R_bd)`.                                      `(YBS7)`

Equation `(YBS7)` includes every derivative created when poles collide.
No individual Yang Weyl channel or printed residue needs to equal an
individual AFE diagonal.  Such a termwise assertion is generally stronger
than `(YBS7)` and is not required.

Conversely, `(YBS4)` together with `(YBS6)` implies `(YBS5)`.  Therefore,
once the total-moment dictionary is fixed, the full distributional
obligation `(YDRT)` is equivalent to the single regular open-orbit identity
`(YOPEN)`.

## 3. What is already closed

The following ingredients of `(YTOT)` and `(YOPEN)` are available:

1. `E_3=1 boxplus 1 boxplus 1` gives
   `L(s,E_3 times sigma)=L(s,sigma)^3` on the regular side;
2. the conductor crossing is the corrected
   `(p-1)^(-1)P B_1P` in natural Grams;
3. all good-prime Hecke--Mobius filters and the translated Whittaker sample
   energy are known;
4. the exact AFE gives the direct and swapped Ratios boundary products;
5. `(YUCT-AN)` proves that any exact same-test realization passes through
   the collision family with only `U^o(1)` cost.

## 4. Exact remaining theorem

Neither `(YTOT)` nor `(YOPEN)` follows merely by multiplying the closed
local identities.  They require one global correlated adelic synthesis
map whose:

1. uncentered dual distribution is the filtered Ratios total moment;
2. regular open orbit is the centered determinant family with all
   rational compensation factors retained;
3. source and target Grams are the same Grams used by the proved crossing
   and translated sample-energy bounds.

This is precisely the global arithmetic-test intertwiner isolated as
`(GATI)`/`(ADRC11)`.  The subtraction lemma shows that a separate six-Weyl
boundary comparison is not an additional theorem after `(YTOT)+(YOPEN)`.
It does not itself prove either identity, `(YDRT)`, the projected Li--Liu
hypothesis or Goldbach.

## 5. Verification

`verify_ydrt_boundary_by_subtraction.py` checks the implication and its
converse over exact rational vector-valued Laurent coefficients, verifies
commutation with coefficient extraction, and retains false guards for
`(YTOT)`, `(YOPEN)` and `(YDRT)`.
