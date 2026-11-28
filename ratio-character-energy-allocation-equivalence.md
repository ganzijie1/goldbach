# Ratio-Character Energy-Allocation Equivalence

## 1. A second character transform

Keep the notation of `quotient-character-second-chaos-interface.md`. For
`u in U_N` define the multiplicative-ratio fiber

`Q_u(z)=sum_(s in U_N)F_(us)(z)F_s(z)`.               `(RA1)`

Then direct expansion gives

`P_chi(z)P_(bar chi)(z)=sum_(u in U_N)chi(u)Q_u(z)`. `(RA2)`

The exact character model has an inverse transform

`M_u(z)=1/phi(N) sum_chi bar(chi(u))B_chi(z)`,

so `B_chi=sum_u chi(u)M_u`. Put

`W_u=Q_u-M_u`.                                        `(RA3)`

The centered second-chaos field is therefore just the multiplicative
Fourier transform

`Z_chi=sum_u chi(u)W_u`.                              `(RA4)`

All principal, imprimitive, nonunit and Gamma corrections must already be in
`M_u`; otherwise `(RA4)` is not the exact Li--Liu residual.

## 2. The selected target is one ratio fiber

Because `chi(-1)chi(u)=chi(-u)`, character orthogonality gives

`1/phi(N) sum_chi chi(-1)Z_chi=W_(-1)`.               `(RA5)`

Thus the selected target polynomial in `(QC7)` is exactly `zW_(-1)`. The
condition `u=-1` is the residue relation `r=-s`, hence `r+s=0 mod N`.

Plancherel in the character variable gives

`sum_chi||Z_chi||_2^2=phi(N)sum_u||W_u||_2^2`.        `(RA6)`

Consequently the diagonal prediction in `(QC-D)` is merely the mean ratio-
fiber energy

`D_2=1/phi(N)sum_u||W_u||_2^2`,                       `(RA7)`

whereas the actual selected energy is `||W_(-1)||_2^2`.

## 3. Exact form of the off-diagonal

The full signed double-character sum satisfies

`sum_(chi,psi)chi(-1)bar(psi(-1))<Z_chi,Z_psi>`

` =phi(N)^2||W_(-1)||_2^2`.                           `(RA8)`

Subtracting the character diagonal yields

`OD=phi(N)^2||W_(-1)||_2^2
    -phi(N)sum_u||W_u||_2^2`.                         `(RA9)`

Therefore `(CC2-ORTH)` is **equivalent** to

`|phi(N)||W_(-1)||_2^2-sum_u||W_u||_2^2|
 <<X^2(log X)^A`.                                     `(RA-EA)`

This is a centered energy-allocation theorem for the single ratio fiber
`u=-1`. It is the multiplicative-coordinate version of `(FEA)`, not an
independent consequence of character orthogonality.

## 4. What the reindexing does and does not buy

Writing `eta=chi bar(psi)` does diagonalize the inner character pair:

`sum_chi <Z_(eta chi),Z_chi>
 =phi(N)sum_u eta(u)||W_u||_2^2`.                     `(RA10)`

But the remaining parity sum over `eta` selects `u=-1` exactly. There is no
second large-sieve gain left to extract. In particular:

1. bounds for each `||Z_chi||_2` control only the average in `(RA7)`;
2. abstract character orthogonality proves `(RA5)--(RA10)` but not `(RA-EA)`;
3. a proof must show arithmetic equidistribution of the *centered* von
   Mangoldt ratio fibers, with the exact target/split model retained.

The coherent obstruction is now transparent: choose `W_u=0` except at
`u=-1`. Then every `Z_chi=chi(-1)W_(-1)`, and the missing factor is exactly
`phi(N)`. Conversely, equal fiber energies make `(RA-EA)` exact even when
the vectors `W_u` themselves are unrelated.

## 5. Refined arithmetic target

The high-frequency theorem `(OPT-L2*)` may be attacked in either of two
exactly equivalent forms:

1. cross-character second-chaos orthogonality `(3.1)+(CC2-ORTH)`;
2. optimal total centered fourth moment `(RA6)` plus the one-fiber allocation
   law `(RA-EA)`.

The second form is better suited to dispersion: opening `||W_(-1)||^2`
produces the fixed-sum four-prime correlation, while averaging over `u`
removes the residue constraint. It also states precisely what a BDH-like
theorem would need to prove. No currently audited theorem supplies this
centered ratio-fiber equidistribution at a growing fixed modulus.

## 6. Verification

`verify_ratio_character_energy_allocation.py` checks `(RA1)--(RA10)` for
random polynomial fibers on even cyclic unit groups, verifies the exact
off-diagonal identity after arbitrary model subtraction, and tests both the
coherent single-fiber obstruction and equal-energy saturation.
