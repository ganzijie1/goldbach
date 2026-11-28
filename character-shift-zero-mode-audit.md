# Character-Shift Amplifier Zero-Mode Audit

## 1. Exact Fourier form

Let `Ghat` have size `d`, let `A` be a set of `H` character shifts, and put

`B(chi)=sum_(eta in A)W(chi eta)`.

With

`What(a)=sum_chi W(chi)bar(chi(a))`,

`Ahat(a)=sum_(eta in A)eta(a)`,

Parseval gives

`d/H^2 sum_chi |B(chi)|^2`

` =H^(-2)sum_(a in F_q^*)|What(a)|^2|Ahat(a)|^2`.      `(CSZ1)`

At the trivial dual residue `a=1`, `Ahat(1)=H` and
`What(1)=sum_chi W(chi)`.  Therefore

right side of `(CSZ1)`

` =|sum_chi W(chi)|^2`

`  +H^(-2)sum_(a!=1)|What(a)|^2|Ahat(a)|^2`.           `(CSZ2)`

The Cauchy inequality `(GDJ1)` is exactly the assertion that the first term
is no larger than itself plus a nonnegative remainder.

## 2. Consequence

Character-shift averaging of a **complete** character family does not create
a spectral gap or an amplifier gain.  For `A=Ghat`, `B(chi)` is the constant
target sum and `(GDJ1)` is equality.  For a subgroup, `(CSZ1)` merely projects
onto its annihilator, which still contains the trivial dual residue.

The diagonal/off-diagonal expansion remains algebraically useful: its
off-diagonal pieces are the Gauss-derivative Jacobi correlations in
`gauss-derivative-jacobi-bridge.md`.  But proving that their signed aggregate
is small is already target-strength information.  The conditional diagonal
budget `theta>4eta` is valid only after that independent estimate; it is not
a gain supplied by Cauchy.

## 3. Corrected role of the Jacobi bridge

The exact identities `(GDJ2)--(GDJ8)` survive unchanged.  They provide:

1. a phase-sensitive description of what the off-diagonal correlations are;
2. a rational trace-function and reciprocal-difference formulation;
3. an interface for coefficient-sensitive estimates or exact main-term
   cancellation.

They do not reduce `(GPC-R)` to an easier coefficient-free moment.  A useful
next step must either:

1. break complete translation invariance through a genuinely incomplete or
   externally weighted character family already present in the Ratios
   formula;
2. prove the signed Jacobi aggregate with exact diagonal/swapped subtraction;
3. estimate `(GPC-R)` directly by a fixed-modulus root-number ratios theorem.

This correction withdraws any wording that the shift/Cauchy step itself
supplies an `H^(-1/2)` saving.

## 4. Primitive and parity restrictions do not remove the zero mode

At a prime modulus, extend the character vector by setting its principal
entry to zero. The primitive-character sum is then literally the complete
character-group sum of the extended vector, so `(CSZ1)--(CSZ2)` apply.

For even characters, work on the even-character subgroup and again set the
principal entry to zero. Odd characters form a complete torsor for that
subgroup. In both parity sectors the target remains the trivial dual
frequency of a complete finite group or torsor. At a composite modulus, the
primitive projector can likewise be absorbed into the vector before summing
over the full character group. Shifting moves the projector inside the
vector but does not remove the invariant total-sum zero mode.

Thus the actual primitive/even organization of the Ratios family creates no
bulk boundary on which a van der Corput amplifier could gain. Any useful
incompleteness must come from an additional external weight not already
absorbed into the character vector.

## 5. Verification

`verify_character_shift_zero_mode.py` checks `(CSZ1)--(CSZ2)`, the exact
diagonal/off-diagonal expansion, subgroup annihilators and equality for the
full character-shift group.
