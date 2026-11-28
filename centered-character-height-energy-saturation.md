# Centered Character-Height Energy Saturation

## 1. The complete label population is an approximate group

Li--Liu's character-height energy counts quadruples satisfying

`chi_1 chi_2=chi_3 chi_4`,
`|t_1+t_2-t_3-t_4|<=1`.                              `(CH1)`

Discretize the heights into unit bins.  If `H` is a character group of
order `Q` and `I_L={0,...,L-1}`, the complete low-amplitude population is
modeled by

`W=H x I_L`, `B=|W|=QL`.                             `(CH2)`

The exact additive energy of `H` is `Q^3`.  For the interval,

`E(I_L)=#{t_1+t_2=t_3+t_4}=(2L^3+L)/3`.              `(CH3)`

Therefore

`E(W)=Q^3(2L^3+L)/3=(2/3+O(L^(-2)))B^3`.             `(CH4)`

Allowing discrepancy at most one changes only the absolute constant.  Thus
the upper scale `E_1(W)<<B^3` in Lemma 5.2 is saturated by the complete low
population.  A positive energy argument cannot replace it by `B^2`.

## 2. Exact first-chaos centering does not help

Let `gamma` be any nontrivial character of `H` and choose any real `theta`.
Put

`a_(chi,t)=gamma(chi) exp(i theta t)`.                 `(CH5)`

Since `sum_(chi in H)gamma(chi)=0`, this field is exactly centered:

`sum_(chi,t)a_(chi,t)=0`.                             `(CH6)`

Nevertheless every exact collision in `(CH1)` has phase

`a_1 a_2 conjugate(a_3 a_4)=1`.                      `(CH7)`

Its weighted fourth energy is therefore exactly the unweighted value
`E(W)asymp B^3`.  Subtracting the two formal Wick pair counts, each of size
`B^2`, still leaves a leading `B^3+O(B^2)` connected remainder in this
deterministic example.

This distinction is essential: zero mean removes the constant first-chaos
mode, but a nontrivial first-chaos character squares to a coherent mode on
every pair-sum fiber.

## 3. Pair-label erasure is saturated on every fiber

Use the cyclic version `G` of the label group, of order `B`, and let
`a_g=gamma(g)` for a nontrivial character.  The tagged convolution at output
`h` has `B` orthogonal components

`v_h(g)=a_g a_(h-g)=gamma(h)`.                        `(CH8)`

Hence its tagged squared norm is `B`.  Erasing the pair label gives

`sum_gv_h(g)=B gamma(h)`,                             `(CH9)`

with squared norm `B^2`.  The loss is exactly `B` on every output fiber,
even though `sum_ga_g=0`.  Equivalently,

`(a*a)(h)=B gamma(h)`,
`||a*a||_2^2=B^3`.                                   `(CH10)`

Thus `(ECTC)` cannot follow from first-chaos centering.  The exact arithmetic
`D_N+K_N` subtraction must remove or decorrelate these coherent pair modes,
not merely the constant label mode.

## 4. Tensor powers preserve the obstruction

For `G^n` and the product character `gamma^(tensor n)`, the same identities
give

`||a^(tensor n)*a^(tensor n)||_2^2=B^(3n)`.           `(CH11)`

The per-copy cubic energy and the factor-`B` erasure loss are unchanged.
Ordinary Strassen asymptotics and the contractive Schatten spectrum therefore
do not reduce this coherent mode.

This is the character-height counterpart of label-erasure rigidity: tensor
powers amplify the alignment multiplicatively instead of averaging it away.

## 5. Consequence for the remaining theorem

The factor `B^2` between Li--Liu's low reconstruction and `(LL-FLAT)` cannot
be recovered from any combination of:

1. cardinality or positive additive-energy bounds for the low labels;
2. exact zero mean of the first-chaos label field;
3. subtraction of only the two abstract Wick pairings;
4. tensor powers or scalar-invariant asymptotic spectral points.

A valid proof must use arithmetic phase information showing that the actual
model-centered von Mangoldt pair field has negligible projection onto every
coherent low-frequency character-height pair mode.  In finite spectral form
this is `(PF-CAR)`; in label geometry it is the blockwise principal-angle law
`(LE-ANG)`; on the zero side it is `(ZCAR)`.

The new point is that the obstruction is not only the all-ones label vector.
Every nontrivial first-chaos character becomes all-ones after restricting its
square to a fixed pair-sum fiber.  Exact centering must therefore be imposed
after forming the Goldbach second chaos.

## 6. Verification

`verify_centered_character_height_energy_saturation.py` checks the interval
energy formula, the product energy, exact zero mean for all nontrivial cyclic
characters, phase-one collision weights, the convolution identity, the
factor-`B` erasure loss and its tensor-power persistence.
