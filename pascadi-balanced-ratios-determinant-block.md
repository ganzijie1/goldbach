# Pascadi's Balanced Determinant Block in the `2/2` Ratios Expansion

## 1. The four-variable block

Let `q` be prime and let all four variables lie in dyadic intervals of a
common length

`N asymp q^(1/2)`.

For shifts

`Re(a)=Re(b)=1/2`, `Re(s)=Re(t)=1/2+eta`, `eta>=0`,

consider the separated ordinary-Ratios block

`B_chi=sum_(m,n,z,l) m^(-a)n^(-b)mu(z)z^(-s)mu(l)l^(-t)`

`       *W_1(m/N)W_2(n/N) chi(mz)bar(chi(nl)).`       `(PBR1)`

Here `W_1,W_2` are fixed smooth functions supported in a compact subinterval
of `(1,2)`.  Imaginary shifts of polylogarithmic height are allowed: their
derivative losses are `q^o(1)`.

Prime-character orthogonality turns the nonprincipal family average into

`(q-1) sum_(mz==nl mod q) (...) - sum_(m,n,z,l)(...).` `(PBR2)`

The second term is the exact principal-character correction.  Every
nonzero lift in the first term has the determinant form

`m z-n l=hq=Delta.`                                  `(PBR3)`

With Pascadi's notation choose

`m_1=m`, `m_2=n`, `n_1=l`, `n_2=z`.

Thus `(PBR3)` is exactly `m_1n_2-m_2n_1=Delta`.  The two approximate-
functional-equation variables `m,n` are the smooth determinant legs, while
the two Mobius reciprocal variables `l,z` are the arbitrary coefficient
legs.  Unlike the four-prime determinant application, no prime weight has
to replace a smooth leg here.

## 2. Exact normalization of Pascadi's estimate

Pascadi's Theorem 5.3 subtracts its explicit Poisson zero-frequency main
term and bounds the remainder by

`||alpha||_2||beta||_2 N^o(1) min{N^(19/20),`

` N^(11/12)+N^(7/8)|Delta|^(1/32)+|Delta|^(1/2)}.`   `(PBR4)`

Take

`alpha_l=mu(l)l^(-t)`, `beta_z=mu(z)z^(-s)`.

On a dyadic interval,

`||alpha||_2,||beta||_2 <<N^(-eta).`                 `(PBR5)`

Write `m^(-a)=N^(-a)(m/N)^(-a)` and similarly for `n`.
The two smooth legs therefore contribute the external absolute factor
`N^(-1)`.  At the balanced lift `|Delta|asymp qasymp N^2`, the second entry
of `(PBR4)` contains `|Delta|^(1/2)asymp N`; the minimum selects
`N^(19/20)`.  Hence the centered remainder for one nonzero lift is

`N^(-1) N^(-2eta) N^(19/20+epsilon)`

` =N^(-1/20-2eta+epsilon).`                          `(PBR6)`

The support of the four dyadic variables permits only `O(1)` values of
`h`, and `(PBR2)` contributes the factor `q-1`.  Summing all nonzero lifts
therefore gives the proved balanced-block bound

`O(q N^(-1/20-2eta+epsilon))`

` =O(q^(1-1/40-eta+epsilon)).`                       `(PBR7)`

At `eta=0` this is the same `q^(-1/40)` relative saving found in the
two-prime endpoint audit.  If the later Mellin displacement costs
`q^(2eta)`, `(PBR7)` still leaves the saving

`q^(-1/40+eta+epsilon)`                              `(PBR8)`

provided `eta<1/40`.  Equivalently, the pre-Mellin saving
`omega=1/40+eta` satisfies the required inequality `omega>2eta` exactly
in that range.

## 3. What has now been proved

This closes a genuine local face of the ordinary fixed-conductor `2/2`
Ratios off-diagonal:

1. both numerator legs may be the actual smooth approximate-functional-
   equation weights;
2. both reciprocal legs may carry the actual Mobius coefficients;
3. the determinant shift may have the critical size `Delta asymp q`;
4. the centered cuspidal/nonzero-frequency remainder has a fixed power
   saving, uniform for polylogarithmic-height shifts.

The result is arithmetic and phase-sensitive.  OpenAI's Euclidean tensor
prices and Strassen spectral points may propagate this saving through
direct sums and tensor products, but they do not create `(PBR7)`; the
automorphic Kloosterman spectrum does.

## 4. Why this is not yet the full Ratios theorem

Three global steps remain.

First, Pascadi centers each fixed determinant layer by its Poisson
zero-frequency term.  The sum of those local main terms must still be
identified, without absolute values, with the exact diagonal and swapped
Euler products in the primitive `2/2` Ratios conjecture.  That identity is
not asserted by Theorem 5.3.

Second, the full inverse-`L` expansion has dyadic reciprocal blocks far
outside `z,l asymp q^(1/2)`.  Theorem 5.3 in the form used above has four
comparable lengths; padding a much shorter leg to the largest scale would
make the smooth weights scale-dependent and does not prove an unbalanced
estimate.  The ultra-long GRH progression theorem closes only a remote
tail, leaving intermediate unbalanced blocks.

Third, composite primitive conductors produce divisor/conductor layers in
the orthogonality formula.  Their zero frequencies, descended moduli and
dual numerator placement required by parity inversion must be assembled
with the same saving.

Consequently `(PBR7)` is a proved local component of `(NAA-R)`, not a proof
of the full fixed-conductor Ratios asymptotic or of the projected Li--Liu
spectral hypothesis.  The remaining theorem is now narrower: an
unbalanced determinant estimate with two smooth numerator legs and two
Mobius legs, together with exact Ratios-main-term and conductor-layer
assembly.

## 5. Primary source and verification

- A. Pascadi, *Sums of Kloosterman fractions and applications*,
  arXiv:2611.34917v1, Theorem 5.3 and its Poisson/Kuznetsov proof,
  `https://arxiv.org/abs/2611.34917`.

`verify_pascadi_balanced_ratios_block.py` checks the determinant-variable
mapping, prime-character orthogonality, lift count, dyadic reciprocal norms
and every exponent conversion in `(PBR5)--(PBR8)`.
