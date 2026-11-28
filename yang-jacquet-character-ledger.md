# Yang--Jacquet Character Ledger

## 1. Inputs from Yang

Yang (6.1), with the full-group correction to the printed (6.3), gives
the section Whittaker integrand

`chi(det g)|det g|^(1+mu_1) Psi([(0,g')]g)`

` *W_sigma(g'^(-1))chi(det g')|det g'|^(3/2+mu_1) dg'`. `(YJCL1)`

Yang (7.4) supplies the outer Tate weights

`xi omega omega'(rho)|rho|^(2s-lambda-1/2)`,

`xi(y)|y|^(lambda+1/2)`.                              `(YJCL2)`

The long-Weyl inverse-transpose conversion in
`maximal-eisenstein-hankel-reduction.md` contributes the central factor
`omega(rho)^(-1)`.  Hence, after replacing `W_(phi^iota)` by the original
Whittaker function, the effective rho character is

`xi omega'(rho)`.                                     `(YJCL2a)`

On the corrected open Jacquet cell take `g=w_Qn(beta,gamma)g_0(rho,y)`.
Since `det w_Q=det n=1` and `det g_0=rho^2`,

`det g=rho^2`.                                        `(YJCL3)`

With `C=g'H` and `det H=-beta rho`,

`det g'=det C/(-beta rho)`.                           `(YJCL4)`

## 2. Combined character and modulus weights

Multiplying the two `chi` factors in `(YJCL1)` gives exactly

`chi(-1)^(-1)chi(det C)chi(rho/beta)`.                `(YJCL5)`

The determinant absolute values in `(YJCL1)` give

`|det C|^(3/2+mu_1)|beta|^(-3/2-mu_1)`

` *|rho|^(1/2+mu_1)`.                                `(YJCL6)`

After inserting `(YJCL2)` and the cancellation `(YJCL2a)`, the complete
regular scalar ledger is

`chi(-1)^(-1)chi(det C)chi(rho/beta)`

` *xi omega'(rho)xi(y)`

` *|det C|^(3/2+mu_1)|beta|^(-3/2-mu_1)`

` *|rho|^(mu_1+2s-lambda)|y|^(lambda+1/2)`.           `(YJCL7)`

This multiplies

`Psi(C) 1_(O^2)(Cq) W_sigma(HC^(-1))bar(psi)(gamma)`

and the measures `dC d beta d gamma d^x rho d^x y`, up to the fixed Haar
normalizations.  On the regular set, additive `d beta` may be written as
`|beta|d^x beta`, shifting the multiplicative exponent of `beta` from
`-3/2-mu_1` to `-1/2-mu_1`.

## 3. Consequence for shell recombination

The `g=0` Whittaker phase `e_p(beta Yt)` is not summed against a flat
`beta` variable: `(YJCL7)` supplies `chi(beta)^(-1)` and the corresponding
Tate power.  Its unit-shell `beta` integral is therefore a genuine Gauss
transform.  Likewise, on the `g=-1` incidence shell, substituting
`rho=a(c_11+b_12Y)/b_12` transfers the `rho` characters in `(YJCL7)` to
the selected residue `a`.

This ledger makes a BFW match plausible but does not prove it.  The two
valuation shells remain additive contributions.  Their `beta,rho,Y`
character sums and their composition with the matrix-test character are
carried out in the shell-character and twisted-BFW modules.  The formerly
proposed regular-block bound `(TBIC-R)` is false at `q=113`; the viable
target must retain the projected residual channels or allow a larger
square-root constant.

No full `(GJH_p)`, `(MEU_p^diag)`, `(THCC)`, projected Li--Liu
hypothesis, or Goldbach theorem is claimed.

## 4. Verification

`verify_yang_jacquet_character_ledger.py` checks `(YJCL3)--(YJCL6)` over
sampled prime fields and exact rational exponent arithmetic, including
the determinant of the corrected Jacquet matrix and the combined powers
of `rho` and `beta`.
